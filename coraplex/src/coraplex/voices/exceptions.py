"""
Exceptions raised by the robot's voices.
"""

from __future__ import annotations

from dataclasses import dataclass

from krrood.exceptions import DataclassException


# %% speaking


@dataclass(kw_only=True)
class SpeechDispatcherMissing(DataclassException):
    """
    The robot was to speak out loud, but speech-dispatcher's client is not installed.
    """

    program: str
    """
    The client program that was looked for.
    """

    def error_message(self) -> str:
        return f"The robot cannot speak: the program {self.program} was not found."

    def suggest_correction(self) -> str:
        return (
            "Install speech-dispatcher (sudo apt install speech-dispatcher) or let the "
            "demonstration print its sentences with a PrintedVoice."
        )
