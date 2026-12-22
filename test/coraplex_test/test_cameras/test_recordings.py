"""
Tests for replaying recordings of the HSR's head camera to the perception.
"""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from datetime import timedelta
from pathlib import Path

import numpy as np
import pytest
import rosbag2_py
from rclpy.serialization import serialize_message
from sensor_msgs.msg import CompressedImage
from tf2_msgs.msg import TFMessage

from coraplex.cameras.recordings import (
    CameraRecordingReplay,
    RecordedCameraMount,
    RecordedFrame,
    RecordedTopic,
    RecordingLoop,
    TransformTopic,
)
from coraplex.cameras.exceptions import RecordedCameraNotOnBase
from coraplex.guest_guiding.recordings import (
    GuestRecordings,
    RecordedGuestGuidingDemonstration,
)
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix
from semantic_digital_twin.adapters.ros.ros2_to_semdt_converters import (
    TransformToSemDTConverter,
)
from semantic_digital_twin.adapters.ros.semdt_to_ros2_converters import (
    HomogeneousTransformationMatrixToRos2Converter,
)

from ..test_guest_guiding.test_demonstration import requires_hsr

# %% a recording


@pytest.fixture
def recording_stamped_with_optical_frame(tmp_path: Path) -> Path:
    """
    :return: The folder of a short recording whose color images are stamped with the
        optical frame of the head camera, as older recordings are.
    """
    recording = tmp_path / "recording"
    writer = rosbag2_py.SequentialWriter()
    writer.open(
        rosbag2_py.StorageOptions(uri=str(recording)),
        rosbag2_py.ConverterOptions("", ""),
    )
    writer.create_topic(
        rosbag2_py.TopicMetadata(
            id=0,
            name=RecordedTopic.COLOR,
            type="sensor_msgs/msg/CompressedImage",
            serialization_format="cdr",
        )
    )
    for index in range(5):
        image = CompressedImage()
        image.header.frame_id = "head_rgbd_sensor_rgb_optical_frame"
        writer.write(RecordedTopic.COLOR, serialize_message(image), index * 10_000_000)
    del writer
    return recording


@pytest.fixture
def recording_written_at_once(tmp_path: Path) -> Path:
    """
    :return: The folder of a recording whose color images were taken 0.1 s apart, by
        their header stamps, but all written to it at the same time.
    """
    recording = tmp_path / "recording_written_at_once"
    writer = rosbag2_py.SequentialWriter()
    writer.open(
        rosbag2_py.StorageOptions(uri=str(recording)),
        rosbag2_py.ConverterOptions("", ""),
    )
    writer.create_topic(
        rosbag2_py.TopicMetadata(
            id=0,
            name=RecordedTopic.COLOR,
            type="sensor_msgs/msg/CompressedImage",
            serialization_format="cdr",
        )
    )
    for index in range(6):
        image = CompressedImage()
        image.header.stamp.nanosec = index * 100_000_000
        writer.write(RecordedTopic.COLOR, serialize_message(image), 0)
    del writer
    return recording


@dataclass(kw_only=True)
class RecordingOfTheCameraOnTheBase:
    """
    A recording whose own tf places the head camera on the base of the robot that took
    it, through a moving joint and a fixed mount.
    """

    folder: Path
    """
    The folder of the recording.
    """

    base_T_camera: HomogeneousTransformationMatrix
    """
    Where its tf places the camera on the base.
    """


