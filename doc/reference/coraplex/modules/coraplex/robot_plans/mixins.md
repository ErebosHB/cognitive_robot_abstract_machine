[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.robot_plans.mixins`

- **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py) (707 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 28 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Provides reusable `ParameterMixin` dataclasses for action inputs, velocity/threshold tuning knobs, and shared behavioural mixins across all `coraplex` actions (deliberately omitting `from __future__ import annotations` so inherited field types remain live type objects for introspection and ORM/EQL). In addition to parameter mixins (`HasArmParameter`, `HasGraspCandidateParameter`, `HasPlanarGoalPoseParameter`, cruise/finger velocity mixins, etc.), it defines `GraspPoseSequence` and five core behavioural mixins: `HasGraspApproach` (ray-to-AABB pre-grasp/retreat geometry), `MovesToolCenterPoint` (constructing `CartesianPose` goals with optional `keep_base_still`), `OperatesGripper`, `ReattachesBranches` (inserting `MoveBranch` world-model reattachments), and `HasVariablePoses` (runtime-bound symbolic pose variables).

> **Module docstring:** Reusable parameters for actions: the inputs an action is given and the knobs that tune
how it carries them out, and the behaviour several actions share.

> **Note:** This module does not use `from __future__ import annotations`, so the
    fields an action inherits from it carry their types as type objects rather than as
    strings that would have to be resolved against the action's own module.

## Contents

- **Classes:** [`HasArmParameter`](#class-hasarmparameter) (0 methods), [`HasCameraParameter`](#class-hascameraparameter) (1 methods), [`HasGraspCandidateParameter`](#class-hasgraspcandidateparameter) (0 methods), [`HasGraspableParameter`](#class-hasgraspableparameter) (0 methods), [`HasToolParameter`](#class-hastoolparameter) (0 methods), [`HasPlanarGoalPoseParameter`](#class-hasplanargoalposeparameter) (0 methods), [`HasLookTargetParameter`](#class-haslooktargetparameter) (0 methods), [`HasGripperConfigurationParameter`](#class-hasgripperconfigurationparameter) (0 methods), [`HasTorsoStateParameter`](#class-hastorsostateparameter) (0 methods), [`HasAllowGripperCollisionParameter`](#class-hasallowgrippercollisionparameter) (0 methods), [`HasGraspDetectionThresholdParameter`](#class-hasgraspdetectionthresholdparameter) (0 methods), [`HasPreApproachCruiseLinearVelocityParameter`](#class-haspreapproachcruiselinearvelocityparameter) (0 methods), [`HasFinalApproachCruiseLinearVelocityParameter`](#class-hasfinalapproachcruiselinearvelocityparameter) (0 methods), [`HasMaxGraspClosingVelocityParameter`](#class-hasmaxgraspclosingvelocityparameter) (0 methods), [`HasLiftCruiseLinearVelocityParameter`](#class-hasliftcruiselinearvelocityparameter) (0 methods), [`HasObjectFrictionParameter`](#class-hasobjectfrictionparameter) (0 methods), [`HasPlacingCruiseLinearVelocityParameter`](#class-hasplacingcruiselinearvelocityparameter) (0 methods), [`HasTransportCruiseLinearVelocityParameter`](#class-hastransportcruiselinearvelocityparameter) (0 methods), [`HasMaxReleaseOpeningVelocityParameter`](#class-hasmaxreleaseopeningvelocityparameter) (0 methods), [`HasRetractCruiseLinearVelocityParameter`](#class-hasretractcruiselinearvelocityparameter) (0 methods), [`HasApproachClearanceParameter`](#class-hasapproachclearanceparameter) (0 methods), [`HasRetreatDistanceParameter`](#class-hasretreatdistanceparameter) (0 methods), [`GraspPoseSequence`](#class-graspposesequence) (1 methods), [`HasGraspApproach`](#class-hasgraspapproach) (5 methods), [`MovesToolCenterPoint`](#class-movestoolcenterpoint) (1 methods), [`OperatesGripper`](#class-operatesgripper) (0 methods), [`ReattachesBranches`](#class-reattachesbranches) (1 methods), [`HasVariablePoses`](#class-hasvariableposes) (4 methods)

## Classes

### Class `HasArmParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L60-L68`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L60-L68) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 16 prod, 5 test

Mixin for actions that operate one of the robot's arms.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arm` | `Arm` | *(required)* | The arm the action uses. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCameraParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L72-L90`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L72-L90) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that point a camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera` | `Camera \| None` | `None` | The camera the action points; `None` stands for the robot's default camera, see `pointed_camera`. |

#### `HasCameraParameter.pointed_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L83-L90`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L83-L90) (8 LOC)

```python
def pointed_camera(self, *, robot: AbstractRobot) -> Camera
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `robot`: `AbstractRobot` — The robot carrying the camera.

**Returns:** `Camera` — `camera`, or the default camera of `robot` if none was given.

**Implementation Details:**
- Key calls: `robot.get_default_camera`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:102 (LookAtAction.create_steps)`

### Class `HasGraspCandidateParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L94-L106`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L94-L106) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 3 test

Mixin for actions that close a gripper on something. The grasp names the object it
is on, so that is not asked for separately.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasp_candidate` | `GraspCandidate` | *(required)* | The grasp to take hold by.  One of the object's own `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_candidates`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGraspableParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L110-L119`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L110-L119) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that act on an object a gripper holds or is to hold, without
being given the grasp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graspable` | `IsGraspable` | *(required)* | The object acted on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasToolParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L123-L131`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L123-L131) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that manipulate an object with a held tool.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tool` | `Tool` | *(required)* | The tool the action uses. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPlanarGoalPoseParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L138-L147`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L138-L147) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 3 test

