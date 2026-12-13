"""
Tracy halves the solid avocado with both hands, opens it, lays the lower half aside and
the upper half cut face down in the middle of the board, and dices the upper half with
the knife's handle raised, down through it and drawn back along its edge.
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
    Tracy halves and opens the avocado, makes room with its left hand, then dices the
    upper half, held where it lies cut face down, first with cuts across the board's
    width, then across its length, and lets the dice go.
    """

    lower_half_grasp_level: float = 0.7
    """
    How far up the lower half, as a share of its height, the left fingertips close round
    it to carry it, cut face up; measured to keep the pads from pressing into it deeper
    than :attr:`TracyDemonstration.grip_squeeze` while it is carried.
    """

    dicing_place: np.ndarray = field(
        default_factory=lambda: np.array([0.09, -0.04, 0.0])
    )
    """
    Where the left hand lays the middle of the upper half to be diced, in the scene, in
    metres: beyond the board's centre and to Tracy's right of it, where no cut comes near
    the lower half and the right forearm keeps clear of the camera pole.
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
        Plan Tracy's motions, halve the avocado with both hands, open it, make room and
        dice the upper half; see :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            upper = self.open_avocado()
            self.make_room(upper=upper)
            dice = self.dice(piece=upper)
            self.bring_knife_back()
            self.fruit.release(pieces=dice)
            self.show_changes()
            self.simulate(duration=self.rest_duration)

    def make_room(self, *, upper: FruitPiece) -> None:
        """
        With the left hand, each half grasped across the board's length, carry the lower
        half, grasped at :attr:`lower_half_grasp_level`, out of the way of the work, as
        far from :attr:`dicing_place` as :meth:`TracyDemonstration.room_offset` finds
        room, and the upper half to :attr:`dicing_place`, then park the left arm.

        :param upper: The upper half, lying cut face down.
        """
        closing_direction = np.array([1.0, 0.0, 0.0])
        self.grasp(
            piece=self.lower_half(),
            closing_direction=closing_direction,
            level=self.lower_half_grasp_level,
        )
        self.set_held_piece_down(offset=self.room_offset(work=self.dicing_place))
        self.grasp(piece=upper, closing_direction=closing_direction)
        footprint = self.footprint(piece=upper)
        self.set_held_piece_down(
            offset=self.dicing_place[:2] - (footprint.low + footprint.high) / 2
        )
        self.park_holding_arm()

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
            raised by :attr:`TracyDemonstration.handle_rise` at the end of the edge that
            turns the knife's tip and the right hand's approach to the handle farthest
            away from Tracy; the knife is drawn back towards the handle.
        """
        whole = self.whole_fruit
        away_from_tracy = point - self.robot.placement[:3, 3]
        away_from_tracy[2] = 0.0
        along_edge = np.cross([0.0, 0.0, 1.0], normal)
        strokes = [
            DownwardStroke(
                through=whole.rotation().T @ (point - whole.position),
                across_blade=whole.rotation().T @ normal,
                pieces=pieces,
                handle_rise=self.handle_rise,
                handle_side=whole.rotation().T @ handle_side,
            )
            for handle_side in (along_edge, -along_edge)
        ]
        starts = [
            next(iter(stroke.blade_path(demonstration=self, fruit_pose=whole)))
            for stroke in strokes
        ]
        reach_away_from_tracy = [
            (
                (start.transformation() @ self.knife_arm.held.tip_in_body)[:3, 2]
                + start.along_edge
            )
            @ away_from_tracy
            for start in starts
        ]
        return strokes[int(np.argmax(reach_away_from_tracy))]

    def knife_posture(self, *, stroke: KnifeStroke) -> np.ndarray:
        """
        :param stroke: A stroke of the knife.
        :return: Positions of the right arm's joints, from its root to its tip, holding
            the knife where the stroke starts, from which the arm follows the knife to
            where the stroke ends clear of the board and Tracy's table: the first of
            those reached from where the arm is, those reached from :attr:`arm_start`
            and those with the wrist turned over that are; those reached from
            :attr:`arm_start` if none are.
        """
        blade_poses = list(
            stroke.blade_path(demonstration=self, fruit_pose=self.whole_fruit)
        )
        start_tip, end_tip = (
            self.in_tracys_world(
                transformation=blade_pose.transformation()
                @ self.knife_arm.held.tip_in_body
            )
            for blade_pose in (blade_poses[0], blade_poses[-1])
        )
        kinematics = self.knife_arm.kinematics
        reached = kinematics.joint_positions_reaching(
            tip_pose=start_tip, start=np.array(self.arm_start)
        )
        turned_over = reached + np.array([0.0, 0.0, 0.0, np.pi, 0.0, np.pi])
        turned_over[4] = -reached[4]
        planner = self.planner
        for find_posture, start in (
            (kinematics.joint_positions_reaching, self.knife_arm.joint_positions),
            (kinematics.joint_positions_near, reached),
            (kinematics.joint_positions_near, turned_over),
        ):
            posture = find_posture(tip_pose=start_tip, start=start)
            planner.set_joint_positions(
                arm=planner.robot.right_arm,
                joint_positions=kinematics.joint_positions_reaching(
                    tip_pose=end_tip, start=posture
                ),
            )
            clear = not planner.contacts_reaching_in(checks=self.arm_clearance_checks)
            self.put_planner_arms()
            if clear:
                return posture
        return reached

    def make_dicing_cut(self, *, stroke: KnifeStroke) -> None:
        """
        Bring the knife :attr:`lift_height` above where a stroke starts, glide it down
        to the start, make the stroke, holding each piece it cuts off where it lies from
        the step it is cut, as a cook's other hand does, and glide the knife back to the
        start and up above it again.

        :param stroke: The stroke.
        """
        start = next(
            iter(stroke.blade_path(demonstration=self, fruit_pose=self.whole_fruit))
        )
        above = start.edge + np.array([0.0, 0.0, self.lift_height])
        staging = start.transformation() @ self.knife_arm.held.tip_in_body
        staging[:3, 3] += above - start.edge
        self.plan_and_move_arm(
            arm=self.knife_arm,
            joint_positions=self.knife_arm.kinematics.joint_positions_reaching(
                tip_pose=self.in_tracys_world(transformation=staging),
                start=self.knife_posture(stroke=stroke),
            ),
        )
        for position in (above, start.edge):
            self.glide(
                body_name=SceneName.KNIFE,
                position=position,
                quaternion=start.quaternion(),
                speed=self.tool_speed,
            )
        self.cut_along(stroke=stroke, holds_cut_pieces=True)
        for position in (start.edge, above):
            self.glide(
                body_name=SceneName.KNIFE,
                position=position,
                quaternion=start.quaternion(),
                speed=self.tool_speed,
            )


# %% entry point


if __name__ == "__main__":
    TracyDicingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it and dice one half."
    )
