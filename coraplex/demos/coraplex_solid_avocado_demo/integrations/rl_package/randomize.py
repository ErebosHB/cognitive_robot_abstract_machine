"""
Sets the solid avocado's ripeness and pit variant on a loaded MuJoCo model.

It writes only into fields the model already has, so nothing is compiled again: on one
model, or as arrays for a batch of simulations. It also names the package's files and
models and reads its parameters. It needs mujoco and numpy only.
"""

from __future__ import annotations

import functools
import json
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import mujoco
import numpy as np
from numpy.typing import ArrayLike

import avocado_physics

# %% names and files


class PackagePath(StrEnum):
    """
    The files and folders of the package, relative to its folder.
    """

    README = "README.md"
    """
    What the package holds and how to use it.
    """

    LICENSE = "LICENSE.txt"
    """
    The licence of the avocado's model.
    """

    NOTICE = "NOTICE.md"
    """
    Who made the avocado's model.
    """

    PHYSICS = "avocado_physics.py"
    """
    The force laws a MuJoCo model cannot express.
    """

    RANDOMIZE = "randomize.py"
    """
    This module.
    """

    PYTEST_SETTINGS = "pytest.ini"
    """
    The settings that let pytest find the package's modules.
    """

    TESTS = "tests/test_package.py"
    """
    The package's own tests.
    """

    RIPENESS_TABLE = "params/ripeness_table.json"
    """
    How every property follows firmness.
    """

    SCHEMA = "params/schema.json"
    """
    The JSON schema of the ripeness table.
    """

    WHOLE_MODEL = "whole/model.xml"
    """
    The whole avocado, medium ripe.
    """

    WHOLE_SCENE = "whole/scene.xml"
    """
    The whole avocado on a floor.
    """

    VARIANTS = "whole/variants"
    """
    The folder of a folder per pit variant.
    """

    TEXTURES = "whole/textures"
    """
    The paintings of skin, flesh and pit.
    """

    STAGES = "whole/stages"
    """
    The whole avocado at the middle of each stage of ripeness.
    """

    SEGMENTED_MODEL = "segmented/model.xml"
    """
    The avocado pre-split into pieces held together by welds.
    """

    SEGMENTED_SCENE = "segmented/scene.xml"
    """
    The pre-split avocado on a floor.
    """

    SEGMENTS = "segmented/segments"
    """
    The meshes of the pre-split avocado's pieces.
    """

    PLANES = "segmented/planes.json"
    """
    The planes the pre-split avocado comes apart along.
    """

    USD = "usd/avocado_ripeness.usda"
    """
    The whole avocado at each stage of ripeness, side by side, for Isaac Sim.
    """


class VariantFile(StrEnum):
    """
    The files of a pit variant, besides the meshes of its parts and convex shapes.
    """

    INERTIAL = "inertial.json"
    """
    The mass, centre of mass and inertia of each part and of the whole avocado.
    """

    PIT_COLLISION = "pit_collision.obj"
    """
    The convex shape the pit collides through.
    """


class ModelName(StrEnum):
    """
    The names in the package's models that users address.
    """

    BODY = "avocado"
    """
    The whole avocado's body, and the start of every other name.
    """

    FREE_JOINT = "avocado_free"
    """
    The whole avocado's free joint.
    """

    VISUAL_CLASS = "avocado_visual"
    """
    The default class of the geoms that are only seen.
    """

    COLLISION_CLASS = "avocado_collision"
    """
    The default class of the convex shapes skin and flesh collide through.
    """

    PIT_COLLISION = "avocado_pit_collision"
    """
    The convex shape the pit collides through, its mesh and its default class.
    """

    SKIN = "avocado_skin"
    """
    The skin's material, and the whole avocado's skin geom and mesh.
    """

    FLESH = "avocado_flesh"
    """
    The flesh's material and painting, and the whole avocado's flesh geom and mesh.
    """

    PIT = "avocado_pit"
    """
    The pit's material, painting, geom and mesh, and the pit's body when pre-split.
    """

    SKIN_NORMAL_MAP = "avocado_skin_normal"
    """
    The painting of the bumps of the skin.
    """

    BASE_SITE = "avocado_base"
    """
    The site at the bottom of the whole avocado, on its long axis.
    """

    STEM_SITE = "avocado_stem"
    """
    The site at the top of the whole avocado, on its long axis.
    """

    EQUATOR_SITE = "avocado_equator"
    """
    The site on the long axis at the height where the whole avocado is widest.
    """

    CENTRE_SITE = "avocado_com"
    """
    The site at the whole avocado's centre of mass.
    """


