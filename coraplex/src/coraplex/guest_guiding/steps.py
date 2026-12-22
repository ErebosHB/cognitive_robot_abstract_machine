"""
Single steps of
:class:`~coraplex.guest_guiding.demonstration.GuestGuidingDemonstration`, each run on
its own from where the robot stands, to try them one at a time.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from datetime import timedelta

from coraplex.guest_guiding.demonstration import (
    GuestGuidingDemonstration,
    GuidingReport,
)
from coraplex.robot_plans.actions.core.robot_body import MoveTorsoAction
from coraplex.guest_guiding.sofa import FreeSeatSentence
from semantic_digital_twin.datastructures.definitions import TorsoState
from semantic_digital_twin.world import World

# %% scanning the sofa


@dataclass(kw_only=True)
class SofaScanningStep(GuestGuidingDemonstration):
    """
    Parks the arm, lowers the torso and centres the head, scans the sofa from where the
    robot stands, as the guest guiding demonstration does on arriving at the sofa, and
    says which seat places are free.
    """

    ros_node_name: str = "hsr_sofa_scanning_step"
    """
    The name of the ROS node the step runs as.
    """

    def perform_plan(self, *, world: World) -> None:
        """
        Differs from :meth:`GuestGuidingDemonstration.perform_plan` in only doing the
        :meth:`departure_nodes` and scanning the sofa, noted in a new :attr:`report`.
        """
        self.report = GuidingReport(clock=self.clock)
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: self.departure_nodes(context=context),
        )
        self.voice.say(
            sentence=FreeSeatSentence.describe(free_seats=self.scan_sofa(world=world))
        )


# %% following a face


@dataclass(kw_only=True)
class FaceFollowingStep(GuestGuidingDemonstration):
    """
    Looks at the first guest waiting at the door, remembers their face and follows it,
    as the guest guiding demonstration does while talking to the guest, but in silence.
    """

    ros_node_name: str = "hsr_face_following_step"
    """
    The name of the ROS node the step runs as.
    """

    following_duration: timedelta = timedelta(seconds=30)
    """
    How long the robot follows the face of the guest.
    """

    following_torso_state: TorsoState = TorsoState.HIGH
    """
    The torso height the robot moves to once before it looks at the guest, so the head
    camera can look up to the face of a standing guest without moving the torso.
    """

    def perform_plan(self, *, world: World) -> None:
        """
        Differs from :meth:`GuestGuidingDemonstration.perform_plan` in only meeting the
        first guest at the door and following their face for
        :attr:`following_duration`, after moving the torso to
        :attr:`following_torso_state`.
        """
        self.execute_sequence(
            world=world,
            build_nodes=lambda context: [
                MoveTorsoAction(torso_state=self.following_torso_state)
            ],
        )
        self.talk_to_guest(
            world=world,
            guest_number=1,
            look_target=self.standing_guest_look_target(
                world=world, world_T_guest=self.queue_place(world=world, index=0)
            ),
            conversation=lambda: time.sleep(self.following_duration.total_seconds()),
            meets_guest=True,
        )
