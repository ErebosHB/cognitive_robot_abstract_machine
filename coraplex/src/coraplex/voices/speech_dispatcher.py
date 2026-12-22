"""
Speaking the robot's sentences out loud through speech-dispatcher.
"""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from enum import StrEnum

from coraplex.voices.exceptions import SpeechDispatcherMissing
from coraplex.voices.printed import PrintedVoice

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