Mixin for actions that drive the robot's base to a spot on the floor.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `planar_goal_pose` | `Pose2D` | *(required)* | Where the robot's base ends up on the floor, and which way the robot faces, given as the heading of the pose. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasLookTargetParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L151-L159`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L151-L159) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Mixin for actions that orient the robot toward a pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `look_target` | `Pose` | *(required)* | The pose the action orients the robot toward. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGripperConfigurationParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L166-L174`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L166-L174) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 2 test

Mixin for actions that bring a gripper into a configuration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gripper_configuration` | `GripperConfiguration` | *(required)* | The configuration the gripper is to reach. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTorsoStateParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L178-L186`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L178-L186) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that set the torso to a defined state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `torso_state` | `TorsoState` | *(required)* | The torso state the action sets. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasAllowGripperCollisionParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L190-L198`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L190-L198) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that may permit the gripper to collide with the environment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `allow_gripper_collision` | `bool` | `False` | Whether the gripper is allowed to touch its surroundings during the action. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGraspDetectionThresholdParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L205-L216`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L205-L216) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 4 prod, 0 test

Mixin for actions that check whether an object is held between the gripper's
fingers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasp_detection_threshold` | `float` | `0.9` | Minimum fraction of sampled rays between the gripper's fingers that must hit the target object for it to count as grasped/held (see `semantic_digital_twin.reasoning.robot_predicates.is_body_gripped`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPreApproachCruiseLinearVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L223-L233`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L223-L233) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 4 prod, 0 test

Mixin for actions that move the gripper to a pre-grasp pose before a grasp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pre_approach_cruise_linear_velocity` | `float \| None` | `None` | Speed (in m/s) of the tool center point approaching the pre-pose, set as the cruise velocity of its pose goal. `None` keeps the default of `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasFinalApproachCruiseLinearVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L237-L247`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L237-L247) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 4 prod, 0 test

Mixin for actions that move the gripper from a pre-grasp pose onto a grasp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `final_approach_cruise_linear_velocity` | `float \| None` | `None` | Speed (in m/s) of the tool center point on the final approach onto the target pose, set as the cruise velocity of its pose goal. `None` keeps the default of `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasMaxGraspClosingVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L251-L262`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L251-L262) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Mixin for actions that close the fingers onto an object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_grasp_closing_velocity` | `float \| None` | `None` | Maximum finger joint velocity (in m/s) used while closing onto the object, enforced via `giskardpy.motion_statechart.tasks.joint_tasks.JointVelocityLimit`. `None` leaves the speed unconstrained. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasLiftCruiseLinearVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L266-L276`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L266-L276) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Mixin for actions that lift a grasped object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lift_cruise_linear_velocity` | `float \| None` | `None` | Speed (in m/s) of the tool center point lifting the object clear of the table after grasping, set as the cruise velocity of its pose goal. `None` keeps the default of `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasObjectFrictionParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L280-L292`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L280-L292) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Mixin for actions that take hold of an object whose friction may be set for them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_friction` | `float \| None` | `None` | Sliding friction coefficient to apply to the target object's geom before this pick, overriding the world's default. Not consumed by this action itself -- applying it is the caller's responsibility (see `physics_simulators.mujoco_simulator.MujocoSimulator.set_geom_friction`); recorded here for persistence. `None` leaves the friction untouched. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPlacingCruiseLinearVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L296-L306`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L296-L306) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 2 test

