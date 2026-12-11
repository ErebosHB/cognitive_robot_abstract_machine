"""
Tests for following the face of the person the robot talks to with its camera.
"""

from __future__ import annotations

# %% imports

import time
from dataclasses import dataclass, field
from datetime import timedelta

import numpy as np
import pytest
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix
from semantic_digital_twin.adapters.multi_sim import MujocoSim
from semantic_digital_twin.predefined_maps.kitchen_environment import (
    KitchenEnvironment,
)
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.robots.hsrb import HSRB
from semantic_digital_twin.semantic_annotations.semantic_annotations import (
    Human,
    Sofa,
)
from semantic_digital_twin.specifications.kinematic_structure_entities import (
    BodySpecification,
)
from semantic_digital_twin.specifications.robots import RobotSpecification
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.geometry import Scale
from semantic_digital_twin.world_description.world_entity import Body

from coraplex.face_tracking import FaceTrackingTask
from semantic_digital_twin.specifications.connections import Connection6DoFSpecification
from cramph.node import EndedByOwner, StatechartNode
from cramph.data_types import ObservationStateValue
from cramph.composites import Parallel
from cramph.data_types import LifeCycleValue
from coraplex.perception import FacePerception, FaceReport
from coraplex.robot_plans.actions.core.misc import FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from ..plan_running import expand, robot_extensions, run_plan

# %% hsr in front of the sofa


@pytest.fixture
def hsr_facing_the_sofa() -> tuple[World, HSRB]:
    """
    The kitchen with the HSR standing in front of the sofa, facing it.
    """
    world = KitchenEnvironment().create_world()
    [sofa] = world.get_semantic_annotations_by_type(Sofa)
    world_T_robot = (
        sofa.root.global_transform
        @ HomogeneousTransformationMatrix.from_xyz_rpy(x=-2.0)
    ).pose
    return world, RobotSpecification(
        semantic_annotation_type=HSRB,
        odometry_T_robot_start=HomogeneousTransformationMatrix.from_xyz_rpy(
            x=world_T_robot.x, y=world_T_robot.y, yaw=world_T_robot.yaw
        ),
    ).spawn(world)


def seat_person(world: World, name: str, seat: SofaSeat) -> Human:
    """
    Seat a person with a head the camera can see on a seat of the sofa.

    :return: The person.
    """
    return Human.get_annotation_specification(
        name, BodySpecification.box(name, Scale(0.25, 0.25, 0.3))
    ).spawn(
        world,
        parent=seat.region_in(world),
        parent_T_self=HomogeneousTransformationMatrix.from_xyz_rpy(z=0.6),
    )


def gaze_angle(robot: HSRB, body: Body) -> float:
    """
    :return: The angle in radians between where the robot's camera looks and the body.
    """
    camera = robot.get_default_camera()
    world_T_camera = camera.root.global_transform.to_np()
    looked_direction = world_T_camera[:3, :3] @ camera.viewing_direction.to_np()[:3]
    body_direction = body.global_transform.to_np()[:3, 3] - world_T_camera[:3, 3]
    cosine = np.dot(looked_direction, body_direction) / (
        np.linalg.norm(looked_direction) * np.linalg.norm(body_direction)
    )
    return float(np.arccos(np.clip(cosine, -1.0, 1.0)))


# %% a person walking past


@dataclass(eq=False, repr=False, kw_only=True)
class PersonWalkingSideways(EndedByOwner, StatechartNode):
    """
    Moves a person sideways at a constant speed on every tick, for as long as its owner
    runs it.
    """

    person: Human
    """
    The person who walks, attached to the world by a connection with six degrees of
    freedom.
    """

    world_V_walk: np.ndarray
    """
    The velocity the person walks at, in meters per second in the world frame.
    """

    def on_tick(self) -> ObservationStateValue:
        connection = self.person.root.parent_connection
        step = self.world_V_walk * self.context.require_tick_duration()
        connection.origin = (
            HomogeneousTransformationMatrix.from_xyz_rpy(
                *step, reference_frame=connection.parent
            )
            @ connection.origin
        )
        return ObservationStateValue.TRUE


# %% the steps of following a face


