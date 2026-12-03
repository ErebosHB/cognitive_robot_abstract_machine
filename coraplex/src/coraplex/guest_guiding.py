"""
The HSR guides the guests arriving at the door of the kitchen lab to the free seats of
the sofa, one after the other, until the sofa is full.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from datetime import timedelta
from enum import StrEnum

import numpy as np
from typing_extensions import Callable

from coraplex.plans.executors import ForwardDrivingPlanExecutor, PlanExecutor
from coraplex.sofa_demonstrations import DoorToSofaDemonstration, FreeSeatSentence
from coraplex.voice import PrintedVoice, RobotVoice
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix, Pose
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human
from semantic_digital_twin.specifications.kinematic_structure_entities import (
    BodySpecification,
)
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.geometry import Color, Scale

# %% what the robot says


class GuidingSentence(StrEnum):
    """
    The sentences the robot says to the guest waiting at the door.
    """

    FOLLOW_ME = "Please follow me to the {seat} seat."
    """
    Asks the guest to come along to a free seat place.
    """

    TAKE_SEAT = "Please take the {seat} seat."
    """
    Asks the guest to sit down, once both are at the sofa.
    """

    NO_SEAT_LEFT = "I am sorry, no seat on the sofa is left for you."
    """
    Tells the guest that every seat place is taken.
    """


class ReportSentence(StrEnum):
    """
    The sentences the robot sums up a run with.
    """

    LOOKED_ONCE = "I looked at the sofa once."
    """
    The robot scanned the sofa once.
    """

    LOOKED_SEVERAL_TIMES = "I looked at the sofa {count} times."
    """
    The robot scanned the sofa several times.
    """

    FIRST_LOOK_NONE = "At first, none of its seats was free."
    """
    No seat place was free when the robot first scanned the sofa.
    """

    FIRST_LOOK_ONE = "At first, one of its {total} seats was free."
    """
    One seat place was free when the robot first scanned the sofa.
    """

    FIRST_LOOK_SEVERAL = "At first, {free} of its {total} seats were free."
    """
    Several seat places were free when the robot first scanned the sofa.
    """

    GUIDED_NONE = "I guided no guest to a seat."
    """
    No guest was guided.
    """

    GUIDED_ONE = "I guided one guest, to the {seat} seat."
    """
    One guest was guided.
    """

    GUIDED_SEVERAL = "I guided {count} guests, to the {seats} seats, in that order."
    """
    Several guests were guided.
    """

    DURATION = "That took me {duration}."
    """
    How long the run took.
    """


class TimeUnit(StrEnum):
    """
    The units a duration is spoken in, in the singular.
    """

    MINUTE = "minute"
    SECOND = "second"


# %% what the robot gathered


@dataclass(kw_only=True)
class SofaLook:
    """
    One scan of the sofa.
    """

    free_seats: list[SofaSeat]
    """
    The seat places the scan found free, from left to right.
    """

    elapsed: timedelta
    """
    How long after the start of the run the scan ended.
    """

    def describe(self) -> str:
        """
        :return: A line naming each seat place as free or taken, such as
            ``left free, right taken``.
        """
        return ", ".join(
            f"{seat.name.lower()} {'free' if seat in self.free_seats else 'taken'}"
            for seat in SofaSeat
        )


@dataclass(kw_only=True)
class GuestSeating:
    """
    One guest the robot guided to a seat place.
    """

    guest_number: int
    """
    Which guest it was, counted from one in the order they arrived.
    """

    seat: SofaSeat
    """
    The seat place the guest sat down on.
    """

    elapsed: timedelta
    """
    How long after the start of the run the guest sat down.
    """


@dataclass(kw_only=True)
class GuidingReport:
    """
    What the robot found out and did during one run, in order.
    """

    clock: Callable[[], float] = time.monotonic
    """
    The clock, in seconds, that the times of the run are taken with.
    """

    started_at: float = field(init=False)
    """
    When the run started, on :attr:`clock`.
    """

    looks: list[SofaLook] = field(default_factory=list)
    """
    The scans of the sofa, in order.
    """

    seatings: list[GuestSeating] = field(default_factory=list)
    """
    The guests guided to a seat place, in order.
    """

    def __post_init__(self) -> None:
        """
        Start the run now, on :attr:`clock`.
        """
        self.started_at = self.clock()

    def elapsed(self) -> timedelta:
        """
        :return: How long the run has been going.
        """
        return timedelta(seconds=self.clock() - self.started_at)

    def record_look(self, *, free_seats: list[SofaSeat]) -> None:
        """
        Note a scan of the sofa that ended now.

        :param free_seats: The seat places the scan found free.
        """
        self.looks.append(SofaLook(free_seats=free_seats, elapsed=self.elapsed()))

    def record_seating(self, *, seat: SofaSeat) -> GuestSeating:
        """
        Note that the next guest sat down on ``seat`` now.

        :return: The seating noted.
        """
        seating = GuestSeating(
            guest_number=len(self.seatings) + 1, seat=seat, elapsed=self.elapsed()
        )
        self.seatings.append(seating)
        return seating

    def spoken_summary(self) -> str:
        """
        :return: What the robot says about the run at its end.
        """
        sentences = [
            ReportSentence.LOOKED_ONCE
            if len(self.looks) == 1
            else ReportSentence.LOOKED_SEVERAL_TIMES.format(count=len(self.looks))
        ]
        if self.looks:
            sentences.append(self.first_look_sentence())
        seat_names = [seating.seat.name.lower() for seating in self.seatings]
        match seat_names:
            case []:
                sentences.append(ReportSentence.GUIDED_NONE)
            case [seat_name]:
                sentences.append(ReportSentence.GUIDED_ONE.format(seat=seat_name))
            case [*leading, last]:
                sentences.append(
                    ReportSentence.GUIDED_SEVERAL.format(
                        count=len(seat_names),
                        seats=f"{', '.join(leading)} and {last}",
                    )
                )
        if self.looks:
            sentences.append(
                FreeSeatSentence.describe(free_seats=self.looks[-1].free_seats)
            )
        sentences.append(
            ReportSentence.DURATION.format(
                duration=self.spoken_duration(elapsed=self.elapsed())
            )
        )
        return " ".join(sentences)

    def first_look_sentence(self) -> str:
        """
        :return: How many seat places the first scan of the sofa found free.
        """
        match len(self.looks[0].free_seats):
            case 0:
                return ReportSentence.FIRST_LOOK_NONE
            case 1:
                return ReportSentence.FIRST_LOOK_ONE.format(total=len(SofaSeat))
            case free:
                return ReportSentence.FIRST_LOOK_SEVERAL.format(
                    free=free, total=len(SofaSeat)
                )

    def to_text(self) -> str:
        """
        :return: Every scan and seating of the run on a line of its own, with the time
            it happened at.
        """
        events = [
            (look.elapsed, f"looked at the sofa: {look.describe()}")
            for look in self.looks
        ] + [
            (
                seating.elapsed,
                f"seated guest {seating.guest_number} on the "
                f"{seating.seat.name.lower()} seat",
            )
            for seating in self.seatings
        ]
        lines = [
            f"{self.format_time(elapsed=elapsed)}  {event}"
            for elapsed, event in sorted(events, key=lambda timed_event: timed_event[0])
        ]
        lines.append(f"{self.format_time(elapsed=self.elapsed())}  done")
        return "\n".join(lines)

    @staticmethod
    def spoken_duration(*, elapsed: timedelta) -> str:
        """
        :return: ``elapsed`` in whole minutes and seconds, such as *1 minute and 5
            seconds*.
        """
        minutes, seconds = divmod(round(elapsed.total_seconds()), 60)
        parts = [
            f"{count} {unit}{'' if count == 1 else 's'}"
            for count, unit in ((minutes, TimeUnit.MINUTE), (seconds, TimeUnit.SECOND))
            if count or (unit is TimeUnit.SECOND and not minutes)
        ]
        return " and ".join(parts)

    @staticmethod
    def format_time(*, elapsed: timedelta) -> str:
        """
        :return: ``elapsed`` as minutes and seconds, such as ``2:05``.
        """
        minutes, seconds = divmod(round(elapsed.total_seconds()), 60)
        return f"{minutes}:{seconds:02d}"


# %% the demonstration


class GuestName(StrEnum):
    """
    The names of the bodies a guest is drawn as in simulation.
    """

    WAITING = "guest_{number}"
    """
    The guest standing at the door.
    """

    SEATED = "seated_guest_{number}"
    """
    The guest sitting on the sofa.
    """


@dataclass(kw_only=True)
class GuestGuidingDemonstration(DoorToSofaDemonstration):
    """
    The HSR drives from the door of the kitchen lab to the sofa while looking at it,
    and scans it. As long as a seat place is free, it drives back to the door looking at
    it, tells the guest waiting there which seats are free and guides the guest to the
    first one. Once the sofa is full, it tells the waiting guest and sums the run up.
    """

    executor_type: type[PlanExecutor] = ForwardDrivingPlanExecutor
    """
    The executor running the plan, by default in MuJoCo.
    """

    ros_node_name: str = "hsr_guide_guests_demo"
    """
    The name of the ROS node the demonstration runs as.
    """

    voice: RobotVoice = field(default_factory=PrintedVoice)
    """
    What the robot says its sentences with.
    """

    clock: Callable[[], float] = time.monotonic
    """
    The clock, in seconds, that the times of the :attr:`report` are taken with.
    """

    guest_waiting_spot: HomogeneousTransformationMatrix = field(
        default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(x=-0.6)
    )
    """
    Where on the floor a guest waits in simulation: in front of the door, outside the
    room, so the robot keeps clear of the guest.
    """

    standing_guest_size: Scale = field(default_factory=lambda: Scale(0.4, 0.4, 1.7))
    """
    The extents of the box a guest standing at the door is shaped as, in meters.
    """

    guest_eye_height: float = 1.6
    """
    The height above the floor the robot looks at a guest standing at the door at, in
    meters.
    """

    guest_color: Color = field(
        default_factory=lambda: Color(hue=0.6, saturation=0.8, value=0.9)
    )
    """
    The color a guest is drawn in, set apart from the people sitting on the sofa from
    the start.
    """

    report: GuidingReport | None = field(init=False, default=None)
    """
    What the robot found out and did during the last run, None before the first.
    """

    def populate_scene(self, *, world: World) -> None:
        """
        As :meth:`DoorToSofaDemonstration.populate_scene`, with the first guest waiting
        at the door.
        """
        super().populate_scene(world=world)
        self.spawn_waiting_guest(world=world, number=1)

    def perform_plan(self, *, world: World) -> None:
        """
        Drive to the sofa while looking at it and scan it. While a seat place is
        free, return to the door, guide the waiting guest there and scan again. Then
        return to the door, tell the waiting guest no seat is left and say the
        :attr:`report`.
        """
        self.report = GuidingReport(clock=self.clock)
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: [
                *self.departure_nodes(context=context),
                *self.drive_while_looking_at(
                    goal=self.scanning_pose(world=world),
                    look_target=self.sofa_look_target(world=world),
                ),
            ],
        )
        free_seats = self.scan_sofa(world=world)
        while free_seats:
            self.return_to_door(world=world)
            self.guide_guest(world=world, free_seats=free_seats)
            free_seats = self.scan_sofa(world=world)
        self.return_to_door(world=world)
        self.voice.say(sentence=GuidingSentence.NO_SEAT_LEFT)
        self.voice.say(sentence=self.report.spoken_summary())

    def scan_sofa(self, *, world: World) -> list[SofaSeat]:
        """
        Scan the sofa from where the robot stands and note it in the :attr:`report`.

        :return: The seat places found free, from left to right.
        """
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: self.scanning_nodes(context=context),
        )
        free_seats = SofaSeat.free_in(world)
        self.report.record_look(free_seats=free_seats)
        return free_seats

    def return_to_door(self, *, world: World) -> None:
        """
        Drive back to where the robot started, turned towards the door, while looking
        at the guest waiting there.
        """
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: self.drive_while_looking_at(
                goal=self.greeting_pose(world=world),
                look_target=self.guest_look_target(world=world),
            ),
        )

    def guide_guest(self, *, world: World, free_seats: list[SofaSeat]) -> None:
        """
        Tell the waiting guest which seat places are free, drive to the sofa looking at
        the first of them and let the guest sit down on it.

        :param free_seats: The free seat places, from left to right.
        """
        seat = free_seats[0]
        seat_name = seat.name.lower()
        self.voice.say(sentence=FreeSeatSentence.describe(free_seats=free_seats))
        self.voice.say(sentence=GuidingSentence.FOLLOW_ME.format(seat=seat_name))
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: self.drive_while_looking_at(
                goal=self.scanning_pose(world=world),
                look_target=Pose.from_xyz_rpy(reference_frame=seat.region_in(world)),
            ),
        )
        self.voice.say(sentence=GuidingSentence.TAKE_SEAT.format(seat=seat_name))
        seating = self.report.record_seating(seat=seat)
        self.seat_guest(world=world, guest_number=seating.guest_number, seat=seat)

    def seat_guest(self, *, world: World, guest_number: int, seat: SofaSeat) -> None:
        """
        Move the waiting guest onto ``seat`` and let the next guest wait at the door.

        :param guest_number: Which guest sits down, counted from one.
        """
        waiting_name = GuestName.WAITING.format(number=guest_number)
        [guest] = [
            human
            for human in world.get_semantic_annotations_by_type(Human)
            if human.root.name.name == waiting_name
        ]
        with world.modify_world():
            world.remove_semantic_annotation(guest)
            world.remove_branch_from_world(guest.root)
        seated_name = GuestName.SEATED.format(number=guest_number)
        seat.place_person_in(
            world,
            Human.get_annotation_specification(
                seated_name,
                BodySpecification.box(seated_name, self.person_size, self.guest_color),
            ),
        )
        self.spawn_waiting_guest(world=world, number=guest_number + 1)

    def spawn_waiting_guest(self, *, world: World, number: int) -> None:
        """
        Let a guest stand at the :attr:`guest_waiting_spot`.

        :param number: Which guest it is, counted from one.
        """
        name = GuestName.WAITING.format(number=number)
        Human.get_annotation_specification(
            name,
            BodySpecification.box(name, self.standing_guest_size, self.guest_color),
        ).spawn(
            world,
            parent_T_self=self.guest_waiting_spot
            @ HomogeneousTransformationMatrix.from_xyz_rpy(
                z=self.standing_guest_size.z / 2
            ),
        )

    def greeting_pose(self, *, world: World) -> Pose:
        """
        :param world: The world the robot drives in.
        :return: Where the robot talks to the waiting guest: where it started, turned
            round to face the door.
        """
        start = self.robot_start.pose
        return Pose.from_xyz_rpy(
            x=start.x, y=start.y, yaw=start.yaw + np.pi, reference_frame=world.root
        )

    def guest_look_target(self, *, world: World) -> Pose:
        """
        :param world: The world the robot drives in.
        :return: Where the face of a guest waiting at the door is.
        """
        spot = self.guest_waiting_spot.pose
        return Pose.from_xyz_rpy(
            x=spot.x, y=spot.y, z=self.guest_eye_height, reference_frame=world.root
        )
