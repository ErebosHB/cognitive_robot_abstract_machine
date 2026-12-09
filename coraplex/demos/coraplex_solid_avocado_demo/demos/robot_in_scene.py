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
            tip; the positions found are the ones nearest to them the steps lead to.
        :return: Positions of the arm's joints within their limits that bring the tip
            within :attr:`tolerance` of the pose.
        :raises PoseOutOfReach: If :attr:`step_limit` steps do not bring it there.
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
        raise PoseOutOfReach(
            frame_name=self.tip.name.name,
            position_error=float(np.linalg.norm(error[:3])),
            orientation_error=float(np.linalg.norm(error[3:])),
        )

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
class RobotInScene:
    """
    A robot standing in a demonstration's scene and touching nothing: the links its arm
    moves are tools led by hand, its other links shapes fixed in the world.
    """

    robot: AbstractRobot
    """
    The robot, its joints where it starts.
    """

    kinematics: ArmKinematics
    """
    The kinematics of the arm that moves.
    """

    placement: np.ndarray
    """
    Where the robot's world lies in the scene, as a 4x4 homogeneous transformation.
    """

    joint_positions: np.ndarray = field(init=False)
    """
    Where the arm's joints are, from its root to its tip.
    """

    moved_bodies: list[Body] = field(init=False)
    """
    The links the arm moves that can be seen.
    """

    gripper_bodies: set[KinematicStructureEntity] = field(init=False)
    """
    The links of the robot's grippers.
    """

    def __post_init__(self) -> None:
        """
        Read where the arm starts, which links it moves and which links make up the
        grippers.
        """
        world = self.kinematics.world
        self.joint_positions = np.array(
            [
                connection.position
                for connection in self.kinematics.arm.active_connections
            ]
        )
        moved = set(
            world.get_kinematic_structure_entities_of_branch(
                root=self.kinematics.arm.active_connections[0].child
            )
        )
        self.moved_bodies = [
            body for body in world.bodies if body in moved and body.visual.shapes
        ]
        self.gripper_bodies = {
            entity
            for gripper in self.robot.all_end_effectors
            for entity in world.get_kinematic_structure_entities_of_branch(
                root=gripper.root
            )
        }

    def fixed_shapes(self) -> list[StudioMesh]:
        """
        :return: The shapes of the links the arm does not move, in the scene.
        """
        world = self.kinematics.world
        return [
            mesh
            for body in world.bodies
            if body not in self.moved_bodies
            for mesh in self.link_meshes(
                body=body,
                placement=self.placement
                @ world.compute_forward_kinematics_np(root=world.root, tip=body),
            )
        ]

    def led_tools(self) -> list[LedTool]:
        """
        :return: The links the arm moves, each a tool led by hand where the arm has it.
        """
        tools = []
        for body, pose in zip(
            self.moved_bodies, self.link_poses(bodies=self.moved_bodies)
        ):
            tools.append(
                LedTool(
                    name=body.name.name,
                    position=tuple(pose.position),
                    quaternion=tuple(pose.quaternion),
                    shapes=self.link_meshes(body=body, placement=np.eye(4)),
                )
            )
        return tools

    def link_meshes(self, *, body: Body, placement: np.ndarray) -> list[StudioMesh]:
        """
        :param body: A link of the robot.
        :param placement: The 4x4 homogeneous transformation from the link's frame
            into the frame its meshes are to be given in.
        :return: The meshes the link is seen as, touching nothing.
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
                    collides=False,
                )
            )
        return meshes

    def link_pose(self, *, body: Body) -> BodyPose:
        """
        :param body: A link the arm moves.
        :return: Where it is in the scene.
        """
        return self.link_poses(bodies=[body])[0]

    def link_poses(self, *, bodies: list[Body]) -> list[BodyPose]:
        """
        :param bodies: Links the arm moves.
        :return: Where each is in the scene, in the same order.
        """
        return BodyPose.from_transformations(
            transformations=np.stack(
                [
                    self.placement
                    @ self.kinematics.frame_pose(
                        frame=body, joint_positions=self.joint_positions
                    )
                    for body in bodies
                ]
            )
        )

    def tip_pose(self) -> np.ndarray:
        """
        :return: Where the arm's tip is in the scene, as a 4x4 homogeneous
            transformation.
        """
        return self.placement @ self.kinematics.frame_pose(
            frame=self.kinematics.tip, joint_positions=self.joint_positions
        )

    def reach(self, *, simulation: FruitSimulation, tip_pose: np.ndarray) -> None:
        """
        Turn the arm's joints from where they are so its tip reaches a pose, and move
        the links it moves there in the simulation.

        :param simulation: The simulation leading the links.
        :param tip_pose: The pose in the scene, as a 4x4 homogeneous transformation.
        :raises PoseOutOfReach: If the arm cannot bring its tip there.
        """
        joint_positions = self.kinematics.joint_positions_reaching(
            tip_pose=np.linalg.inv(self.placement) @ tip_pose,
            start=self.joint_positions,
        )
        if np.array_equal(joint_positions, self.joint_positions):
            return
        self.joint_positions = joint_positions
        for body, pose in zip(
            self.moved_bodies, self.link_poses(bodies=self.moved_bodies)
        ):
            simulation.move_led_body(
                body_name=body.name.name,
                position=pose.position,
                quaternion=pose.quaternion,
            )
