"""
Toya welcomes guests: it greets each guest, learns the guest's name and favourite drink,
and introduces the guests who came before. Run this file, for example with PyCharm's Run
button; see the README next to it for what it needs.
"""

from __future__ import annotations

import argparse
import importlib.util
import signal
import sys
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import StrEnum
from functools import cached_property
from pathlib import Path
from types import FrameType

import rclpy
from action_msgs.msg import GoalStatus
from krrood.exceptions import DataclassException
from krrood.patterns.called_positionally import called_positionally
from krrood.patterns.classproperty import classproperty
from rclpy.action import ActionClient
from rclpy.context import Context
from rclpy.event_handler import PublisherEventCallbacks
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node
from rclpy.publisher import Publisher
from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
from rclpy.signals import install_signal_handlers
from rclpy.subscription import Subscription
from rclpy.task import Future
from rosidl_runtime_py.utilities import get_action, get_message
from std_msgs.msg import String
from typing_extensions import Any

from cramspeech.human_robot_interaction import (
    Conversation,
    HumanRobotInteraction,
    LoudspeakerVoice,
    Voice,
)
from cramspeech.inference.introduction_model import (
    DefaultIntroductionModel,
    IntroductionModel,
)
from cramspeech.microphone import InputDevice, Microphone
from cramspeech.speech_recognizer import SpeechRecognizer
from cramspeech.transcription import (
    WhisperComputeType,
    WhisperLanguage,
    WhisperModelSize,
    WhisperTranscriber,
)


# %% Speech interfaces
class TextToSpeechTopic(StrEnum):
    """
    The topic a text-to-speech node on a laptop reads plain sentences from.
    """

    TEXT = "/tts_text"
    """
    Sentences as ``std_msgs/String``.
    """


class RobotSpeechInterface(StrEnum):
    """
    The inputs of the HSR's speech engine, whose message types the robot's ROS workspace
    provides.
    """

    TOPIC = "/talk_request"
    """
    Topic the speech engine reads sentences from, returning nothing once spoken.
    """

    MESSAGE = "tmc_voice_msgs/msg/Voice"
    """
    Message type of a sentence with its language.
    """

    ACTION = "/talk_request_action"
    """
    Action the speech engine finishes once the sentence has been spoken.
    """

    ACTION_TYPE = "tmc_voice_msgs/action/TalkRequest"
    """
    Action type of :attr:`ACTION`.
    """

    TALKING_SENTENCE = "/talking_sentence"
    """
    Topic the speech engine publishes a sentence on as ``std_msgs/String`` when it
    starts to play it, and an empty text once it has played it to its end.
    """


