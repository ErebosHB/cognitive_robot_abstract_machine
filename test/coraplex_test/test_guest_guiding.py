"""
Tests for receiving the guests arriving at the door and guiding them to the free seats
of the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import timedelta

import time

import numpy as np
import pytest

from coraplex.exceptions import NoScriptedGuestLeft, TooFewGuestLooks
from coraplex.guest_guiding import (
    GuestGuidingDemonstration,
    GuestName,
    GuidingReport,
    GuidingSentence,
    SofaLook,
)
from coraplex.robot_plans.actions.composite.facing import (
    FaceAndLookAtAction,
    NavigateAndLookAtAction,
)
from coraplex.pumas_navigation import PumasPlanExecutor
from coraplex.robot_plans.actions.core.misc import DetectSeatsAction, FollowFaceAction
from coraplex.robot_plans.actions.core.navigation import (
    LookAtAction,
)
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
    ParkArmsAction,
)
from coraplex.voice import RobotVoice
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.robots.hsrb import HSRB
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connections import FixedConnection
from semantic_digital_twin.world_description.world_entity import Body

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
class GuidingOneGuestMoreThanSeats(RecordingGuidingDemonstration):
    """
    Receives one guest more than seat places are free at the start, so the last guest
    finds the sofa full.
    """

    @property
    def guest_count(self) -> int:
        """
        Differs from :attr:`GuestGuidingDemonstration.guest_count` in one guest more.
        """
        return super().guest_count + 1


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
    def from_occupied_seats(
        cls,
        *,
        occupied_seats: list[SofaSeat],
        demonstration_type: type[
            RecordingGuidingDemonstration
        ] = RecordingGuidingDemonstration,
    ) -> GuidedRun:
        """
        :param occupied_seats: The seat places a person sits on from the start.
        :param demonstration_type: The kind of demonstration that guides the guests.
        """
        demonstration = demonstration_type(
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
    With the right seat taken, the one guest is asked to follow the robot and offered
    the left seat at the sofa.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[SofaSeat.RIGHT])
    demonstration, world = run.demonstration, run.world

    assert [seating.seat for seating in demonstration.report.seatings] == [
        SofaSeat.LEFT
    ]
    assert SofaSeat.free_in(world) == []
    assert demonstration.voice.sentences == [
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.LEFT)),
    ]


@requires_hsr
def test_guests_fill_an_empty_sofa_from_left_to_right():
    """
    An empty sofa takes two guests, the first on the left seat, with a look at the sofa
    for each.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[])
    demonstration, world = run.demonstration, run.world

    assert [seating.seat for seating in demonstration.report.seatings] == [
        SofaSeat.LEFT,
        SofaSeat.RIGHT,
    ]
    assert len(demonstration.report.looks) == 2
    assert SofaSeat.free_in(world) == []


@requires_hsr
def test_a_full_sofa_takes_no_guest():
    """
    With both seats taken, no guest arrives and the robot does nothing.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=list(SofaSeat)
    ).demonstration

    assert demonstration.report.seatings == []
    assert demonstration.voice.sentences == []
    assert demonstration.performed == []


@requires_hsr
def test_a_guest_finding_the_sofa_full_is_told_so():
    """
    A guest who follows the robot to a sofa found full is told no seat is left and does
    not sit down.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=[SofaSeat.RIGHT],
        demonstration_type=GuidingOneGuestMoreThanSeats,
    ).demonstration

    assert [seating.guest_number for seating in demonstration.report.seatings] == [1]
    assert demonstration.voice.sentences[-1] == GuidingSentence.NO_SEAT_LEFT


# %% describing the guests who came before


@requires_hsr
def test_the_second_guest_hears_what_the_first_wears():
    """
    At the door, the second guest is told what the first guest wears before being asked
    to follow the robot.
    """
    demonstration = GuidedRun.from_occupied_seats(occupied_seats=[]).demonstration
    first_look = demonstration.guest_looks[0]

    assert demonstration.voice.sentences == [
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.LEFT)),
        GuidingSentence.EARLIER_GUEST_LOOK.format(clothing=first_look.clothing),
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.RIGHT)),
    ]


