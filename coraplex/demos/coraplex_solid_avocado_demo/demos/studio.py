"""
The scene the solid avocado demonstrations work in, described apart from any simulator:
the avocado, the board, poles and robots fixed in the world, and the tools led by hand.
A :class:`Studio` builds the scene in its simulator.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum

import numpy as np
import trimesh
from krrood.patterns.classproperty import classproperty
from fruit.cutting import BodyPose
from fruit.random_pit import RandomPit
from fruit.simulation import FruitSimulation

# %% names


class SceneName(StrEnum):
    """
    The named things of the scene.
    """

    AVOCADO = "avocado"
    """
    The body of the whole avocado, as its model names it.
    """

    KNIFE = "knife"
    """
    The body of the knife, led by hand.
    """

    BLADE_EDGE = "knife_blade_edge"
    """
    The site in the middle of the knife's cutting edge.
    """

    BLADE = "knife_blade"
    """
    The shape of the knife's blade.
    """

    HANDLE = "knife_handle"
    """
    The shape of the knife's handle.
    """

    BOARD = "cutting_board"
    """
    The shape of the cutting board.
    """


class SimulatorName(StrEnum):
    """
    The simulators a studio builds the scene in, as their makers write their names.
    """

    MUJOCO = "MuJoCo"
    ISAAC_SIM = "Isaac Sim"


class StudioMaterial(StrEnum):
    """
    The materials of the studio, as named in the scene.
    """

    WOOD = "studio_wood"
    """
    The cutting board's.
    """

    STEEL = "studio_steel"
    """
    The knife's blade's, the poles' and the spoon's.
    """

    HANDLE = "studio_handle"
    """
    The knife's handle's.
    """

    ROBOT = "studio_robot"
    """
    A robot's arms' and table's.
    """

    GRIPPER = "studio_gripper"
    """
    A robot's grippers'.
    """

    @property
    def colour(self) -> tuple[float, float, float, float]:
        """
        :return: The colour the material is shown in, as red, green, blue and opacity
            from 0 to 1.
        """
        return {
            StudioMaterial.WOOD: (0.78, 0.6, 0.4, 1.0),
            StudioMaterial.STEEL: (0.82, 0.84, 0.87, 1.0),
            StudioMaterial.HANDLE: (0.13, 0.1, 0.08, 1.0),
            StudioMaterial.ROBOT: (0.75, 0.77, 0.8, 1.0),
            StudioMaterial.GRIPPER: (0.16, 0.16, 0.17, 1.0),
        }[self]


# %% shapes


@dataclass(kw_only=True)
class StudioShape(ABC):
    """
    A shape of the scene that is not part of the avocado.
    """

    material: StudioMaterial
    """
    What it is shown made of.
    """

    name: str | None = None
    """
    Its name in the scene; None for a shape nothing refers to.
    """

    collides: bool = True
    """
    Whether other shapes touch it.
    """

    touches_fruit: bool = False
    """
    Whether the avocado's pieces touch it, though nothing else does, as they do a
    tool's: but for the pieces the simulation lets the tool pass through. It counts only
    for a shape that does not collide.
    """

    shown: bool = True
    """
    Whether it is seen; a shape there only to be touched, where something seen already
    stands for it, is not.
    """

    friction: tuple[float, float, float] | None = None
    """
    How hard it resists sliding, turning and rolling against what it touches, as
    coefficients of friction; None for the simulator's own.
    """


@dataclass(kw_only=True)
class StudioBox(StudioShape):
    """
    A box with the axes of the frame it is given in.
    """

    half_size: tuple[float, float, float]
    """
    Half its length, width and height, in metres.
    """

    centre: tuple[float, float, float] = (0.0, 0.0, 0.0)
    """
    Its middle, in metres.
    """


@dataclass(kw_only=True)
class StudioEllipsoid(StudioShape):
    """
    An ellipsoid with the axes of the frame it is given in.
    """

    half_size: tuple[float, float, float]
    """
    Its semi-axes, in metres.
    """

    centre: tuple[float, float, float] = (0.0, 0.0, 0.0)
    """
    Its middle, in metres.
    """


@dataclass(kw_only=True)
class StudioCapsule(StudioShape):
    """
    A cylinder with round ends, around the segment between two points.
    """

    start: np.ndarray
    """
    One end of its axis, in metres.
    """

    end: np.ndarray
    """
    The other end of its axis, in metres.
    """

    radius: float
    """
    Its radius, in metres.
    """


@dataclass(kw_only=True)
class StudioMesh(StudioShape):
    """
    A surface of triangles, such as a link of a robot or a knife read from a file.
    """

    surface: trimesh.Trimesh
    """
    Its triangles, in the frame it is given in, in metres.
    """


# %% the scene


@dataclass(kw_only=True)
class LedTool:
    """
    A tool led by hand, such as the knife or the spoon, that touches nothing but the
    avocado's pieces, through its shapes that touch the fruit.
    """

    name: str
    """
    The name of its body.
    """

    position: tuple[float, float, float]
    """
    Where its frame starts, in the world, in metres.
    """

    quaternion: tuple[float, float, float, float] = (1.0, 0.0, 0.0, 0.0)
    """
    How its frame starts turned in the world, scalar first.
    """

    shapes: list[StudioShape]
    """
    What it looks like, in its frame.
    """

    site_names: list[str] = field(default_factory=list)
    """
    The names of the sites at its frame's origin, such as the middle of a blade's edge.
    """


@dataclass(kw_only=True)
class StudioScene:
    """
    Everything a demonstration's scene holds, for a :class:`Studio` to build.
    """

    avocado_pose: BodyPose
    """
    Where the whole avocado's body starts, its frame's origin at the base and its z
    axis along the long axis to the stem.
    """

    shapes: list[StudioShape]
    """
    The shapes fixed in the world, such as the board and the poles.
    """

    tools: list[LedTool]
    """
    The tools led by hand, in the order they are added.
    """

    pit_seed: int
    """
    The seed of the avocado's pit.
    """

    random_pit: RandomPit | None
    """
    How the pit is varied at random; None keeps the model's own pit.
    """

    floor_height: float = 0.0
    """
    The height the floor lies at, in metres.
    """


# %% building it


@dataclass(kw_only=True)
class Studio(ABC):
    """
    A simulator's way of building a demonstration's scene.
    """

    @classproperty
    @abstractmethod
    def simulator_name(cls) -> SimulatorName:
        """
        :return: The simulator the studio builds the scene in.
        """

    @abstractmethod
    def build(self, *, scene: StudioScene) -> FruitSimulation:
        """
        :param scene: The scene.
        :return: A simulation of it, at rest where the scene puts everything.
        """
