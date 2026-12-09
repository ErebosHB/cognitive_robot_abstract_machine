"""
Tracy halves the solid avocado round its pit with a kitchen knife in its right hand, the
board lying on its table.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field

import numpy as np
import trimesh
from fruit.cutting import BodyPose, FruitPiece
from fruit.knife_strokes import (
    BladePose,
    CircuitStroke,
    LevelStrokeAroundPit,
    OutlineCircuit,
    StrokeAroundPit,
)
from scipy.spatial.transform import Rotation
from semantic_digital_twin.adapters.package_resolver import CompositePathResolver
from semantic_digital_twin.adapters.urdf import URDFParser
from semantic_digital_twin.datastructures.definitions import StaticJointState
from semantic_digital_twin.robots.tracy import Tracy

from semantic_digital_twin.world_description.world_entity import Body
from typing_extensions import Callable

from demos.cutting_demo import AvocadoCuttingDemonstration
from demos.exceptions import AvocadoKeepsMoving, FruitNotCut
from demos.motion_planning import JointTrajectory, MotionPlanner
from demos.robot_in_scene import ArmKinematics, HeldBody, LedArm, RobotInScene
from demos.studio import (
    LedTool,
    SceneName,
    StudioMaterial,
    StudioMesh,
    StudioShape,
)

# %% the knife


@dataclass(kw_only=True)
class MeshKnife:
    """
    A kitchen knife seen as a mesh read from a file, held by a gripper round the middle
    of its handle.
    """

    mesh_address: str = "package://iai_objects/objects/big-knife.stl"
    """
    The mesh file, in metres.
    """

    edge_middle: tuple[float, float, float] = (0.08, 0.0, -0.0184)
    """
    The middle of the cutting edge in the mesh's frame, in metres, measured off the
    mesh.
    """

    along_edge: tuple[float, float, float] = (1.0, 0.0, 0.0)
    """
    The direction the cutting edge runs in, in the mesh's frame.
    """

    into_blade: tuple[float, float, float] = (0.0, 0.0, 1.0)
    """
    The direction from the cutting edge to the spine, in the mesh's frame.
    """

    grip: tuple[float, float, float] = (-0.11, 0.0, 0.002)
    """
    The middle of the handle in the mesh's frame, where the gripper holds it, in metres,
    measured off the mesh.
    """

    handle_end: float = -0.03
    """
    How far along :attr:`along_edge` from the mesh's origin the handle ends and the
    blade begins, in metres, measured off the mesh.
    """

    def mesh_rotation(self) -> np.ndarray:
        """
        :return: The rotation from the mesh's frame into the blade's, whose axes run
            along the edge, from the edge into the blade and across the blade, as the
            knife's blade site has them.
        """
        along_edge = np.array(self.along_edge)
        into_blade = np.array(self.into_blade)
        return np.column_stack(
            [along_edge, into_blade, np.cross(along_edge, into_blade)]
        ).T

    def shapes(self) -> list[StudioShape]:
        """
        :return: The handle and the blade in the frame of the blade, touching nothing.
        """
        mesh = trimesh.load_mesh(CompositePathResolver().resolve(uri=self.mesh_address))
        on_handle = mesh.triangles_center @ np.array(self.along_edge) < self.handle_end
        rotation = self.mesh_rotation()
        shapes = []
        for name, triangles, material in [
            (SceneName.HANDLE, on_handle, StudioMaterial.HANDLE),
            (SceneName.BLADE, ~on_handle, StudioMaterial.STEEL),
        ]:
            part = mesh.submesh([np.flatnonzero(triangles)], append=True)
            part.vertices = (part.vertices - self.edge_middle) @ rotation.T
            shapes.append(
                StudioMesh(name=name, surface=part, material=material, collides=False)
            )
        return shapes

    def grip_pose(self) -> np.ndarray:
        """
        :return: The pose a gripper's tool frame holds the handle in, in the frame of the
            blade, as a 4x4 homogeneous transformation: approaching across the blade,
            the fingers closing from the edge's side to the spine's.
        """
        grip = np.eye(4)
        grip[:3, :3] = np.column_stack(
            [[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, -1.0]]
        )
        grip[:3, 3] = self.mesh_rotation() @ (
            np.array(self.grip) - np.array(self.edge_middle)
        )
        return grip


# %% turning the avocado under the knife


@dataclass(kw_only=True)
class AvocadoTurn:
    """
    The avocado turned once round about a vertical under a knife held still, the knife's
    edge going round the stroke's circuit relative to the avocado.
    """

    demonstration: TracyCuttingDemonstration
    """
    The demonstration the avocado is turned in.
    """

    stroke: CircuitStroke
    """
    The stroke the knife makes relative to the avocado.
    """

    circuit: OutlineCircuit
    """
    The stroke's way round the outline, given with the avocado where it starts.
    """

    centre: np.ndarray
    """
    A point the avocado turns about, in the world, in metres.
    """

    avocado_start: BodyPose
    """
    Where the avocado is before it turns.
    """

    hand_start: np.ndarray
    """
    The positions of the joints of the arm turning the avocado before it turns, from the
    arm's root to its tip.
    """

    wrist_turn_per_radian: float
    """
    How far that arm's last joint turns for each radian the avocado is turned by.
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

    def rotation(self, *, angle: float) -> Rotation:
        """
        :param angle: How far the knife has gone round the avocado, in radians.
        :return: The rotation in the world that turns the avocado that far under the
            knife.
        """
        return Rotation.from_rotvec(-angle * self.circuit.normal)

    def blade_pose(self, *, angle: float, distance: float) -> BladePose:
        """
        :param angle: How far the knife has gone round the avocado, in radians.
        :param distance: How far from the circuit's centre its edge is, in metres.
        :return: The blade there, with the avocado turned that far.
        """
        return self.circuit.blade_pose(
            direction=self.circuit.direction(angle=angle), distance=distance
        ).rotated(rotation=self.rotation(angle=angle), centre=self.centre)

    def turn_avocado(self, *, angle: float) -> None:
        """
        Turn the last joint of the arm holding the avocado, and lead the avocado with
        it, to where it is turned that far from its start.

        :param angle: How far the knife has gone round it, in radians.
        """
        demonstration = self.demonstration
        joint_positions = self.hand_start.copy()
        joint_positions[-1] += angle * self.wrist_turn_per_radian
        demonstration.robot.move_arm(
            arm=demonstration.holding_arm,
            simulation=demonstration.simulation,
            joint_positions=joint_positions,
        )
        rotation = self.rotation(angle=angle)
        start = self.avocado_start
        demonstration.simulation.move_led_body(
            body_name=demonstration.holding_arm.held.body_name,
            position=self.centre + rotation.apply(start.position - self.centre),
            quaternion=(
                rotation * Rotation.from_quat(start.quaternion, scalar_first=True)
            ).as_quat(scalar_first=True),
        )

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
class TracyCuttingDemonstration(AvocadoCuttingDemonstration):
    """
    Tracy, standing at the board, presses the avocado onto it with its left hand and
    turns it once round under the knife its right hand holds still, so the knife cuts
    round the pit; its other arm motions are planned to keep clear of Tracy, its table,
    the board and the avocado, and planned again when the avocado moves.
    """

    knife: MeshKnife = field(default_factory=MeshKnife)
    """
    The knife Tracy holds.
    """

    halving: StrokeAroundPit = field(
        default_factory=lambda: LevelStrokeAroundPit(
            through=np.array([0.003, 0.002, 0.0485]),
            across_blade=np.array([-1.0, 0.0, 0.0]),
            approach=np.array([0.0, 0.0, -1.0]),
        )
    )
    """
    The stroke that halves the avocado round its pit, level with the board, so the
    avocado turns under the knife about the vertical, the knife on Tracy's side of it;
    see :attr:`SolidAvocadoDemonstration.halving`.
    """

    board_on_table: tuple[float, float] = (0.75, 0.0)
    """
    Where the middle of the board lies on Tracy's table, along the axes of the floor
    under it from Tracy's world's origin, in metres: between its arms.
    """

    arm_start: tuple[float, float, float, float, float, float] = (
        3.49,
        -1.75,
        -1.81,
        -1.69,
        0.62,
        0.62,
    )
    """
    The positions Tracy's right arm starts in, from the shoulder to the last wrist
    joint, in radians: elbow up, the knife above its table.
    """

    knuckle_closure: float = 0.62
    """
    How far the knuckles of Tracy's right gripper are turned, in radians: its pads then
    stand as far apart as the knife's handle is high.
    """

    pressing_knuckle_closure: float = 0.8
    """
    How far the knuckles of Tracy's left gripper are turned while it presses on the
    avocado, in radians: closed, so its fingertips press together.
    """

    knife_staging_distance: float = 0.1
    """
    How much farther out than where the knife comes in from its planned motion ends, in
    metres; the knife glides the rest of the way straight in and out.
    """

    blend_duration: float = 0.5
    """
    How long an arm takes from where it is onto the way planned for it, in seconds.
    """

    replanning_distance: float = 0.01
    """
    How far the avocado may be from where Tracy's motions were planned for before they
    are planned again, in metres.
    """

    replanning_angle: float = 0.1
    """
    How far the avocado may be turned from how Tracy's motions were planned for before
    they are planned again, in radians.
    """

    replanning_limit: int = 5
    """
    How often Tracy plans its motions again while its left hand comes down onto the
    avocado.
    """

    robot: RobotInScene = field(init=False)
    """
    Tracy at the board.
    """

    knife_arm: LedArm = field(init=False)
    """
    Tracy's right arm, whose hand holds the knife.
    """

    holding_arm: LedArm = field(init=False)
    """
    Tracy's left arm, whose hand presses the avocado onto the board and turns it.
    """

    holding_arm_park: np.ndarray = field(init=False)
    """
    Where the joints of Tracy's left arm are parked, from its root to its tip.
    """

    planner: MotionPlanner = field(init=False)
    """
    The planner of Tracy's arm motions, in a world of Tracy with the board, the avocado
    and the knife.
    """

    planned_avocado: BodyPose = field(init=False)
    """
    Where the avocado was when Tracy's motions were planned.
    """

    hand_onto_avocado: JointTrajectory = field(init=False)
    """
    The left arm's motion from where it was when planned onto the avocado.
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
        Stand Tracy at the board, holding the knife, then build the scene and the world
        its motions are planned in; see :meth:`SolidAvocadoDemonstration.__post_init__`.
        """
        self.robot = self.tracy_at_the_board()
        self.knife_arm, self.holding_arm = self.robot.arms
        self.holding_arm_park = self.holding_arm.joint_positions.copy()
        self.knife_arm.held = HeldBody(
            body_name=SceneName.KNIFE, tip_in_body=self.knife.grip_pose()
        )
        super().__post_init__()
        self.planner = self.planner_at_the_board()

    def tracy_at_the_board(self) -> RobotInScene:
        """
        :return: Tracy, read from its description, its right arm in :attr:`arm_start`
            with its gripper closed to :attr:`knuckle_closure`, its left arm parked
            with its gripper closed to :attr:`pressing_knuckle_closure`, its table top
            under the board.
        """
        world = URDFParser.from_file(file_path=Tracy.get_ros_file_path()).create_world()
        tracy = Tracy.from_world(world=world)
        tracy.left_arm.get_joint_state_by_type(
            state_type=StaticJointState.PARK
        ).apply_to(world=world)
        with world.batch_state_changes():
            for connection, position in zip(
                tracy.right_arm.active_connections, self.arm_start
            ):
                connection.position = position
            tracy.right_arm.end_effector.knuckle_joint.position = self.knuckle_closure
            tracy.left_arm.end_effector.knuckle_joint.position = (
                self.pressing_knuckle_closure
            )
        placement = np.eye(4)
        placement[:3, 3] = [*(-np.array(self.board_on_table)), -tracy.table.top_z]
        return RobotInScene(
            robot=tracy,
            world=world,
            arms=[
                LedArm(
                    kinematics=ArmKinematics(
                        world=world, arm=arm, tip=arm.end_effector.tool_frame
                    )
                )
                for arm in (tracy.right_arm, tracy.left_arm)
            ],
            placement=placement,
        )

    def planner_at_the_board(self) -> MotionPlanner:
        """
        :return: A planner in a copy of Tracy's world, with boxes round the board and
            the avocado and round the knife in Tracy's right hand.
        """
        planner = MotionPlanner(world=deepcopy(self.robot.world))
        world_T_scene = np.linalg.inv(self.robot.placement)
        board = np.eye(4)
        board[2, 3] = self.board_size[2] / 2
        planner.add_obstacle(
            name=SceneName.BOARD,
            parent=planner.world.root,
            parent_T_obstacle=world_T_scene @ board,
            size=self.board_size,
        )
        low, high = self.fruit.pieces[0].outline.bounds
        planner.add_movable_obstacle(
            name=SceneName.AVOCADO,
            world_T_obstacle=self.avocado_box_pose(),
            size=tuple(high - low),
        )
        knife_bounds = np.vstack(
            [shape.surface.bounds for shape in self.knife.shapes()]
        )
        low, high = knife_bounds.min(axis=0), knife_bounds.max(axis=0)
        knife = np.eye(4)
        knife[:3, 3] = (low + high) / 2
        planner.attach_to_hand(
            arm=planner.robot.right_arm,
            name=SceneName.KNIFE,
            tool_T_obstacle=np.linalg.inv(self.knife_arm.held.tip_in_body) @ knife,
            size=tuple(high - low),
        )
        return planner

    # %% the scene

    def floor_height(self) -> float:
        """
        The floor under Tracy's table; see
        :meth:`SolidAvocadoDemonstration.floor_height`.
        """
        return float(self.robot.placement[2, 3])

    def fixed_shapes(self) -> list[StudioShape]:
        """
        The board and the links of Tracy its arms do not move; see
        :meth:`SolidAvocadoDemonstration.fixed_shapes`.
        """
        return [*super().fixed_shapes(), *self.robot.fixed_shapes()]

    def led_tools(self) -> list[LedTool]:
        """
        The knife, in Tracy's right gripper, and the links of Tracy's arms; see
        :meth:`SolidAvocadoDemonstration.led_tools`.
        """
        knife = BodyPose.from_transformation(
            transformation=self.robot.tip_pose(arm=self.knife_arm)
            @ np.linalg.inv(self.knife_arm.held.tip_in_body)
        )
        return [
            LedTool(
                name=SceneName.KNIFE,
                position=tuple(knife.position),
                quaternion=tuple(knife.quaternion),
                site_names=[SceneName.BLADE_EDGE],
                shapes=self.knife.shapes(),
            ),
            *self.robot.led_tools(),
        ]

    # %% planning

    def plan_motions(self) -> None:
        """
        Plan, from where Tracy's arms are and for where the avocado is, the left arm's
        motion onto the avocado, the right arm's to where the knife comes in, low over
        the board, and the left arm's from the turned avocado back to where it is
        parked.
        """
        fruit = self.fruit
        piece = fruit.pieces[0]
        pose = fruit.pose_of(piece=piece)
        self.planned_avocado = pose
        circuit = self.halving.circuit(demonstration=self, fruit_pose=pose)
        world_T_scene = np.linalg.inv(self.robot.placement)
        planner = self.planner
        tracy = planner.robot
        planner.set_joint_positions(
            arm=tracy.right_arm, joint_positions=self.knife_arm.joint_positions
        )
        planner.set_joint_positions(
            arm=tracy.left_arm, joint_positions=self.holding_arm.joint_positions
        )
        avocado = planner.world.get_body_by_name(name=SceneName.AVOCADO)
        planner.move_obstacle(
            obstacle=avocado, world_T_obstacle=self.avocado_box_pose()
        )
        top = pose.to_world(points=piece.outline.vertices)[:, 2].max()
        hand = np.array([*circuit.centre[:2], top + self.fingertip_reach(), 1.0])
        wrist_turn = (2 * np.pi + self.overturn) * self.wrist_turn_per_radian(
            normal=circuit.normal
        )
        self.hand_onto_avocado = planner.lower_hand_onto(
            arm=tracy.left_arm,
            point=(world_T_scene @ hand)[:3],
            last_joint_position=self.holding_arm_park[-1] - wrist_turn / 2,
            touched=[avocado],
        )
        start = circuit.blade_pose(
            direction=circuit.first_direction,
            distance=self.halving.start_distance(demonstration=self, circuit=circuit)
            + self.knife_staging_distance,
        )
        blade = np.eye(4)
        blade[:3, :3] = Rotation.from_quat(
            start.quaternion(), scalar_first=True
        ).as_matrix()
        blade[:3, 3] = start.edge
        self.knife_to_stroke = planner.move_to_joint_positions(
            arm=tracy.right_arm,
            joint_positions=self.knife_arm.kinematics.joint_positions_reaching(
                tip_pose=world_T_scene @ blade @ self.knife_arm.held.tip_in_body,
                start=self.knife_arm.joint_positions,
            ),
            touched=[avocado, planner.world.get_body_by_name(name=SceneName.BOARD)],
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

    def avocado_box_pose(self) -> np.ndarray:
        """
        :return: The pose in Tracy's world of the middle of the box round the avocado
            where it is, as a 4x4 homogeneous transformation.
        """
        piece = self.fruit.pieces[0]
        low, high = piece.outline.bounds
        box = np.eye(4)
        box[:3, 3] = (low + high) / 2
        return (
            np.linalg.inv(self.robot.placement)
            @ self.fruit.pose_of(piece=piece).transformation()
            @ box
        )

    def avocado_moved(self) -> bool:
        """
        :return: Whether the avocado is farther than :attr:`replanning_distance` from
            where Tracy's motions were planned for, or turned more than
            :attr:`replanning_angle` from how.
        """
        pose = self.fruit.pose_of(piece=self.fruit.pieces[0])
        planned = self.planned_avocado
        turn = (
            Rotation.from_quat(pose.quaternion, scalar_first=True)
            * Rotation.from_quat(planned.quaternion, scalar_first=True).inv()
        )
        return bool(
            np.linalg.norm(pose.position - planned.position) > self.replanning_distance
            or turn.magnitude() > self.replanning_angle
        )

    def fingertip_reach(self) -> float:
        """
        :return: How far the fingertips of Tracy's left gripper reach past its tool
            frame along the approach axis, in metres, as closed for pressing.
        """
        end_effector = self.holding_arm.kinematics.arm.end_effector
        world = self.robot.world
        return max(
            float(
                shape.mesh_in_frame(target_frame=end_effector.tool_frame)
                .vertices[:, 2]
                .max()
            )
            for entity in world.get_kinematic_structure_entities_of_branch(
                root=end_effector.root
            )
            if isinstance(entity, Body)
            for shape in entity.visual.shapes
        )

    def wrist_turn_per_radian(self, *, normal: np.ndarray) -> float:
        """
        :param normal: The normal of the plane the avocado is turned in, in the world.
        :return: How far the last joint of Tracy's left arm turns for each radian its
            hand, pointing down, turns the avocado by as the knife goes round it.
        """
        arm = self.holding_arm
        kinematics = arm.kinematics
        nudged = arm.joint_positions.copy()
        nudged[-1] += 0.1
        before = kinematics.frame_pose(
            frame=kinematics.tip, joint_positions=arm.joint_positions
        )
        after = kinematics.frame_pose(frame=kinematics.tip, joint_positions=nudged)
        axis = Rotation.from_matrix(after[:3, :3] @ before[:3, :3].T).as_rotvec()
        return -float(normal @ axis) / float(np.linalg.norm(axis))

    # %% moving

    def step(self) -> None:
        """
        Turn Tracy's arms so their hands hold what they hold where it is first; see
        :meth:`SolidAvocadoDemonstration.step`.

        :raises PoseOutOfReach: If an arm cannot reach what its hand holds.
        """
        self.robot.follow_held_bodies(simulation=self.simulation)
        super().step()

    def follow(
        self,
        *,
        arm: LedArm,
        trajectory: JointTrajectory,
        stop_condition: Callable[[], bool] | None = None,
    ) -> bool:
        """
        Move an arm along a planned motion, carrying what its hand holds, blending from
        where the arm is onto the motion over :attr:`blend_duration`.

        :param arm: The arm.
        :param trajectory: The motion.
        :param stop_condition: Checked before each step; the arm stops where it is once
            it holds.
        :return: Whether the arm went the whole way.
        """
        offset = arm.joint_positions - trajectory.positions_at(time=0.0)
        time_step = self.simulation.time_step
        for step in range(1, int(np.ceil(trajectory.duration / time_step)) + 1):
            if stop_condition is not None and stop_condition():
                return False
            time_passed = step * time_step
            fading = max(0.0, 1.0 - time_passed / self.blend_duration)
            self.robot.move_arm(
                arm=arm,
                simulation=self.simulation,
                joint_positions=trajectory.positions_at(time=time_passed)
                + fading * offset,
            )
            if arm.held is not None:
                self.robot.lead_held_body(arm=arm, simulation=self.simulation)
            self.step()
        return True

    def bring_hand_onto_avocado(self) -> None:
        """
        Move the left hand onto the avocado, planning Tracy's motions again from where
        its arms are whenever the avocado has moved from where they were planned for.

        :raises AvocadoKeepsMoving: If it moves more often than
            :attr:`replanning_limit`.
        """
        for _ in range(self.replanning_limit + 1):
            if self.follow(
                arm=self.holding_arm,
                trajectory=self.hand_onto_avocado,
                stop_condition=self.avocado_moved,
            ):
                return
            self.plan_motions()
        raise AvocadoKeepsMoving(replanning_limit=self.replanning_limit)

    def take_hold_of_avocado(self) -> None:
        """
        Let the left hand, on the avocado, hold it fixed where it is, as pressed onto
        the board, and lead it from then on; the strokes are given in the avocado's pose
        there.
        """
        piece = self.fruit.pieces[0]
        self.whole_fruit = self.fruit.pose_of(piece=piece)
        self.fruit.grip(pieces=[piece])
        self.show_changes()
        avocado = self.simulation.led_body_pose(body_name=piece.body_name)
        self.holding_arm.held = HeldBody(
            body_name=piece.body_name,
            tip_in_body=np.linalg.inv(avocado.transformation())
            @ self.robot.tip_pose(arm=self.holding_arm),
        )

    def cut_turning(self, *, stroke: CircuitStroke) -> None:
        """
        Glide the knife in to the circled outline from the stroke's side, turn the
        avocado once round under it about the pressing hand's tip, the knife's edge
        following the outline, and glide the knife back out by
        :attr:`knife_staging_distance` past where it came in.

        :param stroke: The stroke, which gives the knife's side and the outline.
        :raises FruitNotCut: If the turn leaves the avocado in another number of pieces
            than two.
        """
        fruit = self.fruit
        circuit = stroke.circuit(demonstration=self, fruit_pose=self.whole_fruit)
        turn = AvocadoTurn(
            demonstration=self,
            stroke=stroke,
            circuit=circuit,
            centre=self.robot.tip_pose(arm=self.holding_arm)[:3, 3],
            avocado_start=fruit.pose_of(piece=fruit.pieces[0]),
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
        step_length = self.step_length()
        edge = circuit.edge_distance(direction=circuit.first_direction)
        for distance in np.arange(start - step_length, edge, -step_length):
            turn.advance_knife(angle=0.0, distance=distance)
        angle, distance = 0.0, edge
        while turn.uncut and angle < 2 * np.pi + self.overturn:
            angle += step_length / distance
            distance = circuit.edge_distance(direction=circuit.direction(angle=angle))
            turn.turn_avocado(angle=angle)
            turn.advance_knife(angle=angle, distance=distance)
        for distance in np.arange(distance + step_length, start, step_length):
            turn.advance_knife(angle=angle, distance=distance)
        staging = turn.blade_pose(
            angle=angle, distance=start + self.knife_staging_distance
        )
        self.glide(
            body_name=SceneName.KNIFE,
            position=staging.edge,
            quaternion=staging.quaternion(),
            speed=self.tool_speed,
        )
        if len(fruit.pieces) != 2:
            raise FruitNotCut(expected_pieces=2, actual_pieces=len(fruit.pieces))

    def run(self) -> None:
        """
        Plan Tracy's motions, then let its left hand press the avocado onto the board
        where it lies and turn it under the knife its right hand brings in, and leave
        the halves where they lie; see :meth:`AvocadoCuttingDemonstration.run`.
        """
        self.plan_motions()
        with self.shown():
            self.bring_hand_onto_avocado()
            self.take_hold_of_avocado()
            self.follow(arm=self.knife_arm, trajectory=self.knife_to_stroke)
            self.cut_turning(stroke=self.halving)
            self.follow(arm=self.knife_arm, trajectory=self.knife_to_stroke.reversed())
            self.follow(arm=self.holding_arm, trajectory=self.hand_off_avocado)
            self.simulate(duration=self.rest_duration)


# %% entry point


if __name__ == "__main__":
    TracyCuttingDemonstration.run_from_command_line(
        description="Let Tracy halve a solid avocado round its pit with a knife in "
        "MuJoCo."
    )
