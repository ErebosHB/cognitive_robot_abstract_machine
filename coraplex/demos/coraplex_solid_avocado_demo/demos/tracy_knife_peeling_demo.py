"""
Tracy picks the whole solid avocado up lengthwise by its base with its left hand and
peels it in the air with the knife, as an apple is peeled: each stroke goes from the
stem towards the hand just under the skin and takes one strip off, and the hand's wrist
turns the avocado on between strips until it has gone once round.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import BodyPose, CuttingPlane, FruitPiece
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import BladePose, PeelingStroke

from demos.solid_avocado_demonstration import CutOff
from demos.studio import SceneName
from demos.tracy_cutting_demo import TracyCuttingDemonstration

# %% the demonstration


@dataclass(kw_only=True)
class TracyKnifePeelingDemonstration(TracyCuttingDemonstration):
    """
    Tracy grips the avocado lengthwise by its base, which sticks out over the board's
    edge, lifts it, peels a strip off with each stroke of the knife and turns it about
    its long axis between strokes until it has gone once round, then sets it back down.
    """

    avocado_heading: float = -np.pi / 2
    """
    How far the avocado lying on its side is turned about the vertical from lying along
    the board's length, in radians: its stem points towards the knife arm and its base
    towards the left hand.
    """

    base_overhang: float = 0.04
    """
    How far the avocado's base sticks out over the board's edge as it lies there, in
    metres, so the left gripper, thicker than the avocado is high, can grip it
    lengthwise.
    """

    holding_distance: float = 0.012
    """
    How far along the avocado's long axis from its base the left hand holds it, in
    metres.
    """

    grip_approach: float = 0.05
    """
    How far back along the avocado's long axis from where it grips the avocado the left
    hand comes in from, in metres.
    """

    peeling_offset: np.ndarray = field(
        default_factory=lambda: np.array([0.25, 0.1, 0.2])
    )
    """
    How far the left hand carries the avocado from where it picks it up, in metres;
    measured as where Tracy's arms keep well apart and its knife arm's wrist high while
    it peels.
    """

    strip_count: int = 12
    """
    How many strips the knife takes off round the avocado, each turned from the last by
    the same angle.
    """

    strip_end: float = 0.047
    """
    How far along the avocado's long axis from its base the knife's pitch along the
    flesh starts, on the hand's side, in metres.
    """

    strip_start: float = 0.104
    """
    How far along the avocado's long axis from its base the knife's pitch along the
    flesh ends, on the stem's side, in metres.
    """

    flesh_taken: float = 0.001
    """
    How deep into the flesh a stroke goes at least, under the skin, in metres.
    """

    profile_spacing: float = 0.0005
    """
    The distance along the avocado's long axis between neighbouring points of the
    flesh's outline a stroke is pitched along, in metres.
    """

    turning_speed: float = 0.3
    """
    How fast on average the left hand turns the avocado about its long axis, in radians
    per second.
    """

    def run(self) -> None:
        """
        Pick the avocado up, peel it once round and set it down where it lay; see
        :meth:`TracyCuttingDemonstration.run`.
        """
        with self.shown():
            self.pick_up_avocado()
            self.move_knife_to(blade_pose=self.knife_staging())
            # the wrist turns away from its nearer joint limit
            turn = -np.copysign(
                2 * np.pi / self.strip_count, self.holding_arm.joint_positions[-1]
            )
            for _ in range(self.strip_count):
                self.peel_strip()
                self.turn_avocado(angle=turn)
            staging = self.knife_staging()
            self.glide(
                body_name=SceneName.KNIFE,
                position=staging.edge,
                quaternion=staging.quaternion(),
                speed=self.tool_speed,
            )
            self.bring_knife_back()
            self.set_held_piece_down(offset=-self.peeling_offset)
            self.park_holding_arm()
            self.simulate(duration=self.rest_duration)

    def avocado_placement(self) -> BodyPose:
        """
        Differs from :meth:`AvocadoCuttingDemonstration.avocado_placement` in that the
        avocado lies with its base :attr:`base_overhang` out over the board's edge.
        """
        placement = super().avocado_placement()
        towards_base = -placement.rotation()[:, 2]
        towards_base[2] = 0.0
        towards_base /= np.linalg.norm(towards_base)
        with np.errstate(divide="ignore"):
            edge = np.min(np.array(self.board_size[:2]) / 2 / np.abs(towards_base[:2]))
        placement.position += (
            edge + self.base_overhang - placement.position @ towards_base
        ) * towards_base
        return placement

    def pick_up_avocado(self) -> None:
        """
        Bring the open left hand in along the avocado's long axis from beyond its base,
        close it round the avocado :attr:`holding_distance` from the base and carry the
        avocado :attr:`peeling_offset` away.
        """
        piece = self.fruit.pieces[0]
        self.turn_gripper(closure=0.0)
        grip = self.lengthwise_grip(piece=piece)
        before = grip.copy()
        before[:3, 3] -= self.grip_approach * grip[:3, 2]
        self.move_tip_to(arm=self.holding_arm, tip_pose=before)
        grip = self.lengthwise_grip(piece=piece)
        self.move_tip_to(arm=self.holding_arm, tip_pose=grip)
        pose = self.fruit.pose_of(piece=piece)
        section = piece.section(
            plane=CuttingPlane(
                point=np.array([0.0, 0.0, self.holding_distance]),
                normal=np.array([0.0, 0.0, 1.0]),
            ),
            materials=piece.materials(),
        )
        width = float(
            np.ptp(section.outline_points() @ (pose.rotation().T @ grip[:3, 0]))
        )
        self.turn_gripper(
            closure=self.closure_for_width(width=width - self.grip_squeeze)
        )
        self.hold_in_hand(piece=piece)
        self.move_hand_to(point=grip[:3, 3] + self.peeling_offset)

    def withdraw_hand(self) -> None:
        """
        Draw the open left hand back along the avocado's long axis by
        :attr:`grip_approach`, the way it came in, before lifting it as
        :meth:`TracyDemonstration.withdraw_hand` does.
        """
        tip = self.robot.tip_pose(arm=self.holding_arm)
        tip[:3, 3] -= self.grip_approach * tip[:3, 2]
        self.move_tip_to(arm=self.holding_arm, tip_pose=tip)
        super().withdraw_hand()

    def lengthwise_grip(self, *, piece: FruitPiece) -> np.ndarray:
        """
        :param piece: The whole avocado.
        :return: The pose of the left hand's tool frame gripping the avocado where it
            lies :attr:`holding_distance` from its base, pointing along its long axis
            towards the stem, its fingers closing level, as a 4x4 homogeneous
            transformation in the scene.
        """
        pose = self.fruit.pose_of(piece=piece)
        axis = pose.rotation()[:, 2]
        closing = np.cross([0.0, 0.0, 1.0], axis)
        closing /= np.linalg.norm(closing)
        # the gripper reaches less far to its tool frame's +y side; that side goes down
        if np.cross(axis, closing)[2] > 0.0:
            closing = -closing
        grip = np.eye(4)
        grip[:3, :3] = np.column_stack([closing, np.cross(axis, closing), axis])
        grip[:3, 3] = pose.position + self.holding_distance * axis
        return grip

    def held_avocado(self) -> FruitPiece:
        """
        :return: The piece of the avocado the left hand holds.
        """
        return self.fruit.piece_named(body_name=self.holding_arm.held.body_name)

    # %% strips

    def peeling_stroke(self) -> PeelingStroke:
        """
        :return: The stroke that takes the strip facing the knife arm's shoulder off the
            avocado the left hand holds, in the frame of where it is: from the stem
            towards the hand, pitched along the flesh between :attr:`strip_end` and
            :attr:`strip_start` and at least :attr:`flesh_taken` under it there.
        """
        piece = self.held_avocado()
        pose = self.fruit.pose_of(piece=piece)
        kinematics = self.knife_arm.kinematics
        shoulder = self.robot.placement @ kinematics.frame_pose(
            frame=kinematics.arm.root, joint_positions=self.knife_arm.joint_positions
        )
        towards_shoulder = shoulder[:3, 3] - pose.position
        towards_shoulder[2] = 0.0
        outward = pose.rotation().T @ towards_shoulder
        outward[2] = 0.0
        outward /= np.linalg.norm(outward)
        section = piece.section(
            plane=CuttingPlane(
                point=np.zeros(3), normal=np.cross([0.0, 0.0, 1.0], outward)
            ),
            materials={FruitMaterial.FLESH},
        )
        along = np.arange(self.strip_end, self.strip_start, self.profile_spacing)
        heights = section.heights_at(
            along=np.array([0.0, 0.0, 1.0]), up=outward, distances=along
        )
        slope = (heights[-1] - heights[0]) / (along[-1] - along[0])
        offset = (heights - slope * along).min() - self.flesh_taken
        normal = outward - slope * np.array([0.0, 0.0, 1.0])
        middle = (self.strip_end + self.strip_start) / 2
        return PeelingStroke(
            through=(offset + slope * middle) * outward + np.array([0.0, 0.0, middle]),
            across_blade=normal / np.linalg.norm(normal),
            pieces=[piece],
            towards=np.array([0.0, 0.0, -1.0]),
        )

    def stroke_approach(self) -> BladePose:
        """
        :return: Where the knife's blade waits before the stroke of
            :meth:`peeling_stroke`: where the stroke starts, lifted off the avocado by
            :attr:`stroke_clearance`.
        """
        pose = self.fruit.pose_of(piece=self.held_avocado())
        stroke = self.peeling_stroke()
        start = next(iter(stroke.blade_path(demonstration=self, fruit_pose=pose)))
        return BladePose(
            edge=start.edge
            + self.stroke_clearance * stroke.plane_in(fruit_pose=pose).normal,
            along_edge=start.along_edge,
            into_blade=start.into_blade,
        )

    def knife_staging(self) -> BladePose:
        """
        :return: Where the knife's planned motions to and from the avocado end:
            :attr:`knife_staging_distance` beyond :meth:`stroke_approach`, away from the
            avocado's stem.
        """
        approach = self.stroke_approach()
        return BladePose(
            edge=approach.edge + self.knife_staging_distance * approach.into_blade,
            along_edge=approach.along_edge,
            into_blade=approach.into_blade,
        )

    def peel_strip(self) -> None:
        """
        Glide the knife to before the stroke of :meth:`peeling_stroke`, make the stroke,
        lift the knife off the avocado by :attr:`stroke_clearance` and glide it back to
        where it waited, clear of the left hand.
        """
        approach = self.stroke_approach()
        self.whole_fruit = self.fruit.pose_of(piece=self.held_avocado())
        stroke = self.peeling_stroke()
        start = next(
            iter(stroke.blade_path(demonstration=self, fruit_pose=self.whole_fruit))
        )
        for blade_pose in (approach, start):
            self.glide(
                body_name=SceneName.KNIFE,
                position=blade_pose.edge,
                quaternion=blade_pose.quaternion(),
                speed=self.tool_speed,
            )
        self.cut_along(stroke=stroke)
        knife = self.simulation.led_body_pose(body_name=SceneName.KNIFE)
        self.glide(
            body_name=SceneName.KNIFE,
            position=knife.position
            + self.stroke_clearance
            * stroke.plane_in(fruit_pose=self.whole_fruit).normal,
            quaternion=knife.quaternion,
            speed=self.tool_speed,
        )
        self.glide(
            body_name=SceneName.KNIFE,
            position=approach.edge,
            quaternion=approach.quaternion(),
            speed=self.tool_speed,
        )

    def advance_knife(
        self,
        *,
        blade_pose: BladePose,
        plane: CuttingPlane,
        pieces: list[FruitPiece],
        materials: frozenset[FruitMaterial],
    ) -> list[CutOff]:
        """
        Differs from :meth:`SolidAvocadoDemonstration.advance_knife` in that the left
        hand holds on to the avocado, which keeps the pit, once a strip comes off it.
        """
        cut_off = super().advance_knife(
            blade_pose=blade_pose, plane=plane, pieces=pieces, materials=materials
        )
        if cut_off:
            self.hold_in_hand(piece=self.fruit.piece_with(material=FruitMaterial.PIT))
        return cut_off

    def turn_avocado(self, *, angle: float) -> None:
        """
        Turn the avocado the left hand holds about its long axis by an angle, starting
        and stopping gently, at :attr:`turning_speed` on average.

        :param angle: The angle, in radians.
        """
        pose = self.fruit.pose_of(piece=self.held_avocado())
        steps = max(
            1, round(abs(angle) / self.turning_speed / self.simulation.time_step)
        )
        self.turn_tip(
            arm=self.holding_arm,
            centre=pose.position,
            axis=pose.rotation()[:, 2],
            angles=angle * (1 - np.cos(np.pi * np.arange(1, steps + 1) / steps)) / 2,
        )


# %% entry point


if __name__ == "__main__":
    TracyKnifePeelingDemonstration.run_from_command_line(
        description="Let Tracy pick a solid avocado up and peel it in strips."
    )
