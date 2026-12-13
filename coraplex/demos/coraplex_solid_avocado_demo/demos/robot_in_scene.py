"""
A robot standing in a demonstration's scene and touching nothing: the kinematics of the
arm that leads a tool, and the robot's links as the scene's fixed shapes and led tools.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from fruit.cutting import BodyPose
from fruit.simulation import FruitSimulation
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix3Dimensional,
)
from krrood.symbolic_math.symbolic_math import (
    CompiledFunction,
    FloatVariable,
    VariableParameters,
)
from scipy.spatial.transform import Rotation
from semantic_digital_twin.robots.robot_parts import AbstractRobot, Arm
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.world_entity import (
    Body,
    KinematicStructureEntity,
)

from demos.exceptions import PoseOutOfReach
from demos.studio import LedTool, StudioMaterial, StudioMesh

# %% the arm's kinematics


@dataclass(kw_only=True)
class ArmKinematics:
    """
    Where the frames an arm moves lie for positions of the arm's joints, and which
    positions bring a frame at the arm's end to a pose.

    The robot's other joints stay where they were when the kinematics were made.
    """

    world: World
    """
    The robot's world.
    """

    arm: Arm
    """
    The arm.
    """

    tip: KinematicStructureEntity
    """
    The frame the arm brings to a pose, such as its gripper's tool frame.
    """

    damping: float = 1e-4
    """
    How much a step towards a pose is held back where the arm is near a singular
    position, in squared metres.
    """

    tolerance: float = 1e-6
    """
    How far the tip may stay from a pose, as the length of its distance in metres and
    its turn in radians taken together.
    """

    waypoint_turn: float = 0.25
    """
    The most the tip turns between two poses on its way to a pose it is to reach, in
    radians.
    """

    waypoint_distance: float = 0.05
    """
    The farthest the tip moves between two poses on its way to a pose it is to reach, in
    metres.
    """

    step_limit: int = 50
    """
    How many steps the arm takes towards a pose at most.
    """

    pose_functions: dict[KinematicStructureEntity, CompiledFunction] = field(
        init=False, default_factory=dict
    )
    """
    The pose in the world of each frame asked for so far, as a function of the arm's
    joint positions, by the frame.
    """

    tip_derivative: CompiledFunction = field(init=False)
    """
    The derivative of the tip's pose in the world by each of the arm's joint positions,
    as a function of them.
    """

    lower_limits: np.ndarray = field(init=False)
    """
    The lowest position of each of the arm's joints, from its root to its tip.
    """

    upper_limits: np.ndarray = field(init=False)
    """
    The highest position of each of the arm's joints, from its root to its tip.
    """

    def __post_init__(self) -> None:
        """
        Compile the derivative of the tip's pose and read the joints' limits.
        """
        self.tip_derivative = (
            self.held_pose_expression(frame=self.tip)
            .jacobian(variables=self.joint_variables)
            .compile(parameters=VariableParameters.from_lists(self.joint_variables))
        )
        limits = [connection.dof.limits for connection in self.arm.active_connections]
        self.lower_limits = np.array(
            [
                -np.inf if limit.lower.position is None else limit.lower.position
                for limit in limits
            ]
        )
        self.upper_limits = np.array(
            [
                np.inf if limit.upper.position is None else limit.upper.position
                for limit in limits
            ]
        )

    @property
    def joint_variables(self) -> list[FloatVariable]:
        """
        The variables of the arm's joint positions, from its root to its tip.
        """
        return [
            connection.raw_dof.variables.position
            for connection in self.arm.active_connections
        ]

    def held_pose_expression(
        self, *, frame: KinematicStructureEntity
    ) -> HomogeneousTransformationMatrix3Dimensional:
        """
        :param frame: A frame of the robot.
        :return: Its pose in the world, with every joint but the arm's held where it
            is now.
        """
        pose = self.world.compose_forward_kinematics_expression(
            root=self.world.root, tip=frame
        )
        moved = set(self.joint_variables)
        held = [variable for variable in pose.free_variables() if variable not in moved]
        return pose.substitute(
            old_variables=held, new_variables=[variable.resolve() for variable in held]
        )

    def frame_pose(
        self, *, frame: KinematicStructureEntity, joint_positions: np.ndarray
    ) -> np.ndarray:
        """
        :param frame: A frame of the robot.
        :param joint_positions: Positions of the arm's joints, from its root to its tip.
        :return: The frame's pose in the world, as a 4x4 homogeneous transformation.
        """
        if frame not in self.pose_functions:
            self.pose_functions[frame] = self.held_pose_expression(frame=frame).compile(
                parameters=VariableParameters.from_lists(self.joint_variables)
            )
        return np.array(self.pose_functions[frame](joint_positions))

    def joint_positions_reaching(
        self, *, tip_pose: np.ndarray, start: np.ndarray
    ) -> np.ndarray:
        """
        :param tip_pose: The pose the tip is to reach in the world, as a 4x4 homogeneous
            transformation.
        :param start: Positions of the arm's joints to start from, from its root to its
            tip; the positions found are the ones the arm reaches by bringing the tip
            straight from where they put it to the pose, turning it evenly.
        :return: Positions of the arm's joints within their limits that bring the tip
            within :attr:`tolerance` of the pose.
        :raises PoseOutOfReach: If the arm cannot follow the tip there.
        """
        joint_positions = np.array(start, dtype=float)
        for waypoint in self.waypoints(tip_pose=tip_pose, start=start):
            joint_positions = self.joint_positions_near(
                tip_pose=waypoint, start=joint_positions
            )
        return joint_positions

    def reachable_joint_positions(
        self, *, tip_pose: np.ndarray, start: np.ndarray
    ) -> np.ndarray | None:
        """
        :param tip_pose: A pose of the tip in the world, as a 4x4 homogeneous
            transformation.
        :param start: Positions of the arm's joints to start from, from its root to its
            tip.
        :return: The positions :meth:`joint_positions_reaching` finds; None where the
            arm cannot follow the tip there.
        """
        joint_positions = np.array(start, dtype=float)
        for waypoint in self.waypoints(tip_pose=tip_pose, start=start):
            joint_positions = self.joint_positions_towards(
                tip_pose=waypoint, start=joint_positions
            )
            error = self.pose_error(tip_pose=waypoint, joint_positions=joint_positions)
            if np.linalg.norm(error) > self.tolerance:
                return None
        return joint_positions

    def waypoints(self, *, tip_pose: np.ndarray, start: np.ndarray) -> list[np.ndarray]:
        """
        :param tip_pose: A pose of the tip in the world, as a 4x4 homogeneous
            transformation.
        :param start: Positions of the arm's joints, from its root to its tip.
        :return: The poses the tip passes going straight from where the positions put
            it to the pose, turning evenly, no farther apart than
            :attr:`waypoint_distance` and :attr:`waypoint_turn`; the pose itself last.
        """
        begin = self.frame_pose(frame=self.tip, joint_positions=start)
        turn = Rotation.from_matrix(tip_pose[:3, :3] @ begin[:3, :3].T).as_rotvec()
        shift = tip_pose[:3, 3] - begin[:3, 3]
        waypoint_count = max(
            1,
            int(
                np.ceil(
                    max(
                        np.linalg.norm(turn) / self.waypoint_turn,
                        np.linalg.norm(shift) / self.waypoint_distance,
                    )
                )
            ),
        )
        waypoints = []
        for index in range(1, waypoint_count):
            fraction = index / waypoint_count
            waypoint = np.eye(4)
            waypoint[:3, :3] = (
                Rotation.from_rotvec(fraction * turn).as_matrix() @ begin[:3, :3]
            )
            waypoint[:3, 3] = begin[:3, 3] + fraction * shift
            waypoints.append(waypoint)
        return [*waypoints, tip_pose]

    def unwind(self, *, joint_positions: np.ndarray) -> np.ndarray:
        """
        :param joint_positions: Positions of the arm's joints, from its root to its tip.
        :return: The same positions, each turned by whole turns as near to zero as its
            joint's limits allow, so the tip is where they put it.
        """
        turned = joint_positions - 2 * np.pi * np.round(joint_positions / (2 * np.pi))
        inside = (turned >= self.lower_limits) & (turned <= self.upper_limits)
        return np.where(inside, turned, joint_positions)

    def joint_positions_near(
        self, *, tip_pose: np.ndarray, start: np.ndarray
    ) -> np.ndarray:
        """
        :param tip_pose: A pose of the tip in the world, as a 4x4 homogeneous
            transformation.
        :param start: Positions of the arm's joints, from its root to its tip.
        :return: The positions of :meth:`joint_positions_towards`, which bring the tip
            within :attr:`tolerance` of the pose.
        :raises PoseOutOfReach: If they do not bring it there.
        """
        joint_positions = self.joint_positions_towards(tip_pose=tip_pose, start=start)
        error = self.pose_error(tip_pose=tip_pose, joint_positions=joint_positions)
        if np.linalg.norm(error) <= self.tolerance:
            return joint_positions
        raise PoseOutOfReach(
            frame_name=self.tip.name.name,
            position_error=float(np.linalg.norm(error[:3])),
            orientation_error=float(np.linalg.norm(error[3:])),
        )

    def joint_positions_towards(
        self, *, tip_pose: np.ndarray, start: np.ndarray
    ) -> np.ndarray:
        """
        :param tip_pose: A pose of the tip in the world, as a 4x4 homogeneous
            transformation.
        :param start: Positions of the arm's joints, from its root to its tip.
        :return: The positions within their joint limits nearest to *start* that damped
            least-squares steps lead to, once they bring the tip within
            :attr:`tolerance` of the pose or after :attr:`step_limit` steps.
        """
        joint_positions = np.array(start, dtype=float)
        for _ in range(self.step_limit):
            error = self.pose_error(tip_pose=tip_pose, joint_positions=joint_positions)
            if np.linalg.norm(error) <= self.tolerance:
                return joint_positions
            velocity = self.tip_velocity(joint_positions=joint_positions)
            step = velocity.T @ np.linalg.solve(
                velocity @ velocity.T + self.damping * np.eye(6), error
            )
            joint_positions = np.clip(
                joint_positions + step, self.lower_limits, self.upper_limits
            )
        return joint_positions

    def pose_error(
        self, *, tip_pose: np.ndarray, joint_positions: np.ndarray
    ) -> np.ndarray:
        """
        :param tip_pose: A pose of the tip in the world, as a 4x4 homogeneous
            transformation.
        :param joint_positions: Positions of the arm's joints, from its root to its tip.
        :return: How far the tip is from the pose, in metres along the world's axes,
            then how far it is turned from it, as a rotation vector in radians.
        """
        pose = self.frame_pose(frame=self.tip, joint_positions=joint_positions)
        turn = Rotation.from_matrix(tip_pose[:3, :3] @ pose[:3, :3].T).as_rotvec()
        return np.concatenate([tip_pose[:3, 3] - pose[:3, 3], turn])

    def tip_velocity(self, *, joint_positions: np.ndarray) -> np.ndarray:
        """
        :param joint_positions: Positions of the arm's joints, from its root to its tip.
        :return: The 6xN matrix of how fast the tip moves along the world's axes and
            turns about them for each joint turning at one radian a second.
        """
        pose = self.frame_pose(frame=self.tip, joint_positions=joint_positions)
        # The derivative of the 4x4 pose comes flattened column by column.
        derivative = np.asarray(self.tip_derivative(joint_positions)).reshape(
            4, 4, -1, order="F"
        )
        turning = np.einsum("ijk,lj->ilk", derivative[:3, :3], pose[:3, :3])
        return np.vstack(
            [derivative[:3, 3], turning[2, 1], turning[0, 2], turning[1, 0]]
        )


# %% the robot in the scene


@dataclass(kw_only=True)
class HeldBody:
    """
    A body of the scene a hand holds, which the hand follows wherever the body is led.
    """

    body_name: str
    """
    The name of the body.
    """

    tip_in_body: np.ndarray
    """
    The pose of the arm's tip in the frame of the body, as a 4x4 homogeneous
    transformation.
    """


@dataclass(kw_only=True)
class LedArm:
    """
    An arm of a robot in a scene, whose links the scene leads where the arm's joints put
    them.
    """

    kinematics: ArmKinematics
    """
    The arm's kinematics.
    """

    held: HeldBody | None = None
    """
    The body the arm's hand holds and follows; None while it holds nothing it follows.
    """

    carried: list[HeldBody] = field(default_factory=list)
    """
    The bodies what the hand holds has picked up, led with the hand but never followed.
    """

    joint_positions: np.ndarray = field(init=False)
    """
    Where the arm's joints are, from its root to its tip.
    """

    moved_bodies: list[Body] = field(init=False)
    """
    The links the arm moves that can be seen.
    """

    def __post_init__(self) -> None:
        """
        Read where the arm starts and which links it moves.
        """
        world = self.kinematics.world
        connections = self.kinematics.arm.active_connections
        self.joint_positions = np.array(
            [connection.position for connection in connections]
        )
        moved = set(
            world.get_kinematic_structure_entities_of_branch(root=connections[0].child)
        )
        self.moved_bodies = [
            body for body in world.bodies if body in moved and body.visual.shapes
        ]


@dataclass(kw_only=True)
class RobotInScene:
    """
    A robot standing in a demonstration's scene and touching nothing: the links its led
    arms move are tools led by hand, its other links shapes fixed in the world.
    """

    robot: AbstractRobot
    """
    The robot, its joints where it starts.
    """

    world: World
    """
    The robot's world.
    """

    arms: list[LedArm]
    """
    The arms that move.
    """

    placement: np.ndarray
    """
    Where the robot's world lies in the scene, as a 4x4 homogeneous transformation.
    """

    touching_links: frozenset[KinematicStructureEntity] = frozenset()
    """
    The links whose meshes touch what they meet in the scene; every other link touches
    nothing.
    """

    gripper_bodies: set[KinematicStructureEntity] = field(init=False)
    """
    The links of the robot's grippers.
    """

    def __post_init__(self) -> None:
        """
        Read which links make up the grippers.
        """
        world = self.world
        self.gripper_bodies = {
            entity
            for gripper in self.robot.all_end_effectors
            for entity in world.get_kinematic_structure_entities_of_branch(
                root=gripper.root
            )
        }

    def fixed_shapes(self) -> list[StudioMesh]:
        """
        :return: The shapes of the links no led arm moves, in the scene.
        """
        world = self.world
        moved = {body for arm in self.arms for body in arm.moved_bodies}
        return [
            mesh
            for body in world.bodies
            if body not in moved
            for mesh in self.link_meshes(
                body=body,
                placement=self.placement
                @ world.compute_forward_kinematics_np(root=world.root, tip=body),
                touches_fruit=False,
            )
        ]

    def led_tools(self) -> list[LedTool]:
        """
        :return: The links the led arms move, each a tool led by hand where its arm has
            it.
        """
        return [
            LedTool(
                name=body.name.name,
                position=tuple(pose.position),
                quaternion=tuple(pose.quaternion),
                shapes=self.link_meshes(
                    body=body, placement=np.eye(4), touches_fruit=True
                ),
            )
            for arm in self.arms
            for body, pose in zip(
                arm.moved_bodies, self.link_poses(arm=arm, bodies=arm.moved_bodies)
            )
        ]

    def link_meshes(
        self, *, body: Body, placement: np.ndarray, touches_fruit: bool
    ) -> list[StudioMesh]:
        """
        :param body: A link of the robot.
        :param placement: The 4x4 homogeneous transformation from the link's frame
            into the frame its meshes are to be given in.
        :param touches_fruit: Whether the meshes of a link that is not one of
            :attr:`touching_links` touch the avocado's pieces, as a tool's do.
        :return: The meshes the link is seen as, touching what they meet if it is one
            of :attr:`touching_links`.
        """
        material = (
            StudioMaterial.GRIPPER
            if body in self.gripper_bodies
            else StudioMaterial.ROBOT
        )
        meshes = []
        for number, shape in enumerate(body.visual.shapes):
            surface = shape.mesh_in_frame(target_frame=body)
            surface.apply_transform(placement)
            meshes.append(
                StudioMesh(
                    name=f"{body.name.name}_{number}",
                    surface=surface,
                    material=material,
                    collides=body in self.touching_links,
                    touches_fruit=touches_fruit,
                )
            )
        return meshes

    def link_poses(self, *, arm: LedArm, bodies: list[Body]) -> list[BodyPose]:
        """
        :param arm: A led arm.
        :param bodies: Links the arm moves.
        :return: Where each is in the scene, in the same order, a gripper's links where
            its knuckles are now.
        """
        kinematics = arm.kinematics
        tip = kinematics.frame_pose(
            frame=kinematics.tip, joint_positions=arm.joint_positions
        )
        return BodyPose.from_transformations(
            transformations=np.stack(
                [
                    self.placement
                    @ (
                        tip
                        @ self.world.compute_forward_kinematics_np(
                            root=kinematics.tip, tip=body
                        )
                        if body in self.gripper_bodies
                        else kinematics.frame_pose(
                            frame=body, joint_positions=arm.joint_positions
                        )
                    )
                    for body in bodies
                ]
            )
        )

    def tip_pose(self, *, arm: LedArm) -> np.ndarray:
        """
        :param arm: A led arm.
        :return: Where the arm's tip is in the scene, as a 4x4 homogeneous
            transformation.
        """
        return self.placement @ arm.kinematics.frame_pose(
            frame=arm.kinematics.tip, joint_positions=arm.joint_positions
        )

    def reach(
        self, *, arm: LedArm, simulation: FruitSimulation, tip_pose: np.ndarray
    ) -> None:
        """
        Turn an arm's joints from where they are so its tip reaches a pose, and move the
        links it moves there in the simulation.

        :param arm: The led arm.
        :param simulation: The simulation leading the links.
        :param tip_pose: The pose in the scene, as a 4x4 homogeneous transformation.
        :raises PoseOutOfReach: If the arm cannot bring its tip there.
        """
        self.move_arm(
            arm=arm,
            simulation=simulation,
            joint_positions=arm.kinematics.joint_positions_reaching(
                tip_pose=np.linalg.inv(self.placement) @ tip_pose,
                start=arm.joint_positions,
            ),
        )

    def move_arm(
        self, *, arm: LedArm, simulation: FruitSimulation, joint_positions: np.ndarray
    ) -> None:
        """
        Put an arm's joints in positions and move the links it moves there in the
        simulation.

        :param arm: The led arm.
        :param simulation: The simulation leading the links.
        :param joint_positions: The positions, from the arm's root to its tip.
        """
        if np.array_equal(joint_positions, arm.joint_positions):
            return
        arm.joint_positions = np.array(joint_positions, dtype=float)
        self.lead_links(arm=arm, simulation=simulation)

    def close_gripper(
        self, *, arm: LedArm, closure: float, simulation: FruitSimulation
    ) -> None:
        """
        Turn the knuckles of an arm's gripper to a position and move its fingers there
        in the simulation.

        :param arm: The led arm.
        :param simulation: The simulation leading the links.
        :param closure: The knuckles' position, in radians; 0 opens the gripper wide.
        """
        arm.kinematics.arm.end_effector.knuckle_joint.position = closure
        self.lead_links(arm=arm, simulation=simulation)

    def lead_links(self, *, arm: LedArm, simulation: FruitSimulation) -> None:
        """
        Move the links an arm moves to where its joints and its gripper's knuckles put
        them, in the simulation.

        :param arm: The led arm.
        :param simulation: The simulation leading the links.
        """
        for body, pose in zip(
            arm.moved_bodies, self.link_poses(arm=arm, bodies=arm.moved_bodies)
        ):
            simulation.move_led_body(
                body_name=body.name.name,
                position=pose.position,
                quaternion=pose.quaternion,
            )

    def follow_held_bodies(self, *, simulation: FruitSimulation) -> None:
        """
        Turn each arm whose hand holds a body so the hand holds it where it is, and lead
        the bodies the hand carries along with it.

        :param simulation: The simulation leading the bodies.
        :raises PoseOutOfReach: If an arm cannot reach the body it holds.
        """
        for arm in self.arms:
            if arm.held is None:
                continue
            body = simulation.led_body_pose(body_name=arm.held.body_name)
            self.reach(
                arm=arm,
                simulation=simulation,
                tip_pose=body.transformation() @ arm.held.tip_in_body,
            )
            self.lead_bodies(arm=arm, simulation=simulation, bodies=arm.carried)

    def lead_held_body(self, *, arm: LedArm, simulation: FruitSimulation) -> None:
        """
        Lead the body an arm's hand holds, and the bodies it carries, to where the hand
        is.

        :param arm: A led arm holding a body.
        :param simulation: The simulation leading the bodies.
        """
        self.lead_bodies(
            arm=arm, simulation=simulation, bodies=[arm.held, *arm.carried]
        )

    def lead_bodies(
        self, *, arm: LedArm, simulation: FruitSimulation, bodies: list[HeldBody]
    ) -> None:
        """
        Lead bodies to where an arm's hand holds them.

        :param arm: The led arm.
        :param simulation: The simulation leading the bodies.
        :param bodies: The bodies, each with where the hand holds it.
        """
        tip = self.tip_pose(arm=arm)
        for held in bodies:
            body = BodyPose.from_transformation(
                transformation=tip @ np.linalg.inv(held.tip_in_body)
            )
            simulation.move_led_body(
                body_name=held.body_name,
                position=body.position,
                quaternion=body.quaternion,
            )
