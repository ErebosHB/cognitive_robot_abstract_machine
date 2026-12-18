"""
Tests for guiding guests in simulation while the perception sees recordings of the HSR's
head camera.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import pytest

from coraplex.cameras.recordings import CameraRecordingPlayer, RecordedCameraMount
from coraplex.guest_guiding.demonstration import GuestGuidingDemonstration
from coraplex.guest_guiding.recordings import (
    GuestRecordings,
    RecordedGuestGuidingDemonstration,
)
from coraplex.perception import FacePerception
from coraplex.robot_plans.actions.composite.facing import (
    FaceAndLookAtAction,
    NavigateAndLookAtAction,
)
from coraplex.robot_plans.actions.core.misc import FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
)
from cramph.node import StatechartNode
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human

from .sofa_run_recording import RunRecording
from .test_demonstration import RecordingVoice, requires_hsr
from .test_real_robot import FaceSeenOnLook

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

    runs: list[list[StatechartNode]] = field(default_factory=list)
    """
    The runs of the demonstration so far, which grows as it runs.
    """

    run_counts: list[int] = field(default_factory=list)
    """
    How many runs the demonstration had made when each recording started, in order.
    """

    def play(self, *, recording: Path, mount: RecordedCameraMount) -> None:
        self.recordings.append(recording)
        self.mounts.append(mount)
        self.run_counts.append(len(self.runs))

    def stop(self) -> None:
        pass


@dataclass(kw_only=True)
class RecordingGuidingInRecordings(RecordedGuestGuidingDemonstration, RunRecording):
    """
    Guides guests in recordings without running its plans or playing the recordings,
    seeing a face at the first look.
    """

    faces: FaceSeenOnLook = field(
        default_factory=lambda: FaceSeenOnLook(first_look_with_face=1)
    )
    """
    What tells whether a face is in view.
    """

    def create_face_perception(self) -> FacePerception:
        return self.faces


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
    demonstration.recording_player = PlayOrderRecordingPlayer(
        runs=demonstration.run_nodes
    )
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


# %% receiving the guests as on the real robot


@requires_hsr
def test_the_door_recording_plays_before_the_robot_looks_for_the_face(
    two_guests_recordings,
):
    """
    The door recording plays before the robot raises its torso and looks for the face,
    so the face it looks for is in the recording.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])

    assert demonstration.recording_player.run_counts[0] == 0


@requires_hsr
def test_the_robot_raises_its_torso_and_looks_for_the_face_at_the_door(
    two_guests_recordings,
):
    """
    At the door the robot raises its torso to the greeting height, then looks for the
    face, which it sees at its first look.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])
    [raise_torso] = demonstration.run_nodes[0]

    assert isinstance(raise_torso, MoveTorsoAction)
    assert raise_torso.torso_state == demonstration.greeting_torso_state
    assert demonstration.performed[1] == [LookAtAction]


@requires_hsr
def test_only_the_head_turns_to_the_sofa_before_the_drive(two_guests_recordings):
    """
    After the conversation at the door the robot drives to the sofa without turning its
    base to it first.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])

    assert not any(
        isinstance(node, FaceAndLookAtAction)
        for nodes in demonstration.run_nodes
        for node in nodes
    )


@requires_hsr
def test_the_head_moves_into_its_default_position_at_the_end(two_guests_recordings):
    """
    Once every guest is guided, the head moves into its default position.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])

    assert demonstration.performed[-1] == [CenterHeadAction]


@requires_hsr
def test_the_sofa_recording_is_lined_up_with_the_default_camera(
    two_guests_recordings,
):
    """
    At the sofa the robot looks at the middle of the seat places with its default
    camera, not with the one it looks at guests with: the sofa recordings line up with
    the seat places from there.
    """
    demonstration = guide_in_recordings(guest_recordings=two_guests_recordings[:1])
    drive_index = next(
        index
        for index, nodes in enumerate(demonstration.run_nodes)
        if any(isinstance(node, NavigateAndLookAtAction) for node in nodes)
    )
    [_, look_at] = demonstration.run_nodes[drive_index + 1]

    assert look_at.camera is None
