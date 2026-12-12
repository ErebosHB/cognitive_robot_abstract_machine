"""
Actions that detect objects around the robot and bring it within reach of a target.
"""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass, field
from datetime import timedelta

from krrood.patterns.classproperty import classproperty
from coraplex.datastructures.enums import (
    DetectionState,
    DetectionTechnique,
    PerceptionSource,
)
from coraplex.face_tracking import FaceTrackingTask
from coraplex.perception import PerceptionQuery, PerceptionTask, SeatPerceptionTask
from cramph.node import NodeArtifacts, StatechartNode
from coraplex.robot_plans.actions.base import (
    Action,
    FollowsMovingTarget,
    ParallelAction,
    SequentialAction,
)
from coraplex.robot_plans.actions.core.exceptions import DetectionTargetMissing
from coraplex.robot_plans.actions.core.navigation import LookAtAction, NavigateAction
from coraplex.robot_plans.actions.core.robot_body import MoveManipulatorAction
from coraplex.robot_plans.mixins import (
    HasArmParameter,
    HasCameraParameter,
    MovesToolCenterPoint,
)
from krrood_spatial_math.spatial_types import (
    HomogeneousTransformationMatrix,
    RotationMatrix,
    Vector3,
    Pose,
    Point3,
    Pose2D,
)
from semantic_digital_twin.datastructures.prefixed_name import PrefixedName
from semantic_digital_twin.world_description.connections import Connection6DoF
from semantic_digital_twin.world_description.geometry import VolumetricBoundingBox
from semantic_digital_twin.world_description.world_entity import (
    Body,
    GravityCompensation,
    SemanticAnnotation,
)
from semantic_digital_twin.semantic_annotations.semantic_annotations import (
    SemanticEnvironmentAnnotation,
)

# %% perceiving


@dataclass(eq=False, repr=False, kw_only=True)
class Perceives(Action, ABC):
    """
    Base class for the actions that ask a perception source what is in the world.
    """

    perception_source: PerceptionSource = field(
        default=PerceptionSource.WORLD_MODEL, init=False
    )
    """
    What answers the perception, as set by the plan transformations configuring the
    action.
    """


@dataclass(eq=False, repr=False, kw_only=True)
class DetectAction(Perceives, SequentialAction, HasCameraParameter):
    """
    Detects an object and writes the pose it is seen at into the world.

    The action fails if no such object is seen.
    """

    technique: DetectionTechnique
    """
    The technique that should be used for detection.
    """

    state: DetectionState | None = None
    """
    The state of the detection, e.g Start Stop for continues perception.
    """

    object_sem_annotation: type[SemanticAnnotation] = None
    """
    The type of the object that should be detected, only considered if technique is
    equal to Type.

    .. note:: Defaults to ``None``; kept as ``Type[...]`` (not ``Optional``) because
        ormatic cannot map ``Optional[Type]`` and would otherwise drop this column.
    """

    detection_box: VolumetricBoundingBox | None = None
    """
    The box in which the object should be detected, None for the box around the robot's
    base that :attr:`default_detection_distance` spans.
    """

    trust_detected_orientation: bool = True
    """
    Whether to trust the perception source's detected orientation.

    When False, only the detected position corrects the object's pose in the world; its
    existing orientation is kept. See
    :attr:`~coraplex.perception.PerceptionQuery.trust_detected_orientation`.
    """

    accept_first_if_multiple: bool = False
    """
    Whether several candidates may be resolved by taking the first one.

    When False, several candidates raise
    :class:`~coraplex.exceptions.UnidentifiedDetections` instead of being chosen between.
    """

    @classproperty
    def default_detection_distance(cls) -> float:
        """
        :return: How far from the robot's base, horizontally in every direction and
            upwards, an object is detected when no :attr:`detection_box` is given.
        """
        return 3.0

    def create_steps(self) -> list[StatechartNode]:
        return [
            PerceptionTask(
                query=self._build_query(),
                answered_by=self.perception_source,
                accept_first_if_multiple=self.accept_first_if_multiple,
            )
        ]

    def _build_query(self) -> PerceptionQuery:
        """
        Build the perception query from this action's parameters.

        :return: The perception query that the detection motion answers.
        :raises DetectionTargetMissing: If neither an object type nor a box is given.
        """
        if not self.object_sem_annotation and self.detection_box is None:
            raise DetectionTargetMissing(self)
        return PerceptionQuery(
            self.object_sem_annotation or SemanticEnvironmentAnnotation,
            (
                self._box_around_robot()
                if self.detection_box is None
                else self.detection_box
            ),
            self.robot,
            self.world,
            trust_detected_orientation=self.trust_detected_orientation,
            camera=self.camera,
        )

    def _box_around_robot(self) -> VolumetricBoundingBox:
        """
        :return: The box reaching :attr:`default_detection_distance` from the robot's
            base horizontally in every direction and upwards from it.
        """
        distance = self.default_detection_distance
        return VolumetricBoundingBox(
            origin=HomogeneousTransformationMatrix(reference_frame=self.robot.root),
            min_x=-distance,
            min_y=-distance,
            min_z=0,
            max_x=distance,
            max_y=distance,
            max_z=distance,
        )


@dataclass(eq=False, repr=False, kw_only=True)
class DetectSeatsAction(Perceives, SequentialAction):
    """
    Looks at each target in turn and updates the seats in view and the people on them
    to the ones perceived there, see :class:`~coraplex.perception.SeatPerceptionTask`.
    """

    look_targets: list[Pose]
    """
    The poses to look at, in the order they are looked at.
    """

    def create_steps(self) -> list[StatechartNode]:
        return [
            step
            for target in self.look_targets
            for step in (
                LookAtAction(look_target=target),
                SeatPerceptionTask(
                    robot=self.robot, answered_by=self.perception_source
                ),
            )
        ]


