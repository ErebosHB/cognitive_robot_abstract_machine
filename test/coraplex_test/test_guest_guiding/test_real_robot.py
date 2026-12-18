"""
Tests for receiving and guiding people of any height on the real HSR.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import pytest

from coraplex.guest_guiding.demonstration import GuidingSentence
from coraplex.guest_guiding.real_robot import (
    ActionAnnouncement,
    RealGuestGuidingDemonstration,
)
from coraplex.guest_guiding.introductions import (
    AnnouncementSentence,
    AnnouncingHost,
    ScriptedHost,
)
from coraplex.perception import (
    FacePerception,
    FaceReport,
    SeatPerception,
    SeatReport,
)
from coraplex.robot_plans.actions.composite.facing import NavigateAndLookAtAction
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
    ParkArmsAction,
)
from cramspeech.human_robot_interaction import InteractionSentence
from krrood_spatial_math.spatial_types import Pose
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.robots.hsrb import HSRBHeadRGBDCamera
from semantic_digital_twin.robots.robot_parts import AbstractRobot
from semantic_digital_twin.specifications.worlds import WorldSpecification
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connections import FixedConnection

from .sofa_run_recording import RunRecording
from .test_demonstration import RecordingVoice, requires_hsr, seat_name

# %% mimics


@dataclass(kw_only=True)
class FaceSeenOnLook(FacePerception):
    """
    Sees a face from a given look on.
    """

    first_look_with_face: int
    """
    The look, counted from one, from which on a face is in view.
    """

    look_count: int = 0
    """
    How often it was asked for faces.
    """

    def report_faces(self, *, world: World) -> list[FaceReport]:
        self.look_count += 1
        if self.look_count < self.first_look_with_face:
            return []
        return [FaceReport(pose=Pose(reference_frame=world.root))]

    def remember_face(self, *, world: World, person_name: str) -> list[FaceReport]:
        return self.report_faces(world=world)


@dataclass(kw_only=True)
class SeatQueriesNotingSpeech(SeatPerception):
    """
    Sees no seats, and notes how much the robot had said at each query.
    """

    voice: RecordingVoice
    """
    The voice of the robot.
    """

    sentence_counts: list[int] = field(default_factory=list)
    """
    How many sentences the robot had said at each query.
    """

    def report_seats(self, robot: AbstractRobot) -> list[SeatReport]:
        self.sentence_counts.append(len(self.voice.sentences))
        return []


@dataclass(kw_only=True)
class RecordingRealDemonstration(RealGuestGuidingDemonstration, RunRecording):
    """
    Guides guests without running its plans, seeing the faces and the sofa it is given.
    """

    faces: FaceSeenOnLook = field(
        default_factory=lambda: FaceSeenOnLook(first_look_with_face=1)
    )
    """
    What tells whether a face is in view.
    """

    scans: list[list[SofaSeat]] = field(default_factory=list)
    """
    The free seat places of each scan of the sofa, in order.
    """

    seats: SeatQueriesNotingSpeech = field(init=False)
    """
    What is asked for the seats before the first guest is received.
    """

    def __post_init__(self) -> None:
        self.seats = SeatQueriesNotingSpeech(voice=self.voice)

    def create_face_perception(self) -> FacePerception:
        return self.faces

    def create_seat_perception(self) -> SeatPerception:
        return self.seats

    def scan_sofa(self, *, world: World) -> list[SofaSeat]:
        return self.scans.pop(0)


def demonstration_and_world(
    **settings,
) -> tuple[RecordingRealDemonstration, World]:
    """
    :param settings: The fields of the demonstration that differ from the defaults.
    :return: A demonstration and the world of a real run of it.
    """
    demonstration = RecordingRealDemonstration(
        voice=RecordingVoice(), clock=lambda: 0.0, **settings
    )
    world = WorldSpecification(
        robots=[demonstration.robot_specification()]
    ).create_world()
    scene = demonstration.build_scene()
    world.merge_world(
        scene,
        root_connection=FixedConnection(
            parent=world.root,
            child=scene.root,
            parent_T_connection_expression=demonstration.map_T_scene,
        ),
    )
    return demonstration, world


# %% finding the face


@requires_hsr
@pytest.mark.parametrize(
    "first_look_with_face, face_height", [(1, 1.7), (2, 1.3), (3, 1.7)]
)
def test_the_robot_looks_until_it_sees_a_face(first_look_with_face, face_height):
    """
    The robot looks at each height in turn, as often as needed, and keeps the height a
    face was seen at.
    """
    demonstration, world = demonstration_and_world(
        faces=FaceSeenOnLook(first_look_with_face=first_look_with_face)
    )

    assert demonstration.find_face_height(world=world) == face_height
    assert len(demonstration.run_nodes) == first_look_with_face
    for [look] in demonstration.run_nodes:
        assert isinstance(look, LookAtAction)
        assert isinstance(look.camera, HSRBHeadRGBDCamera)


@requires_hsr
def test_the_robot_greets_a_guest_whose_face_it_never_sees():
    """
    Without a face in view, the robot stops looking after the given rounds.
    """
    demonstration, world = demonstration_and_world(
        faces=FaceSeenOnLook(first_look_with_face=1000), face_search_rounds=2
    )

    assert demonstration.find_face_height(world=world) == 1.7
    assert demonstration.faces.look_count == 4


# %% the whole run


@requires_hsr
def test_the_guests_are_introduced_once_both_sit():
    """
    The robot raises its torso and asks each guest for their name and favourite drink at
    the door.

    It introduces the guests to each other only after the second one sits, which takes a
    third scan of the sofa here.
    """
    host = ScriptedHost()
    demonstration, world = demonstration_and_world(
        host=host,
        scans=[
            [SofaSeat.LEFT, SofaSeat.RIGHT],
            [SofaSeat.RIGHT],
            [SofaSeat.RIGHT],
            [],
        ],
    )
    anna, ben = host.arriving_guests
    greeting = InteractionSentence.GREETING.format(robot_name=host.robot_name)

    demonstration.perform_plan(world=world)

    assert demonstration.seats.sentence_counts == [0]
    [raise_torso] = demonstration.run_nodes[0]
    assert isinstance(raise_torso, MoveTorsoAction)
    assert raise_torso.torso_state == TorsoState.HIGH
    assert demonstration.voice.sentences == [
        greeting,
        anna.reply_sentence(),
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.LEFT)),
        greeting,
        ben.reply_sentence(),
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.RIGHT)),
        anna.introduction_sentence(listener=ben),
        ben.introduction_sentence(listener=anna),
    ]
    assert demonstration.scans == []


@requires_hsr
def test_the_robot_looks_at_the_sofa_and_drives_without_turning_first():
    """
    After the conversation at the door, the head turns straight to the sofa and the
    robot drives, without turning its base on the spot or centering its head first.
    """
    demonstration, world = demonstration_and_world(
        host=AnnouncingHost(),
        maximum_guest_count=1,
        scans=[[SofaSeat.LEFT, SofaSeat.RIGHT]],
    )

    demonstration.perform_plan(world=world)

    [drive_to_sofa] = [
        nodes
        for nodes in demonstration.run_nodes
        if any(isinstance(node, NavigateAndLookAtAction) for node in nodes)
    ]
    [park_arms, lower_torso, look_at_sofa, drive] = drive_to_sofa
    sofa = demonstration.sofa_look_target(world=world).position.to_np()
    assert isinstance(park_arms, ParkArmsAction)
    assert isinstance(lower_torso, MoveTorsoAction)
    assert lower_torso.torso_state == TorsoState.LOW
    assert isinstance(look_at_sofa, LookAtAction)
    assert look_at_sofa.look_target.position.to_np() == pytest.approx(sofa)
    assert drive.look_at.look_target.position.to_np() == pytest.approx(sofa)


@requires_hsr
def test_the_robot_moves_its_head_into_its_default_position_at_the_end():
    """
    Once the last guest was seated and introduced, the head no longer looks at a guest.
    """
    demonstration, world = demonstration_and_world(
        host=AnnouncingHost(),
        scans=[[SofaSeat.LEFT, SofaSeat.RIGHT], [SofaSeat.RIGHT], []],
    )

    demonstration.perform_plan(world=world)

    assert demonstration.performed[-1] == [CenterHeadAction]


@requires_hsr
def test_the_robot_stops_waiting_for_a_guest_who_does_not_sit():
    """
    The introductions are not held up for longer than the given number of scans.
    """
    demonstration, world = demonstration_and_world(
        scans=[[SofaSeat.RIGHT]] * 5, seating_check_count=3
    )

    demonstration.wait_until_seated(world=world, seat=SofaSeat.RIGHT)

    assert len(demonstration.scans) == 2


# %% without a microphone


@requires_hsr
def test_the_robot_announces_its_actions_instead_of_asking():
    """
    Without a microphone, the robot asks nothing, says what it does where it has not
    just said so, and introduces the guests by the order they arrived in.
    """
    host = AnnouncingHost()
    demonstration, world = demonstration_and_world(
        host=host,
        announces_actions=True,
        scans=[[SofaSeat.LEFT, SofaSeat.RIGHT], [SofaSeat.RIGHT], []],
    )

    def guiding_sentences(*, seat: SofaSeat) -> list[str]:
        return [
            ActionAnnouncement.LOOKING_FOR_FACE,
            AnnouncementSentence.WELCOME.format(robot_name=host.robot_name),
            GuidingSentence.FOLLOW_ME,
            ActionAnnouncement.LOOKING_FOR_SEAT,
            GuidingSentence.TAKE_SEAT.format(seat=seat_name(seat)),
        ]

    demonstration.perform_plan(world=world)

    assert demonstration.voice.sentences == [
        *guiding_sentences(seat=SofaSeat.LEFT),
        ActionAnnouncement.RETURNING_TO_DOOR,
        *guiding_sentences(seat=SofaSeat.RIGHT),
        "Guest 2, this is guest 1.",
        "Guest 1, this is guest 2.",
    ]


@requires_hsr
def test_the_robot_receives_no_more_guests_than_asked_for():
    """
    With one guest at most, the robot stops after seating them, without introductions.
    """
    demonstration, world = demonstration_and_world(
        host=AnnouncingHost(),
        maximum_guest_count=1,
        scans=[[SofaSeat.LEFT, SofaSeat.RIGHT]],
    )

    demonstration.perform_plan(world=world)

    assert len(demonstration.report.seatings) == 1
    assert demonstration.voice.sentences[-1] == GuidingSentence.TAKE_SEAT.format(
        seat=seat_name(SofaSeat.LEFT)
    )
