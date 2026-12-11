"""
Tests for replaying recordings of the HSR's head camera to the perception.
"""

from __future__ import annotations

import threading
import time
from datetime import timedelta
from pathlib import Path

import numpy as np
import pytest

from coraplex.camera_recordings import (
    CameraRecordingReplay,
    RecordedCameraMount,
    RecordedFrame,
    RecordedTopic,
    RecordingLoop,
)
from coraplex.guest_guiding_recordings import (
    GuestRecordings,
    RecordedGuestGuidingDemonstration,
)
from krrood_spatial_math.spatial_types import HomogeneousTransformationMatrix

from .test_guest_guiding import requires_hsr

# %% a recording


@pytest.fixture
def recording_stamped_with_optical_frame(tmp_path: Path) -> Path:
    """
    :return: The folder of a short recording whose color images are stamped with the
        optical frame of the head camera, as older recordings are.
    """
    import rosbag2_py
    from rclpy.serialization import serialize_message
    from sensor_msgs.msg import CompressedImage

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


# %% replaying it


def test_replayed_images_are_stamped_with_the_frame_robokudo_looks_up(
    rclpy_node, recording_stamped_with_optical_frame
):
    """
    Whatever frame a recording's images were stamped with, they are published with the
    camera frame RoboKudo takes the camera pose from.
    """
    from sensor_msgs.msg import CompressedImage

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
