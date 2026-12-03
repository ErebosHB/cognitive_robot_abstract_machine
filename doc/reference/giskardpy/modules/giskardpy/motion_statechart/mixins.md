[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.mixins`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py) (454 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 34 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Central catalog of `ParameterMixin` dataclasses (`HasKinematicChainParameter`, `HasWeightParameter`, `HasGoalPoseParameter`, `HasGoalPointParameter`, `HasGoalStateParameter`, `HasGoalBindingPolicyParameter`, geometric feature parameters, cruise velocity parameters, and two-finger gripper parameters) enforcing uniform field names, types, defaults, and `HasGoal` tagging across all tasks and monitors.

> **Module docstring:** The parameters motion statechart nodes share, one concept per mixin, so that a parameter
has the same name, type and meaning in every node taking it.

## Contents

- **Classes:** [`HasRootLinkParameter`](#class-hasrootlinkparameter) (0 methods), [`HasTipLinkParameter`](#class-hastiplinkparameter) (0 methods), [`HasKinematicChainParameter`](#class-haskinematicchainparameter) (0 methods), [`HasWeightParameter`](#class-hasweightparameter) (0 methods), [`HasGoalPoseParameter`](#class-hasgoalposeparameter) (0 methods), [`HasGoalPointParameter`](#class-hasgoalpointparameter) (0 methods), [`HasGoalPointsParameter`](#class-hasgoalpointsparameter) (0 methods), [`HasGoalOrientationParameter`](#class-hasgoalorientationparameter) (0 methods), [`HasGoalStateParameter`](#class-hasgoalstateparameter) (0 methods), [`HasGoalBindingPolicyParameter`](#class-hasgoalbindingpolicyparameter) (0 methods), [`HasThresholdParameter`](#class-hasthresholdparameter) (0 methods), [`HasPositionThresholdParameter`](#class-haspositionthresholdparameter) (0 methods), [`HasOrientationThresholdParameter`](#class-hasorientationthresholdparameter) (0 methods), [`HasTipPointParameter`](#class-hastippointparameter) (0 methods), [`HasReferencePointParameter`](#class-hasreferencepointparameter) (0 methods), [`HasTipNormalParameter`](#class-hastipnormalparameter) (0 methods), [`HasReferenceNormalParameter`](#class-hasreferencenormalparameter) (0 methods), [`HasTipVectorParameter`](#class-hastipvectorparameter) (0 methods), [`HasReferenceVectorParameter`](#class-hasreferencevectorparameter) (0 methods), [`HasLowerLimitParameter`](#class-haslowerlimitparameter) (0 methods), [`HasUpperLimitParameter`](#class-hasupperlimitparameter) (0 methods), [`HasLowerAngleParameter`](#class-haslowerangleparameter) (0 methods), [`HasUpperAngleParameter`](#class-hasupperangleparameter) (0 methods), [`HasPointingAxisParameter`](#class-haspointingaxisparameter) (0 methods), [`HasHolePointParameter`](#class-hasholepointparameter) (0 methods), [`HasHoleNormalParameter`](#class-hasholenormalparameter) (0 methods), [`HasCruiseVelocityParameter`](#class-hascruisevelocityparameter) (0 methods), [`HasCruiseLinearVelocityParameter`](#class-hascruiselinearvelocityparameter) (0 methods), [`HasCruiseAngularVelocityParameter`](#class-hascruiseangularvelocityparameter) (0 methods), [`HasMaxJointVelocityParameter`](#class-hasmaxjointvelocityparameter) (0 methods), [`HasTwoFingerGripperParameter`](#class-hastwofingergripperparameter) (0 methods), [`HasWidthParameter`](#class-haswidthparameter) (0 methods), [`HasTolerateFingerStallParameter`](#class-hastoleratefingerstallparameter) (0 methods), [`HasFingerStallMinimumTimeParameter`](#class-hasfingerstallminimumtimeparameter) (0 methods)

## Classes

### Class `HasRootLinkParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L27-L35`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L27-L35) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 0 test

A node acting on a kinematic chain, expressed relative to its root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_link` | `KinematicStructureEntity` | *(required)* | The root of the kinematic chain, which the motion is expressed relative to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTipLinkParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L39-L47`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L39-L47) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 0 test

A node moving the tip of a kinematic chain.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_link` | `KinematicStructureEntity` | *(required)* | The tip of the kinematic chain, which is moved. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasKinematicChainParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L51-L59`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L51-L59) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 28 prod, 3 test

Acts on the tip of a kinematic chain relative to its root.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_chain` | `KinematicChain` | *(required)* | The chain whose tip is moved or measured, relative to its root. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasWeightParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L66-L74`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L66-L74) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 8 prod, 3 test

A node whose constraints compete with those of other nodes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `float` | `DefaultWeights.WEIGHT_BELOW_COLLISION_AVOIDANCE.value` | Priority of the constraints of this node relative to those of other nodes. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGoalPoseParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L81-L89`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L81-L89) | **Bases:** `HasGoal`, `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 11 prod, 8 test

A node bringing something to a pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_pose` | `Pose` | *(required)* | The pose this node brings what it moves to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGoalPointParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L93-L101`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L93-L101) | **Bases:** `HasGoal`, `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 11 prod, 5 test

