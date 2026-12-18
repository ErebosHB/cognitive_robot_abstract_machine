"""
What a camera of the simulated robot sees, shown in a window with the seats and the people
the world-model perception finds in view marked on it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import timedelta
from enum import Enum, StrEnum
from queue import SimpleQueue
from threading import Event, Thread

import cv2
import numpy as np
from scipy.spatial.transform import Rotation
from typing_extensions import TYPE_CHECKING

from coraplex.perception import WorldSeatPerception
from semantic_digital_twin.adapters.multi_sim import MujocoCamera, SimulatedPerception
from semantic_digital_twin.datastructures.camera_model import PinholeCameraModel
from semantic_digital_twin.reasoning.robot_predicates import VisibleTo
from semantic_digital_twin.robots.hsrb import HSRB, HSRBHeadRGBDCamera
from semantic_digital_twin.semantic_annotations.semantic_annotations import Human
from semantic_digital_twin.world_description.geometry import CoordinateBounds

if TYPE_CHECKING:
    from rclpy.node import Node

    from physics_simulators.mujoco_simulator import RGBDFrame
    from semantic_digital_twin.adapters.multi_sim import MujocoSim
    from semantic_digital_twin.datastructures.camera_model import FieldOfViewCameraModel
    from semantic_digital_twin.robots.robot_parts import AbstractRobot, Camera
    from semantic_digital_twin.world import World
    from semantic_digital_twin.world_description.shape_collection import (
        ShapeCollection,
    )

# %% marks


class MarkColor(Enum):
    """
    The colors a mark is drawn in, as blue, green and red from 0 to 255.
    """

    FREE_SEAT = (60, 200, 60)
    """
    A seat place nobody sits on.
    """

    OCCUPIED_SEAT = (60, 60, 220)
    """
    A seat place somebody sits on.
    """

    PERSON = (255, 170, 30)
    """
    A person the camera sees.
    """


class MarkLabel(StrEnum):
    """
    The text written above a mark, with format fields for what it names.
    """

    FREE_SEAT = "{seat}: free"
    """
    A seat place nobody sits on.
    """

    OCCUPIED_SEAT = "{seat}: taken"
    """
    A seat place somebody sits on.
    """

    PERSON = "person {name}"
    """
    A person the camera sees.
    """


@dataclass(kw_only=True)
class ImageMark:
    """
    A box in the world to outline on a camera image, with a label.
    """

    world_bounds: CoordinateBounds
    """
    The lowest and highest corner of the box, in the frame of the root of the world.
    """

    label: str
    """
    The text written above the outline.
    """

    color: MarkColor
    """
    The color of the outline and of the label.
    """

    @classmethod
    def from_shapes(
        cls, *, shapes: ShapeCollection, world: World, label: str, color: MarkColor
    ) -> ImageMark:
        """
        :param shapes: The shapes the box encloses.
        :param world: The world the shapes are in.
        :param label: The text written above the outline.
        :param color: The color of the outline and of the label.
        :return: A mark around the box enclosing ``shapes``.
        """
        return cls(
            world_bounds=shapes.as_bounding_box_collection_in_frame(world.root)
            .bounding_box()
            .to_array_bounds(),
            label=label,
            color=color,
        )

    def corners(self) -> np.ndarray:
        """
        :return: The eight corners of the box, one per row, in the frame of the root of
            the world.
        """
        lower, upper = self.world_bounds.lower, self.world_bounds.upper
        return np.array(
            [
                [x, y, z]
                for x in (lower[0], upper[0])
                for y in (lower[1], upper[1])
                for z in (lower[2], upper[2])
            ]
        )


# %% the window


@dataclass(kw_only=True)
class ImageWindow:
    """
    A window showing the latest image it was given. It keeps answering the desktop
    between images, so the desktop never offers to force quit it, until it is closed.

    .. note:: Every OpenCV window call runs in the one thread of the window.
    """

    title: str
    """
    The title of the window.
    """

    event_interval: timedelta = timedelta(milliseconds=50)
    """
    How often the window handles what the desktop sends it.
    """

    images: SimpleQueue[np.ndarray] = field(init=False, default_factory=SimpleQueue)
    """
    The images given and not shown yet, in order.
    """

    closing: Event = field(init=False, default_factory=Event)
    """
    Set once the window is to close.
    """

    thread: Thread | None = field(init=False, default=None)
    """
    The thread that shows the images and handles the window, None before the first.
    """

    def show(self, *, image: np.ndarray) -> None:
        """
        Show ``image`` in the window, opening it with the first image.

        :param image: The image, in BGR.
        """
        self.images.put(image)
        if self.thread is not None:
            return
        self.thread = Thread(target=self.keep_open, name=self.title, daemon=True)
        self.thread.start()

    def close(self) -> None:
        """
        Close the window and wait for its thread to end; does nothing if it never opened.
        """
        if self.thread is None:
            return
        self.closing.set()
        self.thread.join()
        self.thread = None
        self.closing.clear()

    def keep_open(self) -> None:
        """
        Show every image given, the latest last, and handle the window's events every
        :attr:`event_interval`, until :meth:`close` is called. Then close the window.
        """
        interval_in_milliseconds = round(self.event_interval.total_seconds() * 1000)
        while not self.closing.is_set():
            while not self.images.empty():
                cv2.imshow(self.title, self.images.get())
            cv2.waitKey(interval_in_milliseconds)
        cv2.destroyWindow(self.title)
        cv2.waitKey(1)


# %% camera images


@dataclass(kw_only=True)
class CameraImage:
    """
    One image a camera took, with where the camera was and how it projects.
    """

    frame: RGBDFrame
    """
    The image and the pose of the camera's optical frame when it was taken.
    """

    camera_model: PinholeCameraModel
    """
    How the camera projects points onto the image.
    """

    nearest_depth: float = 0.05
    """
    How far in front of the camera, in meters, a corner must lie to be outlined.
    """

    line_thickness: int = 2
    """
    How thick the outlines are drawn, in pixels.
    """

    font_scale: float = 0.6
    """
    How large the labels are written, relative to the font's base size.
    """

    def pixels_of(self, *, world_points: np.ndarray) -> np.ndarray | None:
        """
        :param world_points: Points, one per row, in the frame of the root of the world.
        :return: The pixel each point projects to, one per row, or ``None`` if any point
            is less than :attr:`nearest_depth` in front of the camera.
        """
        world_R_camera = Rotation.from_quat(
            self.frame.camera_quaternion, scalar_first=True
        ).as_matrix()
        camera_points = (world_points - self.frame.camera_position) @ world_R_camera
        depths = camera_points[:, 2]
        if np.any(depths < self.nearest_depth):
            return None
        principal_point = self.camera_model.principal_point
        return np.column_stack(
            [
                self.camera_model.focal_length_x * camera_points[:, 0] / depths
                + principal_point.x,
                self.camera_model.focal_length_y * camera_points[:, 1] / depths
                + principal_point.y,
            ]
        )

    def annotated(self, *, marks: list[ImageMark]) -> np.ndarray:
        """
        :param marks: The boxes to outline.
        :return: The image in blue, green and red, with every mark in front of the
            camera outlined by the rectangle around its projected corners and labelled.
        """
        image = cv2.cvtColor(self.frame.color, cv2.COLOR_RGB2BGR)
        for mark in marks:
            pixels = self.pixels_of(world_points=mark.corners())
            if pixels is None:
                continue
            left, top = np.floor(pixels.min(axis=0)).astype(int)
            right, bottom = np.ceil(pixels.max(axis=0)).astype(int)
            cv2.rectangle(
                image,
                (left, top),
                (right, bottom),
                mark.color.value,
                self.line_thickness,
            )
            cv2.putText(
                image,
                mark.label,
                (left, max(top - self.line_thickness * 3, 0)),
                cv2.FONT_HERSHEY_SIMPLEX,
                self.font_scale,
                mark.color.value,
                self.line_thickness,
            )
        return image


# %% the view


@dataclass(kw_only=True)
class SimulatedCameraView(SimulatedPerception):
    """
    Shows what a camera of the simulated robot sees in a window, every time a frame is
    captured, with the :meth:`seat_marks` and the :meth:`person_marks` outlined. It
    talks to no ROS node.
    """

    robot_type: type[AbstractRobot] = HSRB
    """
    The robot whose camera is shown.
    """

    camera_type: type[Camera[FieldOfViewCameraModel]] = HSRBHeadRGBDCamera
    """
    The camera of the robot whose images are shown.
    """

    window: ImageWindow = field(
        default_factory=lambda: ImageWindow(title="What the robot sees")
    )
    """
    The window the images are shown in.
    """

    simulation: MujocoSim | None = field(init=False, default=None)
    """
    The running simulation the camera renders in, None before perceiving started.
    """

    def mount_cameras(self, *, world: World) -> None:
        MujocoCamera.mount(camera=self.camera(world=world))

    def start_perceiving(self, *, simulation: MujocoSim, ros_node: Node) -> None:
        MujocoCamera.unmount(camera=self.camera(world=simulation.world))
        self.simulation = simulation

    def capture_frame(self) -> None:
        world = self.simulation.world
        image = self.take_image(world=world)
        marks = self.seat_marks(world=world) + self.person_marks(world=world)
        self.window.show(image=image.annotated(marks=marks))

    def stop_perceiving(self) -> None:
        self.window.close()
        self.simulation = None

    def camera(self, *, world: World) -> Camera[FieldOfViewCameraModel]:
        """
        :param world: The world holding the robot.
        :return: The camera of :attr:`camera_type` in ``world``.
        """
        [camera] = world.get_semantic_annotations_by_type(self.camera_type)
        return camera

    def take_image(self, *, world: World) -> CameraImage:
        """
        :param world: The world of the running simulation.
        :return: What the camera sees now.
        """
        camera = self.camera(world=world)
        resolution = camera.resolution
        frame = self.simulation.simulator.capture_rgbd(
            camera_name=camera.root.name.name,
            height=resolution.height,
            width=resolution.width,
        ).result
        return CameraImage(
            frame=frame,
            camera_model=PinholeCameraModel.from_field_of_view(
                resolution=resolution, field_of_view=camera.field_of_view
            ),
        )

    def seat_marks(self, *, world: World) -> list[ImageMark]:
        """
        :param world: The world of the running simulation.
        :return: A mark for every seat place :class:`WorldSeatPerception` reports in
            view, telling whether somebody sits on it.
        """
        [robot] = world.get_semantic_annotations_by_type(self.robot_type)
        return [
            ImageMark.from_shapes(
                shapes=report.seat_place.area,
                world=world,
                label=(
                    MarkLabel.OCCUPIED_SEAT if report.occupied else MarkLabel.FREE_SEAT
                ).format(seat=report.seat_place.name.name),
                color=(
                    MarkColor.OCCUPIED_SEAT if report.occupied else MarkColor.FREE_SEAT
                ),
            )
            for report in WorldSeatPerception().report_seats(robot)
            if report.seat_place is not None
        ]

    def person_marks(self, *, world: World) -> list[ImageMark]:
        """
        :param world: The world of the running simulation.
        :return: A mark for every person the camera sees.
        """
        camera = self.camera(world=world)
        return [
            ImageMark.from_shapes(
                shapes=person.root.collision,
                world=world,
                label=MarkLabel.PERSON.format(name=person.root.name.name),
                color=MarkColor.PERSON,
            )
            for person in world.get_semantic_annotations_by_type(Human)
            if VisibleTo(entity=person.root, camera=camera)()
        ]
