"""
Following the face of the person the robot talks to.

The faces a :class:`~coraplex.perception.FacePerception` reports are kept as one track
per person, and the robot's gaze is moved to the track of the person it talks to only
when it has drifted far enough from where the robot looks.
"""

from __future__ import annotations

# %% imports

from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import timedelta

import numpy as np
import numpy.typing as npt
from cramph.data_types import ObservationStateValue
from cramph.node import EndedByOwner
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix,
    Point3,
)
from semantic_digital_twin.robots.robot_parts import AbstractRobot
from semantic_digital_twin.world import World
from semantic_digital_twin.world_description.world_entity import Body

from coraplex.datastructures.enums import PerceptionSource
from coraplex.perception import (
    FacePerception,
    FaceReport,
    PerceivingNode,
    RoboKudoFacePerception,
    WorldFacePerception,
)

# %% tracks


@dataclass(kw_only=True)
class FaceTrack:
    """
    Where the face of one person was seen last.
    """

    person_name: str
    """
    The name the person introduced themselves with.
    """

    position: npt.NDArray[np.float64]
    """
    The smoothed position of the face in the world frame, in meters.
    """

    last_seen: timedelta
    """
    When the face was seen last.
    """


@dataclass(kw_only=True)
class FaceTracker:
    """
    Keeps one track per identified person and tells where to look to follow one of them.

    A face reported without a name continues the track whose face is closest to it,
    within :attr:`maximum_unidentified_offset`, so a person stays tracked while their
    face is turned too far to be identified.
    """

    world: World
    """
    The world the reported faces and the camera are located in.
    """

    smoothing: float = 0.8
    """
    Weight of a newly reported position against the tracked one, between 0 and 1.
    """

    maximum_unidentified_offset: float = 0.6
    """
    Distance in meters from a tracked face up to which an unidentified face is that
    face.
    """

    track_lifetime: timedelta = field(default=timedelta(seconds=3))
    """
    How long a track is followed after its face was seen last.
    """

    gaze_tolerance: float = np.deg2rad(2.0)
    """
    Angle in radians, seen from the camera, by which the followed face may move away
    from where the robot looks before the robot looks at it again.
    """

    tracks: dict[str, FaceTrack] = field(default_factory=dict)
    """
    The track of every identified person, by name.
    """

    gaze_target: npt.NDArray[np.float64] | None = None
    """
    The position in the world frame the robot was last told to look at, None before.
    """

    def update_tracks(self, *, reports: list[FaceReport], time: timedelta) -> None:
        """
        Move the tracks to the faces reported at the given time.

        :param reports: The faces a perception source reported.
        :param time: When the faces were seen.
        """
        updated_names = set()
        for report in reports:
            position = self.world.transform(
                report.pose, self.world.root
            ).position.to_np()[:3]
            person_name = report.person_name or self._closest_track_name(
                position=position, excluded_names=updated_names
            )
            if person_name is None:
                continue
            track = self.tracks.get(person_name)
            if track is None:
                self.tracks[person_name] = FaceTrack(
                    person_name=person_name, position=position, last_seen=time
                )
            else:
                track.position = (
                    self.smoothing * position + (1 - self.smoothing) * track.position
                )
                track.last_seen = time
            updated_names.add(person_name)

    def _closest_track_name(
        self, *, position: npt.NDArray[np.float64], excluded_names: set[str]
    ) -> str | None:
        """
        :param position: The position of an unidentified face in the world frame.
        :param excluded_names: The persons already seen among the same reports.
        :return: The person whose tracked face is closest to the position, None if none
            is within :attr:`maximum_unidentified_offset`.
        """
        distances = {
            name: float(np.linalg.norm(track.position - position))
            for name, track in self.tracks.items()
            if name not in excluded_names
        }
        closest = min(distances, key=distances.get, default=None)
        if closest is None or distances[closest] > self.maximum_unidentified_offset:
            return None
        return closest

    def next_gaze_target(
        self, *, person_name: str, camera_position: Point3, time: timedelta
    ) -> Point3 | None:
        """
        Decide whether the robot has to look anew to follow the face of a person.

        :param person_name: The person the robot talks to.
        :param camera_position: Where the camera is, in any frame of the world.
        :param time: The current time.
        :return: The point in the world frame to look at, None if the robot keeps
            looking where it does, because it still sees the face or the face is lost.
        """
        track = self.tracks.get(person_name)
        if track is None or time - track.last_seen > self.track_lifetime:
            return None
        camera = self.world.transform(camera_position, self.world.root).to_np()[:3]
        if self.gaze_target is not None:
            looked_direction = self.gaze_target - camera
            face_direction = track.position - camera
            cosine = np.dot(looked_direction, face_direction) / (
                np.linalg.norm(looked_direction) * np.linalg.norm(face_direction)
            )
            if np.arccos(np.clip(cosine, -1.0, 1.0)) <= self.gaze_tolerance:
                return None
        self.gaze_target = track.position.copy()
        return Point3(*self.gaze_target, reference_frame=self.world.root)


# %% following a face inside the motion chart


