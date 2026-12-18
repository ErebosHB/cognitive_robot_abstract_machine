"""
Tests for speaking the robot's sentences through speech-dispatcher.
"""

from __future__ import annotations

import pytest

from coraplex.voices import speech_dispatcher
from coraplex.voices.exceptions import SpeechDispatcherMissing
from coraplex.voices.speech_dispatcher import (
    SpeechDispatcherCommand,
    SpeechDispatcherVoice,
)

# %% speaking out loud


def test_speech_dispatcher_speaks_the_sentence_and_waits(monkeypatch, capsys):
    """
    The sentence is printed, then handed to speech-dispatcher's client, which returns
    once it was spoken.
    """
    commands = []
    monkeypatch.setattr(
        speech_dispatcher.shutil, "which", lambda program: f"/usr/bin/{program}"
    )
    monkeypatch.setattr(
        speech_dispatcher.subprocess,
        "run",
        lambda command, check: commands.append(command),
    )
    spoken_voice = SpeechDispatcherVoice()

    spoken_voice.say(sentence="Hello.")

    assert commands == [
        [SpeechDispatcherCommand.PROGRAM, SpeechDispatcherCommand.WAIT, "Hello."]
    ]
    assert capsys.readouterr().out == f"{spoken_voice.speaker}: Hello.\n"


def test_speech_dispatcher_must_be_installed(monkeypatch):
    """
    Without speech-dispatcher's client, the robot cannot speak.
    """
    monkeypatch.setattr(speech_dispatcher.shutil, "which", lambda program: None)

    with pytest.raises(SpeechDispatcherMissing):
        SpeechDispatcherVoice().say(sentence="Hello.")