@dataclass(eq=False, repr=False, kw_only=True)
class FollowFaceAction(
    Perceives, FollowsMovingTarget, ParallelAction, HasCameraParameter
):
    """
    Looks at the face of a person and keeps following it as the person moves, see
    :class:`~coraplex.face_tracking.FaceTrackingTask`.

    The robot points :attr:`camera` at a body of the world, the gaze target, that the
    tracking moves to the face; until the face is seen, the gaze target stays where the camera looked when
    the action started, :attr:`initial_gaze_distance` ahead of it.
    """

    person_name: str
    """
    The name the person introduced themselves with.
    """

    duration: timedelta | None = None
    """
    How long the face is followed, None to follow it until the action is ended from
    outside, such as by a parallel step that ends the conversation.
    """

    initial_gaze_distance: float = 2.0
    """
    Distance in meters ahead of the camera the gaze target is put at when it is created.
    """

    remembers_face: bool = False
    """
    Whether the robot meets the person: the largest face in view is remembered as
    theirs, so it is followed by :attr:`person_name` from then on, see
    :attr:`~coraplex.face_tracking.FaceTrackingTask.remembers_face`.
    """

    def create_steps(self) -> list[StatechartNode]:
        gaze_target = self.gaze_target()
        return [
            FaceTrackingTask(
                person_name=self.person_name,
                robot=self.robot,
                gaze_target=gaze_target,
                duration=self.duration,
                remembers_face=self.remembers_face,
                answered_by=self.perception_source,
            ),
            LookAtAction(
                look_target=Pose(reference_frame=gaze_target),
                camera=self.camera,
                ends_at_target=False,
            ),
        ]

    def build_artifacts(self) -> NodeArtifacts:
        """
        Differs from :meth:`~cramph.composites.Parallel.build_artifacts` in observing
        True once the face was followed for :attr:`duration`, also when the head cannot
        reach the face, such as at a joint limit.
        """
        [face_tracking] = [
            node for node in self.nodes if isinstance(node, FaceTrackingTask)
        ]
        return NodeArtifacts(observation=face_tracking.observes_true)

    def gaze_target(self) -> Body:
        """
        :return: The body the robot looks at to follow the face of :attr:`person_name`,
            added to the world ahead of the camera if it is not in it yet. A physics
            simulation does not let it fall.
        """
        name = PrefixedName(name=f"{self.person_name}_gaze_target")
        existing = self.world.get_bodies_by_name(name)
        if existing:
            return existing[0]
        camera = self.pointed_camera(robot=self.robot)
        world_T_camera = camera.root.global_transform.to_np()
        camera_V_view = camera.viewing_direction.to_np()[:3]
        world_P_target = (
            world_T_camera[:3, 3]
            + world_T_camera[:3, :3] @ camera_V_view * self.initial_gaze_distance
        )
        gaze_target = Body(name=name)
        gaze_target.add_simulator_property(GravityCompensation(fraction=1.0))
        with self.world.modify_world():
            self.world.add_kinematic_structure_entity(gaze_target)
            connection = Connection6DoF.create_with_dofs(
                world=self.world, parent=self.world.root, child=gaze_target
            )
            self.world.add_connection(connection)
        connection.origin = HomogeneousTransformationMatrix.from_xyz_rpy(
            *world_P_target, reference_frame=self.world.root
        )
        return gaze_target


# %% reaching


@dataclass(eq=False, repr=False, kw_only=True)
class MoveToReach(
    MovesToolCenterPoint,
    SequentialAction,
    HasArmParameter,
):
    """
    Let the robot move to a position facing the target and reach with the end effector of
    :attr:`arm`.
    """

    target_pose_offset_robot: Pose2D
    """
    The pose where the robot should stand with regard to the end effector target pose.

    2D since z-axis is not relevant.
    """

    hip_rotation: float
    """
    Additional yaw applied to the orientation facing the target directly.
    """

    reference_T_grasp: Pose
    """
    The grasp frame the end effector is to reach.
    """

    def create_steps(self) -> list[StatechartNode]:
        return [
            NavigateAction(planar_goal_pose=self.standing_pose),
            MoveManipulatorAction(
                goal_pose=self.arm.end_effector.tool_frame_goal_for_grasp(
                    self.reference_T_grasp
                ),
                arm=self.arm,
                allow_gripper_collision=False,
                position_threshold=self.position_threshold,
                orientation_threshold=self.orientation_threshold,
            ),
        ]

    @property
    def standing_pose(self) -> Pose2D:
        """
        Calculates the pose where the robot should stand to reach the target.

        :return: The calculated standing pose on the floor.
        """
        reference_T_target = self.reference_T_grasp.homogeneous_matrix
        target_V_robot = -Vector3(
            x=self.target_pose_offset_robot.x, y=self.target_pose_offset_robot.y
        )
        target_V_robot.scale(1.0)
        world_z = Vector3.Z()
        target_R_robot_pointing_to_target = RotationMatrix.from_vectors(
            x=target_V_robot, z=world_z
        ) @ RotationMatrix.from_rpy(yaw=self.hip_rotation)

        target_T_robot = HomogeneousTransformationMatrix.from_point_rotation_matrix(
            point=Point3(
                x=self.target_pose_offset_robot.x,
                y=self.target_pose_offset_robot.y,
            ),
            rotation_matrix=target_R_robot_pointing_to_target,
            reference_frame=self.reference_T_grasp.reference_frame,
        )
        reference_T_robot = reference_T_target @ target_T_robot
        world_T_robot = self.world.transform(reference_T_robot.pose, self.world.root)
        return Pose2D.from_pose(world_T_robot)
