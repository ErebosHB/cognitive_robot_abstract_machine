"""
The guest guiding demonstration with guests who are people of any height, perceived by
RoboKudo: on the real HSR, where they need time to arrive and to sit down, or in the
recordings of its head camera.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import timedelta
from enum import StrEnum

import numpy as np

from coraplex.guest_guiding.demonstration import (
    GuestGuidingDemonstration,
    GuestGuidingView,
)
from coraplex.perception import (
    FacePerception,
    RoboKudoFacePerception,
    RoboKudoSeatPerception,
    SeatPerception,
)
from coraplex.plans.executors import PlanExecutor
from coraplex.pumas_navigation import PumasPlanExecutor
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import (
    CenterHeadAction,
    MoveTorsoAction,
)
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat
from semantic_digital_twin.robots.hsrb import HSRBHeadRGBDCamera
from semantic_digital_twin.robots.robot_parts import RobotCamera
from semantic_digital_twin.world import World

# %% what the robot says


class ActionAnnouncement(StrEnum):
    """
    What the robot does next and what the guest should do meanwhile.
    """

    LOOKING_FOR_FACE = (
        "Please stand in front of me. I am moving up to look for your face."
    )
    """
    Said before the robot raises its torso at the door.
    """

    FACE_NOT_SEEN = (
        "I cannot see your face yet. Please stand in front of me and look at me."
    )
    """
    Said after looking at every height without seeing a face.
    """

    LOOKING_FOR_SEAT = "I am looking for a free seat. Please wait next to me."
    """
    Said at the sofa, before the robot scans it.
    """

    RETURNING_TO_DOOR = "I am driving back to the door to receive the next guest."
    """
    Said before the robot leaves the sofa.
    """


# %% guests who are people


@dataclass(kw_only=True)
class PerceivedGuestGuidingDemonstration(GuestGuidingDemonstration):
    """
    The HSR guides guests who are people, whose faces RoboKudo perceives: it raises its
    torso to look for each face, turns only its head to the sofa before it drives, and
    centres its head once every guest is guided.

    .. warning:: Needs RoboKudo running the ``guest_guiding`` pipeline, see the README.
    """

    looking_camera_type: type[RobotCamera] | None = HSRBHeadRGBDCamera
    """
    The type of the camera the robot looks with: the one RoboKudo sees with.
    """

    turns_before_guiding: bool = False
    """
    As :attr:`GuestGuidingDemonstration.turns_before_guiding`: the head turns to the sofa
    right after the conversation, and the base turns as it drives.
    """

    greeting_torso_state: TorsoState = TorsoState.HIGH
    """
    The torso height the robot receives a guest with. With a low torso the head cannot
    tilt far enough to look at the face of a tall guest.
    """

    face_height: float = 1.7
    """
    How high above the floor the robot looks for the face of a standing guest, in meters:
    at the door, the one of the :attr:`searched_face_heights` the face was found at.
    """

    searched_face_heights: list[float] = field(default_factory=lambda: [1.7, 1.3])
    """
    The heights above the floor, in meters, at which the robot looks for the face of the
    guest at the door, in order. From 1.6 m away the camera sees about 0.7 m above and
    below each.
    """

    face_search_rounds: int = 5
    """
    How often the robot looks at all :attr:`searched_face_heights` before it greets the
    guest without having seen their face.
    """

    nearby_face_height: float = 1.55
    """
    The most the robot looks up to for the face of the guest standing beside it at the
    sofa, in meters above the floor, since the head cannot tilt further up that close; a
    taller guest's face is in the upper half of the image.
    """

    announces_actions: bool = False
    """
    Whether the robot says what it does next and what the guest should do meanwhile.
    """

    def perform_plan(self, *, world: World) -> None:
        """
        As :meth:`GuestGuidingDemonstration.perform_plan`, moving the head into its
        default position at the end.
        """
        super().perform_plan(world=world)
        self.execute_sequence(
            world=world, build_nodes=lambda context: [CenterHeadAction()]
        )

    def announce(self, *, announcement: ActionAnnouncement) -> None:
        """
        Say ``announcement`` to its end, if :attr:`announces_actions`.
        """
        if self.announces_actions:
            self.voice.say(sentence=announcement)

    def return_to_door(self, *, world: World) -> None:
        """
        As :meth:`GuestGuidingDemonstration.return_to_door`, after announcing it.
        """
        self.announce(announcement=ActionAnnouncement.RETURNING_TO_DOOR)
        super().return_to_door(world=world)

    def begin_viewing(
        self, *, world: World, view: GuestGuidingView, guest_number: int
    ) -> None:
        """
        Announce the scan of the sofa once the robot arrived there.
        """
        if view is GuestGuidingView.SOFA:
            self.announce(announcement=ActionAnnouncement.LOOKING_FOR_SEAT)
        super().begin_viewing(world=world, view=view, guest_number=guest_number)

    def receive_guest(self, *, world: World, guest_number: int) -> None:
        """
        As :meth:`GuestGuidingDemonstration.receive_guest`, after raising the torso and
        finding the height of the guest's face.
        """
        self.announce(announcement=ActionAnnouncement.LOOKING_FOR_FACE)
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: [
                MoveTorsoAction(torso_state=self.greeting_torso_state)
            ],
        )
        self.face_height = self.find_face_height(world=world)
        super().receive_guest(world=world, guest_number=guest_number)

    def find_face_height(self, *, world: World) -> float:
        """
        Look at each of the :attr:`searched_face_heights` above where the guest waits,
        until a face is in view.

        :return: The height a face was seen at, or the first of them if none was seen in
            :attr:`face_search_rounds`.
        """
        face_perception = self.create_face_perception()
        for _ in range(self.face_search_rounds):
            for height in self.searched_face_heights:
                self.face_height = height
                look_target = self.standing_guest_look_target(
                    world=world, world_T_guest=self.queue_place(world=world, index=0)
                )
                self.execute_sequence(
                    world=world,
                    build_nodes=lambda context: [
                        LookAtAction(
                            look_target=look_target,
                            camera=self.looking_camera(world=world),
                        )
                    ],
                )
                if face_perception.report_faces(world=world):
                    return height
            self.announce(announcement=ActionAnnouncement.FACE_NOT_SEEN)
        return self.searched_face_heights[0]

    def create_face_perception(self) -> FacePerception:
        """
        :return: What tells whether a face is in view.
        """
        return RoboKudoFacePerception(ros_node=self.ros_node)

    def guide_guest(self, *, world: World, guest_number: int) -> None:
        """
        As :meth:`GuestGuidingDemonstration.guide_guest`, looking no higher than
        :attr:`nearby_face_height` for the face of the guest beside the robot.
        """
        self.face_height = min(self.face_height, self.nearby_face_height)
        super().guide_guest(world=world, guest_number=guest_number)


# %% on the real robot


@dataclass(kw_only=True)
class RealGuestGuidingDemonstration(PerceivedGuestGuidingDemonstration):
    """
    The real HSR receives the guests at the door and guides them to the sofa with Pumas,
    as :class:`PerceivedGuestGuidingDemonstration` does. Before it introduces the guests
    to each other, it waits until the guest it offered a seat to sits there.

    .. warning:: Needs RoboKudo running the ``guest_guiding`` pipeline, see the README.
    """

    executor_type: type[PlanExecutor] = PumasPlanExecutor
    """
    The executor running the plan, with Pumas driving the base.
    """

    map_T_scene: HomogeneousTransformationMatrix = field(
        default_factory=lambda: GuestGuidingDemonstration.laser_map_T_scene
    )
    """
    Where the kitchen lies in the map frame the robot localizes in.
    """

    robot_start: HomogeneousTransformationMatrix = field(
        default_factory=lambda: HomogeneousTransformationMatrix.from_xyz_rpy(
            x=1.0, yaw=np.pi
        )
    )
    """
    Where the robot receives the guests, in the frame of the kitchen: 1.6 m from the
    guest in front of the door, so its head can tilt up to the face of a tall guest.
    """

    seating_check_count: int = 4
    """
    How often the robot scans the sofa for the guest sitting down before it introduces
    the guests without having seen them sit.
    """

    perception_start_timeout: timedelta = timedelta(seconds=90)
    """
    How long RoboKudo may take to answer the first query for seats, for which it fetches
    the world with the kitchen from Giskard.
    """

    maximum_guest_count: int = len(SofaSeat)
    """
    How many guests the robot receives at most, also if more seats are free.
    """

    @property
    def guest_count(self) -> int:
        """
        :return: As :attr:`GuestGuidingDemonstration.guest_count`, at most
            :attr:`maximum_guest_count`.
        """
        return min(super().guest_count, self.maximum_guest_count)

    def perform_plan(self, *, world: World) -> None:
        """
        As :meth:`PerceivedGuestGuidingDemonstration.perform_plan`, after RoboKudo
        answered a first query for seats. Otherwise RoboKudo would fetch the world during
        the first scan of the sofa, which takes longer than the scan waits for an answer.
        """
        [robot] = world.get_semantic_annotations_by_type(self.used_robot)
        self.create_seat_perception().report_seats(robot)
        super().perform_plan(world=world)

    def create_seat_perception(self) -> SeatPerception:
        """
        :return: What is asked for the seats in view before the first guest is received.
        """
        return RoboKudoSeatPerception(
            ros_node=self.ros_node, answer_timeout=self.perception_start_timeout
        )

    def introduce_guests(self, *, world: World) -> None:
        """
        As :meth:`GuestGuidingDemonstration.introduce_guests`, once the guest seated last
        sits, if there is another guest to introduce them to.
        """
        if len(self.report.seatings) > 1:
            self.wait_until_seated(world=world, seat=self.report.seatings[-1].seat)
        super().introduce_guests(world=world)

    def wait_until_seated(self, *, world: World, seat: SofaSeat) -> None:
        """
        Scan the sofa until someone sits on ``seat``, at most :attr:`seating_check_count`
        times.
        """
        for _ in range(self.seating_check_count):
            if seat not in self.scan_sofa(world=world):
                return
