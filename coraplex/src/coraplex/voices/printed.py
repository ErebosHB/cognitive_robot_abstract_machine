"""
The voice a demonstration lets the robot say sentences with.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

# %% the voice


class RobotVoice(ABC):
    """
    Something that says the robot's sentences to the people around it.
    """

    @abstractmethod
    def say(self, *, sentence: str) -> None:
        """
        Say ``sentence`` and return once it has been said.

        :param sentence: The sentence the robot says.
        """


@dataclass(kw_only=True)
class PrintedVoice(RobotVoice):
    """
    Prints the robot's sentences on the terminal, for a run nobody listens to.
    """

    speaker: str = "Robot"
    """
    Who the printed sentences are attributed to.
    """

    def say(self, *, sentence: str) -> None:
        print(f"{self.speaker}: {sentence}", flush=True)
