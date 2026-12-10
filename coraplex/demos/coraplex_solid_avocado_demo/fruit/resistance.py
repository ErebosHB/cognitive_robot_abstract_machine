"""
The force a fruit's material puts up against a knife's blade or a spoon's bowl going
through it, as firm as its texture makes it.

The force acts on the tool, where the tool moves under forces, and its reaction on the
piece the tool is in, where that piece is free.
"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

import avocado_physics
import numpy as np

from fruit.cutting import CuttableFruit, FruitPiece, KnifeBlade, SpoonBowl
from fruit.fruit_material import FruitMaterial

# %% a resistance and where it acts


@dataclass(kw_only=True)
class PushBack:
    """
    A force the fruit's material exerts on a tool, and where.
    """

    piece: FruitPiece
    """
    The piece whose material exerts it.
    """

    force: np.ndarray
    """
    The force on the tool in the world, in newtons.
    """

    point: np.ndarray
    """
    Where it acts, in the world, in metres.
    """


@dataclass(kw_only=True)
class MaterialResistance(ABC):
    """
    The force a fruit's material puts up against a tool on a body of the fruit's
    simulation going through it.

    Like dry friction, it opposes the tool's motion through the material with up to its
    full strength, fading out as the tool comes to rest in it.
    """

    fruit: CuttableFruit
    """
    The fruit, whose :attr:`CuttableFruit.texture` gives its strength.
    """

    tool_body: str
    """
    The name of the body the tool is on.
    """

    pushes_pieces: bool = True
    """
    Whether the tool pushes the free piece it is in back with the force it meets.
    """

    resting_speed: float = 0.001
    """
    Speed below which the resistance fades out, in metres per second.
    """

    force: np.ndarray = field(init=False, default_factory=lambda: np.zeros(3))
    """
    The force in newtons the material exerted on the tool in the world at the last
    :meth:`apply`.
    """

    last_positions: dict[str, np.ndarray] = field(init=False, default_factory=dict)
    """
    Where the tool's body and the pieces' bodies were at the last :meth:`apply`, in the
    world, in metres, by the name of the body.
    """

    last_time: float = field(init=False, default=0.0)
    """
    The simulated time of the last :meth:`apply`, in seconds.
    """

    pushed_bodies: list[str] = field(init=False, default_factory=list)
    """
    The names of the bodies the last :meth:`apply` exerted a force on.
    """

    @abstractmethod
    def push_back(self, *, velocities: dict[str, np.ndarray]) -> list[PushBack]:
        """
        :param velocities: How fast the tool's body and each piece's body have moved
            since the last :meth:`apply`, by the name of the body.
        :return: The forces the fruit's pieces exert on the tool now; none where the
            fruit has no texture or the tool is in no piece.
        """

    def stable_force(
        self,
        *,
        piece: FruitPiece,
        point: np.ndarray,
        direction: np.ndarray,
        velocities: dict[str, np.ndarray],
    ) -> float:
        """
        :param piece: A piece the tool goes through.
        :param point: Where the force acts, in the world, in metres.
        :param direction: The unit direction the force pushes the piece in, in the world.
        :param velocities: As :meth:`push_back` is given them.
        :return: The largest force in newtons that brings the tool and the piece where
            it acts no further than to the same speed within one step, however it turns
            them, as dry friction does; unbounded if neither moves under forces.
        """
        simulation = self.fruit.simulation
        point_velocities = {
            name: (
                simulation.point_velocity(body_name=name, point=point)
                if simulation.moves_freely(body_name=name)
                else velocities[name]
            )
            for name in (self.tool_body, piece.body_name)
        }
        speed = max(
            0.0,
            float(
                (point_velocities[self.tool_body] - point_velocities[piece.body_name])
                @ direction
            ),
        )
        bodies = [self.tool_body, *[piece.body_name] * self.pushes_pieces]
        inverse_mass = 0.0
        for body_name in bodies:
            if not simulation.moves_freely(body_name=body_name):
                continue
            arm = point - simulation.centre_of_mass(body_name=body_name)
            turning = np.cross(arm, direction)
            inverse_mass += 1.0 / simulation.body_mass(
                body_name=body_name
            ) + turning @ np.linalg.solve(
                simulation.body_inertia(body_name=body_name), turning
            )
        if inverse_mass == 0.0:
            return math.inf
        return speed / (inverse_mass * simulation.time_step)

    def fading(self, *, speed: float) -> float:
        """
        :param speed: How fast the tool moves into the material, in metres per second.
        :return: The share of its full strength the material resists with at that
            speed.
        """
        return float(
            avocado_physics.fading(speed=speed, resting_speed=self.resting_speed)
        )

    def apply(self) -> np.ndarray:
        """
        Exert the forces of :meth:`push_back` for the next step: on the tool where its
        body moves under forces, and their reactions on the pieces that are free. A body
        led by hand has no velocity of its own, so its velocity is how fast it has been
        moved since the last call.

        :return: The force in newtons the material exerts on the tool, in the world.
        """
        simulation = self.fruit.simulation
        for body_name in self.pushed_bodies:
            simulation.clear_wrench(body_name=body_name)
        self.pushed_bodies = []
        time = simulation.time
        elapsed = time - self.last_time
        velocities, positions = {}, {}
        for name in [self.tool_body, *(piece.body_name for piece in self.fruit.pieces)]:
            positions[name] = simulation.body_pose(body_name=name).position
            if simulation.moves_freely(body_name=name):
                velocities[name] = simulation.point_velocity(
                    body_name=name,
                    point=simulation.centre_of_mass(body_name=name),
                )
            elif name in self.last_positions and elapsed > 0:
                velocities[name] = (
                    positions[name] - self.last_positions[name]
                ) / elapsed
            else:
                velocities[name] = np.zeros(3)
        self.last_positions, self.last_time = positions, time
        pushes = self.push_back(velocities=velocities)
        for push in pushes:
            pushed = [(self.tool_body, 1.0)]
            pushed += [(push.piece.body_name, -1.0)] * self.pushes_pieces
            for body_name, sign in pushed:
                if not simulation.moves_freely(body_name=body_name):
                    continue
                arm = push.point - simulation.centre_of_mass(body_name=body_name)
                simulation.apply_wrench(
                    body_name=body_name,
                    force=sign * push.force,
                    torque=sign * np.cross(arm, push.force),
                )
                self.pushed_bodies.append(body_name)
        self.force = sum((push.force for push in pushes), np.zeros(3))
        return self.force


# %% the knife


@dataclass(kw_only=True)
class CuttingResistance(MaterialResistance):
    """
    The force a fruit's skin and flesh put up against a knife's cutting edge pushing
    through them: their cutting resistance times the length of edge in each, less as
    the blade draws along its edge while it pushes.
    """

    blade: KnifeBlade
    """
    The blade, on :attr:`tool_body`.
    """

    edge_spacing: float = 0.001
    """
    Distance between the points of the cutting edge that are checked, in metres.
    """

    face_margin: float = 0.001
    """
    Depth a plane may reach into a piece and still lie along its face, in metres.
    """

    def push_back(self, *, velocities: dict[str, np.ndarray]) -> list[PushBack]:
        texture = self.fruit.texture
        if texture is None:
            return []
        simulation = self.fruit.simulation
        frame = simulation.site_frame(site_name=self.blade.site_name)
        along_edge, cutting_direction = frame.axes[:, 0], -frame.axes[:, 1]
        offsets = np.arange(
            -self.blade.edge_length / 2, self.blade.edge_length / 2, self.edge_spacing
        )
        edge = frame.position + offsets[:, None] * along_edge
        plane = self.blade.plane(simulation=simulation)
        pushes = []
        for piece in self.fruit.pieces:
            through = velocities[self.tool_body] - velocities[piece.body_name]
            pushing = float(through @ cutting_direction)
            if pushing <= 0.0:
                continue
            local = plane.seen_from(pose=self.fruit.pose_of(piece=piece))
            heights = (piece.outline.vertices - local.point) @ local.normal
            if min(heights.max(), -heights.min()) < self.face_margin:
                continue
            inside = self.fruit.materials_along(piece=piece, plane=plane, points=edge)
            force = float(
                avocado_physics.cutting_force(
                    edge_in_skin=np.count_nonzero(inside.get(FruitMaterial.SKIN, []))
                    * self.edge_spacing,
                    edge_in_flesh=np.count_nonzero(inside.get(FruitMaterial.FLESH, []))
                    * self.edge_spacing,
                    push_speed=pushing,
                    draw_speed=float(through @ along_edge),
                    skin_cutting_resistance=texture.skin_cutting_resistance,
                    flesh_cutting_resistance=texture.flesh_cutting_resistance,
                    slicing_relief=texture.texture.slicing_relief,
                    resting_speed=self.resting_speed,
                )
            )
            if force <= 0.0:
                continue
            point = edge[np.any(list(inside.values()), axis=0)].mean(axis=0)
            magnitude = min(
                force,
                self.stable_force(
                    piece=piece,
                    point=point,
                    direction=cutting_direction,
                    velocities=velocities,
                ),
            )
            pushes.append(
                PushBack(piece=piece, force=-magnitude * cutting_direction, point=point)
            )
        return pushes


# %% the spoon


@dataclass(kw_only=True)
class ScoopingResistance(MaterialResistance):
    """
    The force a fruit's flesh puts up against a spoon's bowl pushing through it: its
    scooping resistance over the bowl's face across its way, as much of it as pushes
    into flesh.

    A scoop, lying in the bowl, puts up nothing.
    """

    bowl: SpoonBowl
    """
    The bowl, on :attr:`tool_body`.
    """

    lead: float = 0.001
    """
    How far ahead in metres of the bowl the room its face pushes into is taken.
    """

    def push_back(self, *, velocities: dict[str, np.ndarray]) -> list[PushBack]:
        texture = self.fruit.texture
        if texture is None:
            return []
        bowl_pose = self.fruit.simulation.body_pose(body_name=self.bowl.body_name)
        flesh = frozenset({FruitMaterial.FLESH})
        semi_axes = np.asarray(self.bowl.half_size)
        pushes = []
        for piece in self.fruit.pieces:
            if piece.body_name in self.fruit.scoops:
                continue
            through = velocities[self.tool_body] - velocities[piece.body_name]
            speed = float(np.linalg.norm(through))
            strength = self.fading(speed=speed)
            if strength <= 0.0:
                continue
            across = bowl_pose.rotation().T @ (through / speed)
            bowl = self.bowl.solid()
            ahead = bowl.translate((self.lead * across).tolist()) - bowl
            pushed_into = self.fruit.filling(
                piece=piece,
                bowl=ahead.transform(
                    bowl_pose.placement_in(frame=self.fruit.pose_of(piece=piece))
                ),
                materials=flesh,
            )
            if pushed_into <= 0.0:
                continue
            force = avocado_physics.scooping_force(
                bowl_face=avocado_physics.bowl_face_area(
                    semi_axes=semi_axes, direction=across
                ),
                flesh_share=pushed_into,
                speed=speed,
                scooping_resistance=texture.scooping_resistance,
                resting_speed=self.resting_speed,
            )
            magnitude = min(
                float(force),
                self.stable_force(
                    piece=piece,
                    point=bowl_pose.position,
                    direction=through / speed,
                    velocities=velocities,
                ),
            )
            pushes.append(
                PushBack(
                    piece=piece,
                    force=-magnitude * through / speed,
                    point=bowl_pose.position,
                )
            )
        return pushes
