"""
Exceptions raised while guiding guests to the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException


# %% introducing the guests


@dataclass(kw_only=True)
class NoScriptedGuestLeft(DataclassException):
    """
    A guest arrived at the door after every guest the script names had been welcomed.
    """

    scripted_guest_count: int
    """
    How many guests the script names.
    """

    def error_message(self) -> str:
        return (
            f"Guest {self.scripted_guest_count + 1} arrived, but the script names only "
            f"{self.scripted_guest_count} guests."
        )

    def suggest_correction(self) -> str:
        return "Name a guest in the script for every free seat place of the sofa."


@dataclass(kw_only=True)
class TooFewGuestLooks(DataclassException):
    """
    More guests are to arrive in simulation than there are looks for them to wear.
    """

    guest_count: int
    """
    How many guests are to arrive.
    """

    look_count: int
    """
    How many looks there are.
    """

    def error_message(self) -> str:
        return (
            f"{self.guest_count} guests are to arrive, but there are only "
            f"{self.look_count} looks for them to wear."
        )

    def suggest_correction(self) -> str:
        return (
            "Give every guest a look, or let people sit on more seat places from the "
            "start."
        )
