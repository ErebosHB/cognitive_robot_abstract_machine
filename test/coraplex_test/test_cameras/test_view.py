"""
Tests for outlining boxes of the world on what a simulated camera sees, and for the
window showing it.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from datetime import timedelta
from threading import Lock

import numpy as np
import pytest

from coraplex.cameras import view as camera_view
from coraplex.cameras.view import CameraImage, ImageMark, ImageWindow, MarkColor
from krrood.patterns.called_positionally import called_positionally
from physics_simulators.mujoco_simulator import RGBDFrame
from semantic_digital_twin.datastructures.camera_model import PinholeCameraModel
from semantic_digital_twin.datastructures.camera_resolution import CameraResolution
from semantic_digital_twin.datastructures.field_of_view import FieldOfView
from semantic_digital_twin.world_description.geometry import CoordinateBounds

# %% fixtures


@pytest.fixture
def camera_model() -> PinholeCameraModel:
    """
    :return: A camera of 640 by 480 pixels and 90 degrees across.
    """
    return PinholeCameraModel.from_field_of_view(
        resolution=CameraResolution(width=640, height=480),
        field_of_view=FieldOfView(
            horizontal_angle=np.pi / 2, vertical_angle=2 * np.arctan(0.75)
        ),
    )


@pytest.fixture
def image(camera_model: PinholeCameraModel) -> CameraImage:
    """
    :return: A black image taken at the origin, the optical axis along the world's z.
    """
    resolution = camera_model.image_resolution
    return CameraImage(
        frame=RGBDFrame(
            color=np.zeros((resolution.height, resolution.width, 3), dtype=np.uint8),
            depth=np.zeros((resolution.height, resolution.width)),
            camera_position=np.zeros(3),
            camera_quaternion=np.array([1.0, 0.0, 0.0, 0.0]),
        ),
        camera_model=camera_model,
    )


def mark_around(*, lower: list[float], upper: list[float]) -> ImageMark:
    """
    :return: A mark around the box from ``lower`` to ``upper``.
    """
    return ImageMark(
        world_bounds=CoordinateBounds(lower=np.array(lower), upper=np.array(upper)),
        label="box",
        color=MarkColor.FREE_SEAT,
    )


# %% projecting


def test_a_point_on_the_optical_axis_projects_to_the_principal_point(
    image: CameraImage, camera_model: PinholeCameraModel
):
    """
    A point straight ahead of the camera lands on the principal point.
    """
    [pixel] = image.pixels_of(world_points=np.array([[0.0, 0.0, 2.0]]))

    principal_point = camera_model.principal_point
    assert pixel == pytest.approx([principal_point.x, principal_point.y])


def test_a_point_to_the_right_projects_by_the_focal_length(
    image: CameraImage, camera_model: PinholeCameraModel
):
    """
    A point half a meter to the right at two meters lands a quarter of the focal length
    right of the principal point.
    """
    [pixel] = image.pixels_of(world_points=np.array([[0.5, 0.0, 2.0]]))

    assert pixel[0] == pytest.approx(
        camera_model.principal_point.x + camera_model.focal_length_x / 4
    )


def test_a_point_behind_the_camera_projects_nowhere(image: CameraImage):
    """
    Points behind the camera have no pixel.
    """
    assert image.pixels_of(world_points=np.array([[0.0, 0.0, -1.0]])) is None


# %% outlining


def test_a_box_has_eight_corners():
    """
    The corners are every combination of the lowest and highest coordinates.
    """
    corners = mark_around(lower=[0.0, 0.0, 0.0], upper=[1.0, 2.0, 3.0]).corners()

    assert sorted(map(tuple, corners)) == sorted(
        (x, y, z) for x in (0.0, 1.0) for y in (0.0, 2.0) for z in (0.0, 3.0)
    )


def test_a_box_in_front_of_the_camera_is_outlined_in_its_color(image: CameraImage):
    """
    The outline of a box in front of the camera passes through the pixel its nearest
    lowest corner projects to.
    """
    mark = mark_around(lower=[-0.5, -0.5, 2.0], upper=[0.5, 0.5, 3.0])
    [left, top] = np.floor(
        image.pixels_of(world_points=np.array([[-0.5, -0.5, 2.0]]))[0]
    ).astype(int)

    annotated = image.annotated(marks=[mark])

    assert tuple(annotated[top, left]) == mark.color.value


def test_a_box_behind_the_camera_is_not_outlined(image: CameraImage):
    """
    A box behind the camera leaves the image as it was.
    """
    annotated = image.annotated(
        marks=[mark_around(lower=[-0.5, -0.5, -3.0], upper=[0.5, 0.5, -2.0])]
    )

    assert not annotated.any()


# %% the window


@dataclass(kw_only=True)
class WindowCallRecording:
    """
    Stands in for the OpenCV window calls and notes each of them, in order, by the name
    of the OpenCV function.
    """

    calls: list[tuple[str, object]] = field(default_factory=list)
    """
    The name of each call and its first argument after the title, in order.
    """

    lock: Lock = field(default_factory=Lock)
    """
    Guards :attr:`calls` against the test reading while the window thread writes.
    """

    @called_positionally
    def show_image(self, title: str, image: np.ndarray) -> None:
        """
        Note that ``image`` was shown, in place of :func:`cv2.imshow`.
        """
        with self.lock:
            self.calls.append(("imshow", image))

    @called_positionally
    def wait_for_key(self, delay: int) -> int:
        """
        Note that the window handled its events for ``delay`` milliseconds, in place of
        :func:`cv2.waitKey`.

        :return: -1, as no key is pressed.
        """
        with self.lock:
            self.calls.append(("waitKey", delay))
        return -1

    @called_positionally
    def destroy_window(self, title: str) -> None:
        """
        Note that the window titled ``title`` was closed, in place of
        :func:`cv2.destroyWindow`.
        """
        with self.lock:
            self.calls.append(("destroyWindow", title))

    def call_names(self) -> list[str]:
        """
        :return: The names of the calls so far, in order.
        """
        with self.lock:
            return [name for name, _ in self.calls]


@pytest.fixture
def window_calls(monkeypatch: pytest.MonkeyPatch) -> WindowCallRecording:
    """
    :return: The recording that the OpenCV window calls of the camera view go to.
    """
    recording = WindowCallRecording()
    monkeypatch.setattr(camera_view.cv2, "imshow", recording.show_image)
    monkeypatch.setattr(camera_view.cv2, "waitKey", recording.wait_for_key)
    monkeypatch.setattr(camera_view.cv2, "destroyWindow", recording.destroy_window)
    return recording


def wait_for_event_handling(*, window_calls: WindowCallRecording, count: int) -> None:
    """
    Wait until the window handled its events ``count`` times.
    """
    while window_calls.call_names().count("waitKey") < count:
        time.sleep(0.001)


def test_the_window_handles_events_between_images(window_calls: WindowCallRecording):
    """
    After showing an image, the window keeps handling its events every interval without
    being given another image, so the desktop sees it answer.
    """
    window = ImageWindow(title="view", event_interval=timedelta(milliseconds=5))
    image = np.zeros((2, 2, 3), dtype=np.uint8)

    window.show(image=image)
    wait_for_event_handling(window_calls=window_calls, count=3)
    window.close()

    [(first_name, shown_image), *later_calls] = window_calls.calls
    assert first_name == "imshow"
    assert shown_image is image
    assert {(name, argument) for name, argument in later_calls[:3]} == {("waitKey", 5)}
    assert later_calls[-2:] == [("destroyWindow", "view"), ("waitKey", 1)]


def test_a_window_never_shown_is_not_closed(window_calls: WindowCallRecording):
    """
    Closing a window that never got an image touches no OpenCV window.
    """
    ImageWindow(title="view").close()

    assert window_calls.calls == []


def test_a_closed_window_opens_again(window_calls: WindowCallRecording):
    """
    An image given after the window was closed opens it again.
    """
    window = ImageWindow(title="view", event_interval=timedelta(milliseconds=5))
    window.show(image=np.zeros((2, 2, 3), dtype=np.uint8))
    window.close()

    window.show(image=np.zeros((2, 2, 3), dtype=np.uint8))
    wait_for_event_handling(window_calls=window_calls, count=3)
    window.close()

    assert window_calls.call_names().count("imshow") == 2
    assert window_calls.call_names().count("destroyWindow") == 2
