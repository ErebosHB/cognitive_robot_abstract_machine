"""
Tests for guiding the guests arriving at the door to the free seats of the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import timedelta

import numpy as np
import pytest

from coraplex.guest_guiding import (
    GuestGuidingDemonstration,
    GuestName,
    GuidingReport,
    GuidingSentence,
    ReportSentence,
    SofaLook,
)
from coraplex.robot_plans.actions.composite.facing import (
    FaceAndLookAtAction,
    NavigateAndLookAtAction,
)
from coraplex.robot_plans.actions.core.misc import DetectSeatsAction, FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import MoveTorsoAction, ParkArmsAction
from coraplex.sofa_demonstrations import FreeSeatSentence
from coraplex.voice import RobotVoice
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.robots.hsrb import HSRB
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human
from semantic_digital_twin.world import World

from .sofa_run_recording import RunRecording

requires_hsr = pytest.mark.skipif(
    not HSRB.is_description_installed(),
    reason="The description of the HSR is not installed",
)

# %% mimics


@dataclass(kw_only=True)
class RecordingVoice(RobotVoice):
    """
    Keeps the sentences it is given instead of saying them.
    """

    sentences: list[str] = field(default_factory=list)
    """
    The sentences said, in order.
    """

    def say(self, *, sentence: str) -> None:
        self.sentences.append(sentence)


@dataclass(kw_only=True)
class SteppingClock:
    """
    A clock that moves on by :attr:`step` seconds every time it is read.
    """

    step: float
    """
    How far the clock moves on per reading, in seconds.
    """

    now: float = 0.0
    """
    The time the clock shows next.
    """

    def __call__(self) -> float:
        reading = self.now
        self.now += self.step
        return reading


@dataclass(kw_only=True)
class RecordingGuidingDemonstration(RunRecording, GuestGuidingDemonstration):
    """
    Guides guests without running its plans, so the seats change only when a guest sits
    down.
    """


@dataclass(kw_only=True)
class GuidedRun:
    """
    A demonstration that guided guests until the sofa was full, and its world.
    """

    demonstration: RecordingGuidingDemonstration
    """
    The demonstration, with a clock standing still.
    """

    world: World
    """
    The world the guests were guided in.
    """

    @classmethod
    def from_occupied_seats(cls, *, occupied_seats: list[SofaSeat]) -> GuidedRun:
        """
        :param occupied_seats: The seat places a person sits on from the start.
        """
        demonstration = RecordingGuidingDemonstration(
            occupied_seats=occupied_seats, voice=RecordingVoice(), clock=lambda: 0.0
        )
        world = demonstration.build_simulated_world()
        demonstration.perform_plan(world=world)
        return cls(demonstration=demonstration, world=world)


def seat_name(seat: SofaSeat) -> str:
    """
    :return: The name the robot calls ``seat`` by.
    """
    return seat.name.lower()


# %% guiding


@requires_hsr
def test_a_guest_is_guided_to_the_one_free_seat():
    """
    With the right seat taken, the waiting guest is told the left seat is free and is
    guided there; the next guest is told that no seat is left.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[SofaSeat.RIGHT])
    demonstration, world = run.demonstration, run.world

    assert [seating.seat for seating in demonstration.report.seatings] == [
        SofaSeat.LEFT
    ]
    assert SofaSeat.free_in(world) == []
    assert demonstration.voice.sentences == [
        FreeSeatSentence.describe(free_seats=[SofaSeat.LEFT]),
        GuidingSentence.FOLLOW_ME.format(seat=seat_name(SofaSeat.LEFT)),
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.LEFT)),
        GuidingSentence.NO_SEAT_LEFT,
        demonstration.report.spoken_summary(),
    ]


@requires_hsr
def test_guests_fill_an_empty_sofa_from_left_to_right():
    """
    An empty sofa takes two guests, the first on the left seat, after three looks.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[])
    demonstration, world = run.demonstration, run.world

    assert [seating.seat for seating in demonstration.report.seatings] == [
        SofaSeat.LEFT,
        SofaSeat.RIGHT,
    ]
    assert len(demonstration.report.looks) == 3
    assert SofaSeat.free_in(world) == []


@requires_hsr
def test_a_full_sofa_takes_no_guest():
    """
    With both seats taken, the robot only tells the waiting guest and sums up.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=list(SofaSeat)
    ).demonstration

    assert demonstration.report.seatings == []
    assert demonstration.voice.sentences == [
        GuidingSentence.NO_SEAT_LEFT,
        demonstration.report.spoken_summary(),
    ]