def test_following_tracks_the_face_and_looks_at_the_gaze_target(
    hsr_facing_the_sofa,
):
    """
    Following a face tracks it and looks at the gaze target.
    """
    world, robot = hsr_facing_the_sofa
    action = FollowFaceAction(person_name="alice")

    expand(action, robot_extensions(robot))

    [tracking] = [
        node for node in action.descendants if isinstance(node, FaceTrackingTask)
    ]
    [look] = [node for node in action.descendants if isinstance(node, LookAtAction)]
    assert tracking.person_name == "alice"
    assert look.look_target.reference_frame is tracking.gaze_target


def test_gaze_target_starts_ahead_of_the_camera(hsr_facing_the_sofa):
    """
    Until the face is seen, following it does not move the camera.
    """
    world, robot = hsr_facing_the_sofa
    action = FollowFaceAction(person_name="alice")

    expand(action, robot_extensions(robot))
    [tracking] = [
        node for node in action.descendants if isinstance(node, FaceTrackingTask)
    ]
    gaze_target = tracking.gaze_target

    assert gaze_angle(robot, gaze_target) == pytest.approx(0.0, abs=1e-6)
    camera_position = robot.get_default_camera().root.global_transform.to_np()[:3, 3]
    assert np.linalg.norm(
        gaze_target.global_transform.to_np()[:3, 3] - camera_position
    ) == pytest.approx(action.initial_gaze_distance)


def test_following_the_same_person_again_looks_at_the_same_gaze_target(
    hsr_facing_the_sofa,
):
    """
    Following the same person again reuses their gaze target.
    """
    world, robot = hsr_facing_the_sofa
    first = FollowFaceAction(person_name="alice")
    second = FollowFaceAction(person_name="alice")

    expand(first, robot_extensions(robot))
    expand(second, robot_extensions(robot))

    assert [
        node.gaze_target
        for action in (first, second)
        for node in action.descendants
        if isinstance(node, FaceTrackingTask)
    ] == [world.get_body_by_name("alice_gaze_target")] * 2


# %% remembering the face of a person the robot meets


@dataclass(kw_only=True)
class RecordingFacePerception(FacePerception):
    """
    Reports no face, recording for each question whom it was asked to remember.
    """

    remembered_names: list[str | None] = field(default_factory=list)
    """
    The name each question asked to remember a face as, None for a question that only
    asked for the faces in view.
    """

    def report_faces(self, *, world: World) -> list[FaceReport]:
        self.remembered_names.append(None)
        return []

    def remember_face(self, *, world: World, person_name: str) -> list[FaceReport]:
        self.remembered_names.append(person_name)
        return []


def tracking_of(*, action: FollowFaceAction, robot: HSRB) -> FaceTrackingTask:
    """
    :return: The tracking of ``action``, once expanded for ``robot``.
    """
    expand(action, robot_extensions(robot))
    [tracking] = [
        node for node in action.descendants if isinstance(node, FaceTrackingTask)
    ]
    return tracking


def test_a_met_face_is_remembered_until_it_is_reported_by_its_name(
    hsr_facing_the_sofa,
):
    """
    Meeting a person, the robot asks to remember the face in view as theirs until a face
    of that name is reported, and then only asks for the faces.
    """
    world, robot = hsr_facing_the_sofa
    tracking = tracking_of(
        action=FollowFaceAction(person_name="alice", remembers_face=True), robot=robot
    )
    perception = RecordingFacePerception()
    tracking.face_perception = perception

    tracking.ask_for_faces()
    tracking.ask_for_faces()
    tracking.face_remembered = True
    tracking.ask_for_faces()

    assert perception.remembered_names == ["alice", "alice", None]


def test_following_a_known_face_remembers_nothing(hsr_facing_the_sofa):
    """
    Following the face of a person met before only asks for the faces in view.
    """
    world, robot = hsr_facing_the_sofa
    tracking = tracking_of(action=FollowFaceAction(person_name="alice"), robot=robot)
    perception = RecordingFacePerception()
    tracking.face_perception = perception

    tracking.ask_for_faces()

    assert perception.remembered_names == [None]


def test_the_face_counts_as_remembered_once_it_is_reported_by_its_name(
    hsr_facing_the_sofa,
):
    """
    Following a person met in the world model, their face is reported by their name, so
    it counts as remembered.
    """
    world, robot = hsr_facing_the_sofa
    seat_person(world, "alice", SofaSeat.LEFT)
    action = FollowFaceAction(
        person_name="alice", duration=timedelta(seconds=1), remembers_face=True
    )

    run_plan(action, robot_extensions(robot))

    [tracking] = [
        node for node in action.descendants if isinstance(node, FaceTrackingTask)
    ]
    assert tracking.face_remembered


