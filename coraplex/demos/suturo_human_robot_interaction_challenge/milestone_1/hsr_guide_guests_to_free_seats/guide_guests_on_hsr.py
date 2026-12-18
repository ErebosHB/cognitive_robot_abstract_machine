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
from pathlib import Path

from rclpy.context import Context

from coraplex.guest_guiding.real_robot import RealGuestGuidingDemonstration
from coraplex.guest_guiding.introductions import AnnouncingHost, ListeningHost
from coraplex.voices.spoken import SpokenVoice
from cramspeech.human_robot_interaction import HumanRobotInteraction
from cramspeech.microphone import Microphone

REPOSITORY = Path(__file__).resolve().parents[5]
"""
The root of the repository.
"""

# The voice of the robot is part of the cramspeech demo, not of its library.
sys.path.insert(0, str(REPOSITORY / "cramspeech/demo/human_robot_interaction"))
from demo import HumanRobotInteractionDemo  # noqa: E402

WITHOUT_MICROPHONE = "--without-microphone"
"""
The option to run without listening to the guests.
"""


def demonstration_of(
    *, settings: HumanRobotInteractionDemo, context: Context, listens: bool
) -> RealGuestGuidingDemonstration:
    """
    :param settings: How the robot talks, and how many guests it receives.
    :param context: The initialized ROS context the robot's voice joins.
    :param listens: Whether the robot asks the guests for their name and favourite
        drink. Otherwise it announces what it does, and no speech model is loaded.
    :return: The demonstration, ready to run.
    """
    if not listens:
        return RealGuestGuidingDemonstration(
            voice=SpokenVoice(
                speech=settings.voice(context=context, microphone=Microphone())
            ),
            host=AnnouncingHost(),
            announces_actions=True,
            maximum_guest_count=settings.guest_count,
        )
    interaction = settings.human_robot_interaction(context=context)
    return RealGuestGuidingDemonstration(
        voice=SpokenVoice(speech=interaction.conversation.voice),
        host=ListeningHost(interaction=interaction),
        maximum_guest_count=settings.guest_count,
    )


# %% running it

if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument(WITHOUT_MICROPHONE, action="store_true")
    options, speech_arguments = parser.parse_known_args()
    # Shows what the robot heard and understood on each try.
    logging.basicConfig()
    logging.getLogger(HumanRobotInteraction.__module__).setLevel(logging.INFO)
    settings = HumanRobotInteractionDemo.from_arguments(arguments=speech_arguments)
    with Context() as context:
        demonstration = demonstration_of(
            settings=settings,
            context=context,
            listens=not options.without_microphone,
        )
        demonstration.run()
        print(demonstration.report.to_text(), flush=True)