class Side(StrEnum):
    """
    The two halves of the pre-split avocado, by the side of the halving plane they lie
    on along the avocado's x axis; the names of their pieces' bodies are
    ``avocado_<side>_<number>``, numbered from the base up.
    """

    NEGATIVE_X = "x_minus"
    """
    The half towards negative x.
    """

    POSITIVE_X = "x_plus"
    """
    The half towards positive x.
    """


def variant_folder(*, variant: int) -> Path:
    """
    :param variant: The number of a pit variant.
    :return: The folder of its files, relative to the package's folder.
    """
    return Path(PackagePath.VARIANTS) / f"v{variant:02d}"


def skin_texture(*, stage: str) -> str:
    """
    :param stage: The name of a stage of ripeness.
    :return: The name of the painting of the skin at its middle.
    """
    return f"{ModelName.SKIN}_{stage}"


def collision_geom_prefix(*, body_name: str) -> str:
    """
    :param body_name: The name of a body of the avocado.
    :return: The start of the names of the convex shapes the body's skin and flesh
        collide through, each followed by its number.
    """
    return f"{body_name}_collision_"


def package_folder() -> Path:
    """
    :return: The package's folder, which holds this module.
    """
    return Path(__file__).resolve().parent


# %% the ripeness table


@dataclass(kw_only=True)
class FirmnessRange:
    """
    The firmness an avocado ripens through.
    """

    hard: float
    """
    Firmness of a fruit just picked.
    """

    overripe: float
    """
    Firmness of a fruit past eating.
    """

    unit: str
    """
    The unit of both.
    """

    definition: str
    """
    How firmness is measured.
    """

    source: str
    """
    Where the two values come from.
    """


@dataclass(kw_only=True)
class BoundaryFirmness:
    """
    The firmness at one position on the ripeness scale.
    """

    ripeness: float
    """
    The position, from 0 for just picked to 1 for past eating.
    """

    firmness: float
    """
    The firmness there, in newtons.
    """


@dataclass(kw_only=True)
class RipenessScale:
    """
    How ripeness, from 0 to 1, follows firmness, and the stages of ripeness on it.
    """

    stages: dict[str, list[float]]
    """
    The lower and upper end of each stage, by its name, from unripe to overripe.
    """

    boundary_firmness: list[BoundaryFirmness]
    """
    The firmness at both ends of the scale and where each later stage begins; ripeness
    is log-linear in firmness between them.
    """

    stage_middle_firmness: dict[str, float]
    """
    The firmness at the middle of each stage, by its name, in newtons.
    """

    def firmness_by_ripeness(self) -> dict[float, float]:
        """
        :return: :attr:`boundary_firmness` by position on the scale.
        """
        return {
            boundary.ripeness: boundary.firmness for boundary in self.boundary_firmness
        }

    def stage(self, *, ripeness: float) -> str:
        """
        :param ripeness: A position on the scale.
        :return: The name of the stage it lies in.
        """
        for name, (lower, upper) in self.stages.items():
            if lower <= ripeness < upper:
                return name
        return list(self.stages)[-1]


