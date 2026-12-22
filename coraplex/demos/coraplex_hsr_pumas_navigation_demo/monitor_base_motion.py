"""
Watches the base of the real HSR while ``real_demo.py`` drives it, and reports how it
arrived at the goal of the demo and turned there.

Start it in its own terminal before ``real_demo.py`` and stop it with Ctrl+C once the
base stands still::

    source ~/ros_clean_env.sh
    $PY monitor_base_motion.py --csv-path before_fix.csv
"""

from __future__ import annotations

import argparse
import csv
import math
import signal
import sys
from dataclasses import dataclass, field, fields
from enum import StrEnum

import rclpy
from geometry_msgs.msg import TransformStamped
from rclpy.duration import Duration
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from rclpy.time import Time
from tf2_ros import Buffer, TransformListener
from typing_extensions import TYPE_CHECKING

from krrood.patterns.called_positionally import called_positionally
from krrood_spatial_math.spatial_types import Pose2D
from real_demo import MapPointDemonstration

if TYPE_CHECKING:
    from types import FrameType

# %% names


class TfFrame(StrEnum):
    """
    The tf frames of the HSR the monitor reads the pose of its base from.
    """

    MAP = "map"
    """
    The frame of the laser map, which the goal is given in.
    """

    ODOMETRY = "odom"
    """
    The frame of the wheel odometry, which does not jump when the localization corrects
    itself.
    """

    BASE = "base_footprint"
    """
    The frame of the base, on the floor.
    """


class SampleColumn(StrEnum):
    """
    The columns of the file the samples of a run are written to.
    """

    SECONDS = "seconds"
    """
    Seconds since the monitor started.
    """

    MAP_X = "map_x"
    """
    Metres along the x-axis of the map frame.
    """

    MAP_Y = "map_y"
    """
    Metres along the y-axis of the map frame.
    """

    MAP_YAW = "map_yaw"
    """
    Radians about the z-axis of the map frame.
    """

    ODOMETRY_X = "odometry_x"
    """
    Metres along the x-axis of the odometry frame.
    """

    ODOMETRY_Y = "odometry_y"
    """
    Metres along the y-axis of the odometry frame.
    """

    ODOMETRY_YAW = "odometry_yaw"
    """
    Radians about the z-axis of the odometry frame.
    """


# %% poses and samples


@dataclass(kw_only=True)
class PlanarPose:
    """
    A pose of the base on the floor.
    """

    x: float
    """
    Metres along the x-axis of its frame.
    """

    y: float
    """
    Metres along the y-axis of its frame.
    """

    yaw: float
    """
    Radians about the z-axis of its frame.
    """

    @classmethod
    def from_transform(cls, *, transform: TransformStamped) -> PlanarPose:
        """
        :return: The pose ``transform`` puts its child frame at, projected on the floor.
        """
        translation = transform.transform.translation
        rotation = transform.transform.rotation
        return cls(
            x=translation.x,
            y=translation.y,
            yaw=math.atan2(
                2 * (rotation.w * rotation.z + rotation.x * rotation.y),
                1 - 2 * (rotation.y * rotation.y + rotation.z * rotation.z),
            ),
        )

    @classmethod
    def from_pose_2d(cls, *, pose: Pose2D) -> PlanarPose:
        """
        :return: The pose ``pose`` describes, in its own reference frame.
        """
        return cls(x=float(pose.x), y=float(pose.y), yaw=float(pose.yaw))

    def position_distance(self, *, other: PlanarPose) -> float:
        """
        :return: The distance between the positions of both poses, in metres.
        """
        return math.hypot(other.x - self.x, other.y - self.y)

    def yaw_difference(self, *, other: PlanarPose) -> float:
        """
        :return: The signed angle from this yaw to the one of ``other``, within
            [-pi, pi].
        """
        return math.atan2(
            math.sin(other.yaw - self.yaw), math.cos(other.yaw - self.yaw)
        )


@dataclass(kw_only=True)
class Sample:
    """
    Where the base stood at one moment.
    """

    seconds: float
    """
    Seconds since the monitor started.
    """

    in_map: PlanarPose
    """
    The pose of the base in the map frame.
    """

    in_odometry: PlanarPose
    """
    The pose of the base in the odometry frame.
    """


