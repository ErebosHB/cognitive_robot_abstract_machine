"""
Tracy, the dual UR10e robot, at a board on its table with a kitchen knife in its right
hand and its left hand free for the avocado, its arm motions planned clear of itself and
the scene.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from copy import deepcopy
from dataclasses import dataclass, field

import manifold3d
import numpy as np
import trimesh
from fruit.cutting import BodyPose, FruitPiece
from fruit.knife_strokes import BladePose, OutlineCircuit
from scipy.spatial.transform import Rotation
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix3Dimensional,
)
from semantic_digital_twin.adapters.package_resolver import CompositePathResolver
from semantic_digital_twin.adapters.urdf import URDFParser
from semantic_digital_twin.collision_checking.collision_matrix import CollisionMatrix
from semantic_digital_twin.datastructures.definitions import StaticJointState
from semantic_digital_twin.robots.robot_parts import Arm
from semantic_digital_twin.robots.tracy import Tracy
from semantic_digital_twin.world_description.geometry import Box, Mesh, Scale
from semantic_digital_twin.world_description.world_entity import (
    Body,
    KinematicStructureEntity,
)
from typing_extensions import Callable, Iterable

from demos.cutting_demo import AvocadoCuttingDemonstration
from demos.exceptions import AvocadoKeepsMoving
from demos.motion_planning import JointTrajectory, MotionPlanner
from demos.robot_in_scene import ArmKinematics, HeldBody, LedArm, RobotInScene
from demos.studio import (
    StudioBox,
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


@dataclass(kw_only=True)
class AvocadoTurn(ABC):
    """
    The piece Tracy's left hand holds turned once round about a vertical under the knife
    its right hand holds still, the knife going round a circuit relative to the piece.
    """

    demonstration: TracyDemonstration
    """
    The demonstration the piece is turned in.
    """

    circuit: OutlineCircuit
    """
    The knife's way round the piece's outline, given with the piece where it starts.
    """

    centre: np.ndarray
    """
    A point the piece turns about, in the world, in metres.
    """

    avocado_start: BodyPose
    """
    Where the piece is before it turns.
    """

    hand_start: np.ndarray
    """
    The positions of the joints of the arm turning the piece before it turns, from the
    arm's root to its tip.
    """

    wrist_turn_per_radian: float
    """
    How far that arm's last joint turns for each radian the piece is turned by.
    """

    @abstractmethod
    def circuit_pose(self, *, direction: np.ndarray, distance: float) -> BladePose:
        """
        :param direction: A direction from the circuit's centre in its plane.
        :param distance: How far from the centre the knife is, in metres.
        :return: The blade there, with the piece where it starts.
        """

    def rotation(self, *, angle: float) -> Rotation:
        """
        :param angle: How far the knife has gone round the piece, in radians.
        :return: The rotation in the world that turns the piece that far under the
            knife.
        """
        return Rotation.from_rotvec(-angle * self.circuit.normal)

    def blade_pose(self, *, angle: float, distance: float) -> BladePose:
        """
        :param angle: How far the knife has gone round the piece, in radians.
        :param distance: How far from the circuit's centre the knife is, in metres.
        :return: The blade there, with the piece turned that far.
        """
        return self.circuit_pose(
            direction=self.circuit.direction(angle=angle), distance=distance
        ).rotated(rotation=self.rotation(angle=angle), centre=self.centre)

    def turn_avocado(self, *, angle: float) -> None:
        """
        Lead the piece to where it is turned that far from its start, and turn the arm
        holding it so its hand holds it there, from where the arm's last joint alone
        would turn the hand.

        :param angle: How far the knife has gone round it, in radians.
        """
        demonstration = self.demonstration
        arm = demonstration.holding_arm
        wrist_turned = self.hand_start.copy()
        wrist_turned[-1] += angle * self.wrist_turn_per_radian
        rotation = self.rotation(angle=angle)
        start = self.avocado_start
        turned = BodyPose(
            position=self.centre + rotation.apply(start.position - self.centre),
            quaternion=(
                rotation * Rotation.from_quat(start.quaternion, scalar_first=True)
            ).as_quat(scalar_first=True),
            velocity=np.zeros(6),
        )
        demonstration.robot.move_arm(
            arm=arm,
            simulation=demonstration.simulation,
            joint_positions=arm.kinematics.joint_positions_reaching(
                tip_pose=demonstration.in_tracys_world(
                    transformation=turned.transformation() @ arm.held.tip_in_body
                ),
                start=wrist_turned,
            ),
        )
        demonstration.simulation.move_led_body(
            body_name=arm.held.body_name,
            position=turned.position,
            quaternion=turned.quaternion,
        )


# %% Tracy at the board


@dataclass(kw_only=True)
class TracyDemonstration(AvocadoCuttingDemonstration, ABC):
    """
    Tracy stands at the board holding the knife in its right hand, the avocado lying on
    its side on the board; its left hand comes down onto the avocado, planned clear of
    Tracy, its table, the board and the avocado, and planned again when the avocado
    moves.
    """

    knife: MeshKnife = field(default_factory=MeshKnife)
    """
    The knife Tracy holds.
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

    knife_rest_shoulder_turn: float = 0.0
    """
    How far the right arm's shoulder stands turned from :attr:`arm_start` once the knife
    is brought back, in radians; negative turns it away from the left arm.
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

    grasp_level: float = 0.5
    """
    How far up a piece, as a share of its height, the tips of Tracy's left fingers close
    round it.
    """

    grip_squeeze: float = 0.002
    """
    How much narrower than a piece Tracy's left gripper closes on it, in metres, so its
    pads press on the piece.
    """

    gripper_duration: float = 0.5
    """
    How long Tracy's left gripper takes to open or close, in seconds.
    """

    twist_angle: float = 0.4
    """
    How far a hand twists what it holds, and back, to break it off what it sticks to, in
    radians.
    """

    twist_duration: float = 1.0
    """
    How long a hand takes to twist what it holds, in seconds.
    """

    handle_rise: float = 0.244
    """
    How far the knife's handle is raised where its edge comes down to the board, in
    radians; measured off Tracy's gripper to keep it 2 cm above the board.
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

    arm_clearance_checks: CollisionMatrix = field(init=False)
    """
    The checks in :attr:`planner`'s world whether a link of Tracy's arms, short of what
    its hands hold, reaches into the board or Tracy's table, or what they hold into the
    table.
    """

    planned_avocado: BodyPose = field(init=False)
    """
    Where the avocado was when Tracy's motions were planned.
    """

    hand_onto_avocado: JointTrajectory = field(init=False)
    """
    The left arm's motion from where it was when planned to :attr:`lift_height` above
    :attr:`pressing_point`.
    """

    pressing_point: np.ndarray = field(init=False)
    """
    Where the left hand's tool frame presses the avocado, in the scene, in metres.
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
        table = self.planner.robot.table.root
        self.arm_clearance_checks = self.planner.arm_clearance_checks(
            obstacles=[
                self.planner.world.get_body_by_name(name=SceneName.BOARD),
                table,
            ],
            held_obstacles=[table],
        )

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
            touching_links=self.touching_links(robot=tracy),
        )

    def touching_links(self, *, robot: Tracy) -> frozenset[KinematicStructureEntity]:
        """
        :param robot: Tracy, read from its description.
        :return: The links of Tracy that touch what they meet in the scene; none, so its
            arms pass through what they do not hold.
        """
        return frozenset()

    def planner_at_the_board(self) -> MotionPlanner:
        """
        :return: A planner in a copy of Tracy's world, with boxes round the board and
            the avocado, and the knife in Tracy's right hand.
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
        avocado = self.piece_box(piece=self.fruit.pieces[0])
        planner.add_movable_obstacle(
            name=SceneName.AVOCADO,
            world_T_obstacle=avocado.origin.to_np(),
            size=(avocado.scale.x, avocado.scale.y, avocado.scale.z),
        )
        planner.attach_to_hand(
            arm=planner.robot.right_arm,
            name=SceneName.KNIFE,
            tool_T_held=np.linalg.inv(self.knife_arm.held.tip_in_body),
            shapes=[
                Mesh.from_trimesh(mesh=shape.surface) for shape in self.knife.shapes()
            ],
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
        The board, the links of Tracy its arms do not move, and its table top, unseen
        under the table's link, for what leaves the board to fall onto; see
        :meth:`SolidAvocadoDemonstration.fixed_shapes`.
        """
        table = self.robot.robot.table
        tabletop = table.tabletop
        centre = (
            self.robot.placement
            @ self.robot.world.compute_forward_kinematics_np(
                root=self.robot.world.root, tip=table.root
            )
            @ tabletop.origin.to_np()
        )[:3, 3]
        return [
            *super().fixed_shapes(),
            *self.robot.fixed_shapes(),
            StudioBox(
                half_size=(
                    tabletop.scale.x / 2,
                    tabletop.scale.y / 2,
                    tabletop.scale.z / 2,
                ),
                centre=tuple(centre),
                material=StudioMaterial.ROBOT,
                shown=False,
            ),
        ]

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
        Plan the demonstration's arm motions from where Tracy's arms are and for where
        the avocado is, remembering that pose in :attr:`planned_avocado`.
        """
        pose = self.fruit.pose_of(piece=self.fruit.pieces[0])
        self.planned_avocado = pose
        self.sync_planner()
        self.plan_arm_motions(avocado=pose)

    def sync_planner(self) -> None:
        """
        Put the planner's arms where Tracy's are, and its avocado, a box round each
        piece of the avocado, where the pieces are.
        """
        planner = self.planner
        self.put_planner_arms()
        avocado = planner.world.get_body_by_name(name=SceneName.AVOCADO)
        planner.move_obstacle(obstacle=avocado, world_T_obstacle=np.eye(4))
        planner.reshape_obstacle(
            obstacle=avocado,
            shapes=[self.piece_box(piece=piece) for piece in self.fruit.pieces],
        )

    def put_planner_arms(self) -> None:
        """
        Put the planner's arms where Tracy's are.
        """
        planner = self.planner
        tracy = planner.robot
        planner.set_joint_positions(
            arm=tracy.right_arm, joint_positions=self.knife_arm.joint_positions
        )
        planner.set_joint_positions(
            arm=tracy.left_arm, joint_positions=self.holding_arm.joint_positions
        )

    def touchable_boxes(self) -> list[Body]:
        """
        :return: The planner's boxes round the avocado and the board, which Tracy's
            hands and what they hold may touch; they keep clear of Tracy's table.
        """
        world = self.planner.world
        return [
            world.get_body_by_name(name=SceneName.AVOCADO),
            world.get_body_by_name(name=SceneName.BOARD),
        ]

    def in_tracys_world(self, *, transformation: np.ndarray) -> np.ndarray:
        """
        :param transformation: A 4x4 homogeneous transformation in the scene.
        :return: The same in Tracy's world.
        """
        return np.linalg.inv(self.robot.placement) @ transformation

    @abstractmethod
    def plan_arm_motions(self, *, avocado: BodyPose) -> None:
        """
        Plan the demonstration's arm motions in :attr:`planner`, whose arms and avocado
        stand where Tracy's and the avocado are, including :attr:`hand_onto_avocado`.

        :param avocado: Where the avocado is.
        """

    def piece_box(self, *, piece: FruitPiece) -> Box:
        """
        :param piece: A piece of the avocado.
        :return: The box round the piece where it is, placed in Tracy's world.
        """
        low, high = piece.outline.bounds
        middle = np.eye(4)
        middle[:3, 3] = (low + high) / 2
        x, y, z = high - low
        return Box(
            origin=HomogeneousTransformationMatrix3Dimensional(
                data=self.in_tracys_world(
                    transformation=self.fruit.pose_of(piece=piece).transformation()
                    @ middle
                )
            ),
            scale=Scale(x=float(x), y=float(y), z=float(z)),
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
        Turn Tracy's arms so their hands hold what they hold where it is and check them
        against :attr:`arm_clearance_checks` first; see
        :meth:`SolidAvocadoDemonstration.step`.

        :raises PoseOutOfReach: If an arm cannot reach what its hand holds.
        :raises ArmReachesIntoObstacle: If an arm reaches into the board or the table,
            or what a hand holds into the table.
        """
        self.robot.follow_held_bodies(simulation=self.simulation)
        self.put_planner_arms()
        self.planner.check_arms_clear(checks=self.arm_clearance_checks)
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
        Move the left hand above the avocado, planning Tracy's motions again from where
        its arms are whenever the avocado has moved from where they were planned for,
        then down onto it at :attr:`pressing_point`.

        :raises AvocadoKeepsMoving: If it moves more often than
            :attr:`replanning_limit`.
        """
        for _ in range(self.replanning_limit + 1):
            if self.follow(
                arm=self.holding_arm,
                trajectory=self.hand_onto_avocado,
                stop_condition=self.avocado_moved,
            ):
                self.move_hand_to(point=self.pressing_point)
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
        self.hold_in_hand(piece=piece)

    # %% handling pieces with the left hand

    def hold_in_hand(self, *, piece: FruitPiece) -> None:
        """
        Let the left hand hold a piece where it is and lead it from then on.

        :param piece: A piece of the avocado.
        """
        self.fruit.grip(pieces=[piece])
        self.show_changes()
        pose = self.simulation.led_body_pose(body_name=piece.body_name)
        self.holding_arm.held = HeldBody(
            body_name=piece.body_name,
            tip_in_body=np.linalg.inv(pose.transformation())
            @ self.robot.tip_pose(arm=self.holding_arm),
        )

    def move_hand_to(self, *, point: np.ndarray) -> None:
        """
        Plan and make the left arm's motion from where it is that brings its tool frame
        to a point, the hand turned as it is, carrying what it holds.

        :param point: The point in the scene, in metres.
        :raises PoseOutOfReach: If the arm cannot reach there.
        """
        tip_pose = self.robot.tip_pose(arm=self.holding_arm)
        tip_pose[:3, 3] = point
        self.move_tip_to(arm=self.holding_arm, tip_pose=tip_pose)

    def turn_gripper(self, *, closure: float) -> None:
        """
        Turn the knuckles of the left gripper to a position over
        :attr:`gripper_duration`.

        :param closure: The position, in radians; 0 opens the gripper wide.
        """
        arm = self.holding_arm
        start = arm.kinematics.arm.end_effector.knuckle_joint.position
        steps = max(1, round(self.gripper_duration / self.simulation.time_step))
        for step in range(1, steps + 1):
            self.robot.close_gripper(
                arm=arm,
                closure=start + (closure - start) * step / steps,
                simulation=self.simulation,
            )
            self.step()

    def closure_for_width(self, *, width: float) -> float:
        """
        :param width: A distance in metres.
        :return: The knuckle position at which the pads of the left gripper stand that
            far apart, within the gripper's range.
        """
        end_effector = self.holding_arm.kinematics.arm.end_effector
        knuckle = end_effector.knuckle_joint
        closures = np.linspace(
            knuckle.dof.limits.lower.position, knuckle.dof.limits.upper.position, 9
        )
        before = knuckle.position
        gaps = []
        for closure in closures:
            knuckle.position = float(closure)
            thumb, finger = (
                self.pad_corners(pad=pad)[:, 0]
                for pad in (end_effector.thumb.tip, end_effector.finger.tip)
            )
            gaps.append(max(thumb.min() - finger.max(), finger.min() - thumb.max()))
        knuckle.position = before
        return float(np.interp(width, gaps[::-1], closures[::-1]))

    def pad_corners(self, *, pad: Body) -> np.ndarray:
        """
        :param pad: The thumb's or the finger's pad of the left gripper.
        :return: The corners of the pad's meshes in the left hand's tool frame, where
            the gripper's knuckles are now, in metres, one row each.
        """
        tool = self.holding_arm.kinematics.arm.end_effector.tool_frame
        return np.vstack(
            [
                shape.mesh_in_frame(target_frame=tool).vertices
                for shape in pad.visual.shapes
            ]
        )

    def pad_gap_at_touch(
        self,
        *,
        piece: FruitPiece,
        tool_pose: np.ndarray,
        refinements: int = 4,
    ) -> float:
        """
        :param piece: A piece of the avocado.
        :param tool_pose: A pose of the left hand's tool frame round the piece, in the
            scene, as a 4x4 homogeneous transformation.
        :param refinements: How often the gap is worked out again with the pads where
            the last gap puts them, as they swing along the piece while closing.
        :return: How far apart the pads of the gripper stand once the first of them,
            closing about the tool frame, reaches the piece, in metres.
        """
        knuckle = self.holding_arm.kinematics.arm.end_effector.knuckle_joint
        before = knuckle.position
        gap = self.piece_width_between_pads(piece=piece, tool_pose=tool_pose)
        for _ in range(refinements):
            knuckle.position = self.closure_for_width(width=gap)
            gap = self.piece_width_between_pads(piece=piece, tool_pose=tool_pose)
        knuckle.position = before
        return gap

    def piece_width_between_pads(
        self, *, piece: FruitPiece, tool_pose: np.ndarray
    ) -> float:
        """
        :param piece: A piece of the avocado.
        :param tool_pose: A pose of the left hand's tool frame round the piece, in the
            scene, as a 4x4 homogeneous transformation.
        :return: Twice the farthest the piece reaches from the tool frame along the
            hand's closing axis across the pads of the gripper as they are now, in
            metres.
        """
        end_effector = self.holding_arm.kinematics.arm.end_effector
        pads = np.vstack(
            [
                self.pad_corners(pad=pad)
                for pad in (end_effector.thumb.tip, end_effector.finger.tip)
            ]
        )
        low, high = pads.min(axis=0), pads.max(axis=0)
        length = 2.0 * float(np.linalg.norm(piece.outline.extents))
        piece_T_tool = (
            np.linalg.inv(self.fruit.pose_of(piece=piece).transformation()) @ tool_pose
        )
        between_pads = (
            manifold3d.Manifold.cube((length, *(high - low)[1:]))
            .translate((-length / 2, low[1], low[2]))
            .transform(piece_T_tool[:3])
        )
        reached = (
            manifold3d.Manifold.batch_boolean(
                [part.solid for part in piece.parts], manifold3d.OpType.Add
            )
            ^ between_pads
        )
        corners = reached.to_mesh().vert_properties[:, :3]
        tool_T_piece = np.linalg.inv(piece_T_tool)
        along_closing = corners @ tool_T_piece[0, :3] + tool_T_piece[0, 3]
        return 2.0 * float(np.abs(along_closing).max())

    def grasp(
        self,
        *,
        piece: FruitPiece,
        closing_direction: np.ndarray,
        point: np.ndarray | None = None,
        level: float | None = None,
    ) -> None:
        """
        Open the left gripper, bring it down round a piece from above, its fingers
        closing along a level direction, close it on the piece and hold the piece.

        :param piece: A piece of the avocado.
        :param closing_direction: The level unit direction in the scene, either way.
        :param point: Where between its fingers the hand holds the piece, in the scene;
            above the middle of the piece at *level* if None.
        :param level: How far up the piece, as a share of its height, the fingertips
            close round it if *point* is None; :attr:`grasp_level` if None.
        :raises PoseOutOfReach: If the arm cannot reach round the piece.
        """
        pose = self.fruit.pose_of(piece=piece)
        if point is None:
            corners = pose.to_world(points=piece.outline.vertices)
            lowest, highest = corners.min(axis=0), corners.max(axis=0)
            point = np.array(
                [
                    *(lowest[:2] + highest[:2]) / 2,
                    lowest[2]
                    + (self.grasp_level if level is None else level)
                    * (highest[2] - lowest[2]),
                ]
            )
        above = self.downward_hand_pose(
            point=point + np.array([0.0, 0.0, self.lift_height]),
            closing_direction=closing_direction,
        )
        self.turn_gripper(closure=0.0)
        self.move_tip_to(arm=self.holding_arm, tip_pose=above)
        self.move_hand_to(point=point)
        gap = self.pad_gap_at_touch(
            piece=piece, tool_pose=self.robot.tip_pose(arm=self.holding_arm)
        )
        self.turn_gripper(closure=self.closure_for_width(width=gap - self.grip_squeeze))
        self.hold_in_hand(piece=piece)

    def downward_hand_pose(
        self, *, point: np.ndarray, closing_direction: np.ndarray
    ) -> np.ndarray:
        """
        :param point: Where the left hand's tool frame is to be, in the scene.
        :param closing_direction: A level unit direction in the scene, either way.
        :return: The pose of the tool frame there pointing straight down, its fingers
            closing along the direction, turned the way nearer to how the hand is, as a
            4x4 homogeneous transformation in the scene.
        """
        tip_x = self.robot.tip_pose(arm=self.holding_arm)[:3, 0]
        closing = (np.sign(tip_x @ closing_direction) or 1.0) * closing_direction
        down = np.array([0.0, 0.0, -1.0])
        pose = np.eye(4)
        pose[:3, :3] = np.column_stack([closing, np.cross(down, closing), down])
        pose[:3, 3] = point
        return pose

    def turn_tip(
        self,
        *,
        arm: LedArm,
        centre: np.ndarray,
        axis: np.ndarray,
        angles: Iterable[float],
    ) -> None:
        """
        Turn an arm's tip from where it is about a line, to one angle each simulation
        step, carrying what it holds and what that carries.

        :param arm: One of Tracy's led arms.
        :param centre: A point of the line in the scene, in metres.
        :param axis: The line's unit direction in the scene.
        :param angles: How far the tip is turned at each step, in radians.
        :raises PoseOutOfReach: If the arm cannot follow the tip.
        """
        start = self.robot.tip_pose(arm=arm)
        for angle in angles:
            turn = np.eye(4)
            turn[:3, :3] = Rotation.from_rotvec(angle * axis).as_matrix()
            turn[:3, 3] = centre - turn[:3, :3] @ centre
            self.robot.reach(arm=arm, simulation=self.simulation, tip_pose=turn @ start)
            self.robot.lead_held_body(arm=arm, simulation=self.simulation)
            self.step()

    def twist_hand(self, *, arm: LedArm) -> None:
        """
        Turn a hand by :attr:`twist_angle` about its approach axis and back over
        :attr:`twist_duration`, carrying what it holds and what that carries.

        :param arm: One of Tracy's led arms.
        """
        start = arm.joint_positions.copy()
        steps = max(1, round(self.twist_duration / self.simulation.time_step))
        for step in range(1, steps + 1):
            joint_positions = start.copy()
            joint_positions[-1] += self.twist_angle * np.sin(np.pi * step / steps)
            self.robot.move_arm(
                arm=arm, simulation=self.simulation, joint_positions=joint_positions
            )
            self.robot.lead_held_body(arm=arm, simulation=self.simulation)
            self.step()

    def set_held_piece_down(self, *, offset: np.ndarray) -> None:
        """
        Lift what the left hand holds by :attr:`lift_height`, carry it level by an
        offset, lower it to :attr:`drop_height` above the board, let go of it and take
        the hand away with :meth:`withdraw_hand`.

        :param offset: How far to carry it, in the scene, in metres; only the horizontal
            part counts.
        """
        arm = self.holding_arm
        piece = self.fruit.piece_named(body_name=arm.held.body_name)
        lowest = (
            self.fruit.pose_of(piece=piece)
            .to_world(points=piece.outline.vertices)[:, 2]
            .min()
        )
        tip = self.robot.tip_pose(arm=arm)[:3, 3]
        up = np.array([0.0, 0.0, self.lift_height])
        across = np.array([offset[0], offset[1], 0.0])
        down = np.array([0.0, 0.0, self.board_size[2] + self.drop_height - lowest])
        for point in (tip + up, tip + up + across, tip + across + down):
            self.move_hand_to(point=point)
        self.let_go()
        self.withdraw_hand()

    def withdraw_hand(self) -> None:
        """
        Lift the open left hand by :attr:`lift_height` from what it has let go of.
        """
        tip = self.robot.tip_pose(arm=self.holding_arm)[:3, 3]
        self.move_hand_to(point=tip + np.array([0.0, 0.0, self.lift_height]))

    def let_go(self) -> None:
        """
        Let the piece the left hand holds move freely, and open the hand.
        """
        arm = self.holding_arm
        self.fruit.release(
            pieces=[self.fruit.piece_named(body_name=arm.held.body_name)]
        )
        self.show_changes()
        arm.held = None
        self.turn_gripper(closure=0.0)

    def park_holding_arm(self) -> None:
        """
        Close the left gripper as for pressing and bring the left arm back to where it
        is parked.
        """
        self.turn_gripper(closure=self.pressing_knuckle_closure)
        self.plan_and_move_arm(
            arm=self.holding_arm, joint_positions=self.holding_arm_park
        )

    # %% planned arm motions

    def planner_arm(self, *, arm: LedArm) -> Arm:
        """
        :param arm: One of Tracy's led arms.
        :return: The same arm of the planner's Tracy.
        """
        tracy = self.planner.robot
        return tracy.right_arm if arm is self.knife_arm else tracy.left_arm

    def move_tip_to(
        self,
        *,
        arm: LedArm,
        tip_pose: np.ndarray,
        posture: np.ndarray | None = None,
    ) -> None:
        """
        Plan and make an arm's motion from where it is that brings its tip into a pose,
        through joint positions reaching it, carrying what it holds.

        :param arm: One of Tracy's led arms.
        :param tip_pose: The pose, in the scene, as a 4x4 homogeneous transformation.
        :param posture: Joint positions the arm's goal is found nearest to, from its
            root to its tip; None for where the arm is.
        :raises PoseOutOfReach: If the arm cannot reach the pose.
        """
        self.plan_and_move_arm(
            arm=arm,
            joint_positions=arm.kinematics.joint_positions_reaching(
                tip_pose=self.in_tracys_world(transformation=tip_pose),
                start=arm.joint_positions if posture is None else posture,
            ),
        )

    def plan_and_move_arm(self, *, arm: LedArm, joint_positions: np.ndarray) -> None:
        """
        Plan and make an arm's motion from where it is into joint positions, clear of
        Tracy, its table and the boxes round the work, carrying what it holds.

        :param arm: One of Tracy's led arms.
        :param joint_positions: The positions, from the arm's root to its tip.
        """
        self.sync_planner()
        self.follow(
            arm=arm,
            trajectory=self.planner.move_to_joint_positions(
                arm=self.planner_arm(arm=arm),
                joint_positions=joint_positions,
                touched=self.touchable_boxes(),
            ),
        )

    # %% moving the knife

    def move_knife_to(self, *, blade_pose: BladePose) -> None:
        """
        Plan and make the right arm's motion from where it is that brings the knife's
        blade into a pose, the arm in the posture nearest :attr:`arm_start`.

        :param blade_pose: The pose, in the scene.
        :raises PoseOutOfReach: If the arm cannot hold the knife there.
        """
        self.move_tip_to(
            arm=self.knife_arm,
            tip_pose=blade_pose.transformation() @ self.knife_arm.held.tip_in_body,
            posture=np.array(self.arm_start),
        )

    def bring_knife_back(self) -> None:
        """
        Plan and make the right arm's motion back to :attr:`arm_start`, its shoulder
        turned by :attr:`knife_rest_shoulder_turn`.
        """
        rest = np.array(self.arm_start)
        rest[0] += self.knife_rest_shoulder_turn
        self.plan_and_move_arm(arm=self.knife_arm, joint_positions=rest)


# %% Tracy's left hand touching the avocado


@dataclass(kw_only=True)
class LeftHandTouchDemonstration(TracyDemonstration, ABC):
    """
    A demonstration in which the links of Tracy's left gripper collide with the avocado
    and press it, and Tracy feels how hard.
    """

    def touching_links(self, *, robot: Tracy) -> frozenset[KinematicStructureEntity]:
        """
        :return: The links of Tracy's left gripper; see
            :meth:`TracyDemonstration.touching_links`.
        """
        return frozenset(robot.left_arm.end_effector.bodies)

    def touching_link_forces(self) -> dict[str, float]:
        """
        :return: The force each of Tracy's touching links presses the pieces of the
            avocado with, in newtons, by the link's name; links pressing nothing left
            out.
        """
        links = {link.name.name for link in self.robot.touching_links}
        pieces = {piece.body_name for piece in self.fruit.pieces}
        forces: dict[str, float] = {}
        for patch in self.simulation.contact_patches(ignored_bodies=frozenset()):
            pressing = patch.body_names & links
            if len(pressing) != 1 or not patch.body_names & pieces:
                continue
            (name,) = pressing
            forces[name] = forces.get(name, 0.0) + patch.force
        return forces