# %% Robot voices
@dataclass(kw_only=True)
class PublishingVoice(Voice, ABC):
    """
    Says sentences by publishing them on a topic a text-to-speech node reads. The node
    does not tell when it has finished, so the microphone stays muted for as long as
    saying the sentence is expected to take.
    """

    node: Node
    """
    The ROS node the publisher belongs to.
    """

    speech_delay: float = 1.0
    """
    Seconds the text-to-speech node is expected to take before it starts speaking a
    published sentence.
    """

    seconds_per_word: float = 0.45
    """
    Seconds the text-to-speech node is expected to take to speak one word.
    """

    echo_duration: float = 0.5
    """
    Seconds the microphone stays muted after a sentence is spoken, so the sound still
    playing and its echo are not heard.
    """

    message_queue_depth: int = 10
    """
    Number of messages the publisher keeps for a subscriber that falls behind.
    """

    speech_node_timeout: float = 5.0
    """
    Seconds to wait for the text-to-speech node to subscribe before saying something.
    """

    publisher: Publisher = field(init=False)
    """
    Publishes the sentences.
    """

    subscribed: Future = field(init=False)
    """
    Completed while the text-to-speech node is subscribed to :attr:`topic`.
    """

    executor: SingleThreadedExecutor = field(init=False)
    """
    Runs the node's callbacks while waiting for the text-to-speech node or a sentence.
    """

    @property
    @abstractmethod
    def topic(self) -> str:
        """
        :return: The topic the text-to-speech node reads.
        """

    @property
    @abstractmethod
    def message_type(self) -> type:
        """
        :return: The message class the text-to-speech node reads.
        """

    @abstractmethod
    def message(self, *, sentence: str) -> Any:
        """
        :param sentence: The text to say.
        :return: *sentence* as a message of :attr:`message_type`.
        """

    def __post_init__(self) -> None:
        """
        Advertise :attr:`topic` on :attr:`node` and note when the text-to-speech node
        subscribes.
        """
        self.subscribed = Future()
        self.publisher = self.node.create_publisher(
            self.message_type,
            self.topic,
            self.message_queue_depth,
            event_callbacks=PublisherEventCallbacks(matched=self.note_subscribers),
        )
        self.executor = SingleThreadedExecutor(context=self.node.context)
        self.executor.add_node(self.node)

    def note_subscribers(self, matched: Any) -> None:
        """
        Complete :attr:`subscribed` once a subscriber is matched, and renew it when the
        last one has left.

        :param matched: The publisher's matched status, with the current subscriber count.
        """
        if matched.current_count == 0:
            self.subscribed = Future()
        elif not self.subscribed.done():
            self.subscribed.set_result(True)

    def speaking_duration(self, *, sentence: str) -> float:
        """
        :param sentence: The text to say.
        :return: Seconds from publishing *sentence* until it is expected to be spoken.
        """
        return self.speech_delay + self.seconds_per_word * len(sentence.split())

    def say(self, *, sentence: str) -> None:
        """
        Say *sentence* with the microphone muted until it is expected to be spoken and
        for :attr:`echo_duration` after.
        """
        self.node.get_logger().info(f"Saying: {sentence}")
        with self.microphone.mute():
            self.speak(sentence=sentence)
            time.sleep(self.echo_duration)

    def speak(self, *, sentence: str) -> None:
        """
        Publish *sentence*, after waiting up to :attr:`speech_node_timeout` for the
        text-to-speech node to subscribe, so the first sentence is not lost; then wait
        :meth:`speaking_duration`.

        :param sentence: The text to say.
        """
        if not self.subscribed.done():
            self.executor.spin_until_future_complete(
                self.subscribed, timeout_sec=self.speech_node_timeout
            )
        if not self.subscribed.done():
            self.node.get_logger().warning(
                f"Nobody listens on {self.topic}, so nobody says: {sentence}"
            )
        self.publisher.publish(self.message(sentence=sentence))
        time.sleep(self.speaking_duration(sentence=sentence))


@dataclass(kw_only=True)
class TextTopicVoice(PublishingVoice):
    """
    Says sentences through a text-to-speech node that reads plain text on
    :attr:`TextToSpeechTopic.TEXT`, such as one on a laptop.
    """

    @property
    def topic(self) -> str:
        return TextToSpeechTopic.TEXT

    @property
    def message_type(self) -> type:
        return String

    def message(self, *, sentence: str) -> String:
        return String(data=sentence)


@dataclass(kw_only=True)
class SentencePlayback:
    """
    One sentence the speech engine is asked to say, followed on
    :attr:`RobotSpeechInterface.TALKING_SENTENCE`.
    """

    sentence: str
    """
    The text the speech engine is asked to say.
    """

    started: Future = field(default_factory=Future)
    """
    Completed once the speech engine starts to play :attr:`sentence`.
    """

    finished: Future = field(default_factory=Future)
    """
    Completed once the speech engine has played :attr:`sentence` to its end.
    """

    def note_talking_sentence(self, *, text: str) -> None:
        """
        :param text: What the speech engine published as the sentence it plays, empty
            once it stopped playing.
        """
        if text == self.sentence and not self.started.done():
            self.started.set_result(True)
        elif not text and self.started.done() and not self.finished.done():
            self.finished.set_result(True)


