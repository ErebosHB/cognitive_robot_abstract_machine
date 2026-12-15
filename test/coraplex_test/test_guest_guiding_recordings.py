"""
Tests for guiding guests in simulation while the perception sees recordings of the HSR's
head camera.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pytest

from coraplex.camera_recordings import CameraRecordingPlayer, RecordedCameraMount
from coraplex.guest_guiding import GuestGuidingDemonstration
from coraplex.guest_guiding_recordings import (
    GuestRecordings,
    RecordedGuestGuidingDemonstration,
)
from coraplex.robot_plans.actions.composite.facing import NavigateAndLookAtAction
from coraplex.robot_plans.actions.core.misc import FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import MoveTorsoAction
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human

from .sofa_run_recording import RunRecording
from .test_guest_guiding import RecordingVoice, requires_hsr

# %% mimics


@dataclass(kw_only=True)
class PlayOrderRecordingPlayer(CameraRecordingPlayer):
    """
    Keeps the recordings it is told to play, and their camera mounts, instead of playing
    them.
    """

    recordings: list[Path] = field(default_factory=list)
    """
    The recordings played, in order.
    """

    mounts: list[RecordedCameraMount] = field(default_factory=list)
    """
    The camera mount of each played recording, in order.
    """

    def play(self, *, recording: Path, mount: RecordedCameraMount) -> None:
        self.recordings.append(recording)
        self.mounts.append(mount)

    def stop(self) -> None:
        pass


@dataclass(kw_only=True)
class RecordingGuidingInRecordings(RunRecording, RecordedGuestGuidingDemonstration):
    """
    Guides guests in recordings without running its plans or playing the recordings.
    """


def guide_in_recordings(
    *, guest_recordings: list[GuestRecordings]
) -> RecordingGuidingInRecordings:
    """
    :param guest_recordings: The recordings of each guest.
    :return: The demonstration after it guided a guest for each of the recordings,
        holding the recordings it played in its player.
    """
    demonstration = RecordingGuidingInRecordings(
        guest_recordings=guest_recordings, voice=RecordingVoice(), clock=lambda: 0.0
    )
    world = demonstration.build_simulated_world()
    demonstration.recording_player = PlayOrderRecordingPlayer()
    demonstration.perform_plan(world=world)
    return demonstration


@pytest.fixture
def two_guests_recordings() -> list[GuestRecordings]:
    """
    :return: Distinct door and sofa recordings for two guests.
    """
    return [
        GuestRecordings(door=Path("door_1"), sofa=Path("sofa_1")),
        GuestRecordings(door=Path("door_2"), sofa=Path("sofa_2")),
    ]


# %% the recordings


@requires_hsr
def test_each_guest_is_seen_in_their_door_and_sofa_recordings(two_guests_recordings):
    """
    The robot sees each guest's door recording at the door and their sofa recording at
    the sofa, guest after guest.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings)

    assert demonstration.recording_player.recordings == [
        path
        for recordings in two_guests_recordings
        for path in (recordings.door, recordings.sofa)
    ]


@requires_hsr
def test_the_guest_at_the_door_is_seen_as_recorded_and_the_sofa_from_the_head_camera(
    two_guests_recordings,
):
    """
    The guest at the door stands where they stood around the robot that recorded them,
    and the sofa is seen from where the head camera is when its recording starts; both
    stay in place in the world, so the robot looks at what they show.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings)

    assert demonstration.recording_player.mounts == [
        RecordedCameraMount.RECORDED_VIEW,
        RecordedCameraMount.CURRENT_VIEW,
    ] * len(two_guests_recordings)


@requires_hsr
def test_the_sofa_is_seen_as_in_its_recordings(two_guests_recordings):
    """
    After the drive to the sofa, the robot lowers its torso and looks at the middle of
    the seat places before the sofa recording starts.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])
    world = demonstration.build_simulated_world()
    drive_index = next(
        index
        for index, nodes in enumerate(demonstration.run_nodes)
        if any(isinstance(node, NavigateAndLookAtAction) for node in nodes)
    )
    [lower_torso, look_at] = demonstration.run_nodes[drive_index + 1]

    assert isinstance(lower_torso, MoveTorsoAction)
    assert lower_torso.torso_state == TorsoState.LOW
    assert isinstance(look_at, LookAtAction)
    assert look_at.look_target.position.to_np() == pytest.approx(
        demonstration.seat_middle_look_target(world=world).position.to_np()
    )


@requires_hsr
def test_one_guest_is_received_for_each_of_the_recordings(two_guests_recordings):
    """
    The robot receives one guest for each pair of recordings, whatever the sofa holds.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])

    assert {
        node.person_name
        for nodes in demonstration.run_nodes
        for node in nodes
        if isinstance(node, FollowFaceAction)
    } == {demonstration.face_name(guest_number=1)}


@requires_hsr
def test_the_guests_in_recordings_are_not_drawn(two_guests_recordings):
    """
    The guests are the people in the recordings, so the scene holds no boxes for them.
    """
    demonstration = RecordingGuidingInRecordings(guest_recordings=two_guests_recordings)

    assert (
        demonstration.build_simulated_world().get_semantic_annotations_by_type(Human)
        == []
    )


@requires_hsr
def test_the_guests_are_guided_as_in_the_guest_guiding_demonstration(
    two_guests_recordings,
):
    """
    The robot runs in the physics and starts where the guest guiding demonstration does;
    only the perception differs.
    """
    demonstration = RecordedGuestGuidingDemonstration(
        guest_recordings=two_guests_recordings
    )
    guest_guiding = GuestGuidingDemonstration()

    assert demonstration.executor_type is guest_guiding.executor_type
    assert demonstration.robot_start.to_np() == pytest.approx(
        guest_guiding.robot_start.to_np()
    )
