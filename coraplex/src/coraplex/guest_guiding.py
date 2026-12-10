"""
The HSR receives the guests arriving at the door of the kitchen lab one after the other,
learns who they are and guides each to a free seat of the sofa, where it introduces the
guests to each other.
"""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from concurrent.futures import ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from datetime import timedelta
from enum import StrEnum

import numpy as np
from typing_extensions import Callable

from coraplex.exceptions import TooFewGuestLooks
from coraplex.plans.executors import ForwardDrivingPlanExecutor, PlanExecutor
from coraplex.robot_plans.actions.core.misc import FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.sofa_demonstrations import DoorToSofaDemonstration
from coraplex.voice import PrintedVoice, RobotVoice
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix, Pose
from semantic_digital_twin.adapters.multi_sim import ContactCategories, MujocoGeom
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human
from semantic_digital_twin.specifications.connections import (
    Connection6DoFSpecification,
)
from semantic_digital_twin.specifications.kinematic_structure_entities import (
    BodySpecification,
)
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.geometry import Color
from semantic_digital_twin.world_description.world_entity import GravityCompensation

# %% what the robot says


class GuidingSentence(StrEnum):
    """
    The sentences the robot says to the guest it receives and guides.
    """

    EARLIER_GUEST_LOOK = "A guest who came before you is wearing {clothing}."
    """
    Describes a guest who arrived earlier, so the guest at the door can recognize them.
    """

    FOLLOW_ME = "Please follow me to the sofa."
    """
    Asks the guest to come along to the sofa.
    """

    TAKE_SEAT = "Please take the {seat} seat."
    """
    Offers the guest a free seat place, once both are at the sofa.
    """

    NO_SEAT_LEFT = "I am sorry, no seat on the sofa is left for you."
    """
    Tells the guest that every seat place is taken.
    """


# %% what the robot gathered


@dataclass(kw_only=True)
class GuestLook:
    """
    What a guest wears, the way the robot perceives and describes it.
    """

    clothing: str
    """
    The clothes, as the robot names them in a sentence, such as *a blue shirt*.
    """

    color: Color
    """
    The color the guest is drawn in, in simulation.
    """


