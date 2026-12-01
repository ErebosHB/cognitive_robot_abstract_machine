"""
The errors the avocado demonstrations raise when a run fails to cut or becomes unstable.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException

# %% the simulation


@dataclass(kw_only=True)
class UnstableSimulation(DataclassException):
    """
    Raised when MuJoCo reports diverging accelerations.
    """

    simulation_time: float
    """
    The simulated time in seconds at which the instability was detected.
    """

    def error_message(self) -> str:
        return f"The simulation became unstable at {self.simulation_time:.3f} s."

    def suggest_correction(self) -> str:
        return "Lower the time step, or move tools and pieces in smaller steps."


# %% cutting


@dataclass(kw_only=True)
class FruitNotCut(DataclassException):
    """
    Raised when a stroke of the knife leaves the fruit in another number of pieces than
    expected.
    """

    expected_pieces: int
    """
    How many pieces the fruit should be in after the stroke.
    """

    actual_pieces: int
    """
    How many pieces it is in.
    """

    def error_message(self) -> str:
        return (
            f"The fruit is in {self.actual_pieces} pieces after the stroke, not in "
            f"{self.expected_pieces}."
        )

    def suggest_correction(self) -> str:
        return (
            "Lead the blade's cutting edge all the way through the fruit, with an edge "
            "longer than the fruit is wide where it is cut."
        )
