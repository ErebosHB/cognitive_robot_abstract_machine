"""
The pieces of a fruit as a USD stage that Isaac Sim can open and simulate: each a rigid
body labelled with what it is, its parts painted as the fruit looks, colliding as
slippery and as soft as the fruit is, and joined to the pieces it sticks to.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import numpy as np
from fruit.appearance import PartSurface
from fruit.cutting import CuttableFruit, FruitPiece
from fruit.fruit_material import FruitMaterial
from pxr import (
    Gf,
    Kind,
    Sdf,
    Usd,
    UsdGeom,
    UsdLux,
    UsdPhysics,
    UsdSemantics,
    UsdShade,
)
from scipy.spatial.transform import Rotation
from semantic_digital_twin.semantic_annotations.qualities.quality import (
    MaterialElasticity,
    PhysicalQuantity,
    Ripeness,
)
from semantic_digital_twin.semantic_annotations.qualities.relationship import (
    HasQualities,
)
from semantic_digital_twin.world import Body
from semantic_digital_twin.world_description.geometry import Color
from semantic_digital_twin.world_description.world_entity import SemanticAnnotation

from integrations.fruit_prims import FruitPrims, StagePath
from integrations.fruit_world import FruitWorld

# %% names on the stage


class LabelTaxonomy(StrEnum):
    """
    The taxonomies of semantic labels the stage labels its prims under.
    """

    CLASS = "class"
    """
    What a prim is, as Isaac Sim's synthetic data names the segments of its images.
    """


class SemanticNamespace(StrEnum):
    """
    The namespaces of the attributes that say what a prim is and what qualities it has.
    """

    SEMANTIC_DIGITAL_TWIN = "sdt"
    """
    The semantic digital twin's, as cramera reads it.
    """


class SemanticAttributeName(StrEnum):
    """
    The names in :attr:`SemanticNamespace.SEMANTIC_DIGITAL_TWIN` of the attributes that
    are not named after a quality.
    """

    CLASS = "class"
    """
    The name of the class of the prim's annotation.
    """

    RIPENESS_STAGE = "ripenessStage"
    """
    The stage of ripeness of a prim's ripeness, in lower case.
    """

    YOUNGS_MODULUS = "youngsModulus"
    """
    The Young's modulus of a prim's material elasticity, in pascals.
    """

    POISSONS_RATIO = "poissonsRatio"
    """
    The Poisson's ratio of a prim's material elasticity.
    """


# %% the stage


@dataclass(kw_only=True)
class FruitStage:
    """
    A USD stage, in metres with z up, holding each piece of a :class:`FruitWorld` as a
    rigid body where it is now, weighing what it weighs. Its parts are meshes that are
    only seen, and the convex shapes it collides through are meshes only collided with.
    """

    fruit_world: FruitWorld
    """
    The world of the pieces.
    """

    fruit: CuttableFruit | None = None
    """
    The fruit the world holds the pieces of, whose look paints the parts, whose friction
    and ripeness say how its pieces collide and whose adhesions join them; None for
    parts of one plain colour each, colliding as rigidly as Isaac Sim's defaults make
    them.
    """

    floor_height: float | None = None
    """
    The height in metres of a static floor the pieces lie on; None for no floor.
    """

    floor_size: float = 2.0
    """
    The length of the floor's sides, in metres.
    """

    floor_colour: Color = field(
        default_factory=lambda: Color.from_rgba(0.72, 0.68, 0.62, 1.0)
    )
    """
    The colour of the floor.
    """

    gravity: float = 9.81
    """
    The acceleration of gravity, pointing down, in metres per second squared.
    """

    restitution: float = 0.0
    """
    Share of its speed a piece keeps when it bounces.
    """

    sky_intensity: float = 250.0
    """
    How bright the light from all round is, in nits.
    """

    sun_intensity: float = 700.0
    """
    How bright the light from one direction is, in nits.
    """

    sun_rotation: tuple[float, float, float] = (40.0, 0.0, 30.0)
    """
    Rotation of the light from one direction about x, then y, then z, in degrees.
    """

    def write(self, *, path: Path) -> None:
        """
        Write the stage, of the pieces as they are now, to a file, and the paintings of
        the fruit's materials into a folder named after it next to it. The stage is lit
        from all round and, casting shadows, from one direction, and has a static floor
        at :attr:`floor_height` if one is given.

        :param path: The file; its extension, such as ``.usda`` or ``.usd``, chooses
            the format.
        """
        stage = Usd.Stage.CreateInMemory()
        prims = FruitPrims(
            stage=stage,
            paintings_folder=path.parent / f"{path.stem}_paintings",
            stage_folder=path.parent,
            restitution=self.restitution,
        )
        UsdGeom.SetStageMetersPerUnit(stage, 1.0)
        UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
        stage.SetDefaultPrim(UsdGeom.Xform.Define(stage, StagePath.WORLD).GetPrim())
        scene = UsdPhysics.Scene.Define(stage, StagePath.PHYSICS)
        scene.CreateGravityDirectionAttr(Gf.Vec3f(0.0, 0.0, -1.0))
        scene.CreateGravityMagnitudeAttr(self.gravity)
        UsdLux.DomeLight.Define(stage, StagePath.SKY).CreateIntensityAttr(
            self.sky_intensity
        )
        sun = UsdLux.DistantLight.Define(stage, StagePath.SUN)
        sun.CreateIntensityAttr(self.sun_intensity)
        sun.AddRotateXYZOp().Set(Gf.Vec3f(*self.sun_rotation))
        if self.floor_height is not None:
            half = self.floor_size / 2.0
            floor = prims.add_mesh(
                path=StagePath.FLOOR,
                vertices=np.array(
                    [
                        [-half, -half, 0.0],
                        [half, -half, 0.0],
                        [half, half, 0.0],
                        [-half, half, 0.0],
                    ]
                ),
                triangles=np.array([[0, 1, 2], [0, 2, 3]]),
            )
            floor.CreateDisplayColorAttr([Gf.Vec3f(*self.floor_colour.to_rgb())])
            floor.AddTranslateOp().Set(Gf.Vec3d(0.0, 0.0, self.floor_height))
            UsdPhysics.CollisionAPI.Apply(floor.GetPrim())
            UsdPhysics.MeshCollisionAPI.Apply(floor.GetPrim()).CreateApproximationAttr(
                UsdPhysics.Tokens.none
            )
        looks = (
            {}
            if self.fruit is None or self.fruit.look is None
            else {
                material: prims.add_look(material=material, tissue=tissue)
                for material, tissue in self.fruit.look.tissues.items()
            }
        )
        for piece, connection in self.fruit_world.connections.items():
            self.add_piece(prims=prims, piece=piece, body=connection.child, looks=looks)
        if self.fruit is not None:
            for adhesion in self.fruit.adhesions:
                prims.add_adhesion(adhesion=adhesion)
        stage.Export(str(path))

    # %% pieces

    def add_piece(
        self,
        *,
        prims: FruitPrims,
        piece: FruitPiece,
        body: Body,
        looks: dict[FruitMaterial, UsdShade.Material],
    ) -> None:
        """
        Add a piece's rigid body, its parts and its collision shapes to a stage, each
        labelled with what it is.

        :param prims: Writes the prims into the stage.
        :param piece: The piece.
        :param body: The piece's body in :attr:`fruit_world`.
        :param looks: The stage's material for each material of the fruit, if painted.
        """
        world = self.fruit_world.world
        path = f"{StagePath.WORLD}/{body.name.name}"
        transform = world.compute_forward_kinematics_np(world.root, body)
        inertial = body.inertial
        prim = prims.add_rigid_body(
            path=path,
            position=transform[:3, 3],
            quaternion=Rotation.from_matrix(transform[:3, :3]).as_quat(
                scalar_first=True
            ),
            mass=inertial.mass,
            centre=inertial.center_of_mass.to_np(),
            inertia=inertial.inertia.data,
        )
        Usd.ModelAPI(prim.GetPrim()).SetKind(Kind.Tokens.component)
        annotation = self.fruit_world.annotations[piece]
        self.label(prim=prim.GetPrim(), annotation=annotation)
        part_annotations = {part.root.name: part for part in annotation.parts}
        parts = {f"{piece.body_name}_{part.material}": part for part in piece.parts}
        for part_body in body.child_kinematic_structure_entities:
            part = parts[part_body.name.name]
            [shape] = part_body.visual.shapes
            look = looks.get(part.material)
            surface = (
                PartSurface.from_triangle_mesh(mesh=shape.mesh_in_frame(body))
                if look is None
                else self.fruit.look.part_surface(
                    material=part.material, solid=part.solid
                )
            )
            mesh = prims.add_part_mesh(
                path=f"{path}/{part_body.name.name}",
                surface=surface,
                look=look,
                colour=shape.color.to_rgb(),
            )
            self.label(prim=mesh.GetPrim(), annotation=part_annotations[part_body.name])
        prims.add_colliders(
            path=path,
            meshes=[shape.mesh_in_frame(body) for shape in body.collision.shapes],
            friction=(
                None if self.fruit is None else self.fruit.simulation.sliding_friction
            ),
            texture=None if self.fruit is None else self.fruit.texture,
            mass=inertial.mass,
        )

    # %% labels

    def label(self, *, prim: Usd.Prim, annotation: SemanticAnnotation) -> None:
        """
        Label a prim with what its annotation says it is, as Isaac Sim's synthetic data
        reads it, and give it, in the semantic digital twin's namespace as cramera reads
        it, the annotation's class, each quantity of its qualities known as one number,
        named after the quality in lower camel case, and the stage of its ripeness.

        :param prim: The prim.
        :param annotation: Its annotation in :attr:`fruit_world`.
        """
        class_name = type(annotation).__name__
        UsdSemantics.LabelsAPI.Apply(prim, LabelTaxonomy.CLASS).CreateLabelsAttr().Set(
            [re.sub(r"(?<!^)(?=[A-Z])", "_", class_name).lower()]
        )
        values: dict[str, str | float] = {SemanticAttributeName.CLASS: class_name}
        qualities = annotation.qualities if isinstance(annotation, HasQualities) else []
        for quality in qualities:
            match quality:
                case MaterialElasticity():
                    intervals = {
                        SemanticAttributeName.YOUNGS_MODULUS: quality.youngs_modulus,
                        SemanticAttributeName.POISSONS_RATIO: quality.poissons_ratio,
                    }
                case PhysicalQuantity() | Ripeness():
                    quality_name = type(quality).__name__
                    intervals = {
                        quality_name[0].lower() + quality_name[1:]: quality.value
                    }
                case _:
                    intervals = {}
            values.update(
                {
                    name: interval.lower
                    for name, interval in intervals.items()
                    if interval.is_singleton()
                }
            )
            if isinstance(quality, Ripeness):
                values[SemanticAttributeName.RIPENESS_STAGE] = (
                    quality.stage.name.lower()
                )
        for name, value in values.items():
            prim.CreateAttribute(
                Sdf.Path.JoinIdentifier(SemanticNamespace.SEMANTIC_DIGITAL_TWIN, name),
                (
                    Sdf.ValueTypeNames.String
                    if isinstance(value, str)
                    else Sdf.ValueTypeNames.Double
                ),
                custom=True,
            ).Set(value)