@pytest.fixture
def recording_of_the_camera_on_the_base(
    tmp_path: Path,
) -> RecordingOfTheCameraOnTheBase:
    """
    :return: A short recording of color images, with the robot's frames from the base
        to the head camera on the dynamic and the static tf topic.
    """
    base_T_torso = HomogeneousTransformationMatrix.from_xyz_rpy(x=-0.08, z=0.75)
    torso_T_camera = HomogeneousTransformationMatrix.from_xyz_rpy(
        y=0.02, z=0.21, roll=-np.pi / 2, yaw=-np.pi / 2 - 0.09
    )
    torso_frame = "torso_lift_link"
    folder = tmp_path / "recording_on_the_base"
    writer = rosbag2_py.SequentialWriter()
    writer.open(
        rosbag2_py.StorageOptions(uri=str(folder)),
        rosbag2_py.ConverterOptions("", ""),
    )
    for topic_id, (topic, message_type) in enumerate(
        [
            (RecordedTopic.COLOR, "sensor_msgs/msg/CompressedImage"),
            (TransformTopic.DYNAMIC, "tf2_msgs/msg/TFMessage"),
            (TransformTopic.STATIC, "tf2_msgs/msg/TFMessage"),
        ]
    ):
        writer.create_topic(
            rosbag2_py.TopicMetadata(
                id=topic_id, name=topic, type=message_type, serialization_format="cdr"
            )
        )
    for topic, parent, child, parent_T_child in [
        (TransformTopic.DYNAMIC, RecordedFrame.BASE, torso_frame, base_T_torso),
        (TransformTopic.STATIC, torso_frame, RecordedFrame.CAMERA, torso_T_camera),
    ]:
        transform = HomogeneousTransformationMatrixToRos2Converter.convert(
            parent_T_child
        )
        transform.header.frame_id = parent
        transform.child_frame_id = child
        writer.write(topic, serialize_message(TFMessage(transforms=[transform])), 0)
    for index in range(5):
        writer.write(
            RecordedTopic.COLOR,
            serialize_message(CompressedImage()),
            index * 10_000_000,
        )
    del writer
    return RecordingOfTheCameraOnTheBase(
        folder=folder, base_T_camera=base_T_torso @ torso_T_camera
    )


# %% replaying it


def test_replayed_images_are_stamped_with_the_frame_robokudo_looks_up(
    rclpy_node, recording_stamped_with_optical_frame
):
    """
    Whatever frame a recording's images were stamped with, they are published with the
    camera frame RoboKudo takes the camera pose from.
    """
    received_frames = []
    received = threading.Event()

    def keep_frame(image: CompressedImage) -> None:
        """
        Note the frame a replayed color image arrived in.
        """
        received_frames.append(image.header.frame_id)
        received.set()

    subscription = rclpy_node.create_subscription(
        CompressedImage, RecordedTopic.COLOR, keep_frame, 10
    )
    publishers = {
        topic: rclpy_node.create_publisher(topic.message_type, topic, 10)
        for topic in RecordedTopic
    }
    loop = RecordingLoop(
        recording=recording_stamped_with_optical_frame,
        node=rclpy_node,
        publishers=publishers,
    )
    loop.start()
    played = loop.wait_for_color_images(count=5, timeout=timedelta(seconds=10))
    received.wait(timeout=5.0)
    loop.stop()
    rclpy_node.destroy_subscription(subscription)

    assert played
    assert set(received_frames) == {RecordedFrame.CAMERA}


def test_a_recording_plays_as_fast_as_its_images_were_taken(
    rclpy_node, recording_written_at_once
):
    """
    A recording plays at the pace its images were taken, also when they were all written
    to it at the same time.
    """
    publishers = {
        topic: rclpy_node.create_publisher(topic.message_type, topic, 10)
        for topic in RecordedTopic
    }
    loop = RecordingLoop(
        recording=recording_written_at_once, node=rclpy_node, publishers=publishers
    )
    started = time.monotonic()
    loop.publish_recording_once()

    assert time.monotonic() - started >= 0.5