@requires_hsr
def test_each_guest_is_seen_in_their_look_at_the_door():
    """
    The report notes for every guest the look the guest was given.
    """
    demonstration = GuidedRun.from_occupied_seats(occupied_seats=[]).demonstration

    assert [
        (sighting.guest_number, sighting.look)
        for sighting in demonstration.report.sightings
    ] == list(enumerate(demonstration.guest_looks, start=1))


@requires_hsr
def test_guests_are_drawn_in_the_color_of_their_look():
    """
    Each guest's box has the color of the guest's look.
    """
    demonstration = GuestGuidingDemonstration()
    guests = GuestGuidingDemonstration.guests_by_name(
        world=demonstration.build_simulated_world()
    )

    assert [
        guests[GuestName.NUMBERED.format(number=number)].root.visual[0].color
        for number in (1, 2)
    ] == [look.color for look in demonstration.guest_looks]


@requires_hsr
def test_too_few_looks_for_the_guests_is_refused():
    """
    A guest without a look to wear cannot be drawn.
    """
    demonstration = GuestGuidingDemonstration()
    demonstration.guest_looks = demonstration.guest_looks[:1]

    with pytest.raises(TooFewGuestLooks):
        demonstration.build_simulated_world()


# %% moving and looking


@requires_hsr
def test_one_guest_takes_five_runs():
    """
    Looking at the guest at the door, talking to them, driving to the sofa, scanning it
    and offering the guest a seat are a run each. The robot starts at the door, so the
    first guest needs no drive there.

    The robot drives to the sofa looking at the sofa, turning to it first.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=[SofaSeat.RIGHT]
    ).demonstration
    driving_while_looking = [
        ParkArmsAction,
        MoveTorsoAction,
        CenterHeadAction,
        FaceAndLookAtAction,
        NavigateAndLookAtAction,
    ]
    scanning = [MoveTorsoAction, DetectSeatsAction, MoveTorsoAction]
    talking = [LookAtAction, FollowFaceAction]

    assert demonstration.performed == [
        [LookAtAction],
        talking,
        driving_while_looking,
        scanning,
        talking,
    ]


@requires_hsr
def test_the_second_guest_is_received_after_a_drive_to_the_door():
    """
    For the second guest the robot drives back to the door looking at the guest, turning
    to the guest first, before it looks at them and talks to them.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[])
    demonstration, world = run.demonstration, run.world
    second_guest_runs = demonstration.performed[5:]
    [*_, face_and_look, navigate_and_look] = demonstration.run_nodes[5]
    at_door = demonstration.guest_look_target(
        world=world, world_T_guest=demonstration.queue_place(world=world, index=0)
    )

    assert second_guest_runs[:3] == [
        [
            ParkArmsAction,
            MoveTorsoAction,
            CenterHeadAction,
            FaceAndLookAtAction,
            NavigateAndLookAtAction,
        ],
        [LookAtAction],
        [LookAtAction, FollowFaceAction],
    ]
    assert face_and_look.look_at.look_target.position.to_np() == pytest.approx(
        at_door.position.to_np()
    )
    assert navigate_and_look.look_at.look_target.position.to_np() == pytest.approx(
        at_door.position.to_np()
    )


