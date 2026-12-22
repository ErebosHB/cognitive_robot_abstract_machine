"""
Simulated runs whose perception RoboKudo answers from recordings of the real HSR's head
camera instead of the world model.
"""

from __future__ import annotations

import threading
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import timedelta
from enum import Enum, StrEnum, auto
from pathlib import Path

from geometry_msgs.msg import TransformStamped
import rosbag2_py
from rclpy.node import Node
from rclpy.publisher import Publisher
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile
from rclpy.serialization import deserialize_message
from rclpy.time import Time
from sensor_msgs.msg import CameraInfo, CompressedImage
from tf2_msgs.msg import TFMessage
from tf2_ros import Buffer

from coraplex.cameras.exceptions import RecordedCameraNotOnBase, RecordingNotPlaying
from coraplex.plans.plan_transformation import PlanRewriting
from coraplex.robot_plans.plan_transformations import DetectWithRoboKudo
from coraplex.guest_guiding.sofa import SofaDemonstration
from cramph.context import ContextExtension
from semantic_digital_twin.adapters.ros.ros2_to_semdt_converters import (
    TransformToSemDTConverter,
)
from semantic_digital_twin.adapters.ros.semdt_to_ros2_converters import (
    HomogeneousTransformationMatrixToRos2Converter,
)
from semantic_digital_twin.adapters.ros.tf_publisher import TFPublisher
from semantic_digital_twin.adapters.ros.world_fetcher import FetchWorldServer
from semantic_digital_twin.robots.robot_parts import AbstractRobot
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.connections import FixedConnection
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix

# %% what the recordings hold


class RecordedTopic(StrEnum):
    """
    The topics of the HSR's head camera a recording holds and RoboKudo's HSR camera
    configuration reads.
    """

    COLOR = "/head_rgbd_sensor/rgb/image_rect_color/compressed"
    """
    The color images.
    """

    DEPTH = "/head_rgbd_sensor/depth_registered/image/compressedDepth"
    """
    The depth images, registered to the color images.
    """

    CAMERA_INFO = "/head_rgbd_sensor/rgb/camera_info"
    """
    The intrinsics of the color camera.
    """

    @property
    def message_type(self) -> type[CompressedImage] | type[CameraInfo]:
        """
        :return: The type of the messages recorded on this topic.
        """
        match self:
            case RecordedTopic.CAMERA_INFO:
                return CameraInfo
            case _:
                return CompressedImage


class RecordedFrame(StrEnum):
    """
    The tf frames RoboKudo's HSR camera configuration looks the camera pose up between,
    and the base of the robot that took a recording.

    A recording's own tf is not replayed: it places the camera in the map of the real
    robot, not in the simulated world.
    """

    MAP = "map"
    """
    The frame the camera pose is looked up in and RoboKudo reports poses in, the root of
    the world on the real robot.
    """

    CAMERA = "head_rgbd_sensor_rgb_frame"
    """
    The frame of the color camera RoboKudo takes the camera pose from, whatever frame
    the recorded images are stamped with.
    """

    BASE = "base_footprint"
    """
    The base of the robot that took a recording, which the recording's own tf connects
    the camera to, if it holds the robot's frames.
    """


class TransformTopic(StrEnum):
    """
    The tf topics a recording holds the robot's frames on and the replay places the
    recorded camera frame on.
    """

    STATIC = "/tf_static"
    """
    The latched transforms, of which a listener keeps the last per frame.
    """

    DYNAMIC = "/tf"
    """
    The transforms that change over time, such as those of the robot's joints.
    """


class RecordedCameraMount(Enum):
    """
    Where the camera that took a replayed recording is, for RoboKudo.
    """

    HEAD_CAMERA = auto()
    """
    On the simulated head camera, moving with it, so RoboKudo sees the recorded images
    from wherever the head camera looks.
    """

    CURRENT_VIEW = auto()
    """
    Fixed in the world where the simulated head camera is when the replay starts, so
    what the recording shows keeps its place in the world while the head moves.
    """

    RECORDED_VIEW = auto()
    """
    Fixed in the world where the camera was on the base of the robot that took the
    recording, with the simulated robot's base where it is when the replay starts, so
    what the recording shows stands where it stood around the real robot.
    """


