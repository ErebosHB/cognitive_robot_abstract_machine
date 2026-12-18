"""
The guest guiding demonstration with a simulated HSR whose perception RoboKudo answers
from recordings of the real HSR's head camera: the faces of the guests at the door and
the people on the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from coraplex.cameras.recordings import (
    RecordedSofaDemonstration,
    RecordedCameraMount,
)
from coraplex.guest_guiding.demonstration import GuestGuidingView
from coraplex.guest_guiding.real_robot import PerceivedGuestGuidingDemonstration
from coraplex.robot_plans.actions.core.navigation import LookAtAction
from coraplex.robot_plans.actions.core.robot_body import MoveTorsoAction
from coraplex.guest_guiding.sofa import DoorToSofaDemonstration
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
    PerceivedGuestGuidingDemonstration, RecordedSofaDemonstration
):
    """
    The guest guiding demonstration in simulation, receiving one guest for each of the
    :attr:`guest_recordings`, whose faces and seats RoboKudo perceives in them, as the
    real HSR receives and guides them. The camera of a recording stays where it was put
    when the recording started, so the robot looks at what the recording shows instead
    of chasing it with its head.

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
        Differs from :attr:`~coraplex.guest_guiding.demonstration.GuestGuidingDemonstration.simulates_guests` in never
        simulating the guests: they are the people in the recordings.
        """
        return False

    @property
    def guest_count(self) -> int:
        """
        Differs from
        :attr:`~coraplex.guest_guiding.demonstration.GuestGuidingDemonstration.guest_count` in one
        guest for each of the :attr:`guest_recordings`.
        """
        return len(self.guest_recordings)

    def receive_guest(self, *, world: World, guest_number: int) -> None:
        """
        As :meth:`PerceivedGuestGuidingDemonstration.receive_guest`, after starting the
        guest's door recording from where the camera was on the robot that took it, so
        the guest stands where they stood around it while the robot looks for their
        face.
        """
        self.recording_player.play(
            recording=self.guest_recordings[guest_number - 1].door,
            mount=RecordedCameraMount.RECORDED_VIEW,
        )
        super().receive_guest(world=world, guest_number=guest_number)

    def begin_viewing(
        self, *, world: World, view: GuestGuidingView, guest_number: int
    ) -> None:
        """
        At the sofa, lower the torso, look at the middle of the seat places, as the
        recordings of the sofa do, and play the guest's sofa recording from where the
        head camera is then; then as
        :meth:`PerceivedGuestGuidingDemonstration.begin_viewing`.

        The door recording already plays since :meth:`receive_guest`.
        """
        if view is GuestGuidingView.SOFA:
            self.execute_sequence(
                world=world,
                build_nodes=lambda context: [
                    MoveTorsoAction(torso_state=self.scanning_torso_state),
                    # The sofa recordings line up with the seat places when the
                    # default camera, not the one that looks at guests, aims there.
                    LookAtAction(look_target=self.seat_middle_look_target(world=world)),
                ],
            )
            self.recording_player.play(
                recording=self.guest_recordings[guest_number - 1].sofa,
                mount=RecordedCameraMount.CURRENT_VIEW,
            )
        super().begin_viewing(world=world, view=view, guest_number=guest_number)
