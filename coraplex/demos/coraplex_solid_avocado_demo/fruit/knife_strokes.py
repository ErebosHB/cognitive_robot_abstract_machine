"""
The strokes a knife makes through a solid fruit, each in one plane, as the poses its
blade passes through.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np
from scipy.spatial.transform import Rotation
from typing_extensions import TYPE_CHECKING, Iterator

from fruit.cutting import (
    BodyPose,
    CuttableFruit,
    CuttingPlane,
    SkinFloor,
    FruitPiece,
)
from fruit.fruit_material import FruitMaterial

if TYPE_CHECKING:
    from demos.solid_avocado_demonstration import SolidAvocadoDemonstration

# %% the blade


@dataclass(kw_only=True)
class BladePose:
    """
    Where the knife's blade is.
    """

    edge: np.ndarray
    """
    The middle of the cutting edge in the world, in metres.
    """

    along_edge: np.ndarray
    """
    The direction the cutting edge runs in, in the world.
    """

    into_blade: np.ndarray
    """
    The direction from the cutting edge into the blade, opposite to the one it cuts in,
    in the world.
    """

    def quaternion(self) -> np.ndarray:
        """
        :return: The orientation of the blade's site in the world, scalar first.
        """
        return Rotation.from_matrix(self.transformation()[:3, :3]).as_quat(
            scalar_first=True
        )

    def transformation(self) -> np.ndarray:
        """
        :return: The pose of the blade's site in the world, as a 4x4 homogeneous
            transformation.
        """
        transformation = np.eye(4)
        transformation[:3, :3] = np.column_stack(
            [
                self.along_edge,
                self.into_blade,
                np.cross(self.along_edge, self.into_blade),
            ]
        )
        transformation[:3, 3] = self.edge
        return transformation

    def rotated(self, *, rotation: Rotation, centre: np.ndarray) -> BladePose:
        """
        :param rotation: A rotation in the world.
        :param centre: The point in the world it turns about, in metres.
        :return: The blade carried along by the rotation.
        """
        return BladePose(
            edge=centre + rotation.apply(self.edge - centre),
            along_edge=rotation.apply(self.along_edge),
            into_blade=rotation.apply(self.into_blade),
        )


# %% strokes


@dataclass(kw_only=True)
class KnifeStroke(ABC):
    """
    One stroke of the knife through the fruit, in one plane.
    """

    through: np.ndarray
    """
    A point the blade's plane goes through, in the frame of the whole fruit, in metres.
    """

    across_blade: np.ndarray
    """
    The normal of the blade's plane, in the frame of the whole fruit.
    """

    def plane_in(self, *, fruit_pose: BodyPose) -> CuttingPlane:
        """
        :param fruit_pose: The pose of the whole fruit before the first stroke.
        :return: The blade's plane in the world.
        """
        return CuttingPlane(
            point=fruit_pose.to_world(points=self.through[None])[0],
            normal=fruit_pose.rotation() @ self.across_blade,
        )

    def materials_cut(self, *, fruit: CuttableFruit) -> frozenset[FruitMaterial]:
        """
        :param fruit: The fruit.
        :return: The materials the stroke cuts through.
        """
        return fruit.materials_cut(materials=None)

    @abstractmethod
    def pieces_to_cut(self, *, fruit: CuttableFruit) -> list[FruitPiece]:
        """
        :param fruit: The fruit before the stroke.
        :return: The pieces the stroke may cut.
        """

    @abstractmethod
    def blade_path(
        self, *, demonstration: SolidAvocadoDemonstration, fruit_pose: BodyPose
    ) -> Iterator[BladePose]:
        """
        :param demonstration: The demonstration the stroke is made in, which simulates
            a step after each pose.
        :param fruit_pose: The pose of the whole fruit before the first stroke.
        :return: The poses the blade passes through, one per simulation step.
        """


@dataclass(kw_only=True)
class DownwardStroke(KnifeStroke):
    """
    The knife moves straight down through the pieces it cuts until just below them, or
    until its edge reaches a part no knife cuts.
    """

    pieces: list[FruitPiece] | None = None
    """
    The pieces the stroke may cut; every piece the fruit is in when it starts if None.
    """

    def pieces_to_cut(self, *, fruit: CuttableFruit) -> list[FruitPiece]:
        return list(fruit.pieces if self.pieces is None else self.pieces)

    def blade_path(
        self, *, demonstration: SolidAvocadoDemonstration, fruit_pose: BodyPose
    ) -> Iterator[BladePose]:
        plane = self.plane_in(fruit_pose=fruit_pose)
        along_edge = np.cross([0.0, 0.0, 1.0], plane.normal)
        along_edge /= np.linalg.norm(along_edge)
        into_blade = np.cross(plane.normal, along_edge)
        fruit = demonstration.fruit
        fruit_top = max(
            fruit.pose_of(piece=piece)
            .to_world(points=piece.outline.vertices)[:, 2]
            .max()
            for piece in fruit.pieces
        )
        bottom = min(
            fruit.pose_of(piece=piece)
            .to_world(points=piece.outline.vertices)[:, 2]
            .min()
            for piece in self.pieces_to_cut(fruit=fruit)
        )
        climb = (
            fruit_top + demonstration.stroke_clearance - plane.point[2]
        ) / into_blade[2]
        edge = plane.point + climb * into_blade
        step_length = demonstration.step_length()
        while edge[2] > bottom - demonstration.stroke_overshoot:
            yield BladePose(edge=edge, along_edge=along_edge, into_blade=into_blade)
            room = demonstration.blade.room_ahead(
                simulation=fruit.simulation,
                points=fruit.section_outline(plane=plane, materials=fruit.uncuttable),
            )
            if room < step_length:
                return
            edge = edge - step_length * into_blade


# %% strokes round an outline


@dataclass(kw_only=True)
class OutlineCircuit:
    """
    The way of the knife's cutting edge once round an outline in the blade's plane,
    facing the outline's middle at a fixed distance from the outline.
    """

    centre: np.ndarray
    """
    The middle of the outline, in the world, in metres.
    """

    normal: np.ndarray
    """
    The normal of the blade's plane, in the world.
    """

    first_direction: np.ndarray
    """
    The direction in the plane from :attr:`centre` to where the edge starts going round.
    """

    outline: np.ndarray
    """
    The corners of the outline in the plane, in the world, one row each.
    """

    clearance: float
    """
    Distance the edge keeps outside the outline, in metres; below zero, inside.
    """

    def direction(self, *, angle: float) -> np.ndarray:
        """
        :param angle: How far round the edge has gone, in radians.
        :return: The direction from :attr:`centre` to the edge there.
        """
        sideways = np.cross(self.normal, self.first_direction)
        return np.cos(angle) * self.first_direction + np.sin(angle) * sideways

    def edge_distance(self, *, direction: np.ndarray) -> float:
        """
        :param direction: A direction in the plane from :attr:`centre`.
        :return: How far from the centre in metres the edge, facing the centre from that
            direction, keeps :attr:`clearance` from the outline.
        """
        reach = ((self.outline - self.centre) @ direction).max()
        return float(reach) + self.clearance

    def blade_pose(self, *, direction: np.ndarray, distance: float) -> BladePose:
        """
        :param direction: A direction in the plane from :attr:`centre`.
        :param distance: How far from the centre the edge is, in metres.
        :return: The blade there, its edge facing the centre.
        """
        return BladePose(
            edge=self.centre + distance * direction,
            along_edge=np.cross(direction, self.normal),
            into_blade=direction,
        )


@dataclass(kw_only=True)
class CircuitStroke(KnifeStroke, ABC):
    """
    The knife comes in from one side until its edge reaches an outline of the fruit in
    the blade's plane, goes once round it, as a cook turns the fruit against the knife,
    and comes out again.
    """

    approach: np.ndarray
    """
    The direction, in the frame of the whole fruit, from the outline to where the knife
    comes in from.
    """

    @abstractmethod
    def circled_materials(self, *, fruit: CuttableFruit) -> frozenset[FruitMaterial]:
        """
        :param fruit: The fruit.
        :return: The materials of the parts whose outline the edge goes round.
        """

    @abstractmethod
    def clearance(self, *, demonstration: SolidAvocadoDemonstration) -> float:
        """
        :param demonstration: The demonstration the stroke is made in.
        :return: How far in metres the edge keeps outside the outline; below zero, how
            far inside.
        """

    def circuit(
        self, *, demonstration: SolidAvocadoDemonstration, fruit_pose: BodyPose
    ) -> OutlineCircuit:
        """
        :param demonstration: The demonstration the stroke is made in.
        :param fruit_pose: The pose of the whole fruit the stroke is given in.
        :return: The way the edge goes once round the outline of the circled materials.
        """
        plane = self.plane_in(fruit_pose=fruit_pose)
        fruit = demonstration.fruit
        circled = fruit.section_outline(
            plane=plane, materials=self.circled_materials(fruit=fruit)
        )
        first_direction = fruit_pose.rotation() @ self.approach
        first_direction -= (first_direction @ plane.normal) * plane.normal
        return OutlineCircuit(
            centre=circled.mean(axis=0),
            normal=plane.normal,
            first_direction=first_direction / np.linalg.norm(first_direction),
            outline=circled,
            clearance=self.clearance(demonstration=demonstration),
        )

    def start_distance(
        self, *, demonstration: SolidAvocadoDemonstration, circuit: OutlineCircuit
    ) -> float:
        """
        :param demonstration: The demonstration the stroke is made in.
        :param circuit: The stroke's way round the outline.
        :return: How far from the circuit's centre the edge comes in from and goes out
            to, :attr:`SolidAvocadoDemonstration.stroke_clearance` outside every piece
            it cuts, in metres.
        """
        fruit = demonstration.fruit
        outline = np.vstack(
            [
                fruit.pose_of(piece=piece).to_world(points=piece.outline.vertices)
                for piece in self.pieces_to_cut(fruit=fruit)
            ]
        )
        reach = np.linalg.norm(outline - circuit.centre, axis=1).max()
        return float(reach) + demonstration.stroke_clearance

    def blade_path(
        self, *, demonstration: SolidAvocadoDemonstration, fruit_pose: BodyPose
    ) -> Iterator[BladePose]:
        circuit = self.circuit(demonstration=demonstration, fruit_pose=fruit_pose)
        start = self.start_distance(demonstration=demonstration, circuit=circuit)
        step_length = demonstration.step_length()
        direction = circuit.first_direction
        distance = start
        while distance > circuit.edge_distance(direction=direction):
            yield circuit.blade_pose(direction=direction, distance=distance)
            distance = max(
                distance - step_length, circuit.edge_distance(direction=direction)
            )
        angle = 0.0
        while angle < 2 * np.pi + demonstration.overturn:
            direction = circuit.direction(angle=angle)
            distance = circuit.edge_distance(direction=direction)
            yield circuit.blade_pose(direction=direction, distance=distance)
            angle += step_length / distance
        while distance < start:
            distance += step_length
            yield circuit.blade_pose(direction=direction, distance=distance)


@dataclass(kw_only=True)
class StrokeAroundPit(CircuitStroke):
    """
    The knife cuts through the piece holding the pit, going round the pit just clear of
    it.
    """

    def circled_materials(self, *, fruit: CuttableFruit) -> frozenset[FruitMaterial]:
        return fruit.uncuttable

    def clearance(self, *, demonstration: SolidAvocadoDemonstration) -> float:
        return demonstration.pit_clearance

    def pieces_to_cut(self, *, fruit: CuttableFruit) -> list[FruitPiece]:
        return [fruit.piece_with(material=FruitMaterial.PIT)]


@dataclass(kw_only=True)
class LevelStrokeAroundPit(StrokeAroundPit):
    """
    The knife cuts round the pit in the level plane through the stroke's point, however
    the fruit lies, as a cook cuts level with the board.
    """

    def plane_in(self, *, fruit_pose: BodyPose) -> CuttingPlane:
        """
        The level plane through the point of the fruit's own plane, its normal pointing
        up or down as that plane's does; see :meth:`KnifeStroke.plane_in`.
        """
        own_plane = super().plane_in(fruit_pose=fruit_pose)
        return CuttingPlane(
            point=own_plane.point,
            normal=np.array([0.0, 0.0, np.sign(own_plane.normal[2])]),
        )


@dataclass(kw_only=True)
class ScoringStroke(CircuitStroke):
    """
    The knife scores the skin of every piece along the outline of the fruit, just deep
    enough to cut through the skin and no other material.
    """

    depth: float
    """
    Depth under the fruit's surface the cutting edge goes to, in metres.
    """

    def circled_materials(self, *, fruit: CuttableFruit) -> frozenset[FruitMaterial]:
        return frozenset(FruitMaterial)

    def clearance(self, *, demonstration: SolidAvocadoDemonstration) -> float:
        return -self.depth

    def materials_cut(self, *, fruit: CuttableFruit) -> frozenset[FruitMaterial]:
        """
        The skin only; see :meth:`KnifeStroke.materials_cut`.
        """
        return fruit.materials_cut(materials=frozenset({FruitMaterial.SKIN}))

    def pieces_to_cut(self, *, fruit: CuttableFruit) -> list[FruitPiece]:
        return list(fruit.pieces)


# %% strokes along the skin


@dataclass(kw_only=True)
class FleshScoringStroke(KnifeStroke):
    """
    The knife's tip is drawn through the flesh of pieces lying cut face up, along the
    inside of their skin, its handle leaning back: it scores the flesh down to the skin
    and cuts no other material.
    """

    pieces: list[FruitPiece]
    """
    The pieces the stroke may cut.
    """

    tip_depth: float
    """
    How far below the flesh the knife's tip runs, into the skin, in metres.
    """

    lean: float
    """
    How far the knife's handle leans back against the way the tip is drawn, from
    upright, in radians.
    """

    floor_spacing: float = 0.0005
    """
    The distance in metres between neighbouring points at which the tip's way follows
    the skin.
    """

    def materials_cut(self, *, fruit: CuttableFruit) -> frozenset[FruitMaterial]:
        """
        The flesh only; see :meth:`KnifeStroke.materials_cut`.
        """
        return fruit.materials_cut(materials=frozenset({FruitMaterial.FLESH}))

    def pieces_to_cut(self, *, fruit: CuttableFruit) -> list[FruitPiece]:
        return list(self.pieces)

    def blade_path(
        self, *, demonstration: SolidAvocadoDemonstration, fruit_pose: BodyPose
    ) -> Iterator[BladePose]:
        plane = self.plane_in(fruit_pose=fruit_pose)
        down = np.array([0.0, 0.0, -1.0])
        drawn = np.cross(down, plane.normal)
        drawn /= np.linalg.norm(drawn)
        fruit = demonstration.fruit
        floor = SkinFloor(pieces=self.pieces, spacing=self.floor_spacing).points(
            fruit=fruit, plane=plane, along=drawn
        )
        if not len(floor):
            return
        floor[:, 2] -= self.tip_depth
        top = max(
            fruit.pose_of(piece=piece)
            .to_world(points=piece.outline.vertices)[:, 2]
            .max()
            for piece in fruit.pieces
        )
        beyond = floor[-1] + demonstration.stroke_overshoot * drawn
        height = top + demonstration.stroke_clearance
        way = np.vstack([[*floor[0, :2], height], floor, beyond, [*beyond[:2], height]])
        along_edge = np.cos(self.lean) * down + np.sin(self.lean) * drawn
        into_blade = np.cross(along_edge, plane.normal)
        into_blade *= -np.sign(into_blade @ drawn)
        tip_distance = demonstration.blade.edge_length / 2
        travelled = np.concatenate(
            [[0.0], np.cumsum(np.linalg.norm(np.diff(way, axis=0), axis=1))]
        )
        for distance in np.arange(0.0, travelled[-1], demonstration.step_length()):
            tip = np.array(
                [np.interp(distance, travelled, way[:, axis]) for axis in range(3)]
            )
            yield BladePose(
                edge=tip - tip_distance * along_edge,
                along_edge=along_edge,
                into_blade=into_blade,
            )
