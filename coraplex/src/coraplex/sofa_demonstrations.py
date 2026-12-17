"""
Demonstrations in which the HSR drives through the kitchen lab to the sofa.
"""

from __future__ import annotations

import sys
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum

import mujoco
import numpy as np
from typing_extensions import Callable

from coraplex.demonstrations import RobotDemonstration
from coraplex.plans.context_extensions import RobotAccess
from coraplex.robot_plans.actions.composite.facing import (
    FaceAndLookAtAction,
    NavigateAndLookAtAction,
)
from coraplex.robot_plans.actions.core.navigation import (
    FaceAtAction,
    LookAtAction,
    LookAtWhileDrivingAction,
    PathPlanningNavigateAction,
)
from coraplex.robot_plans.actions.core.misc import DetectSeatsAction
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
    ParkArmsAction,
)
from cramph.composites import Sequence
from cramph.context import ContextExtension, StatechartContext
from cramph.node import StatechartNode
from cramph.statechart import Statechart
from krrood.patterns.classproperty import classproperty
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix,
    Pose,
    Pose2D,
)
from semantic_digital_twin.adapters.multi_sim import MujocoSim
from semantic_digital_twin.collision_checking.collision_rules import (
    AllowCollisionBetweenGroups,
)
from semantic_digital_twin.predefined_maps.kitchen_environment import (
    KitchenEnvironment,
)
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.robots.hsrb import HSRB
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.robots.robot_parts import AbstractRobot, RobotCamera
from semantic_digital_twin.semantic_annotations.semantic_annotations import (
    Floor,
    Human,
    Sofa,
)
from semantic_digital_twin.specifications.kinematic_structure_entities import (
    BodySpecification,
)
from semantic_digital_twin.specifications.robots import RobotSpecification
from semantic_digital_twin.specifications.worlds import WorldSpecification
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.geometry import Color, Scale

# %% driving to the sofa