@requires_hsr
def test_one_guest_takes_nine_runs():
    """
    Driving to the sofa looking at it, scanning, returning to the door, talking to the
    guest, guiding the guest, talking to the guest at the sofa, scanning again,
    returning to the door and talking to the next guest are a run each.

    Every drive starts with parking the arm and turning to what the robot looks at,
    which may be behind it.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=[SofaSeat.RIGHT]
    ).demonstration
    driving_while_looking = [
        ParkArmsAction,
        FaceAndLookAtAction,
        NavigateAndLookAtAction,
    ]
    scanning = [MoveTorsoAction, DetectSeatsAction, MoveTorsoAction]
    talking = [LookAtAction, FollowFaceAction]

    assert demonstration.performed == [
        driving_while_looking,
        scanning,
        driving_while_looking,
        talking,
        driving_while_looking,
        talking,
        scanning,
        driving_while_looking,
        talking,
    ]


@requires_hsr
def test_the_robot_follows_the_face_of_the_guest_it_talks_to():
    """
    The robot follows the face of the first guest at the door and at the sofa, and that
    of the second guest when it tells them no seat is left.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=[SofaSeat.RIGHT]
    ).demonstration

    assert [
        node.person_name
        for nodes in demonstration.run_nodes
        for node in nodes
        if isinstance(node, FollowFaceAction)
    ] == [GuestName.NUMBERED.format(number=number) for number in (1, 1, 2)]


@requires_hsr
def test_the_robot_looks_at_the_guest_where_it_talks_to_them():
    """
    Before following a face, the robot looks at the guest at the head of the queue at
    the door, and at the guest beside it at the sofa.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[SofaSeat.RIGHT])
    demonstration, world = run.demonstration, run.world
    at_door = demonstration.guest_look_target(
        world=world, world_T_guest=demonstration.queue_place(world=world, index=0)
    )
    at_sofa = demonstration.guest_look_target(
        world=world, world_T_guest=demonstration.guest_spot_at_sofa(world=world)
    )

    assert np.array(
        [
            node.look_target.position.to_np()
            for nodes in demonstration.run_nodes
            for node in nodes
            if isinstance(node, LookAtAction)
        ]
    ) == pytest.approx(
        np.array([target.position.to_np() for target in (at_door, at_sofa, at_door)])
    )


@requires_hsr
def test_the_queue_holds_a_guest_per_free_seat_and_one_more():
    """
    With one seat free, two guests queue at the door: one is guided, one finds the sofa
    full.
    """
    demonstration = GuestGuidingDemonstration(occupied_seats=[SofaSeat.RIGHT])
    world = demonstration.build_simulated_world()

    assert [
        human.root.name.name
        for human in world.get_semantic_annotations_by_type(Human)
        if human.root.name.name.startswith(GuestName.NUMBERED.format(number=""))
    ] == [GuestName.NUMBERED.format(number=number) for number in (1, 2)]


@requires_hsr
def test_the_queue_moves_up_once_a_guest_sits():
    """
    The guest guided to the left seat sits there, and the guest behind it moves to the
    head of the queue.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[SofaSeat.RIGHT])
    guests = {
        human.root.name.name: human
        for human in run.world.get_semantic_annotations_by_type(Human)
    }
    second_guest = guests[GuestName.NUMBERED.format(number=2)]

    assert guests[GuestName.NUMBERED.format(number=1)] in Human.get_instances_in_region(
        SofaSeat.LEFT.region_in(run.world)
    )
    assert second_guest.root.global_transform.position.to_np() == pytest.approx(
        run.demonstration.queue_place(world=run.world, index=0).position.to_np()
    )


