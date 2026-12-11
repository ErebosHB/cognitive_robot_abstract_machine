"""
Tracy halves the solid avocado with both hands, opens it and dices the upper half where
it set it down, cut face down, with the knife's handle raised, down through it and drawn
back along its edge.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import FruitPiece
from fruit.knife_strokes import DownwardStroke, KnifeStroke

from demos.studio import SceneName
from demos.tracy_opening_demo import TracyOpeningDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class TracyDicingDemonstration(TracyOpeningDemonstration):
    """
    Tracy halves and opens the avocado, then dices the upper half, held where it lies
    cut face down, first with cuts across the board's width, then across its length, and
    lets the dice go.
    """

    upper_half_set_aside: np.ndarray = field(
        default_factory=lambda: np.array([0.03, 0.09, 0.0])
    )
    """
    How far the upper half is laid aside, in metres; 3 cm farther from Tracy than
    :attr:`SolidAvocadoDemonstration.upper_half_set_aside`, measured to keep Tracy's
    right forearm clear of the pedestal on its table as the knife is drawn back.
    """

    dice_size: float = 0.016
    """
    How far apart neighbouring cuts of one direction are, in metres.
    """

    edge_overhang: float = 0.005
    """
    How far the knife's edge reaches past what it dices on one side, in metres; the rest
    of the edge reaches out the other way.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, halve the avocado with both hands, open it and dice the
        upper half; see :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            dice = self.dice(piece=self.open_avocado())
            self.bring_knife_back()
            self.fruit.release(pieces=dice)
            self.show_changes()
            self.simulate(duration=self.rest_duration)

    def dice(self, *, piece: FruitPiece) -> list[FruitPiece]:
        """
        Hold a piece where it lies and cut it at :attr:`dice_size` apart across the
        board's width, then across its length.

        :param piece: A piece of the avocado lying on the board.
        :return: The dice, held where they were cut.
        """
        fruit = self.fruit
        fruit.hold(pieces=[piece])
        self.show_changes()
        dice = [piece]
        for normal in (np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0])):
            for point in self.cut_points(pieces=dice, normal=normal):
                before = set(fruit.pieces)
                self.make_dicing_cut(
                    stroke=self.dicing_stroke(point=point, normal=normal, pieces=dice)
                )
                dice = [
                    entry
                    for entry in fruit.pieces
                    if entry in dice or entry not in before
                ]
        return dice

    def cut_points(
        self, *, pieces: list[FruitPiece], normal: np.ndarray
    ) -> list[np.ndarray]:
        """
        :param pieces: Pieces lying on the board.
        :param normal: A level direction in the scene.
        :return: Points in the scene the cuts across the direction go through,
            :attr:`dice_size` apart and centred on what the pieces cover along it,
            each where the middle of the knife's edge cuts through: the edge reaches
            :attr:`edge_overhang` past the pieces on one side and over the other, the
            side nearer the knife of those where it passes over no other piece.
        """
        corners = self.corners(pieces=pieces)
        middle = (corners.min(axis=0) + corners.max(axis=0)) / 2
        along_edge = np.cross([0.0, 0.0, 1.0], normal)
        others = self.corners(
            pieces=[piece for piece in self.fruit.pieces if piece not in pieces]
        )
        reach = corners @ along_edge
        half_edge = self.blade.edge_length / 2
        edge_middles = np.array(
            [
                reach.min() - self.edge_overhang + half_edge,
                reach.max() + self.edge_overhang - half_edge,
            ]
        )
        knife = self.simulation.led_body_pose(body_name=SceneName.KNIFE).position
        nearness = np.abs(edge_middles - knife @ along_edge)
        cut_count = int(np.ceil(np.ptp(corners @ normal) / self.dice_size)) - 1
        points = []
        for index in range(cut_count):
            point = middle + (index - (cut_count - 1) / 2) * self.dice_size * normal
            in_plane = np.abs((others - point) @ normal) <= self.edge_overhang
            blocked = np.array(
                [
                    np.any(
                        in_plane
                        & (np.abs(others @ along_edge - edge_middle) <= half_edge)
                    )
                    for edge_middle in edge_middles
                ]
            )
            edge_middle = edge_middles[
                np.argmin(np.where(blocked, np.inf, nearness))
                if not blocked.all()
                else np.argmin(nearness)
            ]
            points.append(point + (edge_middle - point @ along_edge) * along_edge)
        return points

    def corners(self, *, pieces: list[FruitPiece]) -> np.ndarray:
        """
        :param pieces: Pieces of the avocado.
        :return: The corners of their outlines in the scene, one row each.
        """
        return np.vstack(
            [np.empty((0, 3))]
            + [
                self.fruit.pose_of(piece=piece).to_world(points=piece.outline.vertices)
                for piece in pieces
            ]
        )

    def dicing_stroke(
        self, *, point: np.ndarray, normal: np.ndarray, pieces: list[FruitPiece]
    ) -> KnifeStroke:
        """
        :param point: A point of the plane of a cut, in the scene.
        :param normal: The plane's level normal, in the scene.
        :param pieces: The pieces the cut may cut.
        :return: The knife's stroke down through the pieces along the plane, its handle
            raised by :attr:`TracyDemonstration.handle_rise` and pointing towards the
            knife arm's shoulder, so the knife is drawn back towards Tracy.
        """
        whole = self.whole_fruit
        kinematics = self.knife_arm.kinematics
        shoulder = self.robot.placement @ kinematics.frame_pose(
            frame=kinematics.arm.root, joint_positions=self.knife_arm.joint_positions
        )
        handle_side = shoulder[:3, 3] - point
        handle_side[2] = 0.0
        return DownwardStroke(
            through=whole.rotation().T @ (point - whole.position),
            across_blade=whole.rotation().T @ normal,
            pieces=pieces,
            handle_rise=self.handle_rise,
            handle_side=whole.rotation().T @ handle_side,
        )

    def make_dicing_cut(self, *, stroke: KnifeStroke) -> None:
        """
        Bring the knife to where a stroke starts, the last of the way gliding from where
        the planned motion left it, make the stroke, hold what it cut where it lies, as
        a cook's other hand does, and lift the knife back to where it started.

        :param stroke: The stroke.
        """
        start = next(
            iter(stroke.blade_path(demonstration=self, fruit_pose=self.whole_fruit))
        )
        self.move_knife_to(blade_pose=start)
        self.glide(
            body_name=SceneName.KNIFE,
            position=start.edge,
            quaternion=start.quaternion(),
            speed=self.tool_speed,
        )
        self.fruit.hold(pieces=[entry.piece for entry in self.cut_along(stroke=stroke)])
        self.show_changes()
        self.glide(
            body_name=SceneName.KNIFE,
            position=start.edge,
            quaternion=start.quaternion(),
            speed=self.tool_speed,
        )


# %% entry point


if __name__ == "__main__":
    TracyDicingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it and dice one half."
    )