@dataclass(kw_only=True)
class SofaDemonstration(RobotDemonstration, ABC):
    """
    The HSR drives through the kitchen lab to the sofa, around the furniture.
    """

    used_robot: type[AbstractRobot] = HSRB
    """
    The robot that drives to the sofa.
    """

    collision_avoidance: bool = True
    """
    Whether the robot keeps away from the furniture and from itself.
    """

    scene_joints_movable: bool = False
    """
    Whether the doors and drawers of the kitchen can move, which the plan does not need
    and which slows the physics down.
    """

    integrator: mujoco.mjtIntegrator = mujoco.mjtIntegrator.mjINT_IMPLICITFAST
    """
    How MuJoCo integrates the physics of a physically simulated run.
    """

    clearance: float = 0.05
    """
    How far, beyond its radius, the planned path keeps the base from obstacles, in
    meters.
    """

    scanning_distance: float = 1.5
    """
    How far in front of the front edge of the sofa the robot's base stands after the
    drive, in meters.
    """

    robot_start: HomogeneousTransformationMatrix = field(
        default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(x=0.4)
    )
    """
    Where the robot starts in a simulated run: just inside the door in the south wall of
    the kitchen lab, facing into the room.
    """

    looking_camera_type: type[RobotCamera] | None = None
    """
    The type of the camera that looks at the target of a drive; ``None`` stands for the
    robot's default camera.
    """

    @classproperty
    def laser_map_T_scene(cls) -> HomogeneousTransformationMatrix:
        """
        :return: Where the kitchen lies on the laser map ``apartment_master1_e57`` of
            the kitchen lab, which the real HSR localizes in, for :attr:`map_T_scene`.
        """
        return HomogeneousTransformationMatrix.from_xyz_rpy(x=0.0, y=-0.16, yaw=-0.006)

    def scene_specification(self) -> WorldSpecification:
        return WorldSpecification(world_source=KitchenEnvironment())

    def robot_specification(self) -> RobotSpecification:
        return RobotSpecification(
            semantic_annotation_type=self.used_robot,
            odometry_T_robot_start=self.robot_start,
        )

    def is_scene_populated(self, *, world: World) -> bool:
        return all(
            world.is_kinematic_structure_entity_in_world_by_name(seat.value)
            for seat in SofaSeat
        )

    def acquire_world(self) -> World:
        """
        As :meth:`RobotDemonstration.acquire_world`, where the whole robot may touch the
        floors, which its base is always closer to than collision avoidance allows.
        """
        world = super().acquire_world()
        [robot] = world.get_semantic_annotations_by_type(self.used_robot)
        with world.modify_world():
            world.collision_manager.add_ignore_collision_rule(
                AllowCollisionBetweenGroups(
                    body_group_a=robot.bodies_with_collision,
                    body_group_b=[
                        floor.root
                        for floor in world.get_semantic_annotations_by_type(Floor)
                    ],
                )
            )
        return world

    def build_simulation(self, *, world: World) -> MujocoSim:
        """
        As :meth:`RobotDemonstration.build_simulation`, stepped by :attr:`integrator`.
        """
        return MujocoSim(
            world=world, headless=self.headless, integrator=self.integrator
        )

    def build_context_extensions(self, *, world: World) -> list[ContextExtension]:
        return [
            RobotAccess(
                robot=world.get_semantic_annotations_by_type(self.used_robot)[0]
            ),
        ]

    def scanning_pose(self, *, world: World) -> Pose:
        """
        :param world: The world holding the sofa.
        :return: Where the robot's base stands after the drive:
            :attr:`scanning_distance` in front of the sofa's front edge, facing it.
        """
        [sofa] = world.get_semantic_annotations_by_type(Sofa)
        sofa_front = (
            sofa.root.collision.as_bounding_box_collection_in_frame(sofa.root)
            .bounding_box()
            .min_x
        )
        world_T_scanning_pose = (
            sofa.root.global_transform
            @ HomogeneousTransformationMatrix.from_xyz_rpy(
                x=sofa_front - self.scanning_distance
            )
        ).pose
        return Pose.from_xyz_rpy(
            x=world_T_scanning_pose.x,
            y=world_T_scanning_pose.y,
            yaw=world_T_scanning_pose.yaw,
            reference_frame=world.root,
        )

    @staticmethod
    def sofa_look_target(*, world: World) -> Pose:
        """
        :param world: The world holding the sofa.
        :return: The origin of the sofa, for the robot to look at, in the frame of the
            root of ``world``.
        """
        [sofa] = world.get_semantic_annotations_by_type(Sofa)
        return world.transform(Pose.from_xyz_rpy(reference_frame=sofa.root), world.root)

    def drive_to(self, *, goal: Pose) -> PathPlanningNavigateAction:
        """
        :param goal: Where the robot's base is to stand.
        :return: The drive to ``goal`` around the furniture.
        """
        return PathPlanningNavigateAction(
            planar_goal_pose=Pose2D.from_pose(goal), obstacle_clearance=self.clearance
        )

    def looking_camera(self, *, world: World) -> RobotCamera | None:
        """
        :param world: The world holding the robot.
        :return: The camera of :attr:`looking_camera_type` in ``world``, or None if the
            robot's default camera looks.
        """
        if self.looking_camera_type is None:
            return None
        [camera] = world.get_semantic_annotations_by_type(self.looking_camera_type)
        return camera

    def drive_while_looking_at(
        self,
        *,
        context: StatechartContext,
        goal: Pose,
        look_target: Pose,
        turns_first: bool = True,
    ) -> list[StatechartNode]:
        """
        :param context: The context the nodes run in.
        :param goal: Where the robot's base is to stand.
        :param look_target: What the camera of :attr:`looking_camera_type` looks at.
        :param turns_first: Whether the base turns to ``look_target`` on the spot before
            the camera looks at it; otherwise only the head turns to it.
        :return: The :meth:`departure_nodes`, looking at ``look_target``, then driving
            to ``goal`` with the camera kept on it.
        """
        camera = self.looking_camera(world=context.world)
        look_at = LookAtAction(look_target=look_target, camera=camera)
        drive = NavigateAndLookAtAction(
            navigate=self.drive_to(goal=goal),
            look_at=LookAtWhileDrivingAction(look_target=look_target, camera=camera),
        )
        if not turns_first:
            return [
                *self.departure_nodes(context=context, centers_head=False),
                look_at,
                drive,
            ]
        return [
            *self.departure_nodes(context=context),
            FaceAndLookAtAction(
                face_at=FaceAtAction(look_target=look_target), look_at=look_at
            ),
            drive,
        ]

    def departure_nodes(
        self, *, context: StatechartContext, centers_head: bool = True
    ) -> list[StatechartNode]:
        """
        :param context: The context the nodes run in.
        :param centers_head: Whether the head moves into its default position.
        :return: What the robot does before it turns or drives: park the arm, lower the
            torso and, if ``centers_head``, move the head into its default position.
        """
        parking = [
            ParkArmsAction(
                arms=context.require_extension(
                    extension_type=RobotAccess
                ).robot.all_arms
            ),
            MoveTorsoAction(torso_state=TorsoState.LOW),
        ]
        if not centers_head:
            return parking
        return [*parking, CenterHeadAction()]

    @staticmethod
    def build_sequence(
        *, context: StatechartContext, nodes: list[StatechartNode]
    ) -> Statechart:
        """
        :param context: The context the statechart is built in.
        :param nodes: The nodes to perform one after the other.
        :return: A statechart performing ``nodes`` in sequence.
        """
        statechart = Statechart(context=context)
        statechart.add_node(node=Sequence(nodes=nodes))
        return statechart

    def execute_sequence(
        self,
        *,
        world: World,
        build_nodes: Callable[[StatechartContext], list[StatechartNode]],
    ) -> None:
        """
        Run, in one run of an executor against ``world``, the nodes ``build_nodes``
        returns for the executor's context, one after the other.
        """
        self.execute_statechart(
            world,
            lambda context: self.build_sequence(
                context=context, nodes=build_nodes(context)
            ),
        )


