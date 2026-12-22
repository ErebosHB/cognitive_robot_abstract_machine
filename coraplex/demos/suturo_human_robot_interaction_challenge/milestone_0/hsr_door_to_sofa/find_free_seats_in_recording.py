"""
The door to sofa demo in simulation: a kinematically simulated HSR whose view of the
sofa is a recording of the real HSR's head camera, perceived by RoboKudo.

Start RoboKudo first, then run it from this folder with the folder of a recording of
your own, see the README::

    python find_free_seats_in_recording.py <recording folder>
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from coraplex.cameras.recordings import (
    RecordedSofaDemonstration,
    RecordedCameraMount,
)
from coraplex.plans.executors import KinematicallySimulatedPlanExecutor, PlanExecutor
from free_seats_demonstration import OneLookDoorToSofaDemonstration, main
from semantic_digital_twin.world import World

# %% the demonstration


@dataclass(kw_only=True)
class RecordedDoorToSofaDemonstration(
    OneLookDoorToSofaDemonstration, RecordedSofaDemonstration
):
    """
    The door to sofa demonstration with a kinematically simulated robot, whose
    perception RoboKudo answers from :attr:`recording` seen through the head camera.

    .. warning:: Needs RoboKudo answering seat queries, see the README.
    """

    recording: Path
    """
    The folder of the ``ros2 bag`` recording of the HSR's head camera looking at the
    sofa.
    """

    executor_type: type[PlanExecutor] = KinematicallySimulatedPlanExecutor
    """
    The executor running the plan, which has to simulate the robot.
    """

    def acquire_world(self) -> World:
        """
        As :meth:`RecordedSofaDemonstration.acquire_world`, and start playing
        :attr:`recording` on the head camera of the robot.
        """
        world = super().acquire_world()
        self.recording_player.play(
            recording=self.recording, mount=RecordedCameraMount.HEAD_CAMERA
        )
        return world


# %% running it

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Drive a simulated HSR from the door to the sofa, perceive the sofa in a recording and print which of its seats are free."
    )
    parser.add_argument(
        "recording",
        type=Path,
        help="folder of the ros2 bag recording of the HSR's head camera",
    )
    main(
        RecordedDoorToSofaDemonstration(
            recording=parser.parse_args().recording.expanduser()
        )
    )