Mixin for actions that lower a held object onto where it is put down.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `placing_cruise_linear_velocity` | `float \| None` | `None` | Speed (in m/s) of the tool center point on the final descent onto the target location, set as the cruise velocity of its pose goal. `None` keeps the default of `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTransportCruiseLinearVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L310-L321`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L310-L321) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that carry a held object above where it is put down.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transport_cruise_linear_velocity` | `float \| None` | `None` | Speed (in m/s) of the tool center point carrying the held object above the target location, before the final descent, set as the cruise velocity of its pose goal. `None` keeps the default of `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasMaxReleaseOpeningVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L325-L336`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L325-L336) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that open the gripper to let go of an object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_release_opening_velocity` | `float \| None` | `None` | Maximum finger joint velocity (in m/s) used while opening the gripper to release the object, enforced via `giskardpy.motion_statechart.tasks.joint_tasks.JointVelocityLimit`. `None` leaves the speed unconstrained. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasRetractCruiseLinearVelocityParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L340-L350`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L340-L350) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Mixin for actions that withdraw the gripper from an object they let go of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `retract_cruise_linear_velocity` | `float \| None` | `None` | Speed (in m/s) of the tool center point retracting away from the placed object, set as the cruise velocity of its pose goal. `None` keeps the default of `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasApproachClearanceParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L357-L365`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L357-L365) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 5 prod, 2 test

Mixin for actions that stop the gripper short of an object before moving onto it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `approach_clearance` | `float` | `0.1` | The gap in meters between the object and the gripper at the pre-grasp pose. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasRetreatDistanceParameter`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L369-L377`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L369-L377) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 2 test

Mixin for actions that raise the gripper once it leaves a grasp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `retreat_distance` | `float` | `0.1` | How far in meters the gripper rises when it leaves a grasp or a placed object. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspPoseSequence`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L381-L406`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L381-L406) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

The tool frame goals that approach a grasp, reach it and withdraw from it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pre_grasp` | `Pose` | *(required)* | Where the gripper waits before it moves onto the grasp, clear of the object. |
| `grasp` | `Pose` | *(required)* | The tool frame goal at the grasp itself. |
| `retreat` | `Pose` | *(required)* | Where the gripper rises to when it leaves the grasp. |

#### `GraspPoseSequence.poses`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L402-L406`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L402-L406) (5 LOC)

```python
@property
def poses(self) -> list[Pose]
```

**Explanation:** Read-only property returning `[self.pre_grasp, self.grasp, self.retreat]`.

**Returns:** `list[Pose]` — `pre_grasp`, `grasp` and `retreat`, in this order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/placing.py:137 (PlaceAction.variable_poses)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:171 (PlaceAction.on_start)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:402 (test_move_tcp_follows_sine_waypoints)`

### Class `HasGraspApproach`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L413-L548`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L413-L548) | **Bases:** `Action`, `HasApproachClearanceParameter`, `HasRetreatDistanceParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 11 prod, 5 test

An action that turns a grasp frame (x-axis along the approach, see
`semantic_digital_twin.grasping.grasp_candidates.GraspCandidate`) into the
tool frame goals that approach it, reach it and withdraw from it.

#### `HasGraspApproach.grasp_pose_sequence`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L422-L448`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L422-L448) (27 LOC)

```python
def grasp_pose_sequence(self, *, reference_T_grasp: Pose, end_effector: EndEffector, grasp_candidate: GraspCandidate | None=None) -> GraspPoseSequence
```

