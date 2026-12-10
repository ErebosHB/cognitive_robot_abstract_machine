"""
Hosts that learn each guest's name and favourite drink at the door and, once the guest
sat down, introduce the guest and the guests seated before to each other.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum

from coraplex.exceptions import NoScriptedGuestLeft
from coraplex.guest_guiding import GuestHost, SpokenIntroduction
from coraplex.voice import PrintedVoice, RobotVoice
from cramspeech.human_robot_interaction import (
    Guest,
    HumanRobotInteraction,
    InteractionSentence,
)

# %% introducing the guests to each other


@dataclass(kw_only=True)
class IntroducingHost(GuestHost, ABC):
    """
    Learns each guest's name and favourite drink at the door and answers them. Once the
    guest sat down, it introduces the guest and every guest seated before to each other
    by name and favourite drink.
    """

    guests: list[Guest] = field(default_factory=list)
    """
    The guests welcomed so far, in order of arrival.
    """

    def welcome_guest(self, *, voice: RobotVoice) -> None:
        guest = self.meet_guest(voice=voice)
        voice.say(sentence=guest.reply_sentence())
        self.guests.append(guest)

    def compose_introductions(self) -> list[SpokenIntroduction]:
        *earlier_guests, seated_guest = self.guests
        seated_guest_number = len(self.guests)
        introductions = []
        for earlier_guest_number, earlier_guest in enumerate(earlier_guests, start=1):
            introductions += [
                SpokenIntroduction(
                    sentence=earlier_guest.introduction_sentence(listener=seated_guest),
                    introduced_guest_number=earlier_guest_number,
                ),
                SpokenIntroduction(
                    sentence=seated_guest.introduction_sentence(listener=earlier_guest),
                    introduced_guest_number=seated_guest_number,
                ),
            ]
        return introductions

    @abstractmethod
    def meet_guest(self, *, voice: RobotVoice) -> Guest:
        """
        Greet the guest waiting at the door and learn their name and favourite drink.

        :param voice: What the robot says its sentences with.
        :return: The guest, with the name and favourite drink they told.
        """


# %% guests told by a script


class ScriptedAnswer(StrEnum):
    """
    What a scripted guest answers the robot's greeting, with format fields for what they
    tell.
    """

    INTRODUCTION = "I'm {name} and I really like {favourite_drink}."
    """
    The guest's name and favourite drink.
    """


@dataclass(kw_only=True)
class ScriptedHost(IntroducingHost):
    """
    Meets the guests the script names, in order, each answering the greeting with their
    name and favourite drink, which is printed.
    """

    arriving_guests: list[Guest] = field(
        default_factory=lambda: [
            Guest(name="Anna", favourite_drink="iced tea"),
            Guest(name="Ben", favourite_drink="milk"),
        ]
    )
    """
    The guests that arrive at the door, in order.
    """

    robot_name: str = HumanRobotInteraction.robot_name
    """
    The name the robot introduces itself with.
    """

    def meet_guest(self, *, voice: RobotVoice) -> Guest:
        """
        :raises NoScriptedGuestLeft: When every guest of :attr:`arriving_guests` has
            been welcomed already.
        """
        if len(self.guests) == len(self.arriving_guests):
            raise NoScriptedGuestLeft(scripted_guest_count=len(self.arriving_guests))
        guest = self.arriving_guests[len(self.guests)]
        voice.say(
            sentence=InteractionSentence.GREETING.format(robot_name=self.robot_name)
        )
        PrintedVoice(speaker=guest.name).say(
            sentence=ScriptedAnswer.INTRODUCTION.format(
                name=guest.name, favourite_drink=guest.favourite_drink
            )
        )
        return guest


# %% guests heard through the microphone


@dataclass(kw_only=True)
class ListeningHost(IntroducingHost):
    """
    Asks each guest for their name and favourite drink and hears the answer through the
    microphone, asking again for what it did not understand.
    """

    interaction: HumanRobotInteraction
    """
    Asks the guest and reads their name and favourite drink from what they answer.
    """

    def meet_guest(self, *, voice: RobotVoice) -> Guest:
        """
        Differs from :meth:`IntroducingHost.meet_guest` in asking with the voice of the
        conversation of :attr:`interaction` instead of ``voice``.

        :raises GuestNotUnderstood: When the guest has not told both after every
            question :attr:`interaction` may ask.
        """
        return self.interaction.meet_guest()
