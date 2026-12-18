"""
Tests for the voices the robot says its sentences with.
"""

from __future__ import annotations

import pytest

from coraplex.voices import printed as voice
from coraplex.exceptions import SpeechDispatcherMissing
from coraplex.voices.printed import (
    PrintedVoice,
    SpeechDispatcherCommand,
    SpeechDispatcherVoice,
)

# %% printing


def test_a_printed_sentence_names_its_speaker(capsys):
    """
    A printed voice prints the sentence after its speaker.
    """
    printed_voice = PrintedVoice()

    printed_voice.say(sentence="Hello.")

    assert capsys.readouterr().out == f"{printed_voice.speaker}: Hello.\n"


# %% speaking out loud


def test_speech_dispatcher_speaks_the_sentence_and_waits(monkeypatch, capsys):
    """
    The sentence is printed, then handed to speech-dispatcher's client, which returns
    once it was spoken.
    """
    commands = []
    monkeypatch.setattr(voice.shutil, "which", lambda program: f"/usr/bin/{program}")
    monkeypatch.setattr(
        voice.subprocess, "run", lambda command, check: commands.append(command)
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
    monkeypatch.setattr(voice.shutil, "which", lambda program: None)

    with pytest.raises(SpeechDispatcherMissing):
        SpeechDispatcherVoice().say(sentence="Hello.")
