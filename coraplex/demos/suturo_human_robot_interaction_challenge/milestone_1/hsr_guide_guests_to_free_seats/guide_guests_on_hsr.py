"""
The real HSR receives the guests at the door, hears their names and favourite drinks
through the microphone, guides them to the free seats of the sofa with Pumas driving,
and introduces them to each other once both sit. Start AMCL, Pumas, Giskard and
RoboKudo's ``guest_guiding`` pipeline as the README describes, then run it from this
folder with the repository's ``.venv``::

    source ~/ros_clean_env.sh
    ../../../../../.venv/bin/python guide_guests_on_hsr.py

The robot talks as in the human-robot interaction demo of cramspeech and takes the same
options, such as ``--voice loudspeaker``, ``--device`` or ``--guest-count``. With
``--without-microphone`` it asks the guests nothing and instead says what it does and
what they should do.
"""

from __future__ import annotations

import argparse
import logging
import sys
from enum import StrEnum
from pathlib import Path

from rclpy.context import Context

from coraplex.guest_guiding.introductions import AnnouncingHost, ListeningHost
from coraplex.guest_guiding.real_robot import RealGuestGuidingDemonstration
from coraplex.voices.spoken import SpokenVoice
from cramspeech.human_robot_interaction import HumanRobotInteraction
from cramspeech.microphone import Microphone

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[5] / "cramspeech/demo/human_robot_interaction"
    ),
)
from demo import HumanRobotInteractionDemo  # noqa: E402


# %% options


class GuideGuestsOption(StrEnum):
    """
    The options of this demo besides those of :class:`HumanRobotInteractionDemo`.
    """

    WITHOUT_MICROPHONE = "--without-microphone"
    """
    Asks the guests nothing, so no speech model is loaded, and announces instead what the
    robot does.
    """


# %% running it

if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument(GuideGuestsOption.WITHOUT_MICROPHONE, action="store_true")
    options, speech_arguments = parser.parse_known_args()
    logging.basicConfig()
    logging.getLogger(HumanRobotInteraction.__module__).setLevel(logging.INFO)
    settings = HumanRobotInteractionDemo.from_arguments(arguments=speech_arguments)
    with Context() as context:
        if options.without_microphone:
            demonstration = RealGuestGuidingDemonstration(
                voice=SpokenVoice(
                    speech=settings.voice(context=context, microphone=Microphone())
                ),
                host=AnnouncingHost(),
                announces_actions=True,
                maximum_guest_count=settings.guest_count,
            )
        else:
            interaction = settings.human_robot_interaction(context=context)
            demonstration = RealGuestGuidingDemonstration(
                voice=SpokenVoice(speech=interaction.conversation.voice),
                host=ListeningHost(interaction=interaction),
                maximum_guest_count=settings.guest_count,
            )
        demonstration.run()
        print(demonstration.report.to_text(), flush=True)
