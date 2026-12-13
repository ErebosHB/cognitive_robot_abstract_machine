"""
Motions of a robot's arms that keep clear of the robot itself and of what stands around
it, planned with giskardpy in a world of the robot, before a demonstration plays them.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from cramph.context import StatechartContext
from cramph.executor import StatechartExecutor, TickingExecutorExtension
from cramph.statechart import Statechart
from giskardpy.motion_control import MotionControl
from giskardpy.motion_statechart.graph_node import EndMotion, Task
from giskardpy.motion_statechart.monitors.monitors import LocalMinimumReached
from giskardpy.motion_statechart.tasks.cartesian_tasks import CartesianPose
from giskardpy.motion_statechart.tasks.collision_avoidance import (
    ExternalCollisionAvoidance,
    SelfCollisionAvoidance,
    UpdateTemporaryCollisionRules,
)
from giskardpy.motion_statechart.tasks.joint_tasks import JointPositionList
from giskardpy.motion_statechart.weights import DefaultWeights
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix3Dimensional,
)
from semantic_digital_twin.collision_checking.collision_detector import ClosestPoints
from semantic_digital_twin.collision_checking.collision_matrix import (
    CollisionCheck,
    CollisionMatrix,
)
from semantic_digital_twin.collision_checking.collision_rules import (
    AllowCollisionBetweenGroups,
    AvoidCollisionBetweenGroups,
    CollisionRule,
)
from semantic_digital_twin.datastructures.joint_state import JointState
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.robots.robot_parts import AbstractRobot, Arm
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connections import (
    Connection6DoF,
    FixedConnection,
)
from semantic_digital_twin.world_description.geometry import Box, Scale, Shape
from semantic_digital_twin.world_description.kinematic_chain import KinematicChain
from semantic_digital_twin.world_description.shape_collection import ShapeCollection
from semantic_digital_twin.world_description.world_entity import (
    Body,
    KinematicStructureEntity,
)

from demos.exceptions import ArmReachesIntoObstacle

# %% a planned motion


@dataclass(kw_only=True)
class JointTrajectory:
    """
    The positions an arm's joints pass through over a motion, one row for each tick of
    the motion's controller.
    """

    times: np.ndarray
    """
    The time of each tick since the motion began, rising, in seconds.
    """

    positions: np.ndarray
    """
    The positions of the arm's joints at each tick, from its root to its tip, one row
    for each entry of :attr:`times`.
    """

    @property
    def duration(self) -> float:
        """
        How long the motion takes, in seconds.
        """
        return float(self.times[-1] - self.times[0])

    def positions_at(self, *, time: float) -> np.ndarray:
        """
        :param time: Time since the motion began, in seconds.
        :return: The joints' positions then, on the straight line between the ticks
            around it; the first or last positions before or after the motion.
        """
        return np.array(
            [
                np.interp(time, self.times - self.times[0], column)
                for column in self.positions.T
            ]
        )

    def reversed(self) -> JointTrajectory:
        """
        :return: The same motion played backwards.
        """
        return JointTrajectory(
            times=self.times[-1] - self.times[::-1], positions=self.positions[::-1]
        )


@dataclass(kw_only=True)
class JointTrajectoryRecorder(TickingExecutorExtension):
    """
    Keeps the positions of an arm's joints at the start of a motion and after each tick.
    """

    arm: Arm
    """
    The arm whose joints are kept.
    """

    times: list[float] = field(default_factory=list)
    """
    The time of each entry of :attr:`positions` since the motion began, in seconds.
    """

    positions: list[np.ndarray] = field(default_factory=list)
    """
    The positions of the arm's joints, from its root to its tip, as kept.
    """

    def after_compile(self, *, executor: StatechartExecutor) -> None:
        """
        Keep where the arm's joints start; see
        :meth:`TickingExecutorExtension.after_compile`.
        """
        self.keep_positions(time=0.0)

    def after_tick(self, *, executor: StatechartExecutor) -> None:
        """
        Keep where the tick left the arm's joints; see
        :meth:`TickingExecutorExtension.after_tick`.
        """
        self.keep_positions(time=executor.time)

    def keep_positions(self, *, time: float) -> None:
        """
        Keep the positions the arm's joints have now.

        :param time: The time since the motion began, in seconds.
        """
        self.times.append(time)
        self.positions.append(
            np.array(
                [connection.position for connection in self.arm.active_connections]
            )
        )

    def trajectory(self) -> JointTrajectory:
        """
        :return: The positions kept so far, as a trajectory.
        """
        return JointTrajectory(
            times=np.array(self.times), positions=np.array(self.positions)
        )


# %% the planner


@dataclass(kw_only=True)
class MotionPlanner:
    """
    Plans one arm of a robot at a time while its other arms keep still: each motion
    moves the robot in :attr:`world` and keeps it clear of itself and of the world's
    other bodies, except those the motion may touch.
    """

    world: World
    """
    The world holding the robot, which the planned motions move it in.
    """

    arm_clearance: float = 0.02
    """
    The least distance between two arms of the robot a planned motion keeps, in metres.
    """

    arm_buffer: float = 0.05
    """
    How far beyond :attr:`arm_clearance` an arm starts to keep away from another, in
    metres.
    """

    tick_limit: int = 4000
    """
    How many ticks of its controller a motion may take at most.
    """

    robot: AbstractRobot = field(init=False)
    """
    The robot in :attr:`world`.
    """

    arms: list[Arm] = field(init=False)
    """
    The robot's arms.
    """

    def __post_init__(self) -> None:
        """
        Find the robot and its arms in :attr:`world`.
        """
        (self.robot,) = self.world.get_semantic_annotations_by_type(
            semantic_annotation_type=AbstractRobot
        )
        self.arms = self.world.get_semantic_annotations_by_type(
            semantic_annotation_type=Arm
        )

    # %% the world

    def add_obstacle(
        self,
        *,
        name: str,
        parent: KinematicStructureEntity,
        parent_T_obstacle: np.ndarray,
        size: tuple[float, float, float],
    ) -> Body:
        """
        Add a box the robot's motions keep clear of, fixed to a frame.

        :param name: The name of the box's body.
        :param parent: The frame it is fixed to.
        :param parent_T_obstacle: The pose of the box's middle in that frame, as a 4x4
            homogeneous transformation.
        :param size: Its length, width and height, in metres.
        :return: The box's body, which touches but is never seen.
        """
        box = self.box_body(name=name, size=size)
        self.fix_body(body=box, parent=parent, parent_T_body=parent_T_obstacle)
        return box

    def fix_body(
        self,
        *,
        body: Body,
        parent: KinematicStructureEntity,
        parent_T_body: np.ndarray,
    ) -> None:
        """
        Add a body to :attr:`world`, fixed to a frame.

        :param body: The body, not yet in the world.
        :param parent: The frame it is fixed to.
        :param parent_T_body: The pose of the body in that frame, as a 4x4 homogeneous
            transformation.
        """
        with self.world.modify_world():
            self.world.add_connection(
                connection=FixedConnection(
                    parent=parent,
                    child=body,
                    parent_T_connection_expression=HomogeneousTransformationMatrix3Dimensional(
                        data=parent_T_body, reference_frame=parent
                    ),
                )
            )

    def add_movable_obstacle(
        self,
        *,
        name: str,
        world_T_obstacle: np.ndarray,
        size: tuple[float, float, float],
    ) -> Body:
        """
        Add a box the robot's motions keep clear of, which :meth:`move_obstacle` moves.

        :param name: The name of the box's body.
        :param world_T_obstacle: The pose of the box's middle in the world, as a 4x4
            homogeneous transformation.
        :param size: Its length, width and height, in metres.
        :return: The box's body, which touches but is never seen.
        """
        box = self.box_body(name=name, size=size)
        self.add_movable_body(body=box)
        self.move_obstacle(obstacle=box, world_T_obstacle=world_T_obstacle)
        return box

    def add_movable_body(self, *, body: Body) -> None:
        """
        Add a body the robot's motions keep clear of, which :meth:`move_obstacle` moves,
        at the world's origin.

        :param body: The body, not yet in the world.
        """
        with self.world.modify_world():
            self.world.add_connection(
                connection=Connection6DoF.create_with_dofs(
                    parent=self.world.root, child=body, world=self.world
                )
            )

    def move_obstacle(self, *, obstacle: Body, world_T_obstacle: np.ndarray) -> None:
        """
        :param obstacle: A body added by :meth:`add_movable_obstacle` or
            :meth:`add_movable_body`.
        :param world_T_obstacle: The pose to move its frame to in the world, as a 4x4
            homogeneous transformation.
        """
        obstacle.parent_connection.origin = HomogeneousTransformationMatrix3Dimensional(
            data=world_T_obstacle, reference_frame=self.world.root
        )

    def remove_obstacle(self, *, obstacle: Body) -> None:
        """
        Take a body out of :attr:`world` and out of the collision checks the next motion
        starts with.

        :param obstacle: A body added by :meth:`add_movable_body` or
            :meth:`attach_to_hand`.
        """
        self.world.remove_branch_from_world(root=obstacle)
        self.world.collision_manager.update_collision_matrix()

    def box_body(self, *, name: str, size: tuple[float, float, float]) -> Body:
        """
        :param name: The name of the body.
        :param size: The box's length, width and height, in metres.
        :return: A body that is a box which touches but is never seen.
        """
        return Body(
            name=PrefixedName(name=name),
            collision=ShapeCollection(
                shapes=[Box(scale=Scale(x=size[0], y=size[1], z=size[2]))]
            ),
        )

    def attach_to_hand(
        self,
        *,
        arm: Arm,
        name: str,
        tool_T_held: np.ndarray,
        shapes: list[Shape],
    ) -> Body:
        """
        Add a body an arm's hand holds, such as a tool, which the hand may touch and
        every other body keeps clear of.

        :param arm: The arm.
        :param name: The name of the body.
        :param tool_T_held: The pose of the body in the frame of the hand's tool, as a
            4x4 homogeneous transformation.
        :param shapes: The shapes it touches with, in its own frame.
        :return: The body, which touches but is never seen.
        """
        end_effector = arm.end_effector
        held = Body(
            name=PrefixedName(name=name), collision=ShapeCollection(shapes=shapes)
        )
        self.fix_body(
            body=held, parent=end_effector.tool_frame, parent_T_body=tool_T_held
        )
        with self.world.modify_world():
            self.world.collision_manager.add_ignore_collision_rule(
                rule=AllowCollisionBetweenGroups(
                    body_group_a=[held],
                    body_group_b=list(end_effector.bodies_with_collision),
                )
            )
        return held

    def set_joint_positions(self, *, arm: Arm, joint_positions: np.ndarray) -> None:
        """
        :param arm: An arm of the robot.
        :param joint_positions: The positions to put its joints in, from its root to its
            tip.
        """
        with self.world.batch_state_changes():
            for connection, position in zip(arm.active_connections, joint_positions):
                connection.position = float(position)

    def arm_bodies(self, *, arm: Arm) -> list[Body]:
        """
        :param arm: An arm of the robot.
        :return: The bodies the arm moves that touch, including what its hand holds.
        """
        return [
            entity
            for entity in self.world.get_kinematic_structure_entities_of_branch(
                root=arm.active_connections[0].child
            )
            if isinstance(entity, Body) and entity.collision.shapes
        ]

    def touching_bodies(self, *, arm: Arm) -> list[Body]:
        """
        :param arm: An arm of the robot.
        :return: The bodies the arm touches its work with: what its hand holds, or the
            hand itself while it holds nothing.
        """
        end_effector = arm.end_effector
        held = [
            entity
            for entity in self.world.get_kinematic_structure_entities_of_branch(
                root=end_effector.tool_frame
            )
            if isinstance(entity, Body) and entity.collision.shapes
        ]
        return held or list(end_effector.bodies_with_collision)

    # %% keeping the arms clear

    def arm_clearance_checks(
        self, *, obstacles: list[Body], held_obstacles: list[Body]
    ) -> CollisionMatrix:
        """
        :param obstacles: Bodies of :attr:`world` the robot's arms are to keep out of.
        :param held_obstacles: Bodies of :attr:`world` what the robot's hands hold is to
            keep out of.
        :return: The checks whether a link of one of the robot's arms, short of what its
            hand holds, reaches into one of the obstacles, or what it holds into one of
            the held obstacles.
        """
        checks = set()
        for arm in self.arms:
            held = self.world.get_kinematic_structure_entities_of_branch(
                root=arm.end_effector.tool_frame
            )
            checks |= {
                CollisionCheck.create_and_validate(
                    body_a=link, body_b=obstacle, distance=0.0
                )
                for link in self.arm_bodies(arm=arm)
                for obstacle in (held_obstacles if link in held else obstacles)
            }
        return CollisionMatrix(collision_checks=checks)

    def contacts_reaching_in(self, *, checks: CollisionMatrix) -> list[ClosestPoints]:
        """
        :param checks: Checks between bodies of :attr:`world`, such as those of
            :meth:`arm_clearance_checks`.
        :return: The contacts where, as the robot stands in :attr:`world`, the two
            bodies of a check reach into each other.
        """
        return [
            contact
            for contact in self.world.collision_manager.collision_detector.check_collisions(
                collision_matrix=checks
            ).contacts
            if contact.distance < 0.0
        ]

    def bodies_reached_into(self, *, arm: Arm, bodies: list[Body]) -> list[Body]:
        """
        :param arm: An arm of the robot.
        :param bodies: Bodies of :attr:`world`.
        :return: Those of the bodies :meth:`touching_bodies` reach into, as the robot
            stands in :attr:`world`.
        """
        if not bodies:
            return []
        reached = {
            body
            for contact in self.contacts_reaching_in(
                checks=CollisionMatrix(
                    collision_checks={
                        CollisionCheck.create_and_validate(
                            body_a=touching, body_b=body, distance=0.0
                        )
                        for touching in self.touching_bodies(arm=arm)
                        for body in bodies
                    }
                )
            )
            for body in (contact.body_a, contact.body_b)
        }
        return [body for body in bodies if body in reached]

    def check_arms_clear(self, *, checks: CollisionMatrix) -> None:
        """
        :param checks: Checks of :meth:`arm_clearance_checks`.
        :raises ArmReachesIntoObstacle: If, where the robot stands in :attr:`world`, a
            link of one of its arms or what its hand holds reaches into one of the
            checks' obstacles.
        """
        reaching = self.contacts_reaching_in(checks=checks)
        if not reaching:
            return
        arm_links = {link for arm in self.arms for link in self.arm_bodies(arm=arm)}
        bodies = {
            body for contact in reaching for body in (contact.body_a, contact.body_b)
        }
        raise ArmReachesIntoObstacle(
            link_names=sorted(body.name.name for body in bodies & arm_links),
            obstacle_names=sorted(body.name.name for body in bodies - arm_links),
            depth=-min(contact.distance for contact in reaching),
        )

    # %% motions

    def move_to_pose(
        self,
        *,
        arm: Arm,
        pose: np.ndarray,
        touched: list[Body],
        touched_by_still_arms: tuple[Body, ...] = (),
    ) -> JointTrajectory:
        """
        :param arm: The arm to move.
        :param pose: The pose its hand's tool frame is to reach in the world, as a 4x4
            homogeneous transformation.
        :param touched: Bodies :meth:`touching_bodies` may touch on the way.
        :param touched_by_still_arms: Bodies :meth:`touching_bodies` of the arms kept
            still may touch, such as what their hands hold.
        :return: The motion, after which the robot stands where it ends.
        """
        root = self.world.root
        return self.plan(
            arm=arm,
            goals=[
                CartesianPose(
                    kinematic_chain=KinematicChain(
                        root=root, tip=arm.end_effector.tool_frame
                    ),
                    goal_pose=HomogeneousTransformationMatrix3Dimensional(
                        data=pose, reference_frame=root
                    ),
                )
            ],
            touched=touched,
            touched_by_still_arms=touched_by_still_arms,
        )

    def move_to_joint_positions(
        self,
        *,
        arm: Arm,
        joint_positions: np.ndarray,
        touched: list[Body],
        touched_by_still_arms: tuple[Body, ...] = (),
    ) -> JointTrajectory:
        """
        :param arm: The arm to move.
        :param joint_positions: The positions its joints are to reach, from its root to
            its tip.
        :param touched: Bodies :meth:`touching_bodies` may touch on the way.
        :param touched_by_still_arms: Bodies :meth:`touching_bodies` of the arms kept
            still may touch, such as what their hands hold.
        :return: The motion, after which the robot stands where it ends.
        """
        return self.plan(
            arm=arm,
            goals=[
                JointPositionList(
                    goal_state=JointState.from_mapping(
                        mapping=dict(
                            zip(arm.active_connections, map(float, joint_positions))
                        )
                    )
                )
            ],
            touched=touched,
            touched_by_still_arms=touched_by_still_arms,
        )

    def plan(
        self,
        *,
        arm: Arm,
        goals: list[Task],
        touched: list[Body],
        touched_by_still_arms: tuple[Body, ...] = (),
    ) -> JointTrajectory:
        """
        :param arm: The arm to move.
        :param goals: The tasks the motion fulfils.
        :param touched: Bodies :meth:`touching_bodies` may touch on the way.
        :param touched_by_still_arms: Bodies :meth:`touching_bodies` of the arms kept
            still may touch, such as what their hands hold.
        :return: The motion fulfilling the tasks as far as the robot gets without
            touching anything else, keeping its other arms still and at least
            :attr:`arm_clearance` from them, after which the robot stands where it ends
            and the motion's collision rules are out of force.
        """
        moved = self.arm_bodies(arm=arm)
        still = [other for other in self.arms if other != arm]
        rules: list[CollisionRule] = [
            AvoidCollisionBetweenGroups(
                buffer_zone_distance=self.arm_clearance + self.arm_buffer,
                violated_distance=self.arm_clearance,
                body_group_a=moved,
                body_group_b=self.arm_bodies(arm=other),
            )
            for other in still
        ]
        if touched:
            rules.append(
                AllowCollisionBetweenGroups(
                    body_group_a=self.touching_bodies(arm=arm), body_group_b=touched
                )
            )
        if touched_by_still_arms:
            rules.extend(
                AllowCollisionBetweenGroups(
                    body_group_a=self.touching_bodies(arm=other),
                    body_group_b=list(touched_by_still_arms),
                )
                for other in still
            )
        recorder = JointTrajectoryRecorder(arm=arm)
        executor = StatechartExecutor(
            context=StatechartContext(world=self.world),
            extensions=[MotionControl(), recorder],
        )
        statechart = Statechart(context=executor.context)
        statechart.add_nodes(
            nodes=[
                UpdateTemporaryCollisionRules(temporary_rules=rules),
                *goals,
                *(
                    JointPositionList(
                        goal_state=JointState.from_mapping(
                            mapping={
                                connection: connection.position
                                for connection in other.active_connections
                            }
                        ),
                        weight=DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE,
                    )
                    for other in still
                ),
                ExternalCollisionAvoidance(robot=self.robot),
                SelfCollisionAvoidance(robot=self.robot),
                local_minimum := LocalMinimumReached(),
            ]
        )
        statechart.add_node(node=EndMotion.when_true(node=local_minimum))
        executor.compile(statechart=statechart)
        executor.tick_until_end(timeout=self.tick_limit)
        self.world.collision_manager.take_temporary_rules_out_of_force(rules=rules)
        return recorder.trajectory()
