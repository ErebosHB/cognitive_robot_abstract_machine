"""
Tracy halves the solid avocado round its pit, pressing it onto the board with its left
hand and turning it under the kitchen knife in its right.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import BodyPose, FruitPart, FruitPiece
from fruit.fruit_material import FruitMaterial
from fruit.knife_strokes import (
    BladePose,
    CircuitStroke,
    LevelStrokeAroundPit,
    StrokeAroundPit,
)

from demos.exceptions import FruitNotCut
from demos.motion_planning import JointTrajectory
from demos.studio import SceneName
from demos.tracy_demonstration import AvocadoTurn, TracyDemonstration

# %% turning the avocado under the knife


@dataclass(kw_only=True)
class CuttingTurn(AvocadoTurn):
    """
    The avocado turned once round under the knife, the knife's edge going round a
    stroke's circuit relative to the avocado and cutting as it goes.
    """

    stroke: CircuitStroke
    """
    The stroke the knife makes relative to the avocado.
    """

    uncut: list[FruitPiece] = field(init=False)
    """
    The pieces the stroke has still to cut.
    """

    def __post_init__(self) -> None:
        """
        Read the pieces the stroke is to cut.
        """
        self.uncut = self.stroke.pieces_to_cut(fruit=self.demonstration.fruit)

    def circuit_pose(self, *, direction: np.ndarray, distance: float) -> BladePose:
        return self.circuit.blade_pose(direction=direction, distance=distance)

    def advance_knife(self, *, angle: float, distance: float) -> None:
        """
        Lead the knife's blade to where it is with the avocado turned that far, take a
        step and carry on the stroke's cut; the hand lets go of the avocado once it
        falls apart.

        :param angle: How far the knife has gone round the avocado, in radians.
        :param distance: How far from the circuit's centre its edge is, in metres.
        """
        demonstration = self.demonstration
        fruit = demonstration.fruit
        if demonstration.advance_knife(
            blade_pose=self.blade_pose(angle=angle, distance=distance),
            plane=self.stroke.plane_in(fruit_pose=demonstration.whole_fruit),
            pieces=self.uncut,
            materials=self.stroke.materials_cut(fruit=fruit),
        ):
            demonstration.holding_arm.held = None
        self.uncut = [piece for piece in self.uncut if piece in fruit.pieces]


# %% the demonstration


@dataclass(kw_only=True)
class TracyCuttingDemonstration(TracyDemonstration):
    """
    Tracy presses the avocado onto the board with its left hand and turns it once round
    under the knife its right hand holds still, so the knife cuts round the pit.
    """

    cut_above_pit_middle: float = 0.004
    """
    How far above the middle of the pit, as the avocado is placed, Tracy's cut goes, in
    metres: the pit then stays whole in the lower half, which holds most of it.
    """

    halving: StrokeAroundPit = field(init=False)
    """
    The stroke that halves the avocado round its pit, level with the board, so the
    avocado turns under the knife about the vertical, the knife on Tracy's side of it;
    see :attr:`SolidAvocadoDemonstration.halving`.
    """

    knife_staging_distance: float = 0.1
    """
    How much farther out than where the knife comes in from its planned motion ends, in
    metres; the knife glides the rest of the way straight in and out.
    """

    knife_to_stroke: JointTrajectory = field(init=False)
    """
    The right arm's motion from where it starts to :attr:`knife_staging_distance` out
    from where the knife comes in.
    """

    hand_off_avocado: JointTrajectory = field(init=False)
    """
    The left arm's motion from the turned avocado back to :attr:`holding_arm_park`.
    """

    def __post_init__(self) -> None:
        """
        Lay the halving above the pit's middle; see
        :meth:`TracyDemonstration.__post_init__`.
        """
        super().__post_init__()
        self.halving = self.halving_above_pit()

    def halving_above_pit(self) -> LevelStrokeAroundPit:
        """
        :return: The level stroke round the pit :attr:`cut_above_pit_middle` above its
            middle, the knife coming in from Tracy's side.
        """
        pit = self.fruit.pieces[0].part_of(material=FruitMaterial.PIT)
        lowest, highest = FruitPart.triangle_mesh_of(solid=pit.solid).bounds
        up = self.avocado_placement().rotation().T @ np.array([0.0, 0.0, 1.0])
        return LevelStrokeAroundPit(
            through=(lowest + highest) / 2 + self.cut_above_pit_middle * up,
            across_blade=up,
            approach=self.avocado_placement().rotation().T @ np.array([-1.0, 0.0, 0.0]),
        )

    # %% planning

    def plan_arm_motions(self, *, avocado: BodyPose) -> None:
        """
        Plan the left arm's motion to above where it presses the avocado, its wrist
        turned back by half the turn to come, the right arm's to where the knife comes
        in, low over the board, and the left arm's from the turned avocado back to where
        it is parked.
        """
        piece = self.fruit.pieces[0]
        pose = avocado
        circuit = self.halving.circuit(demonstration=self, fruit_pose=pose)
        world_T_scene = np.linalg.inv(self.robot.placement)
        planner = self.planner
        tracy = planner.robot
        avocado = self.planner_pieces[piece.body_name]
        top = pose.to_world(points=piece.outline.vertices)[:, 2].max()
        self.pressing_point = np.array(
            [*circuit.centre[:2], top + self.fingertip_reach()]
        )
        wrist_turn = (2 * np.pi + self.overturn) * self.wrist_turn_per_radian(
            normal=circuit.normal
        )
        above = self.holding_arm.kinematics.joint_positions_reaching(
            tip_pose=world_T_scene
            @ self.downward_hand_pose(
                point=self.pressing_point + np.array([0.0, 0.0, self.lift_height]),
                closing_direction=np.array([1.0, 0.0, 0.0]),
            ),
            start=self.holding_arm.joint_positions,
        )
        above[-1] = self.holding_arm_park[-1] - wrist_turn / 2
        self.hand_onto_avocado = planner.move_to_joint_positions(
            arm=tracy.left_arm, joint_positions=above, touched=[]
        )
        start = circuit.blade_pose(
            direction=circuit.first_direction,
            distance=self.halving.start_distance(demonstration=self, circuit=circuit)
            + self.knife_staging_distance,
        )
        self.knife_to_stroke = planner.move_to_joint_positions(
            arm=tracy.right_arm,
            joint_positions=self.knife_arm.kinematics.joint_positions_reaching(
                tip_pose=world_T_scene
                @ start.transformation()
                @ self.knife_arm.held.tip_in_body,
                start=self.knife_arm.joint_positions,
            ),
            touched=[planner.world.get_body_by_name(name=SceneName.BOARD)],
        )
        planner.set_joint_positions(
            arm=tracy.right_arm, joint_positions=self.knife_to_stroke.positions[0]
        )
        turned = self.hand_onto_avocado.positions[-1].copy()
        turned[-1] += wrist_turn
        planner.set_joint_positions(arm=tracy.left_arm, joint_positions=turned)
        self.hand_off_avocado = planner.move_to_joint_positions(
            arm=tracy.left_arm, joint_positions=self.holding_arm_park, touched=[avocado]
        )

    # %% cutting

    def cut_turning(self, *, stroke: CircuitStroke) -> None:
        """
        Glide the knife in to the circled outline from the stroke's side, turn the
        avocado once round under it about the pressing hand's tip, the knife's edge
        following the outline and passing through what it cuts, and glide the knife back
        out by
        :attr:`knife_staging_distance` past where it came in.

        :param stroke: The stroke, which gives the knife's side and the outline.
        """
        circuit = stroke.circuit(demonstration=self, fruit_pose=self.whole_fruit)
        turn = CuttingTurn(
            demonstration=self,
            stroke=stroke,
            circuit=circuit,
            centre=self.robot.tip_pose(arm=self.holding_arm)[:3, 3],
            avocado_start=self.simulation.led_body_pose(
                body_name=self.holding_arm.held.body_name
            ),
            hand_start=self.holding_arm.joint_positions.copy(),
            wrist_turn_per_radian=self.wrist_turn_per_radian(normal=circuit.normal),
        )
        start = stroke.start_distance(demonstration=self, circuit=turn.circuit)
        entry = turn.blade_pose(angle=0.0, distance=start)
        self.glide(
            body_name=SceneName.KNIFE,
            position=entry.edge,
            quaternion=entry.quaternion(),
            speed=self.tool_speed,
        )
        edge = circuit.edge_distance(direction=circuit.first_direction)
        self.pieces_cut = frozenset(
            piece.body_name for piece in stroke.pieces_to_cut(fruit=self.fruit)
        )
        distance = start - self.step_length()
        while distance > edge:
            turn.advance_knife(angle=0.0, distance=distance)
            distance -= self.step_length()
        angle, distance = 0.0, edge
        while turn.uncut and angle < 2 * np.pi + self.overturn:
            angle += self.step_length() / distance
            distance = circuit.edge_distance(direction=circuit.direction(angle=angle))
            turn.turn_avocado(angle=angle)
            turn.advance_knife(angle=angle, distance=distance)
        distance += self.step_length()
        while distance < start:
            turn.advance_knife(angle=angle, distance=distance)
            distance += self.step_length()
        self.pieces_cut = frozenset()
        staging = turn.blade_pose(
            angle=angle, distance=start + self.knife_staging_distance
        )
        self.glide(
            body_name=SceneName.KNIFE,
            position=staging.edge,
            quaternion=staging.quaternion(),
            speed=self.tool_speed,
        )

    def run(self) -> None:
        """
        Plan Tracy's motions, then halve the avocado with both hands and leave the
        halves where they lie; see :meth:`AvocadoCuttingDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.halve_with_both_hands()
            self.simulate(duration=self.rest_duration)

    def halve_with_both_hands(self) -> None:
        """
        Let the left hand press the avocado onto the board where it lies and turn it
        under the knife the right hand brings in, then bring both arms back to where
        they started.

        :raises FruitNotCut: If the turn leaves the avocado in another number of pieces
            than two.
        """
        self.bring_hand_onto_avocado()
        self.take_hold_of_avocado()
        self.follow(arm=self.knife_arm, trajectory=self.knife_to_stroke)
        self.cut_turning(stroke=self.halving)
        if len(self.fruit.pieces) != 2:
            raise FruitNotCut(expected_pieces=2, actual_pieces=len(self.fruit.pieces))
        self.follow(arm=self.knife_arm, trajectory=self.knife_to_stroke.reversed())
        self.follow(arm=self.holding_arm, trajectory=self.hand_off_avocado)


# %% entry point


if __name__ == "__main__":
    TracyCuttingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado round its pit with a knife in "
        "MuJoCo."
    )