@dataclass(kw_only=True)
class Step:
    """
    The motion of the base between two consecutive samples, in the base frame.
    """

    start: Sample
    """
    The sample the step starts at.
    """

    duration: float
    """
    Seconds between both samples.
    """

    forward: float
    """
    Metres driven along the base's x-axis.
    """

    sideways: float
    """
    Metres driven along the base's y-axis.
    """

    turn: float
    """
    Radians turned.
    """

    distance_to_goal: float
    """
    Metres from the goal at the end of the step.
    """

    @property
    def translation(self) -> float:
        """
        :return: Metres driven, in any direction.
        """
        return math.hypot(self.forward, self.sideways)

    @classmethod
    def from_samples(cls, *, start: Sample, end: Sample, goal: PlanarPose) -> Step:
        """
        :return: The motion from ``start`` to ``end``, in the frame of the base at
            ``start``.
        """
        x_offset = end.in_odometry.x - start.in_odometry.x
        y_offset = end.in_odometry.y - start.in_odometry.y
        cos_yaw = math.cos(start.in_odometry.yaw)
        sin_yaw = math.sin(start.in_odometry.yaw)
        return cls(
            start=start,
            duration=end.seconds - start.seconds,
            forward=cos_yaw * x_offset + sin_yaw * y_offset,
            sideways=-sin_yaw * x_offset + cos_yaw * y_offset,
            turn=start.in_odometry.yaw_difference(other=end.in_odometry),
            distance_to_goal=end.in_map.position_distance(other=goal),
        )


# %% the report


@dataclass(kw_only=True)
class MotionThresholds:
    """
    The limits that sort the motion of the base into driving, turning and standing.
    """

    approach_radius: float = 1.0
    """
    Metres from the goal within which the base counts as arriving.
    """

    moving_speed: float = 0.03
    """
    Metres per second above which the base counts as driving.
    """

    turning_speed: float = 0.05
    """
    Radians per second above which the base counts as turning.
    """

    final_turn_radius: float = 0.1
    """
    Metres around the end position within which the last turn of the base counts as its
    final turn.
    """

    odometry_noise: float = 0.0005
    """
    Metres a step has to drive to count as motion, so odometry noise is not summed up.
    """

    reversal_angle: float = math.radians(120)
    """
    Radians the travel direction has to change by between two steps to count as a
    reversal, the back and forth of a wiggling base.
    """


@dataclass(kw_only=True)
class MotionReport:
    """
    How the base arrived at the goal and turned there, from the samples of one run.
    """

    samples: list[Sample]
    """
    The samples of the run, in order.
    """

    goal: PlanarPose
    """
    The goal of the run, in the map frame.
    """

    thresholds: MotionThresholds = field(default_factory=MotionThresholds)
    """
    The limits that sort the motion of the base.
    """

    def to_text(self) -> str:
        """
        :return: The report, one value per line.
        """
        if len(self.samples) < 2:
            return "Fewer than two samples: no transform of the base was received."
        steps = self.motion_steps()
        return "\n".join(
            [
                *self.arrival_lines(steps=steps),
                *self.final_turn_lines(final_turn=self.final_turn(steps=steps)),
                *self.end_lines(),
            ]
        )

    def motion_steps(self) -> list[Step]:
        """
        :return: The motion between every two consecutive samples.
        """
        return [
            Step.from_samples(start=start, end=end, goal=self.goal)
            for start, end in zip(self.samples, self.samples[1:])
            if end.seconds > start.seconds
        ]

    def final_turn(self, *, steps: list[Step]) -> list[Step]:
        """
        :return: The ``steps`` from the first to the last one that turns, among the last
            steps within :attr:`MotionThresholds.final_turn_radius` of the end position.
        """
        end = self.samples[-1].in_odometry
        first_near_end = len(steps)
        while (
            first_near_end > 0
            and steps[first_near_end - 1].start.in_odometry.position_distance(other=end)
            <= self.thresholds.final_turn_radius
        ):
            first_near_end -= 1
        near_end = steps[first_near_end:]
        turning = [
            index
            for index, step in enumerate(near_end)
            if abs(step.turn) > self.thresholds.turning_speed * step.duration
        ]
        if not turning:
            return []
        return near_end[turning[0] : turning[-1] + 1]

    def arrival_lines(self, *, steps: list[Step]) -> list[str]:
        """
        :return: The report on the ``steps`` within
            :attr:`MotionThresholds.approach_radius` of the goal.
        """
        arriving = [
            step
            for step in steps
            if step.distance_to_goal <= self.thresholds.approach_radius
        ]
        driving = [
            step
            for step in arriving
            if step.translation > self.thresholds.moving_speed * step.duration
        ]
        turned_while_driving = math.degrees(sum(abs(step.turn) for step in driving))
        return [
            f"Run: {self.samples[-1].seconds:.1f} s, {len(self.samples)} samples",
            "",
            f"Within {self.thresholds.approach_radius:.1f} m of the goal:",
            f"  turned while driving: {turned_while_driving:.1f} deg",
            f"  driven sideways: {sum(abs(step.sideways) for step in arriving):.3f} m",
        ]

    def final_turn_lines(self, *, final_turn: list[Step]) -> list[str]:
        """
        :return: The report on the steps of ``final_turn``.
        """
        if not final_turn:
            return ["", "No final turn: the base did not turn near its end position."]
        moving = [
            step
            for step in final_turn
            if step.translation > self.thresholds.odometry_noise
        ]
        origin = final_turn[0].start.in_odometry
        farthest = max(
            step.start.in_odometry.position_distance(other=origin)
            for step in final_turn
        )
        turned = math.degrees(sum(abs(step.turn) for step in final_turn))
        return [
            "",
            "Final turn (from its first to its last turning step):",
            f"  duration: {sum(step.duration for step in final_turn):.1f} s",
            f"  turned: {turned:.1f} deg",
            f"  driven while turning: {sum(step.translation for step in moving):.3f} m",
            f"  farthest from where it started: {farthest:.3f} m",
            f"  reversals of the travel direction: {self.count_reversals(steps=moving)}",
        ]

    def end_lines(self) -> list[str]:
        """
        :return: The report on where the base ended.
        """
        end = self.samples[-1].in_map
        yaw_error = math.degrees(end.yaw_difference(other=self.goal))
        return [
            "",
            "At the end:",
            f"  distance to the goal: {end.position_distance(other=self.goal):.3f} m",
            f"  yaw error: {yaw_error:.1f} deg",
        ]

    def count_reversals(self, *, steps: list[Step]) -> int:
        """
        :return: How often the travel direction of consecutive ``steps`` changed by more
            than :attr:`MotionThresholds.reversal_angle`.
        """
        return sum(
            1
            for previous, current in zip(steps, steps[1:])
            if previous.forward * current.forward + previous.sideways * current.sideways
            < math.cos(self.thresholds.reversal_angle)
            * previous.translation
            * current.translation
        )