@dataclass(kw_only=True)
class RobotVoice(PublishingVoice):
    """
    Says sentences in English through the HSR's speech engine. Where the engine offers
    :attr:`RobotSpeechInterface.ACTION`, each sentence is spoken to its end with the
    microphone muted; otherwise it is published on :attr:`RobotSpeechInterface.TOPIC`
    as :meth:`PublishingVoice.say` does.
    """

    speech_action_timeout: float = 2.0
    """
    Seconds to wait for the speech engine's action before publishing on its topic
    instead.
    """

    goal_response_timeout: float = 5.0
    """
    Seconds to wait for the speech engine to accept a sentence before going on without
    knowing whether it is spoken.
    """

    result_timeout_margin: float = 10.0
    """
    Seconds beyond :meth:`speaking_duration` to wait for the speech engine to finish a
    sentence before cancelling it and going on.
    """

    playback_start_timeout: float = 10.0
    """
    Seconds to wait for the speech engine to start playing an accepted sentence, which it
    first synthesises, before waiting the expected speaking time instead.
    """

    talking_sentences: Subscription = field(init=False)
    """
    Follows :attr:`RobotSpeechInterface.TALKING_SENTENCE`.
    """

    playback: SentencePlayback | None = field(init=False, default=None)
    """
    The sentence the speech engine was asked to say last.
    """

    speech_action: ActionClient = field(init=False)
    """
    Asks the speech engine to speak a sentence to its end.
    """

    def __post_init__(self) -> None:
        """
        Load the speech engine's message types, then advertise its topic and connect to
        its action.

        :raises RobotVoiceMessagesUnavailable: When the robot's ROS workspace is not
            sourced.
        """
        message_package = RobotSpeechInterface.MESSAGE.split("/")[0]
        if importlib.util.find_spec(message_package) is None:
            raise RobotVoiceMessagesUnavailable(
                message_type=RobotSpeechInterface.MESSAGE
            )
        super().__post_init__()
        self.speech_action = ActionClient(
            self.node, self.action_type, RobotSpeechInterface.ACTION
        )
        self.talking_sentences = self.node.create_subscription(
            String,
            RobotSpeechInterface.TALKING_SENTENCE,
            self.note_talking_sentence,
            QoSProfile(
                depth=self.message_queue_depth,
                durability=DurabilityPolicy.TRANSIENT_LOCAL,
                reliability=ReliabilityPolicy.RELIABLE,
            ),
        )

    @called_positionally
    def note_talking_sentence(self, message: String) -> None:
        """
        Pass *message* on to :attr:`playback`, if a sentence was said.
        """
        if self.playback is not None:
            self.playback.note_talking_sentence(text=message.data)

    @property
    def reports_playback(self) -> bool:
        """
        :return: Whether the speech engine publishes on
            :attr:`RobotSpeechInterface.TALKING_SENTENCE` when it plays a sentence.
        """
        return self.node.count_publishers(RobotSpeechInterface.TALKING_SENTENCE) > 0

    @property
    def topic(self) -> str:
        return RobotSpeechInterface.TOPIC

    @cached_property
    def message_type(self) -> type:
        return get_message(RobotSpeechInterface.MESSAGE)

    @cached_property
    def action_type(self) -> type:
        """
        :return: The action class of :attr:`RobotSpeechInterface.ACTION`.
        """
        return get_action(RobotSpeechInterface.ACTION_TYPE)

    @cached_property
    def speaks_to_the_end(self) -> bool:
        """
        :return: Whether the speech engine offers :attr:`RobotSpeechInterface.ACTION`
            within :attr:`speech_action_timeout`.
        """
        offered = self.speech_action.wait_for_server(
            timeout_sec=self.speech_action_timeout
        )
        self.node.get_logger().info(
            f"Speaking through {RobotSpeechInterface.ACTION} with the microphone muted."
            if offered
            else f"No {RobotSpeechInterface.ACTION}; publishing on "
            f"{RobotSpeechInterface.TOPIC} with the microphone muted for the expected "
            f"speaking time."
        )
        return offered

    def message(self, *, sentence: str) -> Any:
        message = self.message_type()
        message.language = self.message_type.ENGLISH
        message.sentence = sentence
        return message

    def speak(self, *, sentence: str) -> None:
        """
        Speak *sentence* to its end where the speech engine offers its action, otherwise
        as :meth:`PublishingVoice.speak` does. Where the engine reports its playback,
        return once it has played the sentence, see :meth:`wait_until_played`; otherwise
        as the action ends. When the engine does not accept the sentence within
        :attr:`goal_response_timeout`, wait :meth:`speaking_duration`. All is logged.

        .. note:: On the HSR two speech nodes offer the action, and the one that cannot
            speak fails at once while the other speaks, so a failure only means waiting
            for the rest of :meth:`speaking_duration`.
        """
        if not self.speaks_to_the_end:
            super().speak(sentence=sentence)
            return
        logger = self.node.get_logger()
        speaking_duration = self.speaking_duration(sentence=sentence)
        started_at = time.monotonic()
        self.playback = SentencePlayback(sentence=sentence)
        sending = self.speech_action.send_goal_async(
            self.action_type.Goal(data=self.message(sentence=sentence))
        )
        self.executor.spin_until_future_complete(
            sending, timeout_sec=self.goal_response_timeout
        )
        if not sending.done():
            logger.warning(
                f"The speech engine did not answer within {self.goal_response_timeout}"
                f" s; waiting the expected speaking time instead: {sentence}"
            )
            time.sleep(speaking_duration)
            return
        goal = sending.result()
        if not goal.accepted:
            logger.warning(f"The speech engine refused: {sentence}")
            return
        if self.reports_playback:
            self.wait_until_played(goal=goal, speaking_duration=speaking_duration)
            return
        result_timeout = speaking_duration + self.result_timeout_margin
        getting_result = goal.get_result_async()
        self.executor.spin_until_future_complete(
            getting_result, timeout_sec=result_timeout
        )
        if not getting_result.done():
            logger.warning(
                f"The speech engine did not finish within {result_timeout:.1f} s; "
                f"cancelling: {sentence}"
            )
            goal.cancel_goal_async()
            return
        response = getting_result.result()
        if response is not None and response.status != GoalStatus.STATUS_SUCCEEDED:
            logger.warning(
                f"The speech engine ended with goal status {response.status}; waiting "
                f"the expected speaking time, as another may be speaking: {sentence}"
            )
            elapsed = time.monotonic() - started_at
            time.sleep(max(0.0, speaking_duration - elapsed))

    def wait_until_played(self, *, goal: Any, speaking_duration: float) -> None:
        """
        Wait until the speech engine has played :attr:`playback` to its end. Wait
        *speaking_duration* when it does not start within
        :attr:`playback_start_timeout`, and cancel *goal* when it does not finish within
        *speaking_duration* and :attr:`result_timeout_margin`.
        """
        logger = self.node.get_logger()
        sentence = self.playback.sentence
        self.executor.spin_until_future_complete(
            self.playback.started, timeout_sec=self.playback_start_timeout
        )
        if not self.playback.started.done():
            logger.warning(
                f"The speech engine did not start within {self.playback_start_timeout}"
                f" s; waiting the expected speaking time instead: {sentence}"
            )
            time.sleep(speaking_duration)
            return
        finish_timeout = speaking_duration + self.result_timeout_margin
        self.executor.spin_until_future_complete(
            self.playback.finished, timeout_sec=finish_timeout
        )
        if self.playback.finished.done():
            return
        logger.warning(
            f"The speech engine did not finish within {finish_timeout:.1f} s; "
            f"cancelling: {sentence}"
        )
        goal.cancel_goal_async()


