"""
Tests for welcoming the guests at the door and introducing them to each other once they
sat down on the sofa.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pytest
from typing_extensions import TYPE_CHECKING

from coraplex.guest_guiding.exceptions import NoScriptedGuestLeft
from coraplex.guest_guiding.demonstration import GuestName, GuidingSentence
from coraplex.robot_plans.actions.core.misc import FollowFaceAction
from coraplex.guest_guiding.introductions import ListeningHost, ScriptedHost
from cramspeech.human_robot_interaction import (
    Conversation,
    Guest,
    HumanRobotInteraction,
    InteractionSentence,
)
from cramspeech.inference.introduction_model import IntroductionModel
from semantic_digital_twin.adapters.multi_sim import SimulatedPerception
from semantic_digital_twin.predefined_maps.sofa_seats import SofaSeat

from ...cramspeech_test.dataset.conversation_stand_ins import (
    RecognizerHearingScriptedTurns,
    VoiceWritingDownSentences,
)
from ...cramspeech_test.dataset.language_model_stand_ins import (
    LanguageModelWritingTextsInTurn,
)
from .test_demonstration import (
    RecordingGuidingDemonstration,
    RecordingVoice,
    requires_hsr,
    seat_name,
)

if TYPE_CHECKING:
    from rclpy.node import Node

    from semantic_digital_twin.adapters.multi_sim import MujocoSim
    from semantic_digital_twin.world import World

# %% mimics


@dataclass(kw_only=True)
class PerceptionCountingFrames(SimulatedPerception):
    """
    Counts the frames it is asked to capture instead of perceiving anything.
    """

    captured_frame_count: int = 0
    """
    How many frames were captured.
    """

    def mount_cameras(self, *, world: World) -> None:
        pass

    def start_perceiving(self, *, simulation: MujocoSim, ros_node: Node) -> None:
        pass

    def capture_frame(self) -> None:
        self.captured_frame_count += 1

    def stop_perceiving(self) -> None:
        pass


def guided_demonstration(
    *, host: ScriptedHost | ListeningHost, occupied_seats: list[SofaSeat]
) -> RecordingGuidingDemonstration:
    """
    :param host: What the robot says to each guest besides guiding them.
    :param occupied_seats: The seat places a person sits on from the start.
    :return: A demonstration that guided guests until the sofa was full, without running
        its plans.
    """
    demonstration = RecordingGuidingDemonstration(
        occupied_seats=occupied_seats,
        voice=RecordingVoice(),
        host=host,
        clock=lambda: 0.0,
    )
    demonstration.perform_plan(world=demonstration.build_simulated_world())
    return demonstration


# %% scripted guests


@requires_hsr
def test_the_seated_guests_are_introduced_to_each_other():
    """
    Each guest is greeted and answered at the door, the second after hearing what the
    first wears; once the second guest sat down, the robot introduces the two guests to
    each other by name and favourite drink.
    """
    host = ScriptedHost()
    demonstration = guided_demonstration(host=host, occupied_seats=[])
    first_guest, second_guest = host.arriving_guests
    greeting = InteractionSentence.GREETING.format(robot_name=host.robot_name)

    assert demonstration.voice.sentences == [
        greeting,
        first_guest.reply_sentence(),
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.LEFT)),
        GuidingSentence.EARLIER_GUEST_LOOK.format(
            clothing=demonstration.guest_looks[0].clothing
        ),
        greeting,
        second_guest.reply_sentence(),
        GuidingSentence.FOLLOW_ME,
        GuidingSentence.TAKE_SEAT.format(seat=seat_name(SofaSeat.RIGHT)),
        first_guest.introduction_sentence(listener=second_guest),
        second_guest.introduction_sentence(listener=first_guest),
    ]
    assert host.guests == host.arriving_guests


@requires_hsr
def test_the_robot_looks_at_the_guest_it_introduces():
    """
    After talking to each guest at the door, the robot follows the face of the first
    guest while introducing them, then that of the second.
    """
    demonstration = guided_demonstration(host=ScriptedHost(), occupied_seats=[])

    assert [
        node.person_name
        for nodes in demonstration.run_nodes
        for node in nodes
        if isinstance(node, FollowFaceAction)
    ] == [GuestName.NUMBERED.format(number=number) for number in (1, 2, 1, 2)]


@requires_hsr
def test_the_robot_remembers_a_guest_face_only_when_it_meets_them():
    """
    Only the face following of the conversation at the door remembers the face of the
    guest; following it while introducing the guest follows the face remembered there.
    """
    demonstration = guided_demonstration(host=ScriptedHost(), occupied_seats=[])

    assert [
        node.remembers_face
        for nodes in demonstration.run_nodes
        for node in nodes
        if isinstance(node, FollowFaceAction)
    ] == [True, True, False, False]


@requires_hsr
def test_a_single_seated_guest_is_introduced_to_nobody():
    """
    With one seat free, the one guest guided is welcomed but introduced to nobody.
    """
    host = ScriptedHost()
    demonstration = guided_demonstration(host=host, occupied_seats=[SofaSeat.RIGHT])
    [first_guest, _] = host.arriving_guests

    assert host.guests == [first_guest]
    assert host.compose_introductions() == []
    assert demonstration.voice.sentences[-1] == GuidingSentence.TAKE_SEAT.format(
        seat=seat_name(SofaSeat.LEFT)
    )


@requires_hsr
def test_more_free_seats_than_scripted_guests_is_refused():
    """
    A guest arriving after every scripted guest was welcomed cannot be met.
    """
    host = ScriptedHost(arriving_guests=[Guest(name="Anna", favourite_drink="tea")])

    with pytest.raises(NoScriptedGuestLeft):
        guided_demonstration(host=host, occupied_seats=[])


# %% guests heard through the microphone


@requires_hsr
def test_guests_heard_through_the_microphone_are_introduced():
    """
    The names and favourite drinks heard from the guests are the ones the robot
    introduces.
    """
    anna = Guest(name="Anna", favourite_drink="iced tea")
    ben = Guest(name="Ben", favourite_drink="milk")
    introduction_model = IntroductionModel(model_path=Path("instruct_model.gguf"))
    introduction_model.language_model = LanguageModelWritingTextsInTurn(
        texts=[
            '{"name":"Anna","drink":"iced tea"}',
            '{"name":"Ben","drink":"milk"}',
        ]
    )
    host = ListeningHost(
        interaction=HumanRobotInteraction(
            conversation=Conversation(
                voice=VoiceWritingDownSentences(),
                recognizer=RecognizerHearingScriptedTurns(
                    turns=[["I'm Anna and I like ice tea."], ["Ben, I love milk."]]
                ),
            ),
            introduction_model=introduction_model,
        )
    )

    demonstration = guided_demonstration(host=host, occupied_seats=[])

    assert host.guests == [anna, ben]
    assert demonstration.voice.sentences[-2:] == [
        anna.introduction_sentence(listener=ben),
        ben.introduction_sentence(listener=anna),
    ]


# %% what the robot sees


@requires_hsr
def test_a_frame_is_captured_each_time_the_robot_is_back_at_the_door():
    """
    On an empty sofa the robot returns to the door once for each of the two guests.
    """
    perception = PerceptionCountingFrames()
    demonstration = RecordingGuidingDemonstration(
        occupied_seats=[],
        voice=RecordingVoice(),
        clock=lambda: 0.0,
        simulated_perception=perception,
    )

    demonstration.perform_plan(world=demonstration.build_simulated_world())

    assert perception.captured_frame_count == demonstration.guest_count
