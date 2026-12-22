"""
Exceptions raised by what replays and shows the robot's cameras.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing_extensions import TYPE_CHECKING

from krrood.exceptions import DataclassException

if TYPE_CHECKING:
    from datetime import timedelta
    from pathlib import Path


# %% replaying camera recordings


@dataclass(kw_only=True)
class RecordedCameraNotOnBase(DataclassException):
    """
    A recording's own tf does not connect the head camera to the base of the robot that
    took it, so the recorded camera cannot be placed on the simulated robot.
    """

    recording: Path
    """
    The folder of the recording that was to be replayed.
    """

    def error_message(self) -> str:
        return (
            f"The tf of the recording {self.recording} does not connect the head camera "
            "to the robot's base."
        )

    def suggest_correction(self) -> str:
        return (
            "Record the robot's /tf and /tf_static along with the camera topics, or "
            "replay the recording from the simulated head camera's current view."
        )


@dataclass(kw_only=True)
class RecordingNotPlaying(DataclassException):
    """
    A recording of the HSR's head camera did not deliver its images in time.
    """

    recording: Path
    """
    The folder of the recording that was replayed.
    """

    timeout: timedelta
    """
    How long the images were waited for.
    """

    def error_message(self) -> str:
        return (
            f"The recording {self.recording} delivered no camera images within "
            f"{self.timeout.total_seconds()} s."
        )

    def suggest_correction(self) -> str:
        return (
            "Check that the folder is a ros2 bag recording that holds the color images, "
            "depth images and camera info of the HSR's head camera."
        )