# %% replaying a recording


@dataclass(kw_only=True)
class RecordingLoop:
    """
    Publishes the camera topics of one recording again and again, at the pace the
    camera took them, each message stamped now and with :attr:`RecordedFrame.CAMERA`.
    """

    recording: Path
    """
    The folder of the ``ros2 bag`` recording.
    """

    node: Node
    """
    The node whose clock stamps the messages.
    """

    publishers: dict[RecordedTopic, Publisher]
    """
    The publisher of each recorded topic.
    """

    published_color_image_count: int = field(init=False, default=0)
    """
    How many color images were published since the loop started.
    """

    color_image_published: threading.Condition = field(
        init=False, default_factory=threading.Condition
    )
    """
    Notified every time a color image was published.
    """

    stopped: threading.Event = field(init=False, default_factory=threading.Event)
    """
    Set once the loop is to stop.
    """

    thread: threading.Thread | None = field(init=False, default=None)
    """
    The thread publishing, while the loop runs.
    """

    def start(self) -> None:
        """
        Start publishing in a thread of its own.
        """
        self.thread = threading.Thread(target=self.publish_until_stopped, daemon=True)
        self.thread.start()

    def publish_until_stopped(self) -> None:
        """
        Publish the recording from its start, again and again, until :meth:`stop`.
        """
        while not self.stopped.is_set():
            self.publish_recording_once()

    def publish_recording_once(self) -> None:
        """
        Publish every message of the recorded topics once, as far apart in time as the
        camera took them, by their header stamps, whenever they were written to the
        recording.
        """
        reader = rosbag2_py.SequentialReader()
        reader.open(
            rosbag2_py.StorageOptions(uri=str(self.recording)),
            rosbag2_py.ConverterOptions("", ""),
        )
        reader.set_filter(rosbag2_py.StorageFilter(topics=list(RecordedTopic)))
        first_taken_at: int | None = None
        started_at = time.monotonic()
        while reader.has_next() and not self.stopped.is_set():
            topic_name, data, _ = reader.read_next()
            topic = RecordedTopic(topic_name)
            message = deserialize_message(data, topic.message_type)
            taken_at = Time.from_msg(message.header.stamp).nanoseconds
            if first_taken_at is None:
                first_taken_at = taken_at
            self.stopped.wait(
                (taken_at - first_taken_at) / 1e9 - (time.monotonic() - started_at)
            )
            message.header.frame_id = RecordedFrame.CAMERA
            message.header.stamp = self.node.get_clock().now().to_msg()
            self.publishers[topic].publish(message)
            if topic is RecordedTopic.COLOR:
                with self.color_image_published:
                    self.published_color_image_count += 1
                    self.color_image_published.notify_all()

    def wait_for_color_images(self, *, count: int, timeout: timedelta) -> bool:
        """
        :param count: How many color images to wait for.
        :param timeout: How long to wait at most.
        :return: Whether ``count`` color images were published within ``timeout``.
        """
        with self.color_image_published:
            return self.color_image_published.wait_for(
                lambda: self.published_color_image_count >= count,
                timeout=timeout.total_seconds(),
            )

    def stop(self) -> None:
        """
        Stop publishing and wait for the thread to end.
        """
        self.stopped.set()
        if self.thread is not None:
            self.thread.join()
            self.thread = None


class CameraRecordingPlayer(ABC):
    """
    Lets the perception of a simulated robot see a recording of the HSR's head camera.
    """

    @abstractmethod
    def play(self, *, recording: Path, mount: RecordedCameraMount) -> None:
        """
        Stop the recording played so far, if any, and play ``recording`` in a loop from
        a camera mounted as ``mount`` says, until another is played or the player stops.

        :param recording: The folder of the ``ros2 bag`` recording.
        :param mount: Where the camera that took the recording is.
        """

    @abstractmethod
    def stop(self) -> None:
        """
        Stop playing and release what playing needs.
        """


