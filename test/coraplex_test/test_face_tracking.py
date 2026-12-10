"""
Tests for keeping one track per person and deciding when the robot looks at a face anew.
"""

from __future__ import annotations

# %% imports

from datetime import timedelta

import numpy as np
import pytest
from krrood_spatial_math.spatial_types import Point3, Pose
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.world_entity import Body

from coraplex.face_tracking import FaceTracker
from coraplex.perception import FaceReport

# %% fixtures


@pytest.fixture
def world() -> World:
    """
    A world of nothing but its root frame, in which the faces are reported.
    """
    world = World()
    with world.modify_world():
        world.add_kinematic_structure_entity(Body(name=PrefixedName("map")))
    return world


@pytest.fixture
def tracker(world: World) -> FaceTracker:
    """
    A tracker with its default parameters and no tracks.
    """
    return FaceTracker(world=world)


@pytest.fixture
def camera(world: World) -> Point3:
    """
    A camera at head height at the origin.
    """
    return Point3(0.0, 0.0, 1.2, reference_frame=world.root)


def face(
    world: World, x: float, y: float, person_name: str | None = None
) -> FaceReport:
    """
    :return: A face reported at head height at the given place.
    """
    return FaceReport(
        pose=Pose.from_xyz_rpy(x, y, 1.5, reference_frame=world.root),
        person_name=person_name,
    )


def seconds(value: float) -> timedelta:
    """
    :return: The point in time the given number of seconds after the start.
    """
    return timedelta(seconds=value)


def position(point: Point3) -> list[float]:
    """
    :return: The coordinates of the point.
    """
    return point.to_np()[:3].tolist()


# %% tracks


def test_identified_face_starts_the_track_of_its_person(
    world: World, tracker: FaceTracker
) -> None:
    """
    An identified face starts a track under the name of its person.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))

    assert list(tracker.tracks) == ["alice"]
    assert tracker.tracks["alice"].position.tolist() == [1.0, 0.0, 1.5]


def test_new_position_is_smoothed_with_the_tracked_one(
    world: World, tracker: FaceTracker
) -> None:
    """
    A new position of a face is blended with the tracked one.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    tracker.update_tracks(reports=[face(world, 1.0, 0.2, "alice")], time=seconds(1))

    assert tracker.tracks["alice"].position[1] == pytest.approx(tracker.smoothing * 0.2)


def test_unidentified_face_near_a_track_continues_it(
    world: World, tracker: FaceTracker
) -> None:
    """
    A person who turns their head too far to be identified stays tracked.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    tracker.update_tracks(reports=[face(world, 1.0, 0.1)], time=seconds(1))

    assert tracker.tracks["alice"].last_seen == seconds(1)


def test_unidentified_face_far_from_every_track_starts_none(
    world: World, tracker: FaceTracker
) -> None:
    """
    A face without a name too far from every track continues none.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    tracker.update_tracks(reports=[face(world, 1.0, 2.0)], time=seconds(1))

    assert list(tracker.tracks) == ["alice"]
    assert tracker.tracks["alice"].last_seen == seconds(0)


def test_identified_face_is_not_taken_again_by_an_unidentified_one(
    world: World, tracker: FaceTracker
) -> None:
    """
    An unknown face next to an identified person does not move that person's track.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    tracker.update_tracks(
        reports=[face(world, 1.0, 0.0, "alice"), face(world, 1.0, 0.3)],
        time=seconds(1),
    )

    assert tracker.tracks["alice"].position.tolist() == [1.0, 0.0, 1.5]


# %% gaze


def test_first_gaze_goes_to_the_face(
    world: World, tracker: FaceTracker, camera: Point3
) -> None:
    """
    The first gaze target is the position of the followed face.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))

    target = tracker.next_gaze_target(
        person_name="alice", camera_position=camera, time=seconds(0)
    )

    assert position(target) == [1.0, 0.0, 1.5]


def test_small_head_movement_keeps_the_gaze(
    world: World, tracker: FaceTracker, camera: Point3
) -> None:
    """
    Noise and small movements within the gaze tolerance do not move the head.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    tracker.next_gaze_target(
        person_name="alice", camera_position=camera, time=seconds(0)
    )
    small_offset = np.tan(tracker.gaze_tolerance / 2) / tracker.smoothing
    tracker.update_tracks(
        reports=[face(world, 1.0, small_offset, "alice")], time=seconds(1)
    )

    assert (
        tracker.next_gaze_target(
            person_name="alice", camera_position=camera, time=seconds(1)
        )
        is None
    )


def test_large_head_movement_moves_the_gaze(
    world: World, tracker: FaceTracker, camera: Point3
) -> None:
    """
    A head movement beyond the tolerance moves the gaze target.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    tracker.next_gaze_target(
        person_name="alice", camera_position=camera, time=seconds(0)
    )
    tracker.update_tracks(reports=[face(world, 1.0, 1.0, "alice")], time=seconds(1))

    target = tracker.next_gaze_target(
        person_name="alice", camera_position=camera, time=seconds(1)
    )

    assert position(target) == pytest.approx(tracker.tracks["alice"].position)


def test_speaker_change_moves_the_gaze_to_the_new_speaker(
    world: World, tracker: FaceTracker, camera: Point3
) -> None:
    """
    Following another person moves the gaze target to their face.
    """
    tracker.update_tracks(
        reports=[face(world, 1.0, -0.5, "alice"), face(world, 1.0, 0.5, "bob")],
        time=seconds(0),
    )
    tracker.next_gaze_target(
        person_name="alice", camera_position=camera, time=seconds(0)
    )

    target = tracker.next_gaze_target(
        person_name="bob", camera_position=camera, time=seconds(0)
    )

    assert position(target) == [1.0, 0.5, 1.5]


def test_lost_face_keeps_the_gaze(
    world: World, tracker: FaceTracker, camera: Point3
) -> None:
    """
    Once a face was not seen for longer than a track lives, the head stays where it is.
    """
    tracker.update_tracks(reports=[face(world, 1.0, 0.0, "alice")], time=seconds(0))
    later = tracker.track_lifetime + seconds(1)

    assert (
        tracker.next_gaze_target(
            person_name="alice", camera_position=camera, time=later
        )
        is None
    )


def test_unknown_person_keeps_the_gaze(tracker: FaceTracker, camera: Point3) -> None:
    """
    A person without a track gives no new gaze target.
    """
    assert (
        tracker.next_gaze_target(
            person_name="alice", camera_position=camera, time=seconds(0)
        )
        is None
    )