@requires_hsr
@pytest.mark.parametrize("seat", list(SofaSeat))
def test_a_seat_is_looked_at_in_world_coordinates(seat):
    """
    The look target on a seat is the origin of its region, given in the frame of the
    world's root, so a plan shows where it is.
    """
    demonstration = GuestGuidingDemonstration()
    world = demonstration.build_simulated_world()

    look_target = demonstration.seat_look_target(world=world, seat=seat)

    assert look_target.reference_frame == world.root
    assert look_target.position.to_np() == pytest.approx(
        seat.region_in(world).global_transform.position.to_np()
    )


# %% the report


def test_summary_of_one_guest():
    """
    The summary counts the looks, names the free seats of the first look, the seat the
    guest was guided to, that the sofa is full and how long it took.
    """
    report = GuidingReport(clock=SteppingClock(step=0.0))
    report.record_look(free_seats=[SofaSeat.LEFT])
    report.record_seating(seat=SofaSeat.LEFT)
    report.record_look(free_seats=[])

    assert report.spoken_summary() == " ".join(
        [
            ReportSentence.LOOKED_SEVERAL_TIMES.format(count=2),
            ReportSentence.FIRST_LOOK_ONE.format(total=len(SofaSeat)),
            ReportSentence.GUIDED_ONE.format(seat=seat_name(SofaSeat.LEFT)),
            FreeSeatSentence.NONE,
            ReportSentence.DURATION.format(
                duration=GuidingReport.spoken_duration(elapsed=timedelta())
            ),
        ]
    )


def test_summary_of_two_guests():
    """
    Several guests are named by their seats, in the order they were guided.
    """
    report = GuidingReport(clock=SteppingClock(step=0.0))
    report.record_look(free_seats=list(SofaSeat))
    report.record_seating(seat=SofaSeat.LEFT)
    report.record_seating(seat=SofaSeat.RIGHT)

    assert (
        ReportSentence.FIRST_LOOK_SEVERAL.format(
            free=len(SofaSeat), total=len(SofaSeat)
        )
        in report.spoken_summary()
    )
    assert (
        ReportSentence.GUIDED_SEVERAL.format(
            count=2,
            seats=f"{seat_name(SofaSeat.LEFT)} and {seat_name(SofaSeat.RIGHT)}",
        )
        in report.spoken_summary()
    )


def test_summary_of_a_full_sofa():
    """
    A sofa full from the start is looked at once, and nobody is guided.
    """
    report = GuidingReport(clock=SteppingClock(step=0.0))
    report.record_look(free_seats=[])

    assert report.spoken_summary().startswith(
        " ".join(
            [
                ReportSentence.LOOKED_ONCE,
                ReportSentence.FIRST_LOOK_NONE,
                ReportSentence.GUIDED_NONE,
            ]
        )
    )


@pytest.mark.parametrize(
    "seconds, spoken",
    [
        (0, "0 seconds"),
        (1, "1 second"),
        (60, "1 minute"),
        (61, "1 minute and 1 second"),
        (125, "2 minutes and 5 seconds"),
    ],
)
def test_spoken_duration(seconds, spoken):
    """
    A duration is spoken in whole minutes and seconds, leaving out a zero part.
    """
    assert GuidingReport.spoken_duration(elapsed=timedelta(seconds=seconds)) == spoken


def test_report_lists_every_event_at_its_time():
    """
    The written report has a line per look and seating, at the time it happened, and
    ends with the time the run took.
    """
    report = GuidingReport(clock=SteppingClock(step=65.0))
    report.record_look(free_seats=[SofaSeat.LEFT])
    report.record_seating(seat=SofaSeat.LEFT)

    assert report.to_text().splitlines() == [
        f"1:05  looked at the sofa: {report.looks[0].describe()}",
        f"2:10  seated guest 1 on the {seat_name(SofaSeat.LEFT)} seat",
        "3:15  done",
    ]


def test_a_look_names_every_seat_free_or_taken():
    """
    A look names the seats from left to right, each free or taken.
    """
    look = SofaLook(free_seats=[SofaSeat.RIGHT], elapsed=timedelta())

    assert look.describe() == (
        f"{seat_name(SofaSeat.LEFT)} taken, {seat_name(SofaSeat.RIGHT)} free"
    )