@dataclass(kw_only=True)
class CameraRecordingReplay(CameraRecordingPlayer):
    """
    Replays recordings of the HSR's head camera as if a simulated robot's head camera
    took them, and serves the simulated world to RoboKudo while it runs.
    """

    node: Node
    """
    The spun node the world and the tf tree are published through.
    """

    world: World
    """
    The simulated world holding the robot.
    """

    robot: AbstractRobot
    """
    The simulated robot whose default camera stands in for the recorded camera.
    """

    images_before_start: int = 30
    """
    How many color images of a recording are published before :meth:`play` returns,
    so RoboKudo holds an image of the new recording and not one of an earlier replay.
    """

    image_timeout: timedelta = timedelta(seconds=30)
    """
    How long :meth:`play` waits for those images.
    """

    world_server: FetchWorldServer | None = field(init=False, default=None)
    """
    The service RoboKudo fetches :attr:`world` from, while this replay runs.
    """

    tf_publisher: TFPublisher | None = field(init=False, default=None)
    """
    Publishes the tf tree of :attr:`world`, while this replay runs.
    """

    recorded_camera_placement: Publisher | None = field(init=False, default=None)
    """
    Puts the recorded camera frame where the camera that took the current recording
    is, latched on the static tf topic, while this replay runs.
    """

    publishers: dict[RecordedTopic, Publisher] = field(init=False, default_factory=dict)
    """
    The publisher of each recorded topic, while this replay runs.
    """

    playing: RecordingLoop | None = field(init=False, default=None)
    """
    The loop publishing the current recording, while one plays.
    """

    def start(self) -> None:
        """
        Serve :attr:`world` and publish its tf tree.
        """
        self.world_server = FetchWorldServer(node=self.node, world=self.world)
        self.tf_publisher = TFPublisher(node=self.node, _world=self.world)
        self.recorded_camera_placement = self.node.create_publisher(
            TFMessage,
            TransformTopic.STATIC,
            QoSProfile(
                depth=1,
                durability=DurabilityPolicy.TRANSIENT_LOCAL,
                history=HistoryPolicy.KEEP_LAST,
            ),
        )
        self.publishers = {
            topic: self.node.create_publisher(topic.message_type, topic, 10)
            for topic in RecordedTopic
        }

    def play(self, *, recording: Path, mount: RecordedCameraMount) -> None:
        """
        :raises RecordingNotPlaying: If :attr:`images_before_start` color images of
            ``recording`` are not published within :attr:`image_timeout`.
        """
        self.stop_playing()
        self.recorded_camera_placement.publish(
            TFMessage(
                transforms=[
                    self.recorded_camera_transform(mount=mount, recording=recording)
                ]
            )
        )
        self.playing = RecordingLoop(
            recording=recording, node=self.node, publishers=self.publishers
        )
        self.playing.start()
        if not self.playing.wait_for_color_images(
            count=self.images_before_start, timeout=self.image_timeout
        ):
            raise RecordingNotPlaying(recording=recording, timeout=self.image_timeout)

    def recorded_camera_transform(
        self, *, mount: RecordedCameraMount, recording: Path
    ) -> TransformStamped:
        """
        :param mount: Where the camera that took the recording is.
        :param recording: The folder of the ``ros2 bag`` recording.
        :return: The static transform placing the recorded camera frame there: at the
            default camera of :attr:`robot`, or in the root of :attr:`world` where that
            camera is now or where the recorded camera is on the base of :attr:`robot`.
        """
        camera = self.robot.get_default_camera().root
        match mount:
            case RecordedCameraMount.HEAD_CAMERA:
                transform = TransformStamped()
                transform.header.frame_id = self.tf_publisher.frame_names.assign(
                    entity=camera
                )
                transform.transform.rotation.w = 1.0
            case RecordedCameraMount.CURRENT_VIEW:
                transform = HomogeneousTransformationMatrixToRos2Converter.convert(
                    camera.global_transform
                )
                transform.header.frame_id = self.tf_publisher.frame_names.assign(
                    entity=self.world.root
                )
            case RecordedCameraMount.RECORDED_VIEW:
                transform = HomogeneousTransformationMatrixToRos2Converter.convert(
                    self.robot.root.global_transform
                    @ self.recorded_base_T_camera(recording=recording)
                )
                transform.header.frame_id = self.tf_publisher.frame_names.assign(
                    entity=self.world.root
                )
        transform.header.stamp = self.node.get_clock().now().to_msg()
        transform.child_frame_id = RecordedFrame.CAMERA
        return transform

    def recorded_base_T_camera(
        self, *, recording: Path
    ) -> HomogeneousTransformationMatrix:
        """
        :param recording: The folder of the ``ros2 bag`` recording.
        :return: Where the camera was on the base of the robot that took ``recording``,
            as last stated by the recording's own tf.
        :raises RecordedCameraNotOnBase: If that tf does not connect the camera to the
            base.
        """
        recorded_tf = Buffer()
        reader = rosbag2_py.SequentialReader()
        reader.open(
            rosbag2_py.StorageOptions(uri=str(recording)),
            rosbag2_py.ConverterOptions("", ""),
        )
        reader.set_filter(rosbag2_py.StorageFilter(topics=list(TransformTopic)))
        while reader.has_next():
            topic_name, data, _ = reader.read_next()
            for transform in deserialize_message(data, TFMessage).transforms:
                match TransformTopic(topic_name):
                    case TransformTopic.STATIC:
                        recorded_tf.set_transform_static(transform, str(recording))
                    case TransformTopic.DYNAMIC:
                        recorded_tf.set_transform(transform, str(recording))
        if not recorded_tf.can_transform(
            RecordedFrame.BASE, RecordedFrame.CAMERA, Time()
        ):
            raise RecordedCameraNotOnBase(recording=recording)
        return TransformToSemDTConverter.convert(
            recorded_tf.lookup_transform(
                RecordedFrame.BASE, RecordedFrame.CAMERA, Time()
            ).transform,
            self.world,
        )

    def stop_playing(self) -> None:
        """
        Stop publishing the current recording, if one plays.
        """
        if self.playing is None:
            return
        self.playing.stop()
        self.playing = None

    def stop(self) -> None:
        """
        As :meth:`CameraRecordingPlayer.stop`, and stop publishing the tf tree and
        serving the world.
        """
        self.stop_playing()
        if self.tf_publisher is not None:
            self.tf_publisher.stop()
            self.tf_publisher = None
        if self.world_server is not None:
            self.world_server.close()
            self.world_server = None
        for publisher in self.publishers.values():
            self.node.destroy_publisher(publisher)
        self.publishers = {}
        if self.recorded_camera_placement is not None:
            self.node.destroy_publisher(self.recorded_camera_placement)
            self.recorded_camera_placement = None