@requires_hsr
def test_the_sofa_is_scanned_with_the_torso_low():
    """
    The torso stays low while the robot scans the sofa, so the parked arm stays below
    the view of the head camera.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=[SofaSeat.RIGHT]
    ).demonstration
    [scan] = [
        nodes
        for nodes in demonstration.run_nodes
        if any(isinstance(node, DetectSeatsAction) for node in nodes)
    ]

    assert [node.torso_state for node in scan if isinstance(node, MoveTorsoAction)] == [
        TorsoState.LOW,
        TorsoState.LOW,
    ]


@requires_hsr
def test_the_guest_beside_the_robot_stands_clear_of_the_furniture():
    """
    The guest who followed the robot to the sofa stands to the robot's right, where
    their box overlaps no furniture.
    """
    demonstration = GuestGuidingDemonstration()
    world = demonstration.build_simulated_world()
    world_T_spot = demonstration.guest_spot_at_sofa(world=world).to_np()
    half_size = (
        np.array(
            [
                demonstration.person_size.x,
                demonstration.person_size.y,
                demonstration.person_size.z,
            ]
        )
        / 2
    )
    guest_lower = world_T_spot[:3, 3] - half_size
    guest_upper = world_T_spot[:3, 3] + half_size
    [robot] = world.get_semantic_annotations_by_type(HSRB)
    people = {human.root for human in world.get_semantic_annotations_by_type(Human)}
    overlapped = []
    for body in world.bodies:
        if not body.collision or body in robot.bodies or body in people:
            continue
        bounds = body.collision.as_bounding_box_collection_in_frame(
            world.root
        ).bounding_box()
        lower = np.array([bounds.min_x, bounds.min_y, bounds.min_z])
        upper = np.array([bounds.max_x, bounds.max_y, bounds.max_z])
        # Floors only touch the guest from below.
        if upper[2] <= guest_lower[2] + 0.01:
            continue
        if np.all(guest_lower < upper) and np.all(guest_upper > lower):
            overlapped.append(body.name.name)
    robot_T_spot = (
        np.linalg.inv(
            demonstration.scanning_pose(world=world).homogeneous_matrix.to_np()
        )
        @ world_T_spot
    )

    assert overlapped == []
    assert robot_T_spot[1, 3] < 0


@requires_hsr
def test_the_robot_starts_facing_the_first_guest():
    """
    The robot starts where it greets the guests, its base facing the guest at the head
    of the queue.
    """
    demonstration = GuestGuidingDemonstration()
    world = demonstration.build_simulated_world()
    [robot] = world.get_semantic_annotations_by_type(HSRB)
    world_T_base = robot.root.global_transform.to_np()
    base_to_guest = (
        demonstration.queue_place(world=world, index=0).position.to_np()[:2]
        - world_T_base[:2, 3]
    )
    facing = world_T_base[:2, 0]

    assert np.dot(facing, base_to_guest / np.linalg.norm(base_to_guest)) == (
        pytest.approx(1.0)
    )
    assert demonstration.greeting_pose(world=world).position.to_np()[:2] == (
        pytest.approx(world_T_base[:2, 3])
    )


@requires_hsr
def test_the_robot_looks_at_the_sofa_while_driving_to_it():
    """
    Each drive before a scan of the sofa turns to the sofa and keeps the camera on it.
    """
    run = GuidedRun.from_occupied_seats(occupied_seats=[])
    demonstration, world = run.demonstration, run.world
    sofa = demonstration.sofa_look_target(world=world).position.to_np()
    drives_to_sofa = [
        drive
        for drive, following in zip(
            demonstration.run_nodes, demonstration.run_nodes[1:]
        )
        if any(isinstance(node, DetectSeatsAction) for node in following)
    ]

    assert len(drives_to_sofa) == demonstration.guest_count
    for *_, face_and_look, navigate_and_look in drives_to_sofa:
        assert face_and_look.look_at.look_target.position.to_np() == pytest.approx(sofa)
        assert navigate_and_look.look_at.look_target.position.to_np() == pytest.approx(
            sofa
        )


@requires_hsr
def test_the_robot_follows_the_face_of_the_guest_it_talks_to():
    """
    The robot follows the face of each guest at the door and at the sofa.
    """
    demonstration = GuidedRun.from_occupied_seats(occupied_seats=[]).demonstration

    assert [
        node.person_name
        for nodes in demonstration.run_nodes
        for node in nodes
        if isinstance(node, FollowFaceAction)
    ] == [GuestName.NUMBERED.format(number=number) for number in (1, 1, 2, 2)]


@requires_hsr
def test_the_robot_looks_at_the_guest_where_it_talks_to_them():
    """
    The robot looks at the guest at the head of the queue at the door, to see what they
    wear and again before following their face, and at the guest beside it at the sofa.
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
        np.array([target.position.to_np() for target in (at_door, at_door, at_sofa)])
    )


@requires_hsr
def test_the_face_is_followed_until_the_conversation_ended():
    """
    While the conversation goes on, the robot keeps following the guest's face, one run
    after the other; it looks at the guest only before the first.
    """
    demonstration = RecordingGuidingDemonstration(
        conversation_check_interval=timedelta(seconds=0.01)
    )
    world = demonstration.build_simulated_world()

    def converse_for_three_runs() -> None:
        """
        Go on talking until three runs were performed.
        """
        while len(demonstration.performed) < 3:
            time.sleep(0.01)

    demonstration.talk_to_guest(
        world=world,
        guest_number=1,
        look_target=demonstration.guest_look_target(
            world=world, world_T_guest=demonstration.queue_place(world=world, index=0)
        ),
        conversation=converse_for_three_runs,
    )

    assert demonstration.performed == [
        [LookAtAction, FollowFaceAction],
        [FollowFaceAction],
        [FollowFaceAction],
    ]