@dataclass(kw_only=True)
class GuestSighting:
    """
    The robot perceiving what a guest waiting at the door wears.
    """

    guest_number: int
    """
    Which guest it was, counted from one in the order they arrived.
    """

    look: GuestLook
    """
    What the guest wears.
    """

    elapsed: timedelta
    """
    How long after the start of the run the robot perceived it.
    """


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

    sightings: list[GuestSighting] = field(default_factory=list)
    """
    What each guest wore at the door, in order of arrival.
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

    def record_sighting(self, *, guest_number: int, look: GuestLook) -> None:
        """
        Note that the robot perceived now what guest ``guest_number`` wears.
        """
        self.sightings.append(
            GuestSighting(guest_number=guest_number, look=look, elapsed=self.elapsed())
        )

    def record_look(self, *, free_seats: list[SofaSeat]) -> None:
        """
        Note a scan of the sofa that ended now.

        :param free_seats: The seat places the scan found free.
        """
        self.looks.append(SofaLook(free_seats=free_seats, elapsed=self.elapsed()))

    def record_seating(self, *, guest_number: int, seat: SofaSeat) -> None:
        """
        Note that guest ``guest_number`` sat down on ``seat`` now.
        """
        self.seatings.append(
            GuestSeating(guest_number=guest_number, seat=seat, elapsed=self.elapsed())
        )

    def to_text(self) -> str:
        """
        :return: Every sighting, scan and seating of the run on a line of its own, with
            the time it happened at.
        """
        events = (
            [
                (
                    sighting.elapsed,
                    f"saw guest {sighting.guest_number} at the door, wearing "
                    f"{sighting.look.clothing}",
                )
                for sighting in self.sightings
            ]
            + [
                (look.elapsed, f"looked at the sofa: {look.describe()}")
                for look in self.looks
            ]
            + [
                (
                    seating.elapsed,
                    f"seated guest {seating.guest_number} on the "
                    f"{seating.seat.name.lower()} seat",
                )
                for seating in self.seatings
            ]
        )
        lines = [
            f"{self.format_time(elapsed=elapsed)}  {event}"
            for elapsed, event in sorted(events, key=lambda timed_event: timed_event[0])
        ]
        lines.append(f"{self.format_time(elapsed=self.elapsed())}  done")
        return "\n".join(lines)

    @staticmethod
    def format_time(*, elapsed: timedelta) -> str:
        """
        :return: ``elapsed`` as minutes and seconds, such as ``2:05``.
        """
        minutes, seconds = divmod(round(elapsed.total_seconds()), 60)
        return f"{minutes}:{seconds:02d}"


# %% talking with the guests


@dataclass(kw_only=True)
class SpokenIntroduction:
    """
    A sentence introducing one seated guest to another.
    """

    sentence: str
    """
    What the robot says.
    """

    introduced_guest_number: int
    """
    The guest the sentence introduces, whom the robot looks at while saying it, counted
    from one in the order the guests arrived.
    """


class GuestHost(ABC):
    """
    Talks with each guest the robot guides: at the door before guiding them, and on the
    sofa once they sat down.
    """

    @abstractmethod
    def welcome_guest(self, *, voice: RobotVoice) -> None:
        """
        Welcome the guest waiting at the door, before the robot guides them to a seat.

        :param voice: What the robot says its sentences with.
        """

    @abstractmethod
    def compose_introductions(self) -> list[SpokenIntroduction]:
        """
        :return: The sentences introducing the guest welcomed last, who just sat down,
            and every guest welcomed before to each other, in the order they are said.
        """


@dataclass(kw_only=True)
class SilentHost(GuestHost):
    """
    Says nothing to the guests beyond guiding them.
    """

    def welcome_guest(self, *, voice: RobotVoice) -> None:
        pass

    def compose_introductions(self) -> list[SpokenIntroduction]:
        return []


# %% the demonstration


class GuestName(StrEnum):
    """
    The names of the bodies the guests are drawn as in simulation.
    """

    NUMBERED = "guest_{number}"
    """
    A guest, by the number of its place in the queue at the start, counted from one.
    """


@dataclass(kw_only=True)
class GuestGuidingDemonstration(DoorToSofaDemonstration):
    """
    The HSR receives the guests at the door one after the other, one for every seat
    place free at the start. It perceives what each guest wears, describes the guests
    who came before, lets the :attr:`host` welcome the guest and guides the guest to the
    sofa, where it offers them a free seat place and introduces the guests to each other.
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

    host: GuestHost = field(default_factory=SilentHost)
    """
    What the robot says to each guest besides guiding them.
    """

    clock: Callable[[], float] = time.monotonic
    """
    The clock, in seconds, that the times of the :attr:`report` are taken with.
    """

    guest_looks: list[GuestLook] = field(
        default_factory=lambda: [
            GuestLook(
                clothing="a blue shirt",
                color=Color(hue=0.6, saturation=0.8, value=0.9),
            ),
            GuestLook(
                clothing="a green shirt",
                color=Color(hue=0.33, saturation=0.8, value=0.8),
            ),
        ]
    )
    """
    What the guests wear in simulation, in the order they arrive; the robot perceives
    these looks at the door. Their colors are set apart from the people sitting on the
    sofa from the start.
    """

    scanning_torso_state: TorsoState = TorsoState.LOW
    """
    The torso height the robot looks at the sofa from: low, as a higher torso lifts the
    parked arm into the view of the head camera.
    """

    robot_start: HomogeneousTransformationMatrix = field(
        default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(
            x=0.4, yaw=np.pi
        )
    )
    """
    Where the robot starts in a simulated run: just inside the door in the south wall of
    the kitchen lab, facing the first guest waiting in front of it.
    """

    guest_waiting_spot: HomogeneousTransformationMatrix = field(
        default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(x=-0.6)
    )
    """
    Where on the floor the first guest of the queue waits in simulation: in front of the
    door, outside the room, so the robot keeps clear of the guest.
    """

    guest_spacing: float = 0.6
    """
    How far apart the guests queue in simulation, one behind the other away from the
    door, in meters.
    """

    guest_spot_beside_robot: HomogeneousTransformationMatrix = field(
        default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(
            x=0.3, y=0.8
        )
    )
    """
    Where on the floor a guest who followed the robot to the sofa stands in simulation,
    relative to the robot's base standing at :meth:`scanning_pose`.
    """

    guest_following_duration: timedelta = timedelta(seconds=3)
    """
    How long the robot follows the face of the guest it talks to, at least.
    """

    conversation_check_interval: timedelta = timedelta(seconds=0.5)
    """
    How long the robot waits for a conversation to end before it follows the face of
    the guest for another :attr:`guest_following_duration`.
    """

    report: GuidingReport | None = field(init=False, default=None)
    """
    What the robot found out and did during the last run, None before the first.
    """

    @property
    def guest_count(self) -> int:
        """
        :return: How many guests arrive: one for every seat place free at the start.
        """
        return len(SofaSeat) - len(self.occupied_seats)

    def populate_scene(self, *, world: World) -> None:
        """
        As :meth:`DoorToSofaDemonstration.populate_scene`, with a queue of
        :attr:`guest_count` guests at the door.

        :raises TooFewGuestLooks: When :attr:`guest_looks` has no look for every guest.
        """
        if len(self.guest_looks) < self.guest_count:
            raise TooFewGuestLooks(
                guest_count=self.guest_count, look_count=len(self.guest_looks)
            )
        super().populate_scene(world=world)
        for number in range(1, self.guest_count + 1):
            self.spawn_guest(world=world, number=number)

    def perform_plan(self, *, world: World) -> None:
        """
        For every guest in turn, receive the guest waiting at the door and guide them to
        the sofa. The robot starts at the door, facing the first guest; for every later
        guest it returns to the door.
        """
        self.report = GuidingReport(clock=self.clock)
        for guest_number in range(1, self.guest_count + 1):
            if guest_number > 1:
                self.return_to_door(world=world)
            self.receive_guest(world=world, guest_number=guest_number)
            self.guide_guest(world=world, guest_number=guest_number)

    def return_to_door(self, *, world: World) -> None:
        """
        Drive back to where the robot started, facing the door, while looking at the
        guest waiting there.
        """
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: self.drive_while_looking_at(
                context=context,
                goal=self.greeting_pose(world=world),
                look_target=self.guest_look_target(
                    world=world, world_T_guest=self.queue_place(world=world, index=0)
                ),
            ),
        )

    def receive_guest(self, *, world: World, guest_number: int) -> None:
        """
        Look at the guest waiting at the door and note what they wear, capturing a frame
        of :attr:`simulated_perception`, if there is one. Then, following the guest's
        face, describe the guests who came before by what they wear, let the
        :attr:`host` welcome the guest and ask the guest to follow the robot to the sofa.

        :param guest_number: Which guest waits at the door, counted from one.
        """
        world_T_guest = self.queue_place(world=world, index=0)
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: [
                LookAtAction(
                    look_target=self.guest_look_target(
                        world=world, world_T_guest=world_T_guest
                    )
                )
            ],
        )
        if self.simulated_perception is not None:
            self.simulated_perception.capture_frame()
        earlier_looks = [sighting.look for sighting in self.report.sightings]
        # In simulation, the robot perceives the look the guest was given.
        self.report.record_sighting(
            guest_number=guest_number, look=self.guest_looks[guest_number - 1]
        )
        self.talk_to_guest(
            world=world,
            guest_number=guest_number,
            world_T_guest=world_T_guest,
            conversation=lambda: self.hold_door_conversation(
                earlier_looks=earlier_looks
            ),
        )

    def hold_door_conversation(self, *, earlier_looks: list[GuestLook]) -> None:
        """
        Describe each guest who came before by what they wear, let the :attr:`host`
        welcome the guest at the door and ask them to follow the robot.

        :param earlier_looks: What the guests who came before wear, in order of arrival.
        """
        for look in earlier_looks:
            self.voice.say(
                sentence=GuidingSentence.EARLIER_GUEST_LOOK.format(
                    clothing=look.clothing
                )
            )
        self.host.welcome_guest(voice=self.voice)
        self.voice.say(sentence=GuidingSentence.FOLLOW_ME)

    def guide_guest(self, *, world: World, guest_number: int) -> None:
        """
        Drive to the sofa while looking at it, with the guest following, scan the sofa and offer the guest the first free seat place. Once the guest sat
        down, introduce them and the guests seated before to each other. Without a free
        seat place, tell the guest that none is left.

        :param guest_number: Which guest follows the robot, counted from one.
        """
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: self.drive_while_looking_at(
                context=context,
                goal=self.scanning_pose(world=world),
                look_target=self.sofa_look_target(world=world),
            ),
        )
        world_T_guest = self.guest_spot_at_sofa(world=world)
        self.guests_by_name(world=world)[
            GuestName.NUMBERED.format(number=guest_number)
        ].root.parent_connection.origin = world_T_guest
        free_seats = self.scan_sofa(world=world)
        if not free_seats:
            self.talk_to_guest(
                world=world,
                guest_number=guest_number,
                world_T_guest=world_T_guest,
                conversation=lambda: self.voice.say(
                    sentence=GuidingSentence.NO_SEAT_LEFT
                ),
            )
            return
        seat = free_seats[0]
        self.talk_to_guest(
            world=world,
            guest_number=guest_number,
            world_T_guest=world_T_guest,
            conversation=lambda: self.voice.say(
                sentence=GuidingSentence.TAKE_SEAT.format(seat=seat.name.lower())
            ),
        )
        self.report.record_seating(guest_number=guest_number, seat=seat)
        self.seat_guest(world=world, guest_number=guest_number, seat=seat)
        self.introduce_guests(world=world)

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

    def introduce_guests(self, *, world: World) -> None:
        """
        Say every introduction the :attr:`host` composes for the guest who just sat
        down, each while following the face of the guest it introduces.
        """
        guests = self.guests_by_name(world=world)
        for introduction in self.host.compose_introductions():
            guest_number = introduction.introduced_guest_number
            self.talk_to_guest(
                world=world,
                guest_number=guest_number,
                world_T_guest=guests[
                    GuestName.NUMBERED.format(number=guest_number)
                ].root.global_transform,
                conversation=lambda: self.voice.say(sentence=introduction.sentence),
            )

    def talk_to_guest(
        self,
        *,
        world: World,
        guest_number: int,
        world_T_guest: HomogeneousTransformationMatrix,
        conversation: Callable[[], None],
    ) -> None:
        """
        Hold ``conversation`` while following the face of a guest after looking to where
        the guest stands: for at least :attr:`guest_following_duration` and until the
        conversation ended.

        :param guest_number: Which guest the robot talks to, counted from one.
        :param world_T_guest: Where the body of the guest is expected to be.
        :param conversation: What the robot says to the guest and hears from them.
        """
        with ThreadPoolExecutor(max_workers=1) as speaker:
            talking = speaker.submit(conversation)
            self.execute_sequence(
                world=world,
                build_nodes=lambda context: [
                    LookAtAction(
                        look_target=self.guest_look_target(
                            world=world, world_T_guest=world_T_guest
                        )
                    ),
                    self.follow_guest_face(guest_number=guest_number),
                ],
            )
            while not wait(
                [talking], timeout=self.conversation_check_interval.total_seconds()
            ).done:
                self.execute_sequence(
                    world=world,
                    build_nodes=lambda context: [
                        self.follow_guest_face(guest_number=guest_number)
                    ],
                )
            # Reading the result raises what the conversation raised.
            talking.result()

    def follow_guest_face(self, *, guest_number: int) -> FollowFaceAction:
        """
        :param guest_number: Which guest the robot talks to, counted from one.
        :return: Following the face of the guest for :attr:`guest_following_duration`.
        """
        return FollowFaceAction(
            person_name=GuestName.NUMBERED.format(number=guest_number),
            duration=self.guest_following_duration,
        )

    @staticmethod
    def guests_by_name(*, world: World) -> dict[str, Human]:
        """
        :return: Every person in ``world``, guests and those sitting on the sofa from the
            start, by the name of their body.
        """
        return {
            human.root.name.name: human
            for human in world.get_semantic_annotations_by_type(Human)
        }

    def seat_guest(self, *, world: World, guest_number: int, seat: SofaSeat) -> None:
        """
        Move a guest onto ``seat``, and the guests queuing behind it one place forward.

        :param guest_number: Which guest sits down, counted from one.
        """
        guests = self.guests_by_name(world=world)
        guests[
            GuestName.NUMBERED.format(number=guest_number)
        ].root.parent_connection.origin = seat.region_in(world).global_transform
        number = guest_number + 1
        while GuestName.NUMBERED.format(number=number) in guests:
            guests[
                GuestName.NUMBERED.format(number=number)
            ].root.parent_connection.origin = self.queue_place(
                world=world, index=number - guest_number - 1
            )
            number += 1

    def spawn_guest(self, *, world: World, number: int) -> None:
        """
        Let a guest stand at its place in the queue, as a box of :attr:`person_size` in
        the color of its look, that can be moved, and that the physics neither lets fall
        nor pushes away.

        :param number: Which guest it is, counted from one at the head of the queue.
        """
        name = GuestName.NUMBERED.format(number=number)
        guest = Human.get_annotation_specification(
            name,
            BodySpecification.box(
                name,
                self.person_size,
                self.guest_looks[number - 1].color,
                connection_specification=Connection6DoFSpecification(),
            ),
        ).spawn(world, parent_T_self=self.queue_place(world=world, index=number - 1))
        guest.root.add_simulator_property(GravityCompensation(fraction=1.0))
        for shape in guest.root.collision:
            shape.add_simulator_property(
                MujocoGeom(
                    contact_type=ContactCategories.NONE,
                    contact_affinity=ContactCategories.NONE,
                )
            )

    def queue_place(
        self, *, world: World, index: int
    ) -> HomogeneousTransformationMatrix:
        """
        :param world: The world the guests queue in.
        :param index: The place in the queue, counted from zero at the door.
        :return: Where the body of a guest standing at that place is, in the frame of
            the root of ``world``.
        """
        world_T_place = self.guest_waiting_spot @ (
            HomogeneousTransformationMatrix.from_xyz_rpy(
                x=-index * self.guest_spacing, z=self.person_size.z / 2
            )
        )
        world_T_place.reference_frame = world.root
        return world_T_place

    def greeting_pose(self, *, world: World) -> Pose:
        """
        :param world: The world the robot drives in.
        :return: Where the robot talks to the waiting guest: where it started, facing
            the door.
        """
        start = self.robot_start.pose
        return Pose.from_xyz_rpy(
            x=start.x, y=start.y, yaw=start.yaw, reference_frame=world.root
        )

    def guest_spot_at_sofa(self, *, world: World) -> HomogeneousTransformationMatrix:
        """
        :param world: The world the robot drives in.
        :return: Where the body of a guest who followed the robot to the sofa is, at
            :attr:`guest_spot_beside_robot`, in the frame of the root of ``world``.
        """
        world_T_spot = (
            self.scanning_pose(world=world).homogeneous_matrix
            @ self.guest_spot_beside_robot
            @ HomogeneousTransformationMatrix.from_xyz_rpy(z=self.person_size.z / 2)
        )
        world_T_spot.reference_frame = world.root
        return world_T_spot

    def guest_look_target(
        self, *, world: World, world_T_guest: HomogeneousTransformationMatrix
    ) -> Pose:
        """
        :param world: The world the robot drives in.
        :param world_T_guest: Where the body of the guest is.
        :return: The top of the guest.
        """
        place = world_T_guest.position.to_np()
        return Pose.from_xyz_rpy(
            x=place[0],
            y=place[1],
            z=place[2] + self.person_size.z / 2,
            reference_frame=world.root,
        )