# %% following in simulation


def test_camera_ends_up_looking_at_the_followed_person(hsr_facing_the_sofa):
    """
    After following, the camera points at the followed person.
    """
    world, robot = hsr_facing_the_sofa
    alice = seat_person(world, "alice", SofaSeat.LEFT)
    assert gaze_angle(robot, alice.root) > np.deg2rad(10.0)

    run_plan(
        FollowFaceAction(person_name="alice", duration=timedelta(seconds=3)),
        robot_extensions(robot),
    )

    assert gaze_angle(robot, alice.root) < np.deg2rad(10.0)


def test_following_a_face_out_of_the_heads_reach_ends_after_its_duration(
    hsr_facing_the_sofa,
):
    """
    A face the camera sees above what the head can tilt up to is followed as far as the
    head reaches, and the following ends once its duration passed.
    """
    world, robot = hsr_facing_the_sofa
    Human.get_annotation_specification(
        "tall_guest", BodySpecification.box("tall_guest", Scale(0.25, 0.25, 0.3))
    ).spawn(
        world,
        parent_T_self=robot.root.global_transform
        @ HomogeneousTransformationMatrix.from_xyz_rpy(x=1.5, z=2.3),
    )
    action = FollowFaceAction(person_name="tall_guest", duration=timedelta(seconds=3))

    run_plan(action, robot_extensions(robot))

    assert action.life_cycle_state == LifeCycleValue.SUCCEEDED


def test_camera_keeps_a_person_walking_sideways_in_view(hsr_facing_the_sofa):
    """
    While a person walks across in front of the robot, the camera keeps turning to their
    face instead of stopping where it first looked at them.
    """
    world, robot = hsr_facing_the_sofa
    walker = Human.get_annotation_specification(
        "walker",
        BodySpecification.box(
            "walker",
            Scale(0.25, 0.25, 0.3),
            connection_specification=Connection6DoFSpecification(),
        ),
    ).spawn(
        world,
        parent_T_self=robot.root.global_transform
        @ HomogeneousTransformationMatrix.from_xyz_rpy(x=2.0, z=1.2),
    )
    robot_left = robot.root.global_transform.to_np()[:3, 1]
    start = walker.root.global_transform.to_np()[:3, 3]

    run_plan(
        Parallel(
            nodes=[
                FollowFaceAction(person_name="walker", duration=timedelta(seconds=6)),
                PersonWalkingSideways(person=walker, world_V_walk=0.3 * robot_left),
            ]
        ),
        robot_extensions(robot),
    )

    walked = np.linalg.norm(walker.root.global_transform.to_np()[:3, 3] - start)
    assert walked > 1.5
    assert gaze_angle(robot, walker.root) < np.deg2rad(10.0)


def test_camera_turns_to_the_new_speaker(hsr_facing_the_sofa):
    """
    Following another person once the speaker changes turns the camera to them.
    """
    world, robot = hsr_facing_the_sofa
    seat_person(world, "alice", SofaSeat.LEFT)
    bob = seat_person(world, "bob", SofaSeat.RIGHT)
    extensions = robot_extensions(robot)

    run_plan(
        FollowFaceAction(person_name="alice", duration=timedelta(seconds=3)),
        extensions,
    )
    assert gaze_angle(robot, bob.root) > np.deg2rad(10.0)
    run_plan(
        FollowFaceAction(person_name="bob", duration=timedelta(seconds=3)),
        extensions,
    )

    assert gaze_angle(robot, bob.root) < np.deg2rad(10.0)


def test_gaze_target_stays_put_in_a_physics_simulation(hsr_facing_the_sofa):
    """
    A gaze target created while MuJoCo runs stays where it was put, instead of falling.
    """
    world, robot = hsr_facing_the_sofa
    simulation = MujocoSim(world=world, headless=True)
    simulation.start_simulation()
    action = FollowFaceAction(person_name="alice")
    expand(action, robot_extensions(robot))
    [tracking] = [
        node for node in action.descendants if isinstance(node, FaceTrackingTask)
    ]
    created_at = tracking.gaze_target.global_transform.to_np()[:3, 3]

    time.sleep(1.0)
    simulation.stop_simulation()

    assert tracking.gaze_target.global_transform.to_np()[:3, 3] == pytest.approx(
        created_at, abs=1e-3
    )