**Explanation:** Computes a `GraspPoseSequence` (`pre_grasp`, `grasp`, `retreat`) in the tool frame for reaching and withdrawing from `reference_T_grasp` with `end_effector`. It maps `reference_T_grasp` to `tool_goal` via `end_effector.tool_frame_goal_for_grasp`, computes `pre_grasp` retracted along the grasp's `-x` approach axis by `_approach_distance(grasp_candidate)` (bounding-box exit distance plus `approach_clearance`), and computes `retreat` lifted vertically along `world.root`'s `+z` axis by `self.retreat_distance` while preserving `tool_goal`'s orientation.

**Parameters:**
- `reference_T_grasp`: `Pose` — The grasp frame to reach; for a release, where the object is to be put.
- `end_effector`: `EndEffector` — The end effector that is to reach it.
- `grasp_candidate`: `GraspCandidate | None` = `None` — The grasp whose object the pre-grasp pose has to stay outside of; `None` keeps only `approach_clearance`.

**Returns:** `GraspPoseSequence` — The tool frame goals around the grasp.

**Implementation Details:**
- Key calls: `GraspPoseSequence`, `self.pre_grasp_pose`, `self._approach_distance`, `self._retreat_pose`, `end_effector.tool_frame_goal_for_grasp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 11)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:88 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:194 (PickUpAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:276 (GraspingAction.closing_step)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:166 (PlaceAction.on_start)`, `coraplex/src/coraplex/robot_plans/plan_transformations.py:133 (DetectBeforeGrasp.nodes_to_insert)`
- Test references: `test/coraplex_test/test_approach_sequence.py:126 (test_pre_grasp_pose_clears_the_body_it_grasps)`, `test/coraplex_test/test_approach_sequence.py:150 (test_pre_grasp_pose_of_a_surface_grasp_only_adds_the_clearance)`, `test/coraplex_test/test_approach_sequence.py:235 (test_grasp_pose_is_the_middle_of_the_sequence)`, `test/coraplex_test/test_approach_sequence.py:262 (test_retreat_pose_rises_along_the_world_z_axis)`, `test/coraplex_test/test_approach_sequence.py:289 (test_retreat_pose_keeps_the_grasp_orientation)` (+6 more)

#### `HasGraspApproach.pre_grasp_pose`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L451-L466`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L451-L466) (16 LOC)

```python
@staticmethod
def pre_grasp_pose(*, reference_T_grasp: Pose, end_effector: EndEffector, distance: float) -> Pose
```

**Explanation:** The goal back along the direction the gripper approaches a grasp from, aimed at
the point the fingers meet as the grasp itself is.

**Parameters:**
- `reference_T_grasp`: `Pose` — The grasp frame, whose x-axis is the approach.
- `end_effector`: `EndEffector` — The end effector that reaches it.
- `distance`: `float` — How far back along the approach direction, in meters.

**Returns:** `Pose` — The tool frame goal, in `reference_T_grasp`'s frame.

**Implementation Details:**
- Key calls: `end_effector.tool_frame_goal_for_grasp`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:457 (GarmiCleanUpDemonstration.build_statechart)`, `coraplex/src/coraplex/robot_plans/actions/core/container.py:125 (MovesContainerByItsHandle.back_off_pose)`, `coraplex/src/coraplex/robot_plans/mixins.py:439 (HasGraspApproach.grasp_pose_sequence)`

#### `HasGraspApproach._approach_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L468-L487`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L468-L487) (20 LOC)

```python
def _approach_distance(self, *, grasp_candidate: GraspCandidate | None) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `grasp_candidate`: `GraspCandidate | None` — The grasp on the object, or `None` when there is no object.

**Returns:** `float` — The distance in meters from the grasp back to the pre-grasp pose: the distance to the object's bounding box along the approach, plus `approach_clearance`.

**Implementation Details:**
- Key calls: `self.distance_to_boundary`, `grasp_candidate.graspable.root.has_collision`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:442 (HasGraspApproach.grasp_pose_sequence)`
- Test references: `test/coraplex_test/test_approach_sequence.py:177 (test_a_body_without_collision_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:199 (test_a_grasp_outside_the_body_is_approached_from_the_clearance_alone)`, `test/coraplex_test/test_approach_sequence.py:221 (test_a_diagonal_approach_leaves_the_body_through_its_nearest_face)`, `test/coraplex_test/test_approach_sequence.py:347 (_assert_the_gripper_approaches_along_the_grasp)`, `test/coraplex_test/test_approach_sequence.py:434 (test_the_approach_travels_the_distance_it_was_given)`

#### `HasGraspApproach.distance_to_boundary`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L490-L525`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L490-L525) (36 LOC)