# %% scanning the sofa


@dataclass(kw_only=True)
class SofaScanningDemonstration(SofaDemonstration, ABC):
    """
    The HSR drives to the sofa and scans its seat places for people sitting on them.

    Afterwards the world holds a
    :class:`~semantic_digital_twin.semantic_annotations.semantic_annotations.Human` on
    every seat place a person was seen on, and none on the others.
    """

    @abstractmethod
    def scanning_nodes(self, *, context: StatechartContext) -> list[StatechartNode]:
        """
        :param context: The context the nodes run in.
        :return: What the robot does in front of the sofa.
        """

    def build_statechart(self, *, context: StatechartContext) -> Statechart:
        """
        Do :meth:`departure_nodes`, drive to :meth:`scanning_pose` and do
        :meth:`scanning_nodes`.
        """
        return self.build_sequence(
            context=context,
            nodes=[
                *self.departure_nodes(context=context),
                self.drive_to(goal=self.scanning_pose(world=context.world)),
                *self.scanning_nodes(context=context),
            ],
        )


# %% the answer


class FreeSeatSentence(StrEnum):
    """
    The sentences that name the free seat places of the sofa.
    """

    NONE = "No seat on the sofa is free."
    """
    Every seat place has someone sitting on it.
    """

    ONE = "The {seats} seat of the sofa is free."
    """
    Exactly one seat place is free.
    """

    SEVERAL = "The {seats} seats of the sofa are free."
    """
    More than one seat place is free.
    """

    @classmethod
    def describe(cls, *, free_seats: list[SofaSeat]) -> str:
        """
        :param free_seats: The free seat places, from left to right.
        :return: The sentence naming ``free_seats``, such as *The left and right seats
            of the sofa are free.*
        """
        seat_names = [seat.name.lower() for seat in free_seats]
        match seat_names:
            case []:
                return cls.NONE
            case [seat_name]:
                return cls.ONE.format(seats=seat_name)
            case [*leading, last]:
                return cls.SEVERAL.format(seats=f"{', '.join(leading)} and {last}")