# %% watching the base


@dataclass(kw_only=True)
class MonitorOptions:
    """
    The options of the monitor, each one a command line option of the same name.
    """

    map_frame: str = TfFrame.MAP.value
    """
    The tf frame the goal is given in.
    """

    odometry_frame: str = TfFrame.ODOMETRY.value
    """
    The tf frame the motion of the base is measured in.
    """

    base_frame: str = TfFrame.BASE.value
    """
    The tf frame of the base.
    """

    samples_per_second: float = 20.0
    """
    How often the pose of the base is sampled.
    """

    csv_path: str = ""
    """
    The file every sample is written to after the run; none if empty.
    """

    @classmethod
    def from_arguments(cls, *, arguments: list[str]) -> MonitorOptions:
        """
        :return: The options given in ``arguments``, as ``--map-frame odom`` for
            :attr:`map_frame`, and the defaults for the others.
        """
        parser = argparse.ArgumentParser(description=__doc__)
        for option in fields(cls):
            parser.add_argument(
                f"--{option.name.replace('_', '-')}",
                type=type(option.default),
                default=option.default,
            )
        return cls(**vars(parser.parse_args(arguments)))


@dataclass(kw_only=True)
class BaseMotionMonitor:
    """
    Samples the pose of the base from tf until it is stopped, and prints its distance to
    the goal meanwhile.
    """

    options: MonitorOptions
    """
    The frames to read and how often.
    """

    goal: PlanarPose
    """
    The goal of the run, in the map frame.
    """

    node_name: str = "base_motion_monitor"
    """
    The name of the ROS node the monitor listens to tf with.
    """

    status_interval: float = 0.5
    """
    Seconds between two printed status lines.
    """

    missing_frame_warning_delay: float = 3.0
    """
    Seconds without a transform of the base after which the missing frames are reported.
    """

    stop_check_interval: float = 0.1
    """
    Seconds between two checks whether the monitor was stopped.
    """

    samples: list[Sample] = field(init=False, default_factory=list)
    """
    The samples taken so far.
    """

    stopped: bool = field(init=False, default=False)
    """
    Whether the monitor was stopped.
    """

    node: Node = field(init=False)
    """
    The ROS node the monitor listens to tf with.
    """

    tf_buffer: Buffer = field(init=False)
    """
    The transforms received from tf.
    """

    tf_listener: TransformListener = field(init=False)
    """
    Fills :attr:`tf_buffer`.
    """

    started: Time = field(init=False)
    """
    When the monitor started.
    """

    last_status_seconds: float = field(init=False, default=-math.inf)
    """
    When the last status line was printed, in seconds since the start.
    """

    warned_about_missing_frames: bool = field(init=False, default=False)
    """
    Whether the missing transforms were already reported.
    """

    def __post_init__(self) -> None:
        """
        Create the ROS node and sample the base on it.
        """
        self.node = rclpy.create_node(self.node_name)
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self.node)
        self.started = self.node.get_clock().now()
        self.node.create_timer(1.0 / self.options.samples_per_second, self.take_sample)

    def watch(self) -> None:
        """
        Take samples until :meth:`stop` is called.
        """
        print(
            f"Watching {self.options.base_frame} in {self.options.map_frame} and "
            f"{self.options.odometry_frame}; Ctrl+C prints the report.",
            flush=True,
        )
        while not self.stopped:
            rclpy.spin_once(self.node, timeout_sec=self.stop_check_interval)

    @called_positionally
    def stop(self, signal_number: int, stack_frame: FrameType | None) -> None:
        """
        Let :meth:`watch` return, as the handler of a signal.
        """
        self.stopped = True

    def take_sample(self) -> None:
        """
        Store the current pose of the base, and print a status line every
        :attr:`status_interval`.
        """
        seconds = (self.node.get_clock().now() - self.started).nanoseconds * 1e-9
        in_map = self.base_pose(frame=self.options.map_frame)
        in_odometry = self.base_pose(frame=self.options.odometry_frame)
        if in_map is None or in_odometry is None:
            self.warn_about_missing_frames(
                seconds=seconds, in_map=in_map, in_odometry=in_odometry
            )
            return
        self.samples.append(
            Sample(seconds=seconds, in_map=in_map, in_odometry=in_odometry)
        )
        if seconds - self.last_status_seconds < self.status_interval:
            return
        self.last_status_seconds = seconds
        yaw_error = math.degrees(in_map.yaw_difference(other=self.goal))
        print(
            f"{seconds:6.1f} s  to goal {in_map.position_distance(other=self.goal):6.3f} m"
            f"  yaw error {yaw_error:6.1f} deg",
            flush=True,
        )

    def base_pose(self, *, frame: str) -> PlanarPose | None:
        """
        :return: The latest pose of the base in ``frame``, or None if tf has none yet.
        """
        if not self.tf_buffer.can_transform(
            frame, self.options.base_frame, Time(), timeout=Duration(seconds=0)
        ):
            return None
        return PlanarPose.from_transform(
            transform=self.tf_buffer.lookup_transform(
                frame, self.options.base_frame, Time()
            )
        )

    def warn_about_missing_frames(
        self,
        *,
        seconds: float,
        in_map: PlanarPose | None,
        in_odometry: PlanarPose | None,
    ) -> None:
        """
        Print once which frames have no transform of the base, after
        :attr:`missing_frame_warning_delay`.
        """
        if (
            self.warned_about_missing_frames
            or seconds < self.missing_frame_warning_delay
        ):
            return
        self.warned_about_missing_frames = True
        missing = [
            frame
            for frame, pose in [
                (self.options.map_frame, in_map),
                (self.options.odometry_frame, in_odometry),
            ]
            if pose is None
        ]
        print(
            f"No transform from {self.options.base_frame} to {', '.join(missing)} yet; "
            "check the frame names with: ros2 run tf2_tools view_frames",
            flush=True,
        )

    def write_csv(self, *, path: str) -> None:
        """
        Write every sample to ``path``, one row each.
        """
        with open(path, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=list(SampleColumn))
            writer.writeheader()
            writer.writerows(
                {
                    SampleColumn.SECONDS: f"{sample.seconds:.3f}",
                    SampleColumn.MAP_X: f"{sample.in_map.x:.4f}",
                    SampleColumn.MAP_Y: f"{sample.in_map.y:.4f}",
                    SampleColumn.MAP_YAW: f"{sample.in_map.yaw:.4f}",
                    SampleColumn.ODOMETRY_X: f"{sample.in_odometry.x:.4f}",
                    SampleColumn.ODOMETRY_Y: f"{sample.in_odometry.y:.4f}",
                    SampleColumn.ODOMETRY_YAW: f"{sample.in_odometry.yaw:.4f}",
                }
                for sample in self.samples
            )


# %% running it


def main() -> None:
    """
    Watch the base until Ctrl+C, then print the report on the run to the goal of
    :class:`real_demo.MapPointDemonstration`.
    """
    options = MonitorOptions.from_arguments(arguments=sys.argv[1:])
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    monitor = BaseMotionMonitor(
        options=options,
        goal=PlanarPose.from_pose_2d(pose=MapPointDemonstration().map_goal),
    )
    signal.signal(signal.SIGINT, monitor.stop)
    monitor.watch()
    print(MotionReport(samples=monitor.samples, goal=monitor.goal).to_text())
    if options.csv_path:
        monitor.write_csv(path=options.csv_path)
        print(f"Samples written to {options.csv_path}")
    rclpy.shutdown()


if __name__ == "__main__":
    main()