@requires_hsr
def test_what_the_conversation_raised_is_raised():
    """
    A conversation that fails makes talking to the guest fail with its exception.
    """
    demonstration = RecordingGuidingDemonstration()
    world = demonstration.build_simulated_world()

    def fail() -> None:
        """
        Fail as a scripted conversation without a guest left does.
        """
        raise NoScriptedGuestLeft(scripted_guest_count=0)

    with pytest.raises(NoScriptedGuestLeft):
        demonstration.talk_to_guest(
            world=world,
            guest_number=1,
            look_target=demonstration.guest_look_target(
                world=world,
                world_T_guest=demonstration.queue_place(world=world, index=0),
            ),
            conversation=fail,
        )


# %% the queue


@requires_hsr
@pytest.mark.parametrize(
    "occupied_seats, guest_count", [([], 2), ([SofaSeat.RIGHT], 1)]
)
def test_the_queue_holds_a_guest_per_free_seat(occupied_seats, guest_count):
    """
    One guest queues at the door for every seat place free at the start.
    """
    demonstration = GuestGuidingDemonstration(occupied_seats=occupied_seats)
    world = demonstration.build_simulated_world()

    assert [
        human.root.name.name
        for human in world.get_semantic_annotations_by_type(Human)
        if human.root.name.name.startswith(GuestName.NUMBERED.format(number=""))
    ] == [
        GuestName.NUMBERED.format(number=number) for number in range(1, guest_count + 1)
    ]


@requires_hsr
def test_the_queue_moves_up_once_a_guest_sits():
    """
    The guest seated on the left seat sits there, and the guest behind it moves to the
    head of the queue.
    """
    demonstration = GuestGuidingDemonstration()
    world = demonstration.build_simulated_world()

    demonstration.seat_guest(world=world, guest_number=1, seat=SofaSeat.LEFT)

    guests = GuestGuidingDemonstration.guests_by_name(world=world)
    assert guests[GuestName.NUMBERED.format(number=1)] in Human.get_instances_in_region(
        SofaSeat.LEFT.region_in(world)
    )
    assert guests[
        GuestName.NUMBERED.format(number=2)
    ].root.global_transform.position.to_np() == pytest.approx(
        demonstration.queue_place(world=world, index=0).position.to_np()
    )


# %% the report


def test_report_lists_every_event_at_its_time():
    """
    The written report has a line per sighting, look and seating, at the time it
    happened, and ends with the time the run took.
    """
    look = GuestGuidingDemonstration().guest_looks[0]
    report = GuidingReport(clock=SteppingClock(step=65.0))
    report.record_sighting(guest_number=1, look=look)
    report.record_look(free_seats=[SofaSeat.LEFT])
    report.record_seating(guest_number=1, seat=SofaSeat.LEFT)

    assert report.to_text().splitlines() == [
        f"1:05  saw guest 1 at the door, wearing {look.clothing}",
        f"2:10  looked at the sofa: {report.looks[0].describe()}",
        f"3:15  seated guest 1 on the {seat_name(SofaSeat.LEFT)} seat",
        "4:20  done",
    ]


def test_a_look_names_every_seat_free_or_taken():
    """
    A look names the seats from left to right, each free or taken.
    """
    look = SofaLook(free_seats=[SofaSeat.RIGHT], elapsed=timedelta())

    assert look.describe() == (
        f"{seat_name(SofaSeat.LEFT)} taken, {seat_name(SofaSeat.RIGHT)} free"
    )


# %% on the real robot


def real_world_of(*, demonstration: GuestGuidingDemonstration) -> World:
    """
    :param demonstration: A demonstration of the real robot.
    :return: A world rooted in a map frame, holding the scene of ``demonstration`` at
        its :attr:`~GuestGuidingDemonstration.map_T_scene`, as a real run merges it
        into the world the controller serves.
    """
    world = World()
    with world.modify_world():
        world.add_kinematic_structure_entity(Body(name=PrefixedName("map")))
    scene = demonstration.build_scene()
    world.merge_world(
        scene,
        root_connection=FixedConnection(
            parent=world.root,
            child=scene.root,
            parent_T_connection_expression=demonstration.map_T_scene,
        ),
    )
    return world