```python
@staticmethod
def distance_to_boundary(*, body: Body, reference_T_grasp: Pose) -> float
```

**Explanation:** Computes the exact distance in meters a gripper must back up from `reference_T_grasp` along the negative grasp x-axis (`-body_T_grasp[:3, 0]`) before exiting the axis-aligned bounding box of `body` in `body`'s local frame. It transforms `reference_T_grasp` into `body`, evaluates ray-to-slab exit distances for all non-zero direction components across the x, y, and z intervals, and returns `max(min(distances, default=0.0), 0.0)` so grasps already outside the box yield zero.

**Contract (Docstring):** The distance the gripper has to retrace from a grasp before it leaves the
bounding box of `body`.

**Parameters:**
- `body`: `Body` — The body whose bounding box the gripper has to leave.
- `reference_T_grasp`: `Pose` — The grasp frame, whose x-axis is the approach.

**Returns:** `float` — The distance in meters, zero when the grasp already lies outside the box.

**Implementation Details:**
- Key calls: `max`, `min`, `range`, `np.isclose`, `np.array`, `body._world.transform(reference_T_grasp, body).to_np`, `body._world.transform`, `body.collision.as_bounding_box_collection_in_frame(body).bounding_box`, `body.collision.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/container.py:120 (MovesContainerByItsHandle.back_off_pose)`, `coraplex/src/coraplex/robot_plans/mixins.py:482 (HasGraspApproach._approach_distance)`

#### `HasGraspApproach._retreat_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L527-L548`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L527-L548) (22 LOC)

```python
def _retreat_pose(self, *, reference_T_grasp: Pose, tool_goal: Pose) -> Pose
```

