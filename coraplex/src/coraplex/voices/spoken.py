"""
The robot's voice speaking out loud with a voice of cramspeech.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from coraplex.voices.printed import PrintedVoice
from cramspeech.human_robot_interaction import LoudspeakerVoice, Voice
from cramspeech.microphone import Microphone

# %% speaking out loud


@dataclass(kw_only=True)
class SpokenVoice(PrintedVoice):
    """
    Speaks the robot's sentences out loud, besides printing them as
    :meth:`PrintedVoice.say` does, keeping the microphone of :attr:`speech` muted
    meanwhile so the robot never hears itself.
    """

    speech: Voice = field(
        default_factory=lambda: LoudspeakerVoice(microphone=Microphone())
    )
    """
    Speaks the sentences out loud, by default on this computer's loudspeaker with a
    Piper voice.
    """

    def say(self, *, sentence: str) -> None:
        """
        As :meth:`PrintedVoice.say`, then speak ``sentence`` and wait until it was
        spoken.

        :raises PiperNotInstalled: When :attr:`speech` speaks with Piper and no
            ``piper`` program is on the ``PATH``.
        """
        super().say(sentence=sentence)
        self.speech.say(sentence=sentence)