@dataclass(kw_only=True)
class PropertyLaw:
    """
    How one property of the avocado follows its firmness: log-linearly between its
    values in a hard and in an overripe fruit, varied between fruits as firm.
    """

    hard: float
    """
    Its value in a hard fruit.
    """

    overripe: float
    """
    Its value in an overripe fruit.
    """

    unit: str
    """
    The unit of both.
    """

    relative_spread: float
    """
    Standard deviation of its logarithm between fruits as firm.
    """

    description: str
    """
    What the property is.
    """

    source: str
    """
    Where its values come from.
    """

    def fruit_value(
        self, *, softening: float, rng: np.random.Generator | None
    ) -> float:
        """
        :param softening: How far a fruit has softened, from 0 when hard to 1 when
            overripe.
        :param rng: Draws how the fruit differs from others as firm; None for none.
        :return: The property's value in the fruit.
        """
        value = avocado_physics.property_value(
            when_hard=self.hard, when_overripe=self.overripe, softening=softening
        )
        if rng is None:
            return float(value)
        return float(
            avocado_physics.vary(
                value=value, relative_spread=self.relative_spread, rng=rng
            )
        )


class TableConstant(StrEnum):
    """
    The values of the ripeness table that do not change with firmness.
    """

    PRESS_DEPTH = "press_depth"
    """
    Depth of the press firmness is measured with.
    """

    POISSON_RATIO = "poisson_ratio"
    """
    Poisson ratio of the flesh.
    """

    SLICING_RELIEF = "slicing_relief"
    """
    Largest share of the cutting resistance drawing a blade saves.
    """

    CONTACT_IMPEDANCE = "contact_impedance"
    """
    Share of a light press a contact resists at once.
    """

    CRUSHED_IMPEDANCE = "crushed_impedance"
    """
    Share of a deep press a contact resists at once.
    """

    FASTEST_CONTACT_STEPS = "fastest_contact_steps"
    """
    Fewest simulation steps a contact takes to resolve.
    """

    CONTACT_RADIUS = "contact_radius"
    """
    Radius of curvature of the fruit where it is pressed.
    """

    RESTING_SPEED = "resting_speed"
    """
    Speed below which knife and spoon resistance fade out.
    """


@dataclass(kw_only=True)
class Constant:
    """
    A value of the ripeness table that does not change with firmness.
    """

    value: float
    """
    The value.
    """

    unit: str
    """
    Its unit.
    """

    description: str
    """
    What it is.
    """

    source: str
    """
    Where it comes from.
    """


@dataclass(kw_only=True)
class Friction:
    """
    How the avocado's skin and flesh resist sliding.
    """

    coefficients: list[float]
    """
    Sliding, torsional and rolling friction, as MuJoCo's geom friction.
    """

    description: str
    """
    What they hold for.
    """


