"""
The HSR guides the guests at the door to the free seats of the sofa in MuJoCo, hears
each guest's name and favourite drink through the microphone and introduces the seated
guests to each other, speaking with Piper and showing its camera view.

Run it from this folder and answer for each guest when the robot asks::

    python introduce_guests_from_microphone_in_mujoco.py
"""

from __future__ import annotations

from coraplex.cameras.view import SimulatedCameraView
from coraplex.guest_guiding.demonstration import GuestGuidingDemonstration
from coraplex.guest_guiding.introductions import ListeningHost
from coraplex.guest_guiding.sofa import DoorToSofaDemonstration
from coraplex.voices.spoken import SpokenVoice
from cramspeech.human_robot_interaction import (
    Conversation,
    HumanRobotInteraction,
    LoudspeakerVoice,
)
from cramspeech.inference.introduction_model import IntroductionModel
from cramspeech.microphone import Microphone
from cramspeech.speech_recognizer import SpeechRecognizer

# %% running it

if __name__ == "__main__":
    microphone = Microphone()
    speech = LoudspeakerVoice(microphone=microphone)
    demonstration = GuestGuidingDemonstration(
        voice=SpokenVoice(speech=speech),
        host=ListeningHost(
            interaction=HumanRobotInteraction(
                conversation=Conversation(
                    voice=speech, recognizer=SpeechRecognizer(microphone=microphone)
                ),
                introduction_model=IntroductionModel.from_hugging_face(),
            )
        ),
        simulated_perception=SimulatedCameraView(),
        occupied_seats=DoorToSofaDemonstration.occupied_seats_from_command_line(),
    )
    demonstration.run()
    print(demonstration.report.to_text(), flush=True)
