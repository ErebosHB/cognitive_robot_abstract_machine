"""
The real HSR receives the guests at the door, hears their names and favourite drinks
through the microphone, guides them to the free seats of the sofa with Pumas driving,
and introduces them to each other. Start AMCL, Pumas, Giskard and RoboKudo's
``guest_guiding`` pipeline as the README describes, then run it from this folder::

    source ~/ros_clean_env.sh
    python guide_guests_on_hsr.py
"""

from __future__ import annotations

from coraplex.guest_guiding import GuestGuidingDemonstration
from coraplex.guest_introductions import ListeningHost
from coraplex.pumas_navigation import PumasPlanExecutor
from coraplex.spoken_voice import SpokenVoice
from cramspeech.human_robot_interaction import (
    Conversation,
    HumanRobotInteraction,
    LoudspeakerVoice,
)
from cramspeech.inference.introduction_model import IntroductionModel
from cramspeech.microphone import Microphone
from cramspeech.speech_recognizer import SpeechRecognizer
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix

# %% running it

if __name__ == "__main__":
    microphone = Microphone()
    speech = LoudspeakerVoice(microphone=microphone)
    demonstration = GuestGuidingDemonstration(
        executor_type=PumasPlanExecutor,
        map_T_scene=HomogeneousTransformationMatrix.from_xyz_rpy(
            x=0.44, y=0.14, yaw=-0.058
        ),
        voice=SpokenVoice(speech=speech),
        host=ListeningHost(
            interaction=HumanRobotInteraction(
                conversation=Conversation(
                    voice=speech, recognizer=SpeechRecognizer(microphone=microphone)
                ),
                introduction_model=IntroductionModel.from_hugging_face(),
            )
        ),
    )
    demonstration.run()
    print(demonstration.report.to_text(), flush=True)