@dataclass(kw_only=True)
class RipenessTable:
    """
    How every property of the avocado follows its firmness, as
    :attr:`PackagePath.RIPENESS_TABLE` holds it.
    """

    firmness: FirmnessRange
    """
    The firmness an avocado ripens through.
    """

    ripeness: RipenessScale
    """
    How ripeness follows firmness.
    """

    properties: dict[str, PropertyLaw]
    """
    How each property follows firmness, by its name.
    """

    constants: dict[TableConstant, Constant]
    """
    The values that do not change with firmness.
    """

    friction: Friction
    """
    How skin and flesh resist sliding.
    """

    formulas: dict[str, str]
    """
    The formula behind each function of :mod:`avocado_physics`, by its name.
    """

    @classmethod
    def from_json(cls, *, path: Path) -> RipenessTable:
        """
        :param path: A ripeness table.
        :return: What it holds.
        """
        table = json.loads(path.read_text())
        scale = table["ripeness"]
        return cls(
            firmness=FirmnessRange(**table["firmness"]),
            ripeness=RipenessScale(
                stages=scale["stages"],
                boundary_firmness=[
                    BoundaryFirmness(**boundary)
                    for boundary in scale["boundary_firmness"]
                ],
                stage_middle_firmness=scale["stage_middle_firmness"],
            ),
            properties={
                name: PropertyLaw(**law) for name, law in table["properties"].items()
            },
            constants={
                TableConstant(name): Constant(**constant)
                for name, constant in table["constants"].items()
            },
            friction=Friction(**table["friction"]),
            formulas=table["formulas"],
        )

    def softening(self, *, firmness: float) -> float:
        """
        :param firmness: Firmness of a fruit, in newtons.
        :return: How far it has softened, from 0 when hard to 1 when overripe.
        """
        return float(
            avocado_physics.softening(
                firmness=firmness,
                hard_firmness=self.firmness.hard,
                overripe_firmness=self.firmness.overripe,
            )
        )

    def fruit_properties(
        self, *, firmness: float, rng: np.random.Generator | None
    ) -> dict[str, float]:
        """
        :param firmness: Firmness of a fruit, in newtons.
        :param rng: Draws how the fruit differs from others as firm, property by
            property in the table's order; None for none.
        :return: The value of each property in the fruit, by its name.
        """
        softening = self.softening(firmness=firmness)
        return {
            name: law.fruit_value(softening=softening, rng=rng)
            for name, law in self.properties.items()
        }


@functools.cache
def ripeness_table() -> RipenessTable:
    """
    :return: The package's ripeness table.
    """
    return RipenessTable.from_json(path=package_folder() / PackagePath.RIPENESS_TABLE)


# %% the variants' inertia


@dataclass(kw_only=True)
class BodyInertial:
    """
    A body's mass and inertia, as MuJoCo's body fields hold them.
    """

    mass: float
    """
    The mass, as ``body_mass``.
    """

    centre: list[float]
    """
    The centre of mass in the body's frame, as ``body_ipos``.
    """

    principal_moments: list[float]
    """
    The moments of inertia about the principal axes, as ``body_inertia``.
    """

    principal_axes: list[float]
    """
    The orientation of the principal axes in the body's frame, as the quaternion
    ``body_iquat``.
    """


@dataclass(kw_only=True)
class MassProperties:
    """
    The mass of a part or of the whole avocado, and how it is spread.
    """

    mass: float
    """
    The mass in kilograms.
    """

    centre: list[float]
    """
    The centre of mass in the avocado's frame, in metres.
    """

    inertia: list[list[float]]
    """
    The inertia matrix about the centre of mass, in the avocado's axes.
    """

    def full_inertia(self) -> list[float]:
        """
        :return: :attr:`inertia` as MJCF's ``fullinertia``: the moments about the x, y
            and z axes, then the products xy, xz and yz.
        """
        inertia = np.asarray(self.inertia)
        return [
            float(inertia[row, column])
            for row, column in ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
        ]

    def to_body_inertial(self) -> BodyInertial:
        """
        :return: The same mass and inertia, about the principal axes.
        """
        moments, axes = np.linalg.eigh(np.asarray(self.inertia))
        if np.linalg.det(axes) < 0:
            axes[:, 0] = -axes[:, 0]
        quaternion = np.zeros(4)
        mujoco.mju_mat2Quat(quaternion, axes.ravel())
        return BodyInertial(
            mass=self.mass,
            centre=list(self.centre),
            principal_moments=moments.tolist(),
            principal_axes=quaternion.tolist(),
        )


@dataclass(kw_only=True)
class VariantInertial:
    """
    How a pit variant's mass is spread, as its :attr:`VariantFile.INERTIAL` holds it.
    """

    seed: int
    """
    The seed its random pit was grown from.
    """

    parts: dict[str, MassProperties]
    """
    Each part's, by its material.
    """

    total: MassProperties
    """
    The whole avocado's.
    """

    @classmethod
    def from_json(cls, *, path: Path) -> VariantInertial:
        """
        :param path: A variant's inertial file.
        :return: What it holds.
        """
        inertial = json.loads(path.read_text())
        return cls(
            seed=inertial["seed"],
            parts={
                name: MassProperties(**part) for name, part in inertial["parts"].items()
            },
            total=MassProperties(**inertial["total"]),
        )


