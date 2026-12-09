"""
Tracy halves the solid avocado with both hands, opens it and peels the upper half with
the knife: it runs the knife's tip round between skin and flesh while its left hand
turns the half, then lifts the skin off the flesh.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import CuttingPlane, FruitPiece
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import BladePose, OutlineCircuit

from demos.studio import SceneName
from demos.tracy_demonstration import AvocadoTurn
from demos.tracy_opening_demo import TracyOpeningDemonstration

# %% the knife's tip round the rim


@dataclass(kw_only=True)
class PeelingTurn(AvocadoTurn):
    """
    A half lying cut face down turned once round under the knife, the knife's tip
    running round between the half's skin and its flesh, its handle leaning away from
    the half and its edge facing the flesh that comes towards it.
    """

    tip_distance: float
    """
    How far the knife's tip is from the middle of its cutting edge, in metres.
    """

    lean: float
    """
    How far the knife's handle leans away from the half, from upright, in radians.
    """

    def circuit_pose(self, *, direction: np.ndarray, distance: float) -> BladePose:
        along_edge = (
            np.cos(self.lean) * np.array([0.0, 0.0, -1.0])
            - np.sin(self.lean) * direction
        )
        tip = self.circuit.centre + distance * direction
        return BladePose(
            edge=tip - self.tip_distance * along_edge,
            along_edge=along_edge,
            into_blade=np.cross(direction, self.circuit.normal),
        )


# %% the demonstration


@dataclass(kw_only=True)
class TracyKnifePeelingDemonstration(TracyOpeningDemonstration):
    """
    Tracy halves and opens the avocado, presses the upper half, cut face down, onto the
    board with its left hand and turns it once round while the knife's tip runs round
    between skin and flesh, then lifts the loosened skin off the flesh and lays it
    aside.
    """

    peel_height: float = 0.004
    """
    How high above the board the knife's tip runs round, in metres.
    """

    knife_side: np.ndarray = field(default_factory=lambda: np.array([0.0, -1.0, 0.0]))
    """
    The level direction from the half's middle to where the knife's tip runs round, on
    Tracy's right, away from its left arm.
    """

    knife_lean: float = 0.4
    """
    How far the knife's handle leans away from the half, from upright, in radians.
    """

    turning_axis: np.ndarray = field(default_factory=lambda: np.array([0.0, 0.0, -1.0]))
    """
    The axis the half turns about: turning clockwise seen from above, the knife's edge
    faces away from Tracy, so its right hand holds the leaning handle from outside and
    below, away from the left arm.
    """

    skin_set_aside: np.ndarray = field(
        default_factory=lambda: np.array([0.1, 0.0, 0.0])
    )
    """
    How far Tracy lays the skin aside from where it lifts it off, in metres.
    """

    def run(self) -> None:
        """
        Plan Tracy's motions, halve the avocado with both hands, open it and peel the
        upper half; see :meth:`TracyOpeningDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            self.peel_with_knife(piece=self.open_avocado())
            self.simulate(duration=self.rest_duration)

    def peel_with_knife(self, *, piece: FruitPiece) -> FruitPiece:
        """
        Loosen the skin of a half lying cut face down with the knife's tip while the
        left hand turns the half, bring the knife back, and lift the skin off the flesh
        and lay it :attr:`skin_set_aside` away.

        :param piece: The half.
        :return: The skin.
        """
        fruit = self.fruit
        turn = self.press_for_turning(piece=piece)
        self.run_knife_round(turn=turn)
        self.bring_knife_back()
        skin = fruit.separate(
            piece=fruit.piece_named(body_name=self.holding_arm.held.body_name),
            material=FruitMaterial.SKIN,
        )
        fruit.release(
            pieces=[entry for entry in fruit.pieces if fruit.is_held(piece=entry)]
        )
        self.show_changes()
        self.holding_arm.held = None
        tip = self.robot.tip_pose(arm=self.holding_arm)[:3, 3]
        self.move_hand_to(point=tip + np.array([0.0, 0.0, self.lift_height]))
        self.grasp(piece=skin, closing_direction=np.array([1.0, 0.0, 0.0]))
        self.set_held_piece_down(offset=self.skin_set_aside)
        self.park_holding_arm()
        return skin

    def press_for_turning(self, *, piece: FruitPiece) -> PeelingTurn:
        """
        Bring the left hand, pointing down, above the middle of a half lying cut face
        down, its wrist turned back by half the turn to come, press the half onto the
        board and hold it.

        :param piece: The half.
        :return: The turn of the half under the knife's tip from there.
        """
        pose = self.fruit.pose_of(piece=piece)
        rim = CuttingPlane(
            point=np.array([0.0, 0.0, self.board_size[2] + self.peel_height]),
            normal=self.turning_axis,
        )
        outline = pose.to_world(
            points=piece.section(
                plane=rim.seen_from(pose=pose), materials={FruitMaterial.FLESH}
            ).outline_points()
        )
        centre = outline.mean(axis=0)
        top = pose.to_world(points=piece.outline.vertices)[:, 2].max()
        arm = self.holding_arm
        self.move_tip_to(
            arm=arm,
            tip_pose=self.downward_hand_pose(
                point=np.array(
                    [*centre[:2], top + self.fingertip_reach() + self.lift_height]
                ),
                closing_direction=np.array([1.0, 0.0, 0.0]),
            ),
        )
        wrist_turn_per_radian = self.wrist_turn_per_radian(normal=rim.normal)
        wrist_turned_back = arm.joint_positions.copy()
        wrist_turned_back[-1] = (
            arm.kinematics.lower_limits[-1] + arm.kinematics.upper_limits[-1]
        ) / 2 - (2 * np.pi + self.overturn) * wrist_turn_per_radian / 2
        self.sync_planner()
        self.follow(
            arm=arm,
            trajectory=self.planner.move_to_joint_positions(
                arm=self.planner_arm(arm=arm),
                joint_positions=wrist_turned_back,
                touched=self.touchable_boxes(),
            ),
        )
        self.move_hand_to(point=np.array([*centre[:2], top + self.fingertip_reach()]))
        self.hold_in_hand(piece=piece)
        return PeelingTurn(
            demonstration=self,
            circuit=OutlineCircuit(
                centre=centre,
                normal=rim.normal,
                first_direction=self.knife_side,
                outline=outline,
                clearance=0.0,
            ),
            centre=self.robot.tip_pose(arm=arm)[:3, 3],
            avocado_start=self.simulation.led_body_pose(body_name=piece.body_name),
            hand_start=arm.joint_positions.copy(),
            wrist_turn_per_radian=wrist_turn_per_radian,
            tip_distance=self.blade.edge_length / 2,
            lean=self.knife_lean,
        )

    def run_knife_round(self, *, turn: PeelingTurn) -> None:
        """
        Bring the knife's tip down beside the half, glide it in to between skin and
        flesh, turn the half once round under it, and glide it back out.

        :param turn: The turn of the half under the knife's tip.
        """
        circuit = turn.circuit
        rim = circuit.edge_distance(direction=circuit.first_direction)
        start = rim + self.stroke_clearance + self.knife_staging_distance
        self.move_knife_to(blade_pose=turn.blade_pose(angle=0.0, distance=start))
        self.glide_knife_to(blade_pose=turn.blade_pose(angle=0.0, distance=rim))
        step_length = self.step_length()
        angle, distance = 0.0, rim
        while angle < 2 * np.pi + self.overturn:
            angle += step_length / distance
            distance = circuit.edge_distance(direction=circuit.direction(angle=angle))
            turn.turn_avocado(angle=angle)
            blade_pose = turn.blade_pose(angle=angle, distance=distance)
            self.simulation.move_led_body(
                body_name=SceneName.KNIFE,
                position=blade_pose.edge,
                quaternion=blade_pose.quaternion(),
            )
            self.step()
        self.glide_knife_to(blade_pose=turn.blade_pose(angle=angle, distance=start))

    def glide_knife_to(self, *, blade_pose: BladePose) -> None:
        """
        Glide the knife's blade into a pose at :attr:`stroke_speed`.

        :param blade_pose: The pose, in the scene.
        """
        self.glide(
            body_name=SceneName.KNIFE,
            position=blade_pose.edge,
            quaternion=blade_pose.quaternion(),
            speed=self.stroke_speed,
        )


# %% entry point


if __name__ == "__main__":
    TracyKnifePeelingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado, open it and peel one half."
    )