@dataclass(kw_only=True)
class RobotVoiceMessagesUnavailable(DataclassException):
    """
    Raised when the message package of the robot's speech engine cannot be found.
    """

    message_type: str
    """
    The message type the robot's speech engine reads its sentences in.
    """

    def error_message(self) -> str:
        return (
            f"Speaking through the robot's voice needs the message type "
            f"{self.message_type}."
        )

    def suggest_correction(self) -> str:
        return (
            "Source the robot's message types without its cyclone_ws RMW, e.g. "
            "~/ros_clean_env.sh on the SUTURO laptop, or choose another voice."
        )


# %% Voice choice
class VoiceKind(StrEnum):
    """
    Where the robot's sentences are spoken.
    """

    ROBOT = "robot"
    """
    By the HSR's speech engine, through :class:`RobotVoice`.
    """

    TEXT_TOPIC = "tts-text"
    """
    By a text-to-speech node reading plain text, through :class:`TextTopicVoice`.
    """

    LOUDSPEAKER = "loudspeaker"
    """
    On this computer's loudspeaker with Piper, through :class:`LoudspeakerVoice`.
    """


# %% Command line
class InteractionOption(StrEnum):
    """
    The options of the demo.
    """

    INTRODUCTION_MODEL = "--introduction-model"
    """
    Sets :attr:`HumanRobotInteractionDemo.introduction_model_path`.
    """

    VOICE = "--voice"
    """
    Sets :attr:`HumanRobotInteractionDemo.voice_kind`.
    """

    GUEST_COUNT = "--guest-count"
    """
    Sets :attr:`HumanRobotInteractionDemo.guest_count`.
    """

    DEVICE = "--device"
    """
    Sets :attr:`HumanRobotInteractionDemo.device`.
    """

    DEVICE_SAMPLE_RATE = "--device-sample-rate"
    """
    Sets :attr:`HumanRobotInteractionDemo.device_sample_rate`.
    """

    LIST_DEVICES = "--list-devices"
    """
    Prints the available input devices instead of welcoming guests.
    """

    MODEL_SIZE = "--model-size"
    """
    Sets :attr:`HumanRobotInteractionDemo.model_size`.
    """

    COMPUTE_TYPE = "--compute-type"
    """
    Sets :attr:`HumanRobotInteractionDemo.compute_type`.
    """

    LANGUAGE = "--language"
    """
    Sets :attr:`HumanRobotInteractionDemo.language`.
    """

    ECHO_DURATION = "--echo-duration"
    """
    Sets :attr:`HumanRobotInteractionDemo.echo_duration`.
    """