@pytest.fixture
def real_demonstration() -> GuestGuidingDemonstration:
    """
    :return: The demonstration of the real robot, with the kitchen placed in the map
        away from its origin.
    """
    return GuestGuidingDemonstration(
        executor_type=PumasPlanExecutor,
        map_T_scene=HomogeneousTransformationMatrix.from_xyz_rpy(
            x=0.44, y=0.14, yaw=-0.058
        ),
    )


def test_a_real_run_puts_no_guest_boxes_into_the_scene(real_demonstration):
    """
    On the real robot the guests are people, so the scene holds no boxes for them.
    """
    world = real_world_of(demonstration=real_demonstration)

    assert world.get_semantic_annotations_by_type(Human) == []


@requires_hsr
def test_the_door_lies_where_the_kitchen_lies_on_the_map(real_demonstration):
    """
    On the real robot, the place of the waiting guest and the greeting pose lie at the
    door of the kitchen as the map places it.
    """
    real_world = real_world_of(demonstration=real_demonstration)
    simulated_world = GuestGuidingDemonstration().build_simulated_world()
    map_T_scene = real_demonstration.map_T_scene.to_np()

    np.testing.assert_allclose(
        real_demonstration.queue_place(world=real_world, index=0).to_np(),
        map_T_scene
        @ real_demonstration.queue_place(world=simulated_world, index=0).to_np(),
        atol=1e-9,
    )
    np.testing.assert_allclose(
        real_demonstration.greeting_pose(world=real_world).to_np(),
        map_T_scene @ real_demonstration.greeting_pose(world=simulated_world).to_np(),
        atol=1e-9,
    )


def test_the_real_robot_cannot_tell_what_a_guest_wears(real_demonstration):
    """
    Without a perception of clothing, the real robot notes no look for a guest, and the
    report says only that it saw them.
    """
    report = GuidingReport(clock=SteppingClock(step=1.0))

    report.record_sighting(
        guest_number=1, look=real_demonstration.perceive_look(guest_number=1)
    )

    assert report.sightings[0].look is None
    assert report.sightings[0].describe() == "saw guest 1 at the door"


def test_the_real_robot_looks_for_a_standing_guest_at_face_height(real_demonstration):
    """
    On the real robot, the robot looks for the face of a guest standing at the door
    :attr:`~GuestGuidingDemonstration.face_height` above the floor, not at the top of
    the box a simulated guest is.
    """
    world = real_world_of(demonstration=real_demonstration)
    world_T_guest = real_demonstration.queue_place(world=world, index=0)

    look_target = real_demonstration.standing_guest_look_target(
        world=world, world_T_guest=world_T_guest
    )

    floor_height = world_T_guest.to_np()[2, 3] - real_demonstration.person_size.z / 2
    assert look_target.to_np()[2, 3] == pytest.approx(
        floor_height + real_demonstration.face_height
    )
    assert look_target.to_np()[:2, 3] == pytest.approx(world_T_guest.to_np()[:2, 3])


def test_the_real_robot_names_the_faces_of_this_run_apart(real_demonstration):
    """
    On the real robot the name of a guest's face carries the run's label, as RoboKudo
    keeps the faces it remembered in earlier runs.
    """
    assert (
        real_demonstration.face_name(guest_number=1)
        == f"guest_1_{real_demonstration.run_label}"
    )
    assert GuestGuidingDemonstration().face_name(guest_number=1) == "guest_1"


@requires_hsr
def test_the_robot_remembers_a_guest_face_only_when_it_meets_them():
    """
    Only the first face following of the conversation at the door remembers the face of
    the guest; every later one follows the face remembered there.
    """
    demonstration = GuidedRun.from_occupied_seats(
        occupied_seats=[SofaSeat.RIGHT]
    ).demonstration

    assert [
        node.remembers_face
        for nodes in demonstration.run_nodes
        for node in nodes
        if isinstance(node, FollowFaceAction)
    ] == [True, False]