@functools.cache
def variant_inertial(*, variant: int) -> VariantInertial:
    """
    :param variant: The number of a pit variant.
    :return: How its mass is spread.
    """
    return VariantInertial.from_json(
        path=package_folder() / variant_folder(variant=variant) / VariantFile.INERTIAL
    )


def whole_avocado_spec(*, variant: int = 0, stage: str | None = None) -> mujoco.MjSpec:
    """
    :param variant: The number of a pit variant.
    :param stage: The name of a stage of ripeness, at whose middle the skin is painted
        and the contacts give; None for :attr:`PackagePath.WHOLE_MODEL`.
    :return: The whole avocado with the variant's meshes and inertia, to compile or to
        attach into a scene.
    """
    folder = package_folder()
    path = (
        folder / PackagePath.WHOLE_MODEL
        if stage is None
        else folder / PackagePath.STAGES / f"{stage}.xml"
    )
    spec = mujoco.MjSpec.from_file(str(path))
    spec.meshdir = str(folder / variant_folder(variant=variant))
    total = variant_inertial(variant=variant).total
    body = spec.body(ModelName.BODY)
    body.mass = total.mass
    body.ipos = total.centre
    body.fullinertia = total.full_inertia()
    spec.site(ModelName.CENTRE_SITE).pos = total.centre
    return spec


# %% the planes the pre-split avocado comes apart along


@dataclass(kw_only=True)
class Weld:
    """
    A weld that holds two pieces of the pre-split avocado together until it is
    released.
    """

    name: str
    """
    The weld's name in the model.
    """

    bodies: list[str]
    """
    The names of the two pieces' bodies.
    """


@dataclass(kw_only=True)
class MaterialSection:
    """
    The area a plane cuts out of the part of one material of the whole avocado.
    """

    area: float
    """
    The area, in square metres.
    """

    edge_length: list[float]
    """
    The length of a straight cutting edge square to the cutting direction that lies in
    the part, in metres, at every :attr:`SplitPlanes.depth_step` of the cut's depth from
    the first point of the avocado the edge meets.
    """


@dataclass(kw_only=True)
class SplitPlane:
    """
    A plane the pre-split avocado comes apart along.
    """

    name: str
    """
    The plane's name.
    """

    point: list[float]
    """
    A point of the plane, in the avocado's frame, in metres.
    """

    normal: list[float]
    """
    The plane's unit normal, in the avocado's frame.
    """

    cutting_direction: list[float]
    """
    The direction a knife cuts the plane in, in the avocado's frame: downwards when the
    avocado lies on its side as in the scenes.
    """

    welds: list[Weld]
    """
    The welds across the plane, which part the pieces on its two sides once released.
    """

    sections: dict[str, MaterialSection]
    """
    The plane's section through each material of the whole avocado, by the material.
    """

    def release(self, *, model: mujoco.MjModel, data: mujoco.MjData) -> None:
        """
        Let the pieces on the two sides of the plane come apart.

        :param model: The pre-split avocado's model, alone or in a scene.
        :param data: Its simulation state.
        """
        for weld in self.welds:
            data.eq_active[model.equality(weld.name).id] = 0


