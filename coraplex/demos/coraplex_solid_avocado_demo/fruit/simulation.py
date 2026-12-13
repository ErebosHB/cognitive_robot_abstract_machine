"""
The physics simulation a cuttable fruit is in: what the fruit model asks of a simulator,
so that the same fruit, cuts and tools run in any simulator that provides it.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np
import trimesh
from typing_extensions import TYPE_CHECKING

if TYPE_CHECKING:
    from fruit.adhesion import Adhesion
    from fruit.appearance import FruitLook, PartSurface
    from fruit.cutting import BodyPose, ContactPatch, FruitPart, MassDistribution
    from fruit.texture import FruitTexture

# %% what the simulation reports and is given


@dataclass(kw_only=True)
class Frame:
    """
    A frame in the world, such as the one a site on a tool marks.
    """

    position: np.ndarray
    """
    The frame's origin in the world, in metres.
    """

    axes: np.ndarray
    """
    The frame's x, y and z axes in the world, one column each.
    """


@dataclass(kw_only=True)
class Wrench:
    """
    A force and a torque, such as a constraint carries.
    """

    force: np.ndarray
    """
    The force in newtons.
    """

    torque: np.ndarray
    """
    The torque in newton metres.
    """


@dataclass(kw_only=True)
class PaintedPart:
    """
    A part of a piece with the surface it is shown with.
    """

    part: FruitPart
    """
    The part.
    """

    surface: PartSurface
    """
    Its surface, in the frame of its piece's body.
    """


@dataclass(kw_only=True)
class PieceBody:
    """
    Everything a simulation needs to give a piece of a fruit a body of its own.
    """

    name: str
    """
    The name of the body.
    """

    pose: BodyPose
    """
    Where the body goes and how it moves.
    """

    held: bool
    """
    Whether the body is fixed in place instead of free to move.
    """

    distribution: MassDistribution
    """
    The piece's mass and how it is spread.
    """

    parts: list[PaintedPart]
    """
    The piece's parts as they are shown.
    """

    collision_surfaces: list[PartSurface]
    """
    The convex shapes the piece collides through, in the frame of its body.
    """

    bruised_flesh: PartSurface | None = None
    """
    The piece's bruised flesh as it is shown, in the frame of its body, which its
    painted flesh leaves out; None where nothing shows bruised.
    """

    texture: FruitTexture | None
    """
    How soft the fruit is, which its convex shapes give as under a press; None for
    shapes as hard as the simulation makes them.
    """


# %% the simulation


@dataclass(kw_only=True)
class FruitSimulation(ABC):
    """
    A physics simulation holding a fruit's pieces as rigid bodies, with tools led by
    hand and the constraints that stick pieces together.

    Changes to bodies, adhesions and hinges take effect at the next
    :meth:`commit_changes`.
    """

    # %% time

    @property
    @abstractmethod
    def time_step(self) -> float:
        """
        The simulated time one :meth:`step` advances by, in seconds.
        """

    @property
    @abstractmethod
    def time(self) -> float:
        """
        The simulated time so far, in seconds.
        """

    @abstractmethod
    def step(self) -> None:
        """
        Advance the simulation by :attr:`time_step`.

        :raises UnstableSimulation: If the simulation diverges.
        """

    # %% the whole fruit

    @abstractmethod
    def fruit_parts(self, *, body_name: str) -> list[FruitPart]:
        """
        :param body_name: The name of the body of a whole fruit in the scene.
        :return: The fruit's parts, in the frame of its body.
        :raises FruitPartNotFound: If the body, its parts or the shapes it collides
            through are missing.
        """

    @abstractmethod
    def paint_fruit(
        self, *, body_name: str, look: FruitLook, parts: list[PaintedPart]
    ) -> None:
        """
        Show a whole fruit's parts with the paintings of its look.

        :param body_name: The name of the body of the whole fruit.
        :param look: How the fruit looks.
        :param parts: Its parts with the painted surfaces to show them with.
        """

    @abstractmethod
    def soften_fruit(
        self, *, body_name: str, mass: float, texture: FruitTexture
    ) -> None:
        """
        Let the shapes a whole fruit collides through give under a press as its texture
        makes it give.

        :param body_name: The name of the body of the whole fruit.
        :param mass: The fruit's mass, in kilograms.
        :param texture: How firm the fruit is.
        """

    @property
    @abstractmethod
    def sliding_friction(self) -> float:
        """
        How hard the shapes a fruit's pieces collide through resist sliding, as a
        coefficient of friction.
        """

    @abstractmethod
    def part_colour(self, *, part: FruitPart) -> np.ndarray:
        """
        :param part: A part of a piece of the fruit.
        :return: The plain colour the part is shown with, as red, green, blue and
            alpha from 0 to 1.
        """

    @abstractmethod
    def collision_meshes(self, *, body_name: str) -> list[trimesh.Trimesh]:
        """
        :param body_name: The name of a body.
        :return: The shapes the body collides through, in its frame.
        """

    # %% bodies

    @abstractmethod
    def body_pose(self, *, body_name: str) -> BodyPose:
        """
        :param body_name: The name of a body.
        :return: Where its frame is and, for a body free to move, how it moves; a body
            fixed or led by hand has no velocity.
        """

    @abstractmethod
    def centre_of_mass(self, *, body_name: str) -> np.ndarray:
        """
        :param body_name: The name of a body.
        :return: Its centre of mass in the world, in metres.
        """

    @abstractmethod
    def moves_freely(self, *, body_name: str) -> bool:
        """
        :param body_name: The name of a body.
        :return: Whether it moves under forces, neither fixed nor led by hand.
        """

    @abstractmethod
    def body_mass(self, *, body_name: str) -> float:
        """
        :param body_name: The name of a body.
        :return: Its mass, in kilograms.
        """

    @abstractmethod
    def body_inertia(self, *, body_name: str) -> np.ndarray:
        """
        :param body_name: The name of a body.
        :return: Its 3x3 inertia tensor about its centre of mass, in the world's axes,
            in kilogram square metres.
        """

    @abstractmethod
    def point_velocity(self, *, body_name: str, point: np.ndarray) -> np.ndarray:
        """
        :param body_name: The name of a body that moves freely.
        :param point: A point in the world, in metres.
        :return: The velocity in the world of the point moving with the body, in metres
            per second.
        """

    @abstractmethod
    def site_frame(self, *, site_name: str) -> Frame:
        """
        :param site_name: The name of a site on a body, such as a blade's edge.
        :return: The site's frame.
        :raises FruitPartNotFound: If the scene has no such site.
        """

    @abstractmethod
    def led_body_pose(self, *, body_name: str) -> BodyPose:
        """
        :param body_name: The name of a body led by hand.
        :return: The pose it was last moved into, without velocity.
        """

    @abstractmethod
    def move_led_body(
        self, *, body_name: str, position: np.ndarray, quaternion: np.ndarray
    ) -> None:
        """
        Move a body led by hand into a pose, where it is from the next step on.

        :param body_name: The name of the body.
        :param position: Where its frame goes, in the world, in metres.
        :param quaternion: Its orientation, scalar first.
        """

    @abstractmethod
    def put_free_body(self, *, body_name: str, pose: BodyPose) -> None:
        """
        Put a body that moves freely into a pose, moving as the pose says.

        :param body_name: The name of the body.
        :param pose: Where it goes and how it moves.
        """

    @abstractmethod
    def apply_wrench(
        self, *, body_name: str, force: np.ndarray, torque: np.ndarray
    ) -> None:
        """
        Add a force and a torque about its centre of mass to those a freely moving body
        is pushed with in the next steps.

        :param body_name: The name of the body.
        :param force: The force in the world, in newtons.
        :param torque: The torque in the world, in newton metres.
        """

    @abstractmethod
    def clear_wrench(self, *, body_name: str) -> None:
        """
        Stop pushing a body with the forces of :meth:`apply_wrench`; nothing happens for
        a body that is gone.

        :param body_name: The name of the body.
        """

    # %% tools passing through pieces

    @property
    @abstractmethod
    def fruit_touching_bodies(self) -> frozenset[str]:
        """
        The names of the led bodies with shapes that touch the fruit's pieces, though
        nothing else.
        """

    @abstractmethod
    def let_bodies_pass(self, *, passing: dict[str, frozenset[str]]) -> None:
        """
        Let each of :attr:`fruit_touching_bodies` pass through the pieces' bodies given
        for it, and touch every other piece's body, until the next call.

        :param passing: The names of the pieces' bodies each led body passes through,
            by the led body's name; a led body left out passes through none.
        """

    @abstractmethod
    def bodies_reached_into(
        self, *, body_name: str, body_names: frozenset[str]
    ) -> frozenset[str]:
        """
        :param body_name: The name of one of :attr:`fruit_touching_bodies`.
        :param body_names: The names of pieces' bodies.
        :return: The names of those its shapes that touch the fruit reach into, as the
            bodies stand after the last step.
        """

    @abstractmethod
    def contact_patches(self, *, ignored_bodies: frozenset[str]) -> list[ContactPatch]:
        """
        :param ignored_bodies: The names of bodies whose patches with one another are
            left out, such as the pieces of one fruit.
        :return: Each patch where two shapes press together after a step, but for those
            between two of the ignored bodies.
        """

    # %% changing the bodies

    @abstractmethod
    def add_piece_body(self, *, body: PieceBody) -> None:
        """
        :param body: The body of a piece to add.
        """

    @abstractmethod
    def remove_body(self, *, body_name: str) -> None:
        """
        :param body_name: The name of a piece's body to take out, with its shapes.
        """

    @abstractmethod
    def hold_bodies(self, *, body_names: list[str]) -> None:
        """
        Fix bodies in place where they are.

        :param body_names: The names of bodies that move freely.
        """

    @abstractmethod
    def grip_bodies(self, *, body_names: list[str]) -> None:
        """
        Let bodies be led by hand from where they are.

        :param body_names: The names of the bodies.
        """

    @abstractmethod
    def release_bodies(self, *, body_names: list[str]) -> None:
        """
        Let fixed or led bodies move freely.

        :param body_names: The names of the bodies.
        """

    @abstractmethod
    def add_adhesion(self, *, adhesion: Adhesion) -> None:
        """
        Weld the two bodies of an adhesion together and let them no longer touch.

        :param adhesion: The adhesion, between bodies lying as stuck.
        """

    @abstractmethod
    def remove_adhesion(self, *, adhesion: Adhesion) -> None:
        """
        Let go of the weld of an adhesion at once and let its bodies touch again.

        :param adhesion: An adhesion added before.
        """

    @abstractmethod
    def adhesion_load(self, *, adhesion: Adhesion) -> Wrench:
        """
        :param adhesion: An adhesion in effect.
        :return: The force and torque its weld carries after a step.
        """

    @abstractmethod
    def add_hinge(
        self,
        *,
        first: str,
        second: str,
        anchors: list[np.ndarray],
        time_constant: float,
    ) -> None:
        """
        Join two bodies at points they keep together, about which they may turn, and let
        them no longer touch.

        :param first: The name of one body.
        :param second: The name of the other.
        :param anchors: The points, in the frame both bodies share as they lie now.
        :param time_constant: How fast in seconds the joint pulls them back together.
        """

    @abstractmethod
    def hinge_anchors(self, *, first: str, second: str) -> list[np.ndarray]:
        """
        :param first: The name of a body.
        :param second: The name of the body :meth:`add_hinge` joined it to.
        :return: The points the hinge holds them at, in the frame of *first*; none if
            they are not hinged.
        """

    @abstractmethod
    def commit_changes(self, *, placed: dict[str, BodyPose]) -> None:
        """
        Let the changes since the last commit take effect, carrying on from the current
        state.

        :param placed: Where each body added or released since then is and how it moves,
            by the body's name.
        """

    # %% showing it

    @abstractmethod
    def open_viewer(self, *, camera_target: np.ndarray) -> SimulationViewer:
        """
        :param camera_target: The point the viewer's camera looks at, in metres.
        :return: A window showing this simulation as it runs.
        """


# %% the viewer


@dataclass(kw_only=True)
class SimulationViewer(ABC):
    """
    A window that shows a simulation as it runs.
    """

    @abstractmethod
    def is_open(self) -> bool:
        """
        :return: Whether the window is still open.
        """

    @abstractmethod
    def show_changes(self) -> None:
        """
        Show the scene as :meth:`FruitSimulation.commit_changes` last left it, from the
        same point of view; a scene already shown is not loaded again.
        """

    @abstractmethod
    def draw(self) -> None:
        """
        Draw the simulation's current state.
        """

    @abstractmethod
    def close(self) -> None:
        """
        Close the window and wait until it is gone.
        """