A node bringing the tip of a kinematic chain to a point, or aiming it at one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_point` | `Point3` | *(required)* | The point the tip is brought to or aimed at. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGoalPointsParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L105-L113`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L105-L113) | **Bases:** `HasGoal`, `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 3 test

A node moving the tip of a kinematic chain along a sequence of points.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_points` | `list[Point3]` | *(required)* | The points the tip passes in order, all in one reference frame, ending at the last. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGoalOrientationParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L117-L125`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L117-L125) | **Bases:** `HasGoal`, `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node turning the tip of a kinematic chain to an orientation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_orientation` | `RotationMatrix` | *(required)* | The orientation the tip is turned to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGoalStateParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L129-L137`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L129-L137) | **Bases:** `HasGoal`, `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 4 test

A node moving joints to positions of their own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_state` | `JointState` | *(required)* | The position each joint is moved to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasGoalBindingPolicyParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L141-L149`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L141-L149) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node whose goal is given relative to a frame that may move.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_binding_policy` | `GoalBindingPolicy` | `GoalBindingPolicy.Bind_on_start` | When the pose of the frame the goal is given in is read. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasThresholdParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L153-L161`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L153-L161) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 22 prod, 7 test

A node that counts its goal as reached once its error is small enough.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.01` | Error at or below which the goal counts as reached, in the node's own units. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPositionThresholdParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L165-L173`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L165-L173) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 7 test

A node that counts a goal position as reached once it is close enough.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position_threshold` | `float` | `0.01` | Distance at or below which the position counts as reached, in meters. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasOrientationThresholdParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L177-L185`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L177-L185) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 5 test

