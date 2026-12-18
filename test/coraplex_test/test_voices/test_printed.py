"""
Tests for printing the robot's sentences.
"""

from __future__ import annotations

from coraplex.voices.printed import PrintedVoice


# %% printing


def test_a_printed_sentence_names_its_speaker(capsys):
    """
    A printed voice prints the sentence after its speaker.
    """
    printed_voice = PrintedVoice()

    printed_voice.say(sentence="Hello.")

    assert capsys.readouterr().out == f"{printed_voice.speaker}: Hello.\n"
