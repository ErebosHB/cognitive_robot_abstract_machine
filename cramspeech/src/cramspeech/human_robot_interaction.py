"""
Welcoming guests by voice: the robot greets each guest, learns the guest's name and
favourite drink, and tells every later guest about the guests who came before.
"""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from contextlib import closing
from dataclasses import dataclass, field
from enum import StrEnum
from math import inf

from cramspeech.exceptions import GuestNotUnderstood
from cramspeech.inference.introduction_model import (
    GuestDetail,
    GuestIntroduction,
    IntroductionModel,
)
from cramspeech.microphone import Microphone
from cramspeech.piper import Speaker
from cramspeech.speech_recognizer import SpeechRecognizer


# %% Voices
@dataclass(kw_only=True)
class Voice(ABC):
    """
    Says sentences out loud, keeping the microphone muted while it speaks so the robot
    never hears itself.
    """

    microphone: Microphone
    """
    The microphone that is muted while a sentence is spoken.
    """

    @abstractmethod
    def say(self, *, sentence: str) -> None:
        """
        Say *sentence* and return once it has been spoken, the microphone muted
        meanwhile.

        :param sentence: The text to say.
        """


@dataclass(kw_only=True)
class LoudspeakerVoice(Voice):
    """
    Says sentences on this computer's loudspeaker with a Piper voice, the microphone
    muted meanwhile so the robot never hears itself.
    """

    speaker: Speaker = field(default_factory=Speaker)
    """
    Speaks the sentences.
    """

    def say(self, *, sentence: str) -> None:
        """
        Say *sentence* and return once it has been played.

        :raises PiperNotInstalled: When no ``piper`` program is on the ``PATH``.
        """
        with self.microphone.mute():
            self.speaker.say(text=sentence)


# %% Conversation
@dataclass(kw_only=True)
class Conversation:
    """
    A spoken exchange in turns: the robot says something, then hears the answer.
    """

    voice: Voice
    """
    Says the robot's sentences.
    """

    recognizer: SpeechRecognizer
    """
    Hears and transcribes what is said.
    """

    def say(self, *, sentences: list[str]) -> None:
        """
        Say *sentences* as one text, so they are spoken in order without a break.

        :param sentences: The sentences to say, in order.
        """
        self.voice.say(sentence=" ".join(sentences))

    def hear_answer(self, *, timeout: float) -> str | None:
        """
        Listen for what somebody says.

        The robot's voice mutes the microphone while it speaks, so what is heard is
        somebody else.

        :param timeout: Seconds of audio without speech starting after which nobody
            answered.
        :return: The words of the first utterance that holds any, ``None`` when nobody
            answered.
        :raises MicrophoneStopped: When the microphone stops delivering audio.
        """
        transcripts = self.recognizer.hear_utterances_until_quiet(timeout=timeout)
        with closing(transcripts):
            for transcript in transcripts:
                if transcript.text:
                    return transcript.text
        return None


# %% Guests
@dataclass(kw_only=True)
class Guest:
    """
    A guest the robot has met.
    """

    name: str
    """
    The name the guest told the robot.
    """

    favourite_drink: str
    """
    The drink the guest likes most.
    """

    def reply_sentence(self) -> str:
        """
        :return: The robot's answer once it knows this guest's name and favourite drink.
        """
        return InteractionSentence.REPLY.format(
            favourite_drink=self.favourite_drink, name=self.name
        )

    def introduction_sentence(self, *, listener: Guest) -> str:
        """
        :param listener: The guest this guest is introduced to.
        :return: What the robot tells ``listener`` about this guest.
        """
        return InteractionSentence.GUEST_INTRODUCTION.format(
            listener_name=listener.name,
            guest_name=self.name,
            favourite_drink=self.favourite_drink,
        )


# %% Sentences
class InteractionSentence(StrEnum):
    """
    What the robot says, with format fields for what it fills in.
    """

    GREETING = (
        "Hi, I'm {robot_name}, nice to meet you. What's your name and what is your "
        "favourite drink?"
    )
    """
    The first question to a new guest.
    """

    NOTHING_UNDERSTOOD = (
        "Sorry, I did not understand you. Could you tell me your name and your "
        "favourite drink, please?"
    )
    """
    Asked when the guest has told the robot neither detail yet.
    """

    NAME_MISSING = (
        "Sorry, I did not catch your name. Could you tell me your name, please?"
    )
    """
    Asked when the guest has not told the robot their name yet.
    """

    FAVOURITE_DRINK_MISSING = (
        "Sorry, I did not catch your favourite drink. What do you like to drink?"
    )
    """
    Asked when the guest has told their name but not their favourite drink.
    """

    REPLY = "Hmmm... I can't drink {favourite_drink}, but nice to meet you, {name}."
    """
    The answer once the robot knows the guest's name and favourite drink.
    """

    GUEST_INTRODUCTION = (
        "{listener_name}, this is {guest_name}. Their favourite drink is "
        "{favourite_drink}."
    )
    """
    Introduces one guest to another by name and favourite drink.
    """

    WAITING_FOR_NEXT_GUEST = "I will wait here for the next guest."
    """
    Said after a guest was met while more guests are expected.
    """