@dataclass(kw_only=True)
class SplitPlanes:
    """
    The planes the pre-split avocado comes apart along and the welds that hold the pit,
    as :attr:`PackagePath.PLANES` holds them.
    """

    depth_step: float
    """
    The spacing of the cut depths the sections' edge lengths are given at, in metres.
    """

    planes: list[SplitPlane]
    """
    The planes: first the one that halves the avocado round the pit, then those across
    its long axis, from the base up.
    """

    pit_adhesions: list[Weld]
    """
    The welds that hold the pit in each half.
    """

    @classmethod
    def from_json(cls, *, path: Path) -> SplitPlanes:
        """
        :param path: A file of split planes.
        :return: What it holds.
        """
        planes = json.loads(path.read_text())
        return cls(
            depth_step=planes["depth_step"],
            planes=[
                SplitPlane(
                    name=plane["name"],
                    point=plane["point"],
                    normal=plane["normal"],
                    cutting_direction=plane["cutting_direction"],
                    welds=[Weld(**weld) for weld in plane["welds"]],
                    sections={
                        material: MaterialSection(**section)
                        for material, section in plane["sections"].items()
                    },
                )
                for plane in planes["planes"]
            ],
            pit_adhesions=[Weld(**weld) for weld in planes["pit_adhesions"]],
        )


@functools.cache
def split_planes() -> SplitPlanes:
    """
    :return: The planes the package's pre-split avocado comes apart along.
    """
    return SplitPlanes.from_json(path=package_folder() / PackagePath.PLANES)


# %% setting ripeness


@dataclass(kw_only=True)
class RipenessFields:
    """
    The model fields that ripeness and pit variant set, laid out as the model lays them
    out, with a leading axis over the simulations of a batch.
    """

    geom_solref: np.ndarray
    """
    As :attr:`mujoco.MjModel.geom_solref`.
    """

    geom_solimp: np.ndarray
    """
    As :attr:`mujoco.MjModel.geom_solimp`.
    """

    geom_friction: np.ndarray
    """
    As :attr:`mujoco.MjModel.geom_friction`.
    """

    mat_texid: np.ndarray
    """
    As :attr:`mujoco.MjModel.mat_texid`.
    """

    body_mass: np.ndarray
    """
    As :attr:`mujoco.MjModel.body_mass`.
    """

    body_ipos: np.ndarray
    """
    As :attr:`mujoco.MjModel.body_ipos`.
    """

    body_inertia: np.ndarray
    """
    As :attr:`mujoco.MjModel.body_inertia`.
    """

    body_iquat: np.ndarray
    """
    As :attr:`mujoco.MjModel.body_iquat`.
    """

    site_pos: np.ndarray
    """
    As :attr:`mujoco.MjModel.site_pos`.
    """

    @classmethod
    def from_model(cls, *, model: mujoco.MjModel) -> RipenessFields:
        """
        :param model: A model.
        :return: The model's own fields, so that writing into them changes the model.
        """
        return cls(
            geom_solref=model.geom_solref,
            geom_solimp=model.geom_solimp,
            geom_friction=model.geom_friction,
            mat_texid=model.mat_texid,
            body_mass=model.body_mass,
            body_ipos=model.body_ipos,
            body_inertia=model.body_inertia,
            body_iquat=model.body_iquat,
            site_pos=model.site_pos,
        )

    def repeated(self, *, simulations: int) -> RipenessFields:
        """
        :param simulations: The number of simulations of a batch.
        :return: A copy of these fields for each of them, stacked.
        """
        return RipenessFields(
            **{
                name: np.repeat(array[None], simulations, axis=0)
                for name, array in vars(self).items()
            }
        )

    def simulation_slice(self, *, simulation: int) -> RipenessFields:
        """
        :param simulation: The index of a simulation of a batch.
        :return: The fields of that simulation, so that writing into them changes the
            batch.
        """
        return RipenessFields(
            **{name: array[simulation] for name, array in vars(self).items()}
        )


