"""
Tests for the robot's voice speaking out loud with a voice of cramspeech.
"""

from __future__ import annotations

import pytest

from coraplex.voices.spoken import SpokenVoice

from ...cramspeech_test.dataset.conversation_stand_ins import VoiceWritingDownSentences

# %% speaking


def test_a_sentence_is_printed_and_spoken(capsys: pytest.CaptureFixture[str]):
    """
    The sentence is printed with the speaker's name and handed to the cramspeech voice.
    """
    speech = VoiceWritingDownSentences()
    voice = SpokenVoice(speech=speech, speaker="Toya")

    voice.say(sentence="Please follow me.")

    assert capsys.readouterr().out == "Toya: Please follow me.\n"
    assert speech.sentences == ["Please follow me."]
