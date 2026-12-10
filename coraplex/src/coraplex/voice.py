"""
The voice a demonstration lets the robot say sentences with.
"""

from __future__ import annotations

import shutil
import subprocess
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import StrEnum

from coraplex.exceptions import SpeechDispatcherMissing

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


# %% speaking out loud


class SpeechDispatcherCommand(StrEnum):
    """
    The command line of speech-dispatcher's client that speaks a sentence.
    """

    PROGRAM = "spd-say"
    """
    The client program.
    """

    WAIT = "--wait"
    """
    Makes the client return only once the sentence has been spoken.
    """


@dataclass(kw_only=True)
class SpeechDispatcherVoice(PrintedVoice):
    """
    Speaks the robot's sentences through the computer's speakers with speech-dispatcher,
    besides printing them as :meth:`PrintedVoice.say` does.
    """

    def say(self, *, sentence: str) -> None:
        """
        As :meth:`PrintedVoice.say`, then speak ``sentence`` and wait until it was spoken.

        :raises SpeechDispatcherMissing: If speech-dispatcher's client is not installed.
        """
        super().say(sentence=sentence)
        if shutil.which(SpeechDispatcherCommand.PROGRAM) is None:
            raise SpeechDispatcherMissing(program=SpeechDispatcherCommand.PROGRAM)
        subprocess.run(
            [SpeechDispatcherCommand.PROGRAM, SpeechDispatcherCommand.WAIT, sentence],
            check=True,
        )