@dataclass(eq=False, repr=False, kw_only=True)
class FaceTrackingTask(EndedByOwner, PerceivingNode):
    """
    Statechart node that keeps moving :attr:`gaze_target` to the face of the person the
    robot talks to, so a look at the gaze target follows them.

    A source outside this process is asked in a thread, so the control loop never waits.
    It observes True once :attr:`duration` of control-loop time passed, never if None.
    """

    person_name: str
    """
    The name of the person whose face is followed.
    """

    robot: AbstractRobot
    """
    The robot whose camera looks.
    """

    gaze_target: Body
    """
    The body moved to the followed face, attached to the world root by a connection with
    six degrees of freedom.
    """

    duration: timedelta | None = None
    """
    How long the face is followed, None to follow it until the owner ends the node.
    """

    query_period: timedelta = field(default=timedelta(seconds=0.25))
    """
    The least time between asking the perception source twice.
    """

    remembers_face: bool = False
    """
    Whether the perception source is asked to remember the largest face in view as
    :attr:`person_name`, as when the robot meets the person, until it reports a face of
    that name.
    """

    face_remembered: bool = field(init=False, default=False)
    """
    Whether the perception source reported a face of :attr:`person_name` since the node
    started.
    """

    face_perception: FacePerception | None = field(init=False, default=None)
    """
    The source reporting the faces, resolved during :meth:`set_up`.
    """

    tracker: FaceTracker | None = field(init=False, default=None)
    """
    The tracks of the faces seen since the node started, None before it started.
    """

    _reporting: ThreadPoolExecutor | None = field(init=False, default=None, repr=False)
    """
    The thread the perception source is asked in while the node runs.
    """

    _pending_reports: Future | None = field(init=False, default=None, repr=False)
    """
    The answer of the perception source that has been asked last, None while none is
    asked.
    """

    _tick_count: int = field(init=False, default=0, repr=False)
    """
    How many ticks the node ran since it started.
    """

    _next_query_time: timedelta = field(
        init=False, default_factory=timedelta, repr=False
    )
    """
    The time from which on the perception source may be asked again.
    """

    def set_up(self) -> None:
        """
        Choose the face perception of the source the node is answered by.
        """
        super().set_up()
        match self.answered_by:
            case PerceptionSource.WORLD_MODEL:
                self.face_perception = WorldFacePerception(robot=self.robot)
            case PerceptionSource.ROBOKUDO:
                self.face_perception = RoboKudoFacePerception(ros_node=self.ros_node)

    def on_start(self) -> None:
        """
        Start without tracks and with a fresh thread for asking the perception source.
        """
        self.tracker = FaceTracker(world=self.robot._world)
        self._reporting = ThreadPoolExecutor(max_workers=1)
        self._pending_reports = None
        self._tick_count = 0
        self._next_query_time = timedelta()
        self.face_remembered = False

    def on_tick(self) -> ObservationStateValue | None:
        """
        Ask for faces every :attr:`query_period` and look anew once they are reported.

        :return: True once :attr:`duration` passed, otherwise None.
        """
        self._tick_count += 1
        now = timedelta(seconds=self._tick_count * self.context.require_tick_duration())
        if self._pending_reports is None and now >= self._next_query_time:
            self._next_query_time = now + self.query_period
            self._pending_reports = self._reporting.submit(self.ask_for_faces)
            if self.answered_by is PerceptionSource.WORLD_MODEL:
                self._pending_reports.result()
        if self._pending_reports is not None and self._pending_reports.done():
            reports = self._pending_reports.result()
            self.face_remembered = self.face_remembered or any(
                report.person_name == self.person_name for report in reports
            )
            self.tracker.update_tracks(reports=reports, time=now)
            self._pending_reports = None
            self.move_gaze_target(time=now)
        if self.duration is not None and now >= self.duration:
            return ObservationStateValue.TRUE
        return None

    def ask_for_faces(self) -> list[FaceReport]:
        """
        Ask the perception source for the faces in view, and to remember the largest one
        as :attr:`person_name` while :attr:`remembers_face` asks for it and no face of
        that name was reported yet.

        :return: One report per face in view.
        """
        world = self.robot._world
        if self.remembers_face and not self.face_remembered:
            return self.face_perception.remember_face(
                world=world, person_name=self.person_name
            )
        return self.face_perception.report_faces(world=world)

    def move_gaze_target(self, *, time: timedelta) -> None:
        """
        Move :attr:`gaze_target` to the followed face if the robot has to look anew.

        :param time: The current time, counted from the start of the node.
        """
        camera = self.robot.get_default_camera()
        target = self.tracker.next_gaze_target(
            person_name=self.person_name,
            camera_position=camera.root.global_transform.position,
            time=time,
        )
        if target is None:
            return
        world = self.robot._world
        self.gaze_target.parent_connection.origin = (
            HomogeneousTransformationMatrix.from_xyz_rpy(
                *target.to_np()[:3], reference_frame=world.root
            )
        )
        print(
            f"[FACE-DEBUG] t={time.total_seconds():.1f}s gaze target set to "
            f"{target.to_np()[:3].round(2)}, now at "
            f"{world.compute_forward_kinematics_np(world.root, self.gaze_target)[:3, 3].round(2)}, "
            f"robot world id {id(world)}, context world id {id(self.context.world)}, "
            f"gaze target world id {id(self.gaze_target._world)}",
            flush=True,
        )

    def on_end(self) -> None:
        """
        Stop asking the perception source and drop an unanswered question.
        """
        self._reporting.shutdown(wait=False, cancel_futures=True)
        self._pending_reports = None