# %% the demonstration


@dataclass(kw_only=True)
class RecordedSofaDemonstration(SofaDemonstration, ABC):
    """
    A simulated sofa demonstration whose perception RoboKudo answers from recordings of the HSR's head
    camera played by :attr:`recording_player`, instead of from the world model.

    .. warning:: Needs RoboKudo running a pipeline that answers the run's queries.
    """

    recording_player: CameraRecordingPlayer | None = field(init=False, default=None)
    """
    Plays the recordings while the demonstration runs.
    """

    def build_scene(self) -> World:
        """
        As :meth:`SofaDemonstration.build_scene`, fixed below a root named like the
        frame RoboKudo reports poses in, as the real robot's world is.
        """
        world = World.create_with_root_body(str(RecordedFrame.MAP))
        scene = super().build_scene()
        world.merge_world(
            scene, root_connection=FixedConnection(parent=world.root, child=scene.root)
        )
        return world

    def acquire_world(self) -> World:
        """
        As :meth:`SofaDemonstration.acquire_world`, then start serving the world to
        RoboKudo, ready to play recordings.
        """
        world = super().acquire_world()
        replay = CameraRecordingReplay(
            node=self.ros_node,
            world=world,
            robot=world.get_semantic_annotations_by_type(self.used_robot)[0],
        )
        replay.start()
        self.recording_player = replay
        return world

    def build_context_extensions(self, *, world: World) -> list[ContextExtension]:
        """
        As :meth:`SofaDemonstration.build_context_extensions`, with the perception
        answered by RoboKudo.
        """
        return [
            *super().build_context_extensions(world=world),
            PlanRewriting(transformations=[DetectWithRoboKudo()]),
        ]

    def tear_down(self) -> None:
        """
        Stop the replay, then as :meth:`SofaDemonstration.tear_down`.
        """
        if self.recording_player is not None:
            self.recording_player.stop()
            self.recording_player = None
        super().tear_down()