@requires_hsr
def test_a_later_recording_is_seen_from_where_the_camera_is_then(
    rclpy_node, recording_stamped_with_optical_frame
):
    """
    Each recording played from the current view is seen from where the head camera is
    when it starts, also by a tf listener that heard the earlier ones.
    """
    from rclpy.time import Time
    from tf2_ros import Buffer, TransformListener

    demonstration = RecordedGuestGuidingDemonstration(
        guest_recordings=[
            GuestRecordings(
                door=recording_stamped_with_optical_frame,
                sofa=recording_stamped_with_optical_frame,
            )
        ]
    )
    world = demonstration.build_simulated_world()
    [robot] = world.get_semantic_annotations_by_type(demonstration.used_robot)
    tf_buffer = Buffer()
    listener = TransformListener(tf_buffer, rclpy_node)
    replay = CameraRecordingReplay(
        node=rclpy_node, world=world, robot=robot, images_before_start=5
    )
    replay.start()
    replay.play(
        recording=recording_stamped_with_optical_frame,
        mount=RecordedCameraMount.CURRENT_VIEW,
    )
    robot.drive.origin = HomogeneousTransformationMatrix.from_xyz_rpy(
        x=2.0, y=1.0, reference_frame=world.root
    )
    replay.play(
        recording=recording_stamped_with_optical_frame,
        mount=RecordedCameraMount.CURRENT_VIEW,
    )
    camera_position = robot.get_default_camera().root.global_transform.to_np()[:3, 3]
    seen_from = lambda: (
        tf_buffer.lookup_transform(
            RecordedFrame.MAP, RecordedFrame.CAMERA, Time()
        ).transform.translation
    )
    deadline = time.monotonic() + 5.0
    while time.monotonic() < deadline and not np.allclose(
        [seen_from().x, seen_from().y, seen_from().z], camera_position, atol=1e-3
    ):
        time.sleep(0.1)
    position = seen_from()
    replay.stop()
    listener.unregister()

    assert [position.x, position.y, position.z] == pytest.approx(
        camera_position, abs=1e-3
    )


@requires_hsr
def test_a_recording_is_seen_from_where_its_camera_was_on_the_base(
    rclpy_node, recording_of_the_camera_on_the_base
):
    """
    Played as recorded, a recording is seen from where its own tf placed the camera on
    the base, with the simulated robot's base where it stands.
    """
    demonstration = RecordedGuestGuidingDemonstration(
        guest_recordings=[
            GuestRecordings(
                door=recording_of_the_camera_on_the_base.folder,
                sofa=recording_of_the_camera_on_the_base.folder,
            )
        ]
    )
    world = demonstration.build_simulated_world()
    [robot] = world.get_semantic_annotations_by_type(demonstration.used_robot)
    robot.drive.origin = HomogeneousTransformationMatrix.from_xyz_rpy(
        x=2.0, y=1.0, yaw=0.5, reference_frame=world.root
    )
    replay = CameraRecordingReplay(node=rclpy_node, world=world, robot=robot)
    replay.start()
    placement = replay.recorded_camera_transform(
        mount=RecordedCameraMount.RECORDED_VIEW,
        recording=recording_of_the_camera_on_the_base.folder,
    )
    world_frame = replay.tf_publisher.frame_names.assign(world.root)
    replay.stop()

    assert placement.child_frame_id == RecordedFrame.CAMERA
    assert placement.header.frame_id == world_frame
    assert TransformToSemDTConverter.convert(
        placement.transform, world
    ).to_np() == pytest.approx(
        (
            robot.root.global_transform
            @ recording_of_the_camera_on_the_base.base_T_camera
        ).to_np(),
        abs=1e-6,
    )


@requires_hsr
def test_a_recording_without_the_robots_frames_cannot_be_seen_as_recorded(
    rclpy_node, recording_stamped_with_optical_frame
):
    """
    A recording whose tf does not connect the camera to the base cannot be played as
    recorded.
    """
    demonstration = RecordedGuestGuidingDemonstration(
        guest_recordings=[
            GuestRecordings(
                door=recording_stamped_with_optical_frame,
                sofa=recording_stamped_with_optical_frame,
            )
        ]
    )
    world = demonstration.build_simulated_world()
    [robot] = world.get_semantic_annotations_by_type(demonstration.used_robot)
    replay = CameraRecordingReplay(node=rclpy_node, world=world, robot=robot)

    with pytest.raises(RecordedCameraNotOnBase):
        replay.recorded_base_T_camera(recording=recording_stamped_with_optical_frame)