@dataclass(kw_only=True)
class FruitRipeness:
    """
    How ripe the avocado of one simulation is, and every value that ripeness and its
    pit variant set in the model, by the name of what it belongs to.
    """

    firmness: float
    """
    Firmness in newtons.
    """

    ripeness: float
    """
    Ripeness, from 0 for just picked to 1 for past eating.
    """

    stage: str
    """
    The name of its stage of ripeness.
    """

    properties: dict[str, float]
    """
    The value of each property of the ripeness table, by its name.
    """

    skin_texture: str
    """
    The painting the skin's material shows.
    """

    geom_solref: dict[str, list[float]]
    """
    The ``solref`` of each convex shape skin and flesh collide through, by its name.
    """

    geom_solimp: list[float]
    """
    Their ``solimp``.
    """

    geom_friction: list[float]
    """
    Their friction.
    """

    body_inertial: BodyInertial | None
    """
    The mass and inertia of the whole avocado's body, and so where its centre of mass
    site lies; None where the model's stay.
    """

    def write(self, *, model: mujoco.MjModel, fields: RipenessFields) -> None:
        """
        :param model: The model the values were worked out for.
        :param fields: Fields laid out like the model's, which take the values.
        """
        for name, solref in self.geom_solref.items():
            geom_id = model.geom(name).id
            fields.geom_solref[geom_id] = solref
            fields.geom_solimp[geom_id] = self.geom_solimp
            fields.geom_friction[geom_id] = self.geom_friction
        fields.mat_texid[
            model.material(ModelName.SKIN).id, mujoco.mjtTextureRole.mjTEXROLE_RGB
        ] = model.texture(self.skin_texture).id
        if self.body_inertial is None:
            return
        body_id = model.body(ModelName.BODY).id
        fields.body_mass[body_id] = self.body_inertial.mass
        fields.body_ipos[body_id] = self.body_inertial.centre
        fields.body_inertia[body_id] = self.body_inertial.principal_moments
        fields.body_iquat[body_id] = self.body_inertial.principal_axes
        fields.site_pos[model.site(ModelName.CENTRE_SITE).id] = (
            self.body_inertial.centre
        )


def fruit_ripeness(
    model: mujoco.MjModel,
    *,
    firmness: float,
    variant: int | None = None,
    rng: np.random.Generator | None = None,
) -> FruitRipeness:
    """
    :param model: A model of the package, whole or pre-split, alone or in a scene.
    :param firmness: Firmness of the avocado, in newtons.
    :param variant: The pit variant the whole avocado is to weigh as; None keeps the
        model's.
    :param rng: Draws how the fruit differs from others as firm; None for none.
    :return: How ripe the avocado is and the values that sets in the model.
    """
    table = ripeness_table()
    ripeness = float(
        avocado_physics.ripeness(
            firmness=firmness, boundary_firmness=table.ripeness.firmness_by_ripeness()
        )
    )
    stage = table.ripeness.stage(ripeness=ripeness)
    constants = {name: constant.value for name, constant in table.constants.items()}
    body_inertial = (
        None
        if variant is None
        else variant_inertial(variant=variant).total.to_body_inertial()
    )
    geom_solref = {}
    for geom_id in range(model.ngeom):
        body_id = model.geom_bodyid[geom_id]
        body_name = model.body(body_id).name
        name = model.geom(geom_id).name
        if not name.startswith(collision_geom_prefix(body_name=body_name)):
            continue
        mass = (
            body_inertial.mass
            if body_inertial is not None and body_name == ModelName.BODY
            else float(model.body_mass[body_id])
        )
        geom_solref[name] = avocado_physics.contact_solref(
            mass=mass,
            firmness=firmness,
            press_depth=constants[TableConstant.PRESS_DEPTH],
            impedance=constants[TableConstant.CONTACT_IMPEDANCE],
            timestep=model.opt.timestep,
            fastest_contact_steps=int(constants[TableConstant.FASTEST_CONTACT_STEPS]),
        ).tolist()
    return FruitRipeness(
        firmness=float(firmness),
        ripeness=ripeness,
        stage=stage,
        properties=table.fruit_properties(firmness=firmness, rng=rng),
        skin_texture=skin_texture(stage=stage),
        geom_solref=geom_solref,
        geom_solimp=avocado_physics.contact_solimp(
            press_depth=constants[TableConstant.PRESS_DEPTH],
            impedance=constants[TableConstant.CONTACT_IMPEDANCE],
            crushed_impedance=constants[TableConstant.CRUSHED_IMPEDANCE],
        ).tolist(),
        geom_friction=list(table.friction.coefficients),
        body_inertial=body_inertial,
    )


