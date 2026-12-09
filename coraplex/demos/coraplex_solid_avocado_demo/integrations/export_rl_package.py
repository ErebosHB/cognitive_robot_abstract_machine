"""
Writes the solid avocado as a package for reinforcement learning that needs only mujoco
and numpy: the whole avocado with its pit variants and stages of ripeness, the avocado
pre-split along fixed planes, the parameters over ripening, the force laws a MuJoCo model
cannot express, and the package's own tests and README.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import shutil
import string
import xml.etree.ElementTree as ElementTree
from dataclasses import dataclass, field
from pathlib import Path

import avocado_physics
import manifold3d
import mujoco
import numpy as np
from demos.avocado_model import AvocadoMeshes, AvocadoModelFile
from demos.studio import SceneName
from fruit.appearance import AvocadoAppearance, FruitLook, PartSurface
from fruit.cutting import (
    CuttableFruit,
    CuttingPlane,
    FruitPart,
    FruitPiece,
    MassDistribution,
    PlaneSection,
)
from fruit.fruit_material import FruitMaterial
from fruit.mujoco_simulation import MuJoCoFruitSimulation
from fruit.random_pit import RandomPit
from fruit.resistance import MaterialResistance
from fruit.texture import AvocadoTexture, DrawnQuantity, TextureProperty
from krrood.patterns.path_enumeration import PathEnumeration
from PIL import Image
from semantic_digital_twin.semantic_annotations.qualities.quality import RipenessStage
from typing_extensions import Any

from integrations.exceptions import SegmentNameTaken
from integrations.export_ripeness_to_usd import RipenessLineup
from integrations.rl_package.randomize import (
    BoundaryFirmness,
    Constant,
    FirmnessRange,
    Friction,
    MassProperties,
    MaterialSection,
    ModelName,
    PackagePath,
    PropertyLaw,
    RipenessScale,
    RipenessTable,
    Side,
    SplitPlane,
    SplitPlanes,
    TableConstant,
    VariantFile,
    VariantInertial,
    Weld,
    collision_geom_prefix,
    skin_texture,
    variant_folder,
)

# %% names and files


class PackageSource(PathEnumeration):
    """
    The files of this repository the package is made from.
    """

    PHYSICS = Path(__file__).resolve().parents[1] / "avocado_physics.py"
    """
    The force laws a MuJoCo model cannot express.
    """

    RANDOMIZE = Path(__file__).resolve().parent / "rl_package" / "randomize.py"
    """
    Setting ripeness and pit variant on a loaded model.
    """

    PYTEST_SETTINGS = Path(__file__).resolve().parent / "rl_package" / "pytest.ini"
    """
    The settings that let pytest find the package's modules.
    """

    TESTS = Path(__file__).resolve().parent / "rl_package" / "tests" / "test_package.py"
    """
    The package's own tests, which skip outside a package the generator wrote.
    """

    SCHEMA = Path(__file__).resolve().parent / "rl_package" / "schema.json"
    """
    The JSON schema of the ripeness table.
    """

    PARAMETER_DESCRIPTIONS = (
        Path(__file__).resolve().parent / "rl_package" / "parameter_descriptions.json"
    )
    """
    The unit, meaning and source of each parameter, and the formulas of the force laws.
    """

    README_TEMPLATE = (
        Path(__file__).resolve().parent / "rl_package" / "readme_template.md"
    )
    """
    The package's README, with the numbers the package is written with left open.
    """

    LICENSE = AvocadoModelFile.LICENSE
    """
    The licence of the avocado's model.
    """

    NOTICE = AvocadoModelFile.NOTICE
    """
    Who made the avocado's model.
    """


# %% the package


@dataclass(kw_only=True)
class RlPackage:
    """
    The solid avocado for reinforcement learning, written to a folder.
    """

    output: Path
    """
    The package's folder.
    """

    variant_count: int = 16
    """
    Number of pit variants, grown from the seeds 0 upwards.
    """

    painting_seed: int = 0
    """
    Seed of the noise the paintings are drawn from.
    """

    cross_cuts: int = 4
    """
    Number of cuts across the long axis through each half of the pre-split avocado.
    """

    model_stage: RipenessStage = RipenessStage.RIPE
    """
    The stage of ripeness of the whole avocado's main model and of the pre-split one.
    """

    texture: AvocadoTexture = field(default_factory=AvocadoTexture)
    """
    How the avocado's texture follows its ripeness.
    """

    appearance: AvocadoAppearance = field(default_factory=AvocadoAppearance)
    """
    How the avocado looks.
    """

    random_pit: RandomPit = field(default_factory=RandomPit)
    """
    How the pit varies.
    """

    halving_normal: tuple[float, float, float] = (-1.0, 0.0, 0.0)
    """
    The normal of the plane through the pit's centre of mass that halves the pre-split
    avocado, in the avocado's frame.
    """

    halving_direction: tuple[float, float, float] = (0.0, 1.0, 0.0)
    """
    The direction a knife cuts the halving plane in, in the avocado's frame.
    """

    cross_direction: tuple[float, float, float] = (1.0, 0.0, 0.0)
    """
    The direction a knife cuts the planes across the long axis in, in the avocado's
    frame.
    """

    weld_time_constant: float = 0.004
    """
    Time constant of the welds between pieces of the pre-split avocado, in seconds.
    """

    cut_gap: float = 0.0005
    """
    Gap between the convex shapes of neighbouring pieces of the pre-split avocado, so
    that welded pieces do not touch, in metres.
    """

    drop_height: float = 0.001
    """
    Height above the floor the scenes let the avocado go from, in metres.
    """

    depth_step: float = 0.001
    """
    Spacing of the cut depths the planes' sections are measured at, in metres.
    """

    strip_width: float = 0.0001
    """
    Width of the strip of a section an edge length is measured over, in metres.
    """

    usd: bool = False
    """
    Whether to write the three stages of ripeness to USD as well.
    """

    def write(self) -> None:
        """
        Write every file of the package.
        """
        inertials = [
            self.write_variant(seed=seed) for seed in range(self.variant_count)
        ]
        fruit = self.avocado(seed=0)
        table = self.write_ripeness_table(fruit=fruit)
        self.write_textures(fruit=fruit, table=table)
        pose = self.resting_pose(whole=fruit.pieces[0])
        extents = fruit.pieces[0].outline.extents
        self.write_whole_models(fruit=fruit, table=table, pose=pose)
        planes = self.write_segmented(fruit=fruit, table=table, pose=pose)
        for source, target in {
            PackageSource.PHYSICS: PackagePath.PHYSICS,
            PackageSource.RANDOMIZE: PackagePath.RANDOMIZE,
            PackageSource.PYTEST_SETTINGS: PackagePath.PYTEST_SETTINGS,
            PackageSource.TESTS: PackagePath.TESTS,
            PackageSource.SCHEMA: PackagePath.SCHEMA,
            PackageSource.LICENSE: PackagePath.LICENSE,
            PackageSource.NOTICE: PackagePath.NOTICE,
        }.items():
            shutil.copyfile(source, self.package_file(path=target))
        self.write_readme(
            inertials=inertials, table=table, planes=planes, extents=extents
        )
        if self.usd:
            RipenessLineup(pit_seed=0, texture=self.texture).write(
                path=self.package_file(path=PackagePath.USD)
            )

    def package_file(self, *, path: str | Path) -> Path:
        """
        :param path: A file of the package, relative to its folder.
        :return: Where the file goes, its folder made if it was missing.
        """
        target = self.output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        return target

    def avocado(self, *, seed: int) -> CuttableFruit:
        """
        :param seed: The seed of the random pit.
        :return: The whole avocado with that pit, painted.
        """
        spec = AvocadoMeshes().spec()
        self.random_pit.apply_to(spec=spec, body_name=SceneName.AVOCADO, seed=seed)
        model = spec.compile()
        return CuttableFruit(
            simulation=MuJoCoFruitSimulation(
                spec=spec, model=model, data=mujoco.MjData(model)
            ),
            body_name=SceneName.AVOCADO,
            appearance=self.appearance,
        )

    def resting_pose(self, *, whole: FruitPiece) -> list[float]:
        """
        :param whole: The whole avocado.
        :return: The position and orientation of the avocado's frame that lays it on
            its side just above the floor, its x axis pointing down and its middle
            above the origin.
        """
        lowest, highest = whole.outline.bounds
        return [
            -(lowest[2] + highest[2]) / 2,
            -(lowest[1] + highest[1]) / 2,
            highest[0] + self.drop_height,
            np.sqrt(0.5),
            0.0,
            np.sqrt(0.5),
            0.0,
        ]

    @staticmethod
    def mass_properties(*, distribution: MassDistribution) -> MassProperties:
        """
        :param distribution: The mass distribution of a part or a piece.
        :return: The same, as the package's files hold it.
        """
        return MassProperties(
            mass=float(distribution.mass),
            centre=distribution.centre.tolist(),
            inertia=distribution.inertia.tolist(),
        )

    def contact_solref(
        self, *, fruit: CuttableFruit, mass: float, firmness: float
    ) -> np.ndarray:
        """
        :param fruit: An avocado, whose contact settings the package keeps.
        :param mass: Mass of the body whose contacts give, in kilograms.
        :param firmness: Firmness of the avocado, in newtons.
        :return: The ``solref`` of the body's convex shapes, as a cuttable fruit sets
            it.
        """
        return avocado_physics.contact_solref(
            mass=mass,
            firmness=firmness,
            press_depth=self.texture.press_depth,
            impedance=fruit.simulation.contact_impedance,
            timestep=fruit.simulation.model.opt.timestep,
            fastest_contact_steps=fruit.simulation.fastest_contact_steps,
        )

    # %% parameters

    def write_ripeness_table(self, *, fruit: CuttableFruit) -> RipenessTable:
        """
        Write how every property follows firmness, with its unit, spread and source.

        :param fruit: An avocado, whose contact settings and friction the table states.
        :return: The table written.
        """
        descriptions = json.loads(PackageSource.PARAMETER_DESCRIPTIONS.read_text())
        texture = self.texture
        constants = {
            TableConstant.PRESS_DEPTH: texture.press_depth,
            TableConstant.POISSON_RATIO: texture.poisson_ratio,
            TableConstant.SLICING_RELIEF: texture.slicing_relief,
            TableConstant.CONTACT_IMPEDANCE: fruit.simulation.contact_impedance,
            TableConstant.CRUSHED_IMPEDANCE: fruit.simulation.crushed_impedance,
            TableConstant.FASTEST_CONTACT_STEPS: fruit.simulation.fastest_contact_steps,
            TableConstant.CONTACT_RADIUS: fruit.contact_radius,
            TableConstant.RESTING_SPEED: MaterialResistance.resting_speed,
        }
        table = RipenessTable(
            firmness=FirmnessRange(
                hard=texture.hard_firmness,
                overripe=texture.overripe_firmness,
                **descriptions["firmness"],
            ),
            ripeness=RipenessScale(
                stages={
                    stage.name.lower(): [stage.value.lower, stage.value.upper]
                    for stage in RipenessStage
                },
                boundary_firmness=[
                    BoundaryFirmness(ripeness=position, firmness=value)
                    for position, value in sorted(texture.boundary_firmness.items())
                ],
                stage_middle_firmness={
                    stage.name.lower(): texture.firmness(ripeness=stage.value.center())
                    for stage in RipenessStage
                },
            ),
            properties={
                name: PropertyLaw(
                    hard=law.when_hard,
                    overripe=law.when_overripe,
                    relative_spread=law.relative_spread,
                    **descriptions["properties"][name],
                )
                for name, law in vars(texture).items()
                if isinstance(law, TextureProperty)
            },
            constants={
                name: Constant(value=value, **descriptions["constants"][name])
                for name, value in constants.items()
            },
            friction=Friction(
                coefficients=fruit.simulation.spec.find_default(
                    fruit.simulation.collision_class
                ).geom.friction.tolist(),
                **descriptions["friction"],
            ),
            formulas=descriptions["formulas"],
        )
        self.package_file(path=PackagePath.RIPENESS_TABLE).write_text(
            json.dumps(dataclasses.asdict(table), indent=2) + "\n"
        )
        return table

    # %% the whole avocado

    def write_variant(self, *, seed: int) -> VariantInertial:
        """
        Write a pit variant's painted part meshes, its convex shapes and its inertia.

        :param seed: The seed of its pit, which numbers the variant.
        :return: Its inertia, as written.
        """
        fruit = self.avocado(seed=seed)
        folder = variant_folder(variant=seed)
        whole = fruit.pieces[0]
        for part in whole.parts:
            self.write_obj(
                path=self.package_file(path=folder / f"{part.material}.obj"),
                surface=fruit.part_surface(part=part),
            )
        for number, hull in enumerate(fruit.collision_shapes(piece=whole)):
            self.write_obj(
                path=self.package_file(path=folder / f"collision_{number}.obj"),
                surface=PartSurface.from_triangle_mesh(mesh=hull),
            )
        pit = whole.part_of(material=FruitMaterial.PIT)
        self.write_obj(
            path=self.package_file(path=folder / VariantFile.PIT_COLLISION),
            surface=PartSurface.from_triangle_mesh(
                mesh=FruitPart.triangle_mesh_of(solid=pit.solid).convex_hull
            ),
        )
        inertial = VariantInertial(
            seed=seed,
            parts={
                str(part.material): self.mass_properties(
                    distribution=part.mass_distribution()
                )
                for part in whole.parts
            },
            total=self.mass_properties(distribution=whole.mass_distribution()),
        )
        self.package_file(path=folder / VariantFile.INERTIAL).write_text(
            json.dumps(dataclasses.asdict(inertial), indent=2) + "\n"
        )
        return inertial

    def write_textures(self, *, fruit: CuttableFruit, table: RipenessTable) -> None:
        """
        Paint the skin at the middle of each stage of ripeness, and the bumps of the
        skin, the flesh and the pit as at the main model's stage, into PNG files.

        :param fruit: The whole avocado whose shape the paintings follow.
        :param table: The ripeness table, whose stages the skin is painted at.
        """
        solids = {part.material: part.solid for part in fruit.pieces[0].parts}
        paintings = {}
        for stage, (lower, upper) in table.ripeness.stages.items():
            tissues = FruitLook.from_solids(
                appearance=self.appearance,
                solids=solids,
                ripening=(lower + upper) / 2,
                generator=DrawnQuantity.APPEARANCE.generator(seed=self.painting_seed),
            ).tissues
            paintings[skin_texture(stage=stage)] = tissues[FruitMaterial.SKIN].colour
            if stage == self.model_stage.name.lower():
                paintings[ModelName.SKIN_NORMAL_MAP] = tissues[FruitMaterial.SKIN].bumps
                paintings[ModelName.FLESH] = tissues[FruitMaterial.FLESH].colour
                paintings[ModelName.PIT] = tissues[FruitMaterial.PIT].colour
        for name, pixels in paintings.items():
            Image.fromarray(pixels).save(
                self.package_file(path=Path(PackagePath.TEXTURES) / f"{name}.png")
            )

    def write_whole_models(
        self, *, fruit: CuttableFruit, table: RipenessTable, pose: list[float]
    ) -> None:
        """
        Write the whole avocado's model at the main model's stage of ripeness, one at
        the middle of each stage, and a scene with the avocado lying on a floor.

        :param fruit: The whole avocado of the first variant.
        :param table: The ripeness table.
        :param pose: Where the scene lets the avocado go.
        """
        for stage in table.ripeness.stages:
            path = self.package_file(path=Path(PackagePath.STAGES) / f"{stage}.xml")
            self.write_xml(
                path=path,
                root=self.whole_model(fruit=fruit, table=table, stage=stage, path=path),
            )
        path = self.package_file(path=PackagePath.WHOLE_MODEL)
        self.write_xml(
            path=path,
            root=self.whole_model(
                fruit=fruit,
                table=table,
                stage=self.model_stage.name.lower(),
                path=path,
            ),
        )
        self.write_xml(
            path=self.package_file(path=PackagePath.WHOLE_SCENE),
            root=self.scene(model_file=path.name, pose=pose, body_count=1),
        )

    def whole_model(
        self, *, fruit: CuttableFruit, table: RipenessTable, stage: str, path: Path
    ) -> ElementTree.Element:
        """
        :param fruit: The whole avocado of the first variant.
        :param table: The ripeness table.
        :param stage: The stage of ripeness at whose middle the skin is painted and the
            contacts give.
        :param path: Where the model goes, which its meshes and paintings are found
            from.
        :return: The whole avocado's model, with the first variant's meshes.
        """
        whole = fruit.pieces[0]
        properties = self.mass_properties(distribution=whole.mass_distribution())
        root = self.model_root(
            fruit=fruit,
            table=table,
            stage=stage,
            path=path,
            mesh_folder=self.output / variant_folder(variant=0),
        )
        body = self.add_element(
            parent=root.find("worldbody"), tag="body", name=ModelName.BODY
        )
        self.add_element(parent=body, tag="freejoint", name=ModelName.FREE_JOINT)
        self.add_inertial(body=body, properties=properties)
        for part in whole.parts:
            self.add_mesh_geom(
                root=root,
                body=body,
                name=f"{ModelName.BODY}_{part.material}",
                file=f"{part.material}.obj",
                geom_class=ModelName.VISUAL_CLASS,
                material=f"{ModelName.BODY}_{part.material}",
            )
        solref = self.contact_solref(
            fruit=fruit,
            mass=properties.mass,
            firmness=table.ripeness.stage_middle_firmness[stage],
        )
        for number in range(len(fruit.collision_shapes(piece=whole))):
            self.add_mesh_geom(
                root=root,
                body=body,
                name=f"{collision_geom_prefix(body_name=ModelName.BODY)}{number}",
                file=f"collision_{number}.obj",
                geom_class=ModelName.COLLISION_CLASS,
                solref=solref,
            )
        self.add_mesh_geom(
            root=root,
            body=body,
            name=ModelName.PIT_COLLISION,
            file=VariantFile.PIT_COLLISION,
            geom_class=ModelName.PIT_COLLISION,
        )
        lowest, highest = whole.outline.bounds
        vertices = whole.outline.vertices
        widest = vertices[np.argmax(np.linalg.norm(vertices[:, :2], axis=1)), 2]
        for name, position in {
            ModelName.BASE_SITE: [0.0, 0.0, lowest[2]],
            ModelName.STEM_SITE: [0.0, 0.0, highest[2]],
            ModelName.EQUATOR_SITE: [0.0, 0.0, widest],
            ModelName.CENTRE_SITE: properties.centre,
        }.items():
            self.add_element(
                parent=body, tag="site", name=name, pos=position, size=[0.002], group=3
            )
        return root

    def model_root(
        self,
        *,
        fruit: CuttableFruit,
        table: RipenessTable,
        stage: str,
        path: Path,
        mesh_folder: Path,
    ) -> ElementTree.Element:
        """
        :param fruit: The avocado whose options, contact settings and materials the
            model takes on.
        :param table: The ripeness table, whose stages the skin can be painted at.
        :param stage: The stage of ripeness the skin is painted at.
        :param path: Where the model goes.
        :param mesh_folder: The folder its meshes lie in.
        :return: A model without bodies: its compiler settings, options, default
            classes, paintings and materials.
        """
        options = fruit.simulation.model.opt
        geom_classes = {
            part.material: part.geom_class
            for piece in fruit.pieces
            for part in piece.parts
        }
        collision = fruit.simulation.spec.find_default(
            fruit.simulation.collision_class
        ).geom
        pit = fruit.simulation.spec.find_default(geom_classes[FruitMaterial.PIT]).geom
        root = ElementTree.Element("mujoco", model=ModelName.BODY)
        self.add_element(
            parent=root,
            tag="compiler",
            angle="radian",
            meshdir=os.path.relpath(mesh_folder, path.parent),
            texturedir=os.path.relpath(self.output / PackagePath.TEXTURES, path.parent),
        )
        self.add_element(
            parent=root,
            tag="option",
            timestep=options.timestep,
            integrator=mujoco.mjtIntegrator(options.integrator)
            .name.removeprefix("mjINT_")
            .lower(),
            cone=mujoco.mjtCone(options.cone).name.removeprefix("mjCONE_").lower(),
            impratio=options.impratio,
        )
        defaults = self.add_element(parent=root, tag="default")
        for geom_class, attributes in {
            ModelName.VISUAL_CLASS: dict(contype=0, conaffinity=0, group=2),
            ModelName.COLLISION_CLASS: dict(
                group=3,
                condim=collision.condim,
                friction=collision.friction,
                solimp=avocado_physics.contact_solimp(
                    press_depth=self.texture.press_depth,
                    impedance=fruit.simulation.contact_impedance,
                    crushed_impedance=fruit.simulation.crushed_impedance,
                ),
                solmix=fruit.simulation.softness_weight,
                rgba=collision.rgba,
            ),
            ModelName.PIT_COLLISION: dict(
                group=3,
                condim=pit.condim,
                friction=pit.friction,
                solref=pit.solref,
                solimp=pit.solimp,
                rgba=[
                    *fruit.simulation.spec.material(pit.material).rgba[:3],
                    collision.rgba[3],
                ],
            ),
        }.items():
            self.add_element(
                parent=self.add_element(
                    parent=defaults, tag="default", **{"class": geom_class}
                ),
                tag="geom",
                type="mesh",
                **attributes,
            )
        assets = self.add_element(parent=root, tag="asset")
        for name in [
            *(skin_texture(stage=name) for name in table.ripeness.stages),
            ModelName.SKIN_NORMAL_MAP,
            ModelName.FLESH,
            ModelName.PIT,
        ]:
            self.add_element(
                parent=assets, tag="texture", name=name, type="2d", file=f"{name}.png"
            )
        for material, geom_class in geom_classes.items():
            name = f"{ModelName.BODY}_{material}"
            source = fruit.simulation.spec.material(
                fruit.simulation.spec.find_default(geom_class).geom.material
            )
            element = self.add_element(
                parent=assets,
                tag="material",
                name=name,
                specular=source.specular,
                shininess=source.shininess,
            )
            if material is not FruitMaterial.SKIN:
                self.add_element(parent=element, tag="layer", texture=name, role="rgb")
                continue
            self.add_element(
                parent=element,
                tag="layer",
                texture=skin_texture(stage=stage),
                role="rgb",
            )
            self.add_element(
                parent=element,
                tag="layer",
                texture=ModelName.SKIN_NORMAL_MAP,
                role="normal",
            )
        self.add_element(parent=root, tag="worldbody")
        return root

    def scene(
        self, *, model_file: str, pose: list[float], body_count: int
    ) -> ElementTree.Element:
        """
        :param model_file: The model the scene includes, from the scene's folder.
        :param pose: Where the scene lets the avocado go.
        :param body_count: The number of the model's bodies, each on a free joint, which
            all start at that pose.
        :return: A lit scene of the model above a floor, with a keyframe ``resting``
            that lets the avocado go lying on its side.
        """
        root = ElementTree.Element("mujoco", model=f"{ModelName.BODY}_scene")
        self.add_element(parent=root, tag="include", file=model_file)
        world = self.add_element(parent=root, tag="worldbody")
        self.add_element(
            parent=world,
            tag="light",
            name="sun",
            pos=[0.3, -0.4, 1.2],
            dir=[-0.25, 0.35, -1.0],
            directional="true",
        )
        self.add_element(
            parent=world,
            tag="geom",
            name="floor",
            type="plane",
            size=[0.5, 0.5, 0.05],
            rgba=[0.82, 0.8, 0.76, 1.0],
        )
        self.add_element(
            parent=self.add_element(parent=root, tag="keyframe"),
            tag="key",
            name="resting",
            qpos=pose * body_count,
        )
        return root

    # %% the pre-split avocado

    def write_segmented(
        self, *, fruit: CuttableFruit, table: RipenessTable, pose: list[float]
    ) -> SplitPlanes:
        """
        Cut the avocado in halves round the pit and each half across, write each piece
        as a body of its own, held to its neighbours by welds to release, a scene with
        it lying on a floor, and the planes it comes apart along.

        :param fruit: The whole avocado of the first variant, which is cut.
        :param table: The ripeness table.
        :param pose: Where the scene lets the avocado go.
        :return: The planes, as written.
        """
        whole = fruit.pieces[0]
        solids = {part.material: part.solid for part in whole.parts}
        lowest, highest = whole.outline.bounds
        halving = CuttingPlane(
            point=whole.part_of(material=FruitMaterial.PIT).mass_distribution().centre,
            normal=np.array(self.halving_normal),
        )
        cross_planes = [
            CuttingPlane(
                point=np.array(
                    [
                        0.0,
                        0.0,
                        lowest[2]
                        + (highest[2] - lowest[2]) * number / (self.cross_cuts + 1),
                    ]
                ),
                normal=np.array([0.0, 0.0, 1.0]),
            )
            for number in range(1, self.cross_cuts + 1)
        ]
        fruit.cut(plane=halving)
        pit = fruit.separate(
            piece=fruit.piece_with(material=FruitMaterial.PIT),
            material=FruitMaterial.PIT,
        )
        for plane in cross_planes:
            fruit.cut(
                plane=plane,
                pieces=[piece for piece in fruit.pieces if piece is not pit],
            )
        pieces = {ModelName.PIT: pit}
        for piece in fruit.pieces:
            if piece is pit:
                continue
            centre = piece.mass_distribution().centre
            side = (
                Side.NEGATIVE_X
                if (centre - halving.point) @ halving.normal > 0
                else Side.POSITIVE_X
            )
            slice_number = int(
                np.searchsorted([plane.point[2] for plane in cross_planes], centre[2])
            )
            name = f"{ModelName.BODY}_{side}_{slice_number}"
            if name in pieces:
                raise SegmentNameTaken(name=name)
            pieces[name] = piece
        path = self.package_file(path=PackagePath.SEGMENTED_MODEL)
        stage = self.model_stage.name.lower()
        root = self.model_root(
            fruit=fruit,
            table=table,
            stage=stage,
            path=path,
            mesh_folder=self.output / PackagePath.SEGMENTS,
        )
        for name, piece in pieces.items():
            self.add_segment(
                fruit=fruit,
                piece=piece,
                name=name,
                firmness=table.ripeness.stage_middle_firmness[stage],
                cut_planes=[halving, *cross_planes],
                root=root,
            )
        planes = SplitPlanes(
            depth_step=self.depth_step,
            planes=[
                self.split_plane(
                    name="halving",
                    plane=halving,
                    direction=self.halving_direction,
                    welds=[
                        Weld(
                            name=f"cut_halving_{number}",
                            bodies=[
                                f"{ModelName.BODY}_{Side.NEGATIVE_X}_{number}",
                                f"{ModelName.BODY}_{Side.POSITIVE_X}_{number}",
                            ],
                        )
                        for number in range(self.cross_cuts + 1)
                    ],
                    solids=solids,
                ),
                *(
                    self.split_plane(
                        name=f"cross_{number}",
                        plane=plane,
                        direction=self.cross_direction,
                        welds=[
                            Weld(
                                name=f"cut_cross_{number}_{side}",
                                bodies=[
                                    f"{ModelName.BODY}_{side}_{number - 1}",
                                    f"{ModelName.BODY}_{side}_{number}",
                                ],
                            )
                            for side in Side
                        ],
                        solids=solids,
                    )
                    for number, plane in enumerate(cross_planes, start=1)
                ),
            ],
            pit_adhesions=[
                Weld(
                    name=f"pit_adhesion_{side}",
                    bodies=[
                        ModelName.PIT,
                        min(
                            (
                                name
                                for name, piece in pieces.items()
                                if name.startswith(f"{ModelName.BODY}_{side}_")
                                and fruit.touches(first=pit.parts, second=piece.parts)
                            ),
                            key=lambda name: np.linalg.norm(
                                pieces[name].mass_distribution().centre - halving.point
                            ),
                        ),
                    ],
                )
                for side in Side
            ],
        )
        for plane in planes.planes:
            plane.welds = [
                weld
                for weld in plane.welds
                if all(body in pieces for body in weld.bodies)
                and fruit.touches(
                    first=pieces[weld.bodies[0]].parts,
                    second=pieces[weld.bodies[1]].parts,
                )
            ]
        equality = self.add_element(parent=root, tag="equality")
        for weld in [
            *(weld for plane in planes.planes for weld in plane.welds),
            *planes.pit_adhesions,
        ]:
            first, second = (
                pieces[body].mass_distribution().centre for body in weld.bodies
            )
            self.add_element(
                parent=equality,
                tag="weld",
                name=weld.name,
                body1=weld.bodies[0],
                body2=weld.bodies[1],
                anchor=(first + second) / 2,
                solref=[self.weld_time_constant, 1.0],
            )
        self.write_xml(path=path, root=root)
        self.write_xml(
            path=self.package_file(path=PackagePath.SEGMENTED_SCENE),
            root=self.scene(model_file=path.name, pose=pose, body_count=len(pieces)),
        )
        self.package_file(path=PackagePath.PLANES).write_text(
            json.dumps(dataclasses.asdict(planes), indent=2) + "\n"
        )
        return planes

    def add_segment(
        self,
        *,
        fruit: CuttableFruit,
        piece: FruitPiece,
        name: str,
        firmness: float,
        cut_planes: list[CuttingPlane],
        root: ElementTree.Element,
    ) -> None:
        """
        Write a piece's painted part meshes and convex shapes, and add its body to the
        pre-split avocado's model. The convex shapes keep half of :attr:`cut_gap` away
        from every plane the avocado was cut along.

        :param fruit: The cut avocado.
        :param piece: One of its pieces.
        :param name: The name of the piece's body.
        :param firmness: Firmness the piece's contacts give at, in newtons.
        :param cut_planes: The planes the avocado was cut along, in its frame.
        :param root: The pre-split avocado's model.
        """
        properties = self.mass_properties(distribution=piece.mass_distribution())
        body = self.add_element(parent=root.find("worldbody"), tag="body", name=name)
        self.add_element(parent=body, tag="freejoint", name=f"{name}_free")
        self.add_inertial(body=body, properties=properties)
        for part in piece.parts:
            geom_name = (
                ModelName.PIT
                if part.material is FruitMaterial.PIT
                else f"{name}_{part.material}"
            )
            self.write_obj(
                path=self.package_file(
                    path=Path(PackagePath.SEGMENTS) / f"{geom_name}.obj"
                ),
                surface=fruit.part_surface(part=part),
            )
            self.add_mesh_geom(
                root=root,
                body=body,
                name=geom_name,
                file=f"{geom_name}.obj",
                geom_class=ModelName.VISUAL_CLASS,
                material=f"{ModelName.BODY}_{part.material}",
            )
        solref = self.contact_solref(
            fruit=fruit, mass=properties.mass, firmness=firmness
        )
        hulls = []
        for geom in fruit.simulation.spec.body(piece.body_name).geoms:
            if geom.classname.name != fruit.simulation.collision_class:
                continue
            hull = manifold3d.Manifold.hull_points(
                np.reshape(fruit.simulation.spec.mesh(geom.meshname).uservert, (-1, 3))
            )
            for plane in cut_planes:
                side = np.sign(
                    (np.array(properties.centre) - plane.point) @ plane.normal
                )
                hull = hull.trim_by_plane(
                    tuple(side * plane.normal),
                    float(side * plane.normal @ plane.point + self.cut_gap / 2),
                )
            if not hull.is_empty():
                hulls.append(hull)
        for number, hull in enumerate(hulls):
            geom_name = f"{collision_geom_prefix(body_name=name)}{number}"
            self.write_obj(
                path=self.package_file(
                    path=Path(PackagePath.SEGMENTS) / f"{geom_name}.obj"
                ),
                surface=PartSurface.from_triangle_mesh(
                    mesh=FruitPart.triangle_mesh_of(solid=hull)
                ),
            )
            self.add_mesh_geom(
                root=root,
                body=body,
                name=geom_name,
                file=f"{geom_name}.obj",
                geom_class=ModelName.COLLISION_CLASS,
                solref=solref,
            )
        if FruitMaterial.PIT not in piece.materials():
            return
        self.write_obj(
            path=self.package_file(
                path=Path(PackagePath.SEGMENTS) / f"{ModelName.PIT_COLLISION}.obj"
            ),
            surface=PartSurface.from_triangle_mesh(
                mesh=FruitPart.triangle_mesh_of(
                    solid=piece.part_of(material=FruitMaterial.PIT).solid
                ).convex_hull
            ),
        )
        self.add_mesh_geom(
            root=root,
            body=body,
            name=ModelName.PIT_COLLISION,
            file=f"{ModelName.PIT_COLLISION}.obj",
            geom_class=ModelName.PIT_COLLISION,
        )

    def split_plane(
        self,
        *,
        name: str,
        plane: CuttingPlane,
        direction: tuple[float, float, float],
        welds: list[Weld],
        solids: dict[FruitMaterial, manifold3d.Manifold],
    ) -> SplitPlane:
        """
        :param name: The plane's name.
        :param plane: The plane, in the avocado's frame.
        :param direction: The direction a knife cuts it in, in the avocado's frame.
        :param welds: The welds across it.
        :param solids: The whole avocado's part of each material, in its frame.
        :return: The plane, with its section through each material and the length of a
            knife's edge in each at every :attr:`depth_step` of the cut.
        """
        sections = {
            material: PlaneSection.through(solids=[solid], plane=plane)
            for material, solid in solids.items()
        }
        along = next(iter(sections.values())).in_plane_axes @ np.array(direction)
        along /= np.linalg.norm(along)
        turn = np.array([along, [-along[1], along[0]]])
        areas = {
            str(material): manifold3d.CrossSection(
                [loop @ turn.T for loop in section.loops], manifold3d.FillRule.Positive
            )
            for material, section in sections.items()
            if section.loops
        }
        bounds = np.array([area.bounds() for area in areas.values()])
        start, bottom = bounds[:, 0].min(), bounds[:, 1].min()
        end, top = bounds[:, 2].max(), bounds[:, 3].max()
        depths = np.arange(0.0, end - start + self.depth_step / 2, self.depth_step)
        return SplitPlane(
            name=name,
            point=plane.point.tolist(),
            normal=plane.normal.tolist(),
            cutting_direction=list(direction),
            welds=welds,
            sections={
                material: MaterialSection(
                    area=area.area(),
                    edge_length=[
                        round(
                            (
                                area
                                ^ manifold3d.CrossSection.square(
                                    [self.strip_width, top - bottom]
                                ).translate(
                                    [start + depth - self.strip_width / 2, bottom]
                                )
                            ).area()
                            / self.strip_width,
                            7,
                        )
                        for depth in depths
                    ],
                )
                for material, area in areas.items()
            },
        )

    # %% documentation

    def write_readme(
        self,
        *,
        inertials: list[VariantInertial],
        table: RipenessTable,
        planes: SplitPlanes,
        extents: np.ndarray,
    ) -> None:
        """
        Fill the README's template with the avocado's size, the variants' masses, the
        parameters and the pre-split avocado's welds.

        :param inertials: The inertia of each variant.
        :param table: The ripeness table.
        :param planes: The planes the pre-split avocado comes apart along.
        :param extents: The whole avocado's size along its x, y and z axes, in metres.
        """
        parts = [str(material) for material in FruitMaterial]
        masses = 1000 * np.array(
            [
                [inertial.parts[part].mass for part in parts] + [inertial.total.mass]
                for inertial in inertials
            ]
        )
        middle = table.ripeness.stage_middle_firmness
        text = string.Template(PackageSource.README_TEMPLATE.read_text()).substitute(
            variant_count=self.variant_count,
            last_variant=variant_folder(variant=self.variant_count - 1).name,
            cross_cuts=self.cross_cuts,
            model_stage=self.model_stage.name.lower(),
            length=f"{100 * extents[2]:.1f}",
            width=f"{100 * max(extents[:2]):.1f}",
            hard_firmness=f"{table.firmness.hard:g}",
            overripe_firmness=f"{table.firmness.overripe:g}",
            unripe_middle=f"{middle['unripe']:.0f}",
            ripe_middle=f"{middle['ripe']:.0f}",
            overripe_middle=f"{middle['overripe']:.1f}",
            mass_rows="\n".join(
                f"| {label} | {masses[:, column].min():.1f} | "
                f"{masses[:, column].mean():.1f} | {masses[:, column].max():.1f} |"
                for column, label in enumerate([*parts, "whole"])
            ),
            property_rows="\n".join(
                f"| `{name}` | {law.hard:.4g} | {law.overripe:.4g} | {law.unit} | "
                f"{law.relative_spread:g} | {law.source} |"
                for name, law in table.properties.items()
            ),
            constant_rows="\n".join(
                f"| `{name}` | {constant.value:g} | {constant.unit} | "
                f"{constant.description} |"
                for name, constant in table.constants.items()
            ),
            weld_rows="\n".join(
                f"| `{weld.name}` | `{weld.bodies[0]}` | `{weld.bodies[1]}` |"
                for weld in [
                    *(weld for plane in planes.planes for weld in plane.welds),
                    *planes.pit_adhesions,
                ]
            ),
        )
        self.package_file(path=PackagePath.README).write_text(text)

    # %% writing files

    @classmethod
    def add_inertial(
        cls, *, body: ElementTree.Element, properties: MassProperties
    ) -> None:
        """
        :param body: A body of a model.
        :param properties: The mass and inertia it is to have.
        """
        cls.add_element(
            parent=body,
            tag="inertial",
            pos=properties.centre,
            mass=properties.mass,
            fullinertia=properties.full_inertia(),
        )

    @classmethod
    def add_mesh_geom(
        cls,
        *,
        root: ElementTree.Element,
        body: ElementTree.Element,
        name: str,
        file: str,
        geom_class: str,
        **attributes: Any,
    ) -> None:
        """
        Add a mesh and a geom of the same name that shows it.

        :param root: The model.
        :param body: The body the geom belongs to.
        :param name: The name of mesh and geom.
        :param file: The mesh's file, in the model's folder of meshes.
        :param geom_class: The geom's default class; a geom of
            :attr:`ModelName.VISUAL_CLASS` is drawn with smooth normals.
        :param attributes: Further attributes of the geom.
        """
        smooth = (
            {"smoothnormal": "true"} if geom_class == ModelName.VISUAL_CLASS else {}
        )
        cls.add_element(
            parent=root.find("asset"), tag="mesh", name=name, file=file, **smooth
        )
        cls.add_element(
            parent=body,
            tag="geom",
            name=name,
            mesh=name,
            **{"class": geom_class},
            **attributes,
        )

    @staticmethod
    def add_element(
        *, parent: ElementTree.Element, tag: str, **attributes: Any
    ) -> ElementTree.Element:
        """
        :param parent: An element of a model.
        :param tag: The tag of its new child.
        :param attributes: The child's attributes; numbers and arrays are written as
            MJCF reads them.
        :return: The child.
        """
        written = {}
        for name, value in attributes.items():
            if isinstance(value, (list, tuple, np.ndarray)):
                written[name] = " ".join(f"{float(item):.9g}" for item in value)
            elif isinstance(value, float):
                written[name] = f"{value:.9g}"
            else:
                written[name] = str(value)
        return ElementTree.SubElement(parent, tag, written)

    @staticmethod
    def write_xml(*, path: Path, root: ElementTree.Element) -> None:
        """
        :param path: The file to write.
        :param root: The model to write into it, indented.
        """
        ElementTree.indent(root)
        path.write_text(ElementTree.tostring(root, encoding="unicode") + "\n")

    @staticmethod
    def write_obj(*, path: Path, surface: PartSurface) -> None:
        """
        Write a surface as an OBJ file, with where each corner lies in its painting
        where it has that; a vertex whose corners face different ways is split, so that
        smooth normals keep sharp edges sharp.

        :param path: The file to write.
        :param surface: The surface.
        """
        if surface.texture_coordinates is None:
            lines = [f"v {x:.9g} {y:.9g} {z:.9g}" for x, y, z in surface.vertices]
            lines += [f"f {a + 1} {b + 1} {c + 1}" for a, b, c in surface.triangles]
            path.write_text("\n".join(lines) + "\n")
            return
        first_corners, triangles = surface.split_vertices(
            corner_values=[surface.corner_normals.reshape(-1, 3)]
        )
        vertices = surface.vertices[surface.triangles.ravel()[first_corners]]
        lines = [f"v {x:.9g} {y:.9g} {z:.9g}" for x, y, z in vertices]
        lines += [
            f"vt {u:.7g} {v:.7g}" for u, v in surface.texture_coordinates.reshape(-1, 2)
        ]
        lines += [
            f"f {a + 1}/{3 * number + 1} {b + 1}/{3 * number + 2} "
            f"{c + 1}/{3 * number + 3}"
            for number, (a, b, c) in enumerate(triangles)
        ]
        path.write_text("\n".join(lines) + "\n")


# %% entry point


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Write the solid avocado as a package for reinforcement learning."
    )
    parser.add_argument("--out", type=Path, required=True, help="the package's folder")
    parser.add_argument(
        "--variants",
        type=int,
        default=RlPackage.variant_count,
        help="the number of pit variants",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=RlPackage.painting_seed,
        help="the seed of the paintings",
    )
    parser.add_argument(
        "--cross-cuts",
        type=int,
        default=RlPackage.cross_cuts,
        help="the number of cuts across each half of the pre-split avocado",
    )
    parser.add_argument(
        "--usd", action="store_true", help="also write the stages of ripeness to USD"
    )
    arguments = parser.parse_args()
    RlPackage(
        output=arguments.out,
        variant_count=arguments.variants,
        painting_seed=arguments.seed,
        cross_cuts=arguments.cross_cuts,
        usd=arguments.usd,
    ).write()
    print(f"Wrote the avocado package to {arguments.out}.")
