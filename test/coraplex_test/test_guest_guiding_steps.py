"""
Tests for running single steps of the guest guiding demonstration on their own.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta

import pytest

from coraplex.guest_guiding_steps import FaceFollowingStep, SofaScanningStep
from coraplex.robot_plans.actions.core.misc import DetectSeatsAction, FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import (
    LookAtAction,
)
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
    ParkArmsAction,
)
from coraplex.sofa_demonstrations import FreeSeatSentence
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat

from .sofa_run_recording import RunRecording
from .test_guest_guiding import RecordingVoice, requires_hsr

# %% mimics


@dataclass(kw_only=True)
class RecordingSofaScan(RunRecording, SofaScanningStep):
    """
    Scans the sofa without running its plans.
    """


@dataclass(kw_only=True)
class RecordingFaceFollowing(RunRecording, FaceFollowingStep):
    """
    Follows a face without running its plans.
    """


# %% scanning the sofa


@requires_hsr
def test_the_sofa_scan_gets_ready_to_drive_then_scans():
    """
    The scan parks the arm, lowers the torso and centres the head in a run of its own,
    then scans the sofa as the guest guiding demonstration does.
    """
    step = RecordingSofaScan(voice=RecordingVoice())
    step.perform_plan(world=step.build_simulated_world())

    assert step.performed == [
        [ParkArmsAction, MoveTorsoAction, CenterHeadAction],
        [MoveTorsoAction, DetectSeatsAction, MoveTorsoAction],
    ]


@requires_hsr
def test_the_sofa_scan_says_and_reports_the_free_seats():
    """
    With a person on the right seat, the scan says and reports the left seat free.
    """
    step = RecordingSofaScan(voice=RecordingVoice(), occupied_seats=[SofaSeat.RIGHT])
    step.perform_plan(world=step.build_simulated_world())

    assert step.voice.sentences == [
        FreeSeatSentence.describe(free_seats=[SofaSeat.LEFT])
    ]
    assert [look.free_seats for look in step.report.looks] == [[SofaSeat.LEFT]]


# %% following a face


@requires_hsr
def test_the_face_following_first_moves_the_torso_to_the_following_height():
    """
    Before it looks at the guest, the robot moves its torso in a run of its own, so the
    head camera can look up to a standing guest's face without moving the torso.
    """
    step = RecordingFaceFollowing(following_duration=timedelta())
    step.perform_plan(world=step.build_simulated_world())
    [move_torso] = step.run_nodes[0]

    assert isinstance(move_torso, MoveTorsoAction)
    assert move_torso.torso_state == step.following_torso_state


@requires_hsr
def test_the_face_following_meets_the_guest_at_the_door():
    """
    Once the torso is in place, the robot looks to where the first guest waits at the
    door, then follows their face, remembering it as theirs.
    """
    step = RecordingFaceFollowing(following_duration=timedelta())
    world = step.build_simulated_world()
    step.perform_plan(world=world)
    [look_at, follow_face] = step.run_nodes[1]

    assert isinstance(look_at, LookAtAction)
    assert look_at.look_target.position.to_np() == pytest.approx(
        step.standing_guest_look_target(
            world=world, world_T_guest=step.queue_place(world=world, index=0)
        ).position.to_np()
    )
    assert isinstance(follow_face, FollowFaceAction)
    assert follow_face.person_name == step.face_name(guest_number=1)
    assert follow_face.remembers_face


@requires_hsr
def test_the_face_is_followed_for_the_following_duration():
    """
    After moving the torso and meeting the guest, the robot keeps following the face,
    one run after the other, until the following duration has passed.
    """
    step = RecordingFaceFollowing(
        following_duration=timedelta(seconds=0.2),
        conversation_check_interval=timedelta(seconds=0.01),
    )
    step.perform_plan(world=step.build_simulated_world())

    assert len(step.performed) > 2
    assert step.performed[2:] == [[FollowFaceAction]] * (len(step.performed) - 2)