# %% Human-robot interaction
@dataclass(kw_only=True)
class HumanRobotInteraction:
    """
    Greets guests one after another and remembers each guest's name and favourite
    drink, to tell every later guest about them.
    """

    conversation: Conversation
    """
    How the robot talks with the guests.
    """

    introduction_model: IntroductionModel
    """
    Reads the name and favourite drink from a guest's answer.
    """

    robot_name: str = "Toya"
    """
    The name the robot introduces itself with.
    """

    guest_count: int = 2
    """
    How many guests the robot welcomes before it stops.
    """

    question_count: int = 4
    """
    The most questions the robot asks one guest, the greeting included.
    """

    answer_timeout: float = 15.0
    """
    Seconds the robot waits for a guest to start answering a question.
    """

    guests: list[Guest] = field(default_factory=list)
    """
    The guests met so far, in order of arrival.
    """

    def welcome_guests(self) -> None:
        """
        Meet :attr:`guest_count` guests: greet each, tell each about the guests who came
        before, and wait for the next guest to say something before greeting them.

        :raises GuestNotUnderstood: When a guest does not tell their name and favourite
            drink within :attr:`question_count` questions.
        :raises MicrophoneStopped: When the microphone stops delivering audio.
        """
        for _ in range(self.guest_count):
            if self.guests:
                self.conversation.hear_answer(timeout=inf)
            guest = self.meet_guest()
            self.conversation.say(sentences=self.welcome_sentences(new_guest=guest))
            self.guests.append(guest)

    def meet_guest(self) -> Guest:
        """
        Greet a guest and ask until the guest has told their name and favourite drink.

        :return: The guest with the name and favourite drink they told.
        :raises GuestNotUnderstood: When the guest has not told both within
            :attr:`question_count` questions.
        :raises MicrophoneStopped: When the microphone stops delivering audio.
        """
        logger = logging.getLogger(__name__)
        introduction = GuestIntroduction(name=None, favourite_drink=None)
        question = InteractionSentence.GREETING.format(robot_name=self.robot_name)
        for try_number in range(1, self.question_count + 1):
            self.conversation.say(sentences=[question])
            answer = self.conversation.hear_answer(timeout=self.answer_timeout)
            if answer is None:
                logger.info(
                    f"Try {try_number}/{self.question_count}: nobody answered within "
                    f"{self.answer_timeout} s."
                )
            else:
                understood = self.introduction_model.read_introduction(
                    question=question, answer=answer, robot_name=self.robot_name
                )
                introduction = introduction.merge(later_introduction=understood)
                logger.info(
                    f"Try {try_number}/{self.question_count}: heard {answer!r} -> "
                    f"name {understood.name!r}, drink {understood.favourite_drink!r}; "
                    f"so far name {introduction.name!r}, "
                    f"drink {introduction.favourite_drink!r}"
                )
            if not introduction.missing_details:
                return Guest(
                    name=introduction.name, favourite_drink=introduction.favourite_drink
                )
            question = self.follow_up_question(introduction=introduction)
        raise GuestNotUnderstood(
            missing_details=introduction.missing_details,
            question_count=self.question_count,
        )

    def follow_up_question(
        self, *, introduction: GuestIntroduction
    ) -> InteractionSentence:
        """
        :param introduction: What the guest has told so far, with a detail missing.
        :return: The question for what the guest has not told yet, the name first.
        """
        missing_details = introduction.missing_details
        if len(missing_details) == len(GuestDetail):
            return InteractionSentence.NOTHING_UNDERSTOOD
        if GuestDetail.NAME in missing_details:
            return InteractionSentence.NAME_MISSING
        return InteractionSentence.FAVOURITE_DRINK_MISSING

    def welcome_sentences(self, *, new_guest: Guest) -> list[str]:
        """
        :param new_guest: The guest who just told their name and favourite drink, not
            yet in :attr:`guests`.
        :return: The reply to *new_guest*, one introduction per guest met before in
            order of arrival, and, while more guests are expected, that the robot waits.
        """
        sentences = [new_guest.reply_sentence()]
        sentences.extend(
            earlier_guest.introduction_sentence(listener=new_guest)
            for earlier_guest in self.guests
        )
        if len(self.guests) + 1 < self.guest_count:
            sentences.append(InteractionSentence.WAITING_FOR_NEXT_GUEST)
        return sentences