A node that counts a goal orientation as reached once it is close enough.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `orientation_threshold` | `float` | `0.01` | Angle at or below which the orientation counts as reached, in radians. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTipPointParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L192-L200`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L192-L200) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 9 prod, 7 test

A node moving or observing a point fixed on a link.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_point` | `Point3` | *(required)* | The point moved or observed, in the frame of the link it is fixed on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasReferencePointParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L204-L212`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L204-L212) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 9 prod, 7 test

A node measuring a point it moves or observes against another point.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_point` | `Point3` | *(required)* | The point the moved or observed point is measured against. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTipNormalParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L216-L224`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L216-L224) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 8 prod, 5 test

A node turning or observing a plane fixed on a link.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_normal` | `Vector3` | *(required)* | The normal of the plane turned or observed, in the frame of the link it is fixed on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasReferenceNormalParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L228-L236`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L228-L236) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 8 prod, 5 test

A node relating a plane it turns or observes to another plane.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_normal` | `Vector3` | *(required)* | The normal of the plane the turned or observed plane is related to. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTipVectorParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L240-L248`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L240-L248) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node turning or observing a direction fixed on a link.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_vector` | `Vector3` | *(required)* | The direction turned or observed, in the frame of the link it is fixed on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasReferenceVectorParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L252-L260`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L252-L260) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node measuring the angle of a direction it turns or observes to another direction.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reference_vector` | `Vector3` | *(required)* | The direction the angle of the turned or observed direction is measured from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasLowerLimitParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L264-L273`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L264-L273) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 5 test

A node keeping a distance between two points above a bound.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_limit` | `float` | *(required)* | The smallest distance allowed between the two points, in meters, as the node measures it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasUpperLimitParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L277-L286`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L277-L286) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 5 test

A node keeping a distance between two points below a bound.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `upper_limit` | `float` | *(required)* | The largest distance allowed between the two points, in meters, as the node measures it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasLowerAngleParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L290-L298`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L290-L298) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node keeping the angle between two directions above a bound.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_angle` | `float` | *(required)* | The smallest angle allowed between the two directions, in radians. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasUpperAngleParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L302-L310`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L302-L310) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node keeping the angle between two directions below a bound.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `upper_angle` | `float` | *(required)* | The largest angle allowed between the two directions, in radians. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasPointingAxisParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L314-L322`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L314-L322) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 4 test

A node aiming an axis of a link at a point.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pointing_axis` | `Vector3` | *(required)* | The axis aimed at the point, in the frame of the link it is fixed on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasHolePointParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L326-L334`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L326-L334) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node inserting what a gripper holds into a hole.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hole_point` | `Point3` | *(required)* | The center of the opening of the hole. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasHoleNormalParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L338-L346`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L338-L346) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A node inserting what a gripper holds along the axis of a hole.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `hole_normal` | `Vector3` | *(required)* | The axis of the hole, pointing out of its opening. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCruiseVelocityParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L353-L361`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L353-L361) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 20 prod, 7 test

A node that approaches its goal at a set speed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cruise_velocity` | `float` | `DefaultCruiseVelocity.TRANSLATION` | How fast the goal is approached, in the units of the node's error per second. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCruiseLinearVelocityParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L365-L373`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L365-L373) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 5 test

A node that approaches a goal position at a set speed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cruise_linear_velocity` | `float` | `DefaultCruiseVelocity.TRANSLATION` | How fast the goal position is approached, in m/s. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCruiseAngularVelocityParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L377-L385`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L377-L385) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 17 prod, 11 test

A node that approaches a goal orientation at a set speed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cruise_angular_velocity` | `float` | `DefaultCruiseVelocity.ROTATION` | How fast the goal orientation is approached, in rad/s. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasMaxJointVelocityParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L389-L398`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L389-L398) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 4 test

A node that may cap how fast the joints it drives move.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_joint_velocity` | `float \| None` | `None` | The highest speed of each joint allowed, in rad/s or m/s; None leaves the joints capped only by their own limits. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTwoFingerGripperParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L405-L413`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L405-L413) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 4 test

A node moving the fingers of a two-finger gripper.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `two_finger_gripper` | `HasTwoFingers` | *(required)* | The gripper whose fingers move. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasWidthParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L417-L426`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L417-L426) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 4 test

A node bringing the fingertips of a two-finger gripper to a given width.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `float` | *(required)* | How far apart the fingertips' facing surfaces are to stand, in metres; negative where they are to overlap, as a fully closed gripper's may. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasTolerateFingerStallParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L430-L439`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L430-L439) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 5 test

A node closing fingers that may stop short of their goal on an object between them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tolerate_finger_stall` | `bool` | `False` | Whether fingers that have stopped approaching their goal count as done, even short of it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasFingerStallMinimumTimeParameter`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/mixins.py:L443-L454`](../../../../../../giskardpy/src/giskardpy/motion_statechart/mixins.py#L443-L454) | **Bases:** `ParameterMixin` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 5 test

A node telling fingers that stopped short of their goal from fingers still moving.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `finger_stall_minimum_time` | `float \| None` | `None` | How long the fingers must have stopped approaching their goal before a stall counts, in seconds.  None keeps `giskardpy.motion_statechart.monitors.monitors.LocalMinimumReached.minimum_time`. |

*No methods defined directly on this class (pure data/enum/marker class).*