def apply_ripeness(
    model: mujoco.MjModel,
    *,
    firmness: float,
    variant: int | None = None,
    rng: np.random.Generator | None = None,
) -> FruitRipeness:
    """
    Make the avocado as soft as its firmness makes it and show its skin's stage of
    ripeness; with a variant, let the whole avocado weigh as that pit variant does.

    :param model: A model of the package, whole or pre-split, alone or in a scene.
    :param firmness: Firmness of the avocado, in newtons.
    :param variant: The pit variant the whole avocado is to weigh as; None keeps the
        model's.
    :param rng: Draws how the fruit differs from others as firm; None for none.
    :return: How ripe the avocado is and every value set.
    """
    ripeness = fruit_ripeness(model, firmness=firmness, variant=variant, rng=rng)
    ripeness.write(model=model, fields=RipenessFields.from_model(model=model))
    return ripeness


@dataclass(kw_only=True)
class BatchRipeness:
    """
    How ripe the avocado of each simulation of a batch is, and the model fields that
    sets, each with a leading axis over the simulations.
    """

    firmness: np.ndarray
    """
    Firmness in newtons.
    """

    ripeness: np.ndarray
    """
    Ripeness, from 0 for just picked to 1 for past eating.
    """

    properties: dict[str, np.ndarray]
    """
    The value of each property of the ripeness table, by its name.
    """

    fields: RipenessFields
    """
    The model fields, to set on a batched MJX or MuJoCo Warp model.
    """


def batch_ripeness(
    model: mujoco.MjModel,
    *,
    firmness: ArrayLike,
    variants: ArrayLike | None = None,
    rng: np.random.Generator | None = None,
) -> BatchRipeness:
    """
    :param model: A model of the package, whole or pre-split, alone or in a scene.
    :param firmness: Firmness of the avocado in each simulation, in newtons.
    :param variants: The pit variant the whole avocado of each simulation weighs as;
        None keeps the model's in all.
    :param rng: Draws how each fruit differs from others as firm; None for none.
    :return: How ripe each avocado is and the model fields that sets.
    """
    firmness = np.atleast_1d(np.asarray(firmness, dtype=float))
    simulations = len(firmness)
    variant_numbers = (
        [None] * simulations
        if variants is None
        else np.atleast_1d(np.asarray(variants, dtype=int)).tolist()
    )
    fields = RipenessFields.from_model(model=model).repeated(simulations=simulations)
    fruits = [
        fruit_ripeness(model, firmness=float(fruit_firmness), variant=variant, rng=rng)
        for fruit_firmness, variant in zip(firmness, variant_numbers, strict=True)
    ]
    for simulation, fruit in enumerate(fruits):
        fruit.write(model=model, fields=fields.simulation_slice(simulation=simulation))
    return BatchRipeness(
        firmness=firmness,
        ripeness=np.array([fruit.ripeness for fruit in fruits]),
        properties={
            name: np.array([fruit.properties[name] for fruit in fruits])
            for name in ripeness_table().properties
        },
        fields=fields,
    )


def sample_firmness(
    *, rng: np.random.Generator, size: int | None = None
) -> float | np.ndarray:
    """
    :param rng: The source of randomness.
    :param size: How many firmnesses to draw; None for one.
    :return: Firmness in newtons, drawn log-uniformly between an overripe and a hard
        fruit's.
    """
    firmness = ripeness_table().firmness
    drawn = avocado_physics.sample_firmness(
        rng=rng,
        hard_firmness=firmness.hard,
        overripe_firmness=firmness.overripe,
        size=size,
    )
    return float(drawn) if size is None else drawn