# %% finding the free seats


@dataclass(kw_only=True)
class DoorToSofaDemonstration(SofaScanningDemonstration):
    """
    The HSR drives from the door of the kitchen lab to the sofa and scans its seat
    places for people sitting on them.
    """

    ros_node_name: str = "hsr_door_to_sofa_demo"
    """
    The name of the ROS node the demonstration runs as.
    """

    scanning_torso_state: TorsoState = TorsoState.HIGH
    """
    The torso height the robot looks at the sofa from.
    """

    occupied_seats: list[SofaSeat] = field(default_factory=list)
    """
    The seat places a person sits on in a simulated run.
    """

    person_size: Scale = field(default_factory=lambda: Scale(0.4, 0.4, 0.8))
    """
    The extents of the box a person sitting on the sofa is shaped as, in meters.
    """

    person_color: Color = field(
        default_factory=lambda: Color(hue=0.0, saturation=0.8, value=0.9)
    )
    """
    The color a person sitting on the sofa is drawn in.
    """

    @staticmethod
    def occupied_seats_from_command_line() -> list[SofaSeat]:
        """
        :return: The seat places named on the command line, such as ``LEFT RIGHT``.
        """
        return [SofaSeat[argument.upper()] for argument in sys.argv[1:]]

    def populate_scene(self, *, world: World) -> None:
        """
        As :meth:`SofaScanningDemonstration.populate_scene`, with a person on each of
        the :attr:`occupied_seats`.
        """
        super().populate_scene(world=world)
        for seat in self.occupied_seats:
            name = f"person_on_{seat.value}"
            seat.place_person_in(
                world,
                Human.get_annotation_specification(
                    name,
                    BodySpecification.box(name, self.person_size, self.person_color),
                ),
            )

    @classproperty
    def recorded_scanning_distance(cls) -> float:
        """
        :return: How far in front of the front edge of the sofa the robot's base stands
            for its head camera to be as far from the seat cushions as in the recordings
            of the sofa, about 2.15 m, in meters.
        """
        return 1.8

    @staticmethod
    def seat_middle_look_target(*, world: World) -> Pose:
        """
        :param world: The world holding the sofa.
        :return: The middle of the seat places, to see all of them in one look, in the
            frame of the root of ``world``.
        """
        seat_middle_x, seat_middle_y, seat_middle_z = np.mean(
            [
                seat.region_in(world).global_transform.position.to_np()[:3]
                for seat in SofaSeat
            ],
            axis=0,
        )
        return Pose.from_xyz_rpy(
            x=seat_middle_x,
            y=seat_middle_y,
            z=seat_middle_z,
            reference_frame=world.root,
        )

    def look_targets(self, *, world: World) -> list[Pose]:
        """
        :param world: The world holding the sofa.
        :return: What the robot looks at, one after the other, to see the seat places:
            each of them.
        """
        return [
            Pose.from_xyz_rpy(reference_frame=seat.region_in(world))
            for seat in SofaSeat
        ]

    def scanning_nodes(self, *, context: StatechartContext) -> list[StatechartNode]:
        """
        Put the torso at :attr:`scanning_torso_state`, look at the :meth:`look_targets`
        for people sitting on the seat places and lower the torso again.
        """
        return [
            MoveTorsoAction(torso_state=self.scanning_torso_state),
            DetectSeatsAction(look_targets=self.look_targets(world=context.world)),
            MoveTorsoAction(torso_state=TorsoState.LOW),
        ]