**Explanation:** The tool frame goal `retreat_distance` above the grasp along the world's
z-axis (a grasp frame's own z-axis can lie flat).

**Parameters:**
- `reference_T_grasp`: `Pose` — The grasp frame that was reached.
- `tool_goal`: `Pose` — The tool frame goal at the grasp, whose orientation is kept.

**Returns:** `Pose` — The retreat pose, in `reference_T_grasp`'s frame.

**Implementation Details:**
- Key calls: `Pose`, `world.transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:445 (HasGraspApproach.grasp_pose_sequence)`

### Class `MovesToolCenterPoint`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L552-L609`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L552-L609) | **Bases:** `Action`, `HasPositionThresholdParameter`, `HasOrientationThresholdParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 22 prod, 6 test

An action that moves an arm's tool center point.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position_threshold` | `float` | `0.005` | Tighter than that of a pose goal, so an approach does not stop short of a small object. |
| `orientation_threshold` | `float` | `0.02` | Looser than that of a pose goal. |

#### `MovesToolCenterPoint.tool_center_point_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L570-L609`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L570-L609) (40 LOC)

```python
def tool_center_point_goal(self, *, target: Pose, arm: Arm, cruise_linear_velocity: float | None=None, cruise_angular_velocity: float | None=None) -> CartesianPose
```

**Explanation:** Builds a GiskardPy `CartesianPose` goal moving `arm.end_effector.tool_frame` relative to `self.controlled_root` to `target`, applying `self.position_threshold`, `self.orientation_threshold`, and either caller-supplied or `DefaultCruiseVelocity` linear/angular cruise speeds. Before returning the goal, it attaches every node returned by `self.keep_base_still()` as child nodes on the `CartesianPose` composite so non-full-body mobile bases remain anchored while the arm moves.

**Parameters:**
- `target`: `Pose` — Where the tool center point should end up.
- `arm`: `Arm` — The arm whose tool center point is moved.
- `cruise_linear_velocity`: `float | None` = `None` — Speed of the tool center point, in m/s, or `None` for the default of `CartesianPose`.
- `cruise_angular_velocity`: `float | None` = `None` — How fast the tool center point turns, in rad/s, or `None` for the default of `CartesianPose`.

**Returns:** `CartesianPose` — The goal moving the tool center point there, holding the task keeping the base still, see `coraplex.robot_plans.actions.base.Action.keep_base_still`.

**Implementation Details:**
- Key calls: `self.keep_base_still`, `goal.add_node`, `CartesianPose`, `KinematicChain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 3)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:620 (PouringAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:619 (PouringAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/container.py:148 (MovesContainerByItsHandle.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:95 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:110 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:201 (PickUpAction.create_steps)` (+5 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1659 (test_a_pose_of_the_tool_center_point_holds_what_accompanies_it)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1688 (test_a_tool_center_point_goal_approaches_at_the_speed_asked_for)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1718 (test_a_tool_center_point_goal_turns_at_the_speed_asked_for)`

### Class `OperatesGripper`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L613-L625`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L613-L625) | **Bases:** `Action`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 17 prod, 0 test

An action that brings a gripper into a configuration, such as opening or closing
it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gripper_goal_type` | `type[MovesGripperToConfiguration]` | `field(default=MoveFingers, init=False)` | The kind of node bringing the gripper into the configurations this action asks for, as set by the plan transformations configuring the action. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReattachesBranches`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L629-L655`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L629-L655) | **Bases:** `Action`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 10 prod, 0 test

An action that moves a branch of the kinematic structure under a new parent in the
world model, such as an object it picks up or a robot it carries along.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reattaches_in_world_model` | `bool` | `field(default=True, init=False)` | Whether the world model is told that a branch moved under its new parent, rather than contact carrying it there. |

#### `ReattachesBranches.reattach`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L641-L655`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L641-L655) (15 LOC)

```python
def reattach(self, *, branch_root: KinematicStructureEntity, new_parent: KinematicStructureEntity) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `branch_root`: `KinematicStructureEntity` — The root of the branch to move.
- `new_parent`: `KinematicStructureEntity` — The entity the branch is moved under.

**Returns:** `list[StatechartNode]` — The node moving `branch_root` under `new_parent`, none unless this action `reattaches_in_world_model`.

**Implementation Details:**
- Key calls: `MoveBranch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:335 (ElevatorNavigation.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:328 (ElevatorNavigation.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:179 (PickUpAction._grasp_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:126 (PlaceAction.create_steps)`

### Class `HasVariablePoses`

**Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L659-L707`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L659-L707) | **Bases:** `Action`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 2 test

An action with poses whose values are known only once it runs, such as goals that
depend on how an object is held then. The poses are over float variables of the
statechart, which the action sets.

#### `HasVariablePoses.variable_poses`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L668-L671`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L668-L671) (4 LOC)

```python
@property
@abstractmethod
def variable_poses(self) -> list[Pose]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[Pose]` — The poses of this action made by `create_variable_pose`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.robot_plans.actions.core.placing.PlaceAction.variable_poses`
- Intra-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:695 (HasVariablePoses.set_up)`

#### `HasVariablePoses.create_variable_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L673-L687`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L673-L687) (15 LOC)

```python
def create_variable_pose(self, *, name: str, reference_frame: CartesianFrame3D) -> Pose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — Names the variables of the pose, unique among the variable poses of this action.
- `reference_frame`: `CartesianFrame3D` — The frame the pose is in.

**Returns:** `Pose` — A new pose over float variables of its own, which `set_variable_pose` sets.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/placing.py:94 (PlaceAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:91 (PlaceAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:88 (PlaceAction.create_steps)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:1033 (TurnToAGoalSetOnStart.create_steps)`

#### `HasVariablePoses.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L689-L696`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L689-L696) (8 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Differs from `cramph.node.StatechartNode.set_up` in registering the float
variables of `variable_poses`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.context.float_variable_data.register_expression`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `HasVariablePoses.set_variable_pose`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/mixins.py:L698-L707`](../../../../../../coraplex/src/coraplex/robot_plans/mixins.py#L698-L707) (10 LOC)

```python
def set_variable_pose(self, *, variable_pose: Pose, value: Pose) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_pose`: `Pose` — One of `variable_poses`.
- `value`: `Pose` — The pose `variable_pose` takes, in any frame.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`, `reference_T_pose.to_np()[:3, :4].T.flatten`, `reference_T_pose.to_np`, `self.world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/placing.py:172 (PlaceAction.on_start)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:1053 (TurnToAGoalSetOnStart.on_start)`