@dataclass(kw_only=True)
class HumanRobotInteractionDemo:
    """
    The settings of the demo, from the command line or the defaults.
    """

    introduction_model_path: Path | None = None
    """
    The GGUF file of the instruct model that reads a guest's name and favourite drink,
    ``None`` to download :class:`DefaultIntroductionModel` into the Hugging Face cache.
    """

    voice_kind: VoiceKind = VoiceKind.ROBOT
    """
    Where the robot's sentences are spoken.
    """

    guest_count: int = HumanRobotInteraction.guest_count
    """
    How many guests the robot welcomes before it stops.
    """

    device: int | str | None = None
    """
    Index or name of the input device as ``python -m sounddevice`` lists it, ``None``
    for the system's default input.
    """

    device_sample_rate: int | None = None
    """
    Samples per second the input device records at, ``None`` for Whisper's own rate.
    """

    model_size: WhisperModelSize = WhisperModelSize.SMALL
    """
    Which Whisper model transcribes the speech.
    """

    compute_type: WhisperComputeType = WhisperComputeType.INT8
    """
    Number format the Whisper model runs in.
    """

    language: WhisperLanguage = WhisperLanguage.ENGLISH
    """
    The language the Whisper model expects the speech in.
    """

    echo_duration: float = PublishingVoice.echo_duration
    """
    Seconds the microphone of a voice speaking through ROS stays muted after each
    sentence, so the robot does not hear the end of its own sentence as the guest.
    """

    node_name: str = "human_robot_interaction"
    """
    Name of the ROS node that publishes what the robot says.
    """

    @classproperty
    def signal_exit_status_base(cls) -> int:
        """
        :return: The number shells add to a signal's number to report a process that
            the signal ended.
        """
        return 128

    @classmethod
    @called_positionally
    def stop(cls, signal_number: int, frame: FrameType | None) -> None:
        """
        Exit with the status shells give a process the signal ended, unwinding the
        interaction so it releases the microphone.

        :param signal_number: The signal that stops the interaction.
        :param frame: The frame the signal interrupted.
        """
        sys.exit(cls.signal_exit_status_base + signal_number)

    @classmethod
    def from_arguments(cls, *, arguments: list[str]) -> HumanRobotInteractionDemo:
        """
        Read the settings, or print the input devices and exit when they were asked
        for.

        :param arguments: The command line after the program name.
        :return: The settings the options set, the defaults for the others.
        """
        options = cls.argument_parser().parse_args(arguments)
        if options.list_devices:
            print("\n".join(str(device) for device in InputDevice.list_available()))
            sys.exit(0)
        device = options.device
        return cls(
            introduction_model_path=options.introduction_model,
            voice_kind=options.voice,
            guest_count=options.guest_count,
            device=int(device) if device is not None and device.isdigit() else device,
            device_sample_rate=options.device_sample_rate,
            model_size=options.model_size,
            compute_type=options.compute_type,
            language=options.language,
            echo_duration=options.echo_duration,
        )

    @classmethod
    def argument_parser(cls) -> argparse.ArgumentParser:
        """
        :return: The parser of every option of the demo, its defaults those of this
            class.
        """
        defaults = cls()
        parser = argparse.ArgumentParser(
            description="Greet guests, learn each guest's name and favourite drink, "
            "and introduce them to the guests who came later."
        )
        parser.add_argument(
            InteractionOption.INTRODUCTION_MODEL,
            type=Path,
            default=defaults.introduction_model_path,
            help="GGUF file of an instruct model in the chat format of Qwen "
            f"(default: {DefaultIntroductionModel.FILE}, downloaded into the Hugging "
            "Face cache on first use)",
        )
        parser.add_argument(
            InteractionOption.VOICE,
            type=VoiceKind,
            choices=list(VoiceKind),
            default=defaults.voice_kind,
            help=f"{VoiceKind.ROBOT}: the HSR's speech engine on "
            f"{RobotSpeechInterface.TOPIC}; {VoiceKind.TEXT_TOPIC}: plain text on "
            f"{TextToSpeechTopic.TEXT}; {VoiceKind.LOUDSPEAKER}: Piper on this "
            f"computer (default: {defaults.voice_kind})",
        )
        parser.add_argument(
            InteractionOption.GUEST_COUNT,
            type=int,
            default=defaults.guest_count,
            help=f"how many guests to welcome (default: {defaults.guest_count})",
        )
        parser.add_argument(
            InteractionOption.DEVICE,
            default=defaults.device,
            help=f"index, or any unique part of the name, of the input device "
            f"{InteractionOption.LIST_DEVICES} shows (default: the system's input)",
        )
        parser.add_argument(
            InteractionOption.DEVICE_SAMPLE_RATE,
            type=int,
            default=defaults.device_sample_rate,
            help="samples per second the input device records at, for devices that "
            "cannot record at 16000 Hz, such as 48000",
        )
        parser.add_argument(
            InteractionOption.LIST_DEVICES,
            action="store_true",
            help="print the input devices, the default one starred, and exit",
        )
        parser.add_argument(
            InteractionOption.MODEL_SIZE,
            type=WhisperModelSize,
            choices=list(WhisperModelSize),
            default=defaults.model_size,
            help=f"Whisper model (default: {defaults.model_size})",
        )
        parser.add_argument(
            InteractionOption.COMPUTE_TYPE,
            type=WhisperComputeType,
            choices=list(WhisperComputeType),
            default=defaults.compute_type,
            help=f"number format of the model (default: {defaults.compute_type})",
        )
        parser.add_argument(
            InteractionOption.LANGUAGE,
            type=WhisperLanguage,
            choices=list(WhisperLanguage),
            default=defaults.language,
            help=f"language of the speech (default: {defaults.language})",
        )
        parser.add_argument(
            InteractionOption.ECHO_DURATION,
            type=float,
            default=defaults.echo_duration,
            help="seconds the microphone stays muted after each sentence the robot "
            f"says through ROS (default: {defaults.echo_duration})",
        )
        return parser

    def human_robot_interaction(self, *, context: Context) -> HumanRobotInteraction:
        """
        :param context: The initialized ROS context the node joins.
        :return: An interaction with these settings, not greeting yet.
        """
        introduction_model = (
            IntroductionModel.from_hugging_face()
            if self.introduction_model_path is None
            else IntroductionModel(model_path=self.introduction_model_path)
        )
        microphone = Microphone(
            device=self.device, device_sample_rate=self.device_sample_rate
        )
        recognizer = SpeechRecognizer(
            microphone=microphone,
            transcriber=WhisperTranscriber(
                model_size=self.model_size,
                language=self.language,
                compute_type=self.compute_type,
            ),
        )
        return HumanRobotInteraction(
            conversation=Conversation(
                voice=self.voice(context=context, microphone=microphone),
                recognizer=recognizer,
            ),
            introduction_model=introduction_model,
            guest_count=self.guest_count,
        )

    def voice(self, *, context: Context, microphone: Microphone) -> Voice:
        """
        :param context: The initialized ROS context a voice's node joins.
        :param microphone: The microphone a voice mutes while it speaks.
        :return: The voice of :attr:`voice_kind`.
        :raises RobotVoiceMessagesUnavailable: When the robot's voice is chosen but the
            robot's ROS workspace is not sourced.
        """
        if self.voice_kind is VoiceKind.LOUDSPEAKER:
            return LoudspeakerVoice(microphone=microphone)
        node = rclpy.create_node(self.node_name, context=context)
        if self.voice_kind is VoiceKind.TEXT_TOPIC:
            return TextTopicVoice(
                node=node, microphone=microphone, echo_duration=self.echo_duration
            )
        return RobotVoice(
            node=node, microphone=microphone, echo_duration=self.echo_duration
        )


# %% Running the demo
def main() -> None:
    """
    Welcome the guests with the settings of the command line, until all are welcomed or
    the process is stopped by Ctrl+C or SIGTERM, which releases the microphone and shuts
    down ROS, also while the voice waits for ROS.
    """
    settings = HumanRobotInteractionDemo.from_arguments(arguments=sys.argv[1:])
    for stop_signal in (signal.SIGINT, signal.SIGTERM):
        signal.signal(stop_signal, HumanRobotInteractionDemo.stop)
    with Context() as context:
        # rclpy's handlers wake waiting executors, then call the handlers set above.
        install_signal_handlers()
        settings.human_robot_interaction(context=context).welcome_guests()


if __name__ == "__main__":
    main()
