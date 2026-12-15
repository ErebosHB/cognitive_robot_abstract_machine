"""
The guest guiding demonstration with a simulated HSR whose perception RoboKudo answers
from recordings of the real HSR's head camera: the faces of the guests at the door and
the people on the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from coraplex.camera_recordings import (
    RecordedSofaDemonstration,
    RecordedCameraMount,
)
from coraplex.guest_guiding import GuestGuidingDemonstration, GuestGuidingView
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import MoveTorsoAction
from coraplex.sofa_demonstrations import DoorToSofaDemonstration
from semantic_digital_twin.world import World

# %% the recordings of one guest


@dataclass(kw_only=True)
class GuestRecordings:
    """
    The recordings of the HSR's head camera the robot sees while it receives and guides
    one guest.
    """

    door: Path
    """
    The folder of the ``ros2 bag`` recording of the guest at the door, whose face the
    robot remembers and follows.
    """

    sofa: Path
    """
    The folder of the ``ros2 bag`` recording of the sofa as the robot finds it when it
    arrives with the guest, seen as in the recordings of the sofa; it plays on while the
    robot talks to the guests at the sofa.
    """


# %% the demonstration


@dataclass(kw_only=True)
class RecordedGuestGuidingDemonstration(
    GuestGuidingDemonstration, RecordedSofaDemonstration
):
    """
    The guest guiding demonstration in simulation, receiving one guest for each of the
    :attr:`guest_recordings`, whose faces and seats RoboKudo perceives in them. The
    camera of a recording stays where the head camera was when it started, so the robot
    looks at what the recording shows instead of chasing it with its head.

    .. warning:: Needs RoboKudo running the ``guest_guiding`` pipeline, see the README.
    """

    guest_recordings: list[GuestRecordings]
    """
    The recordings of each guest, in the order the guests arrive.
    """

    ros_node_name: str = "hsr_guide_guests_in_recordings_demo"
    """
    The name of the ROS node the demonstration runs as.
    """

    scanning_distance: float = DoorToSofaDemonstration.recorded_scanning_distance
    """
    How far in front of the front edge of the sofa the robot's base stands to scan it,
    in meters: as far as in the recordings of the sofa.
    """

    @property
    def simulates_guests(self) -> bool:
        """
        Differs from :attr:`GuestGuidingDemonstration.simulates_guests` in never
        simulating the guests: they are the people in the recordings.
        """
        return False

    @property
    def guest_count(self) -> int:
        """
        Differs from :attr:`GuestGuidingDemonstration.guest_count` in one guest for each
        of the :attr:`guest_recordings`.
        """
        return len(self.guest_recordings)

    def begin_viewing(
        self, *, world: World, view: GuestGuidingView, guest_number: int
    ) -> None:
        """
        Play the guest's recording of ``view``: at the door from where the camera was on
        the robot that took it, so the guest stands where they stood around it; at the
        sofa from where the head camera is after lowering the torso and looking at the
        middle of the seat places, as the recordings of the sofa do.
        """
        recordings = self.guest_recordings[guest_number - 1]
        match view:
            case GuestGuidingView.GUEST_AT_DOOR:
                self.recording_player.play(
                    recording=recordings.door, mount=RecordedCameraMount.RECORDED_VIEW
                )
            case GuestGuidingView.SOFA:
                self.execute_sequence(
                    world=world,
                    build_nodes=lambda context: [
                        MoveTorsoAction(torso_state=self.scanning_torso_state),
                        LookAtAction(
                            look_target=self.seat_middle_look_target(world=world)
                        ),
                    ],
                )
                self.recording_player.play(
                    recording=recordings.sofa, mount=RecordedCameraMount.CURRENT_VIEW
                )
