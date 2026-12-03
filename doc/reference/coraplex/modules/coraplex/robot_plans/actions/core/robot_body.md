[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.robot_body`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py) (246 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements robot-internal articulation actions: `MoveTorsoAction`, `SetGripperAction`, `MoveFingersToWidthAction`, `ParkArmsAction`, `FollowToolCenterPointPathAction`, and `MoveManipulatorAction`. These actions wrap GiskardPy joint, gripper, and Cartesian goals—including width-based pinching with optional squeeze and finger-stall tolerance (`MoveFingersToWidthAction`), multi-arm static `PARK` joint positioning with optional `JointVelocityLimit` (`ParkArmsAction`), waypoint sequences with base stabilization (`FollowToolCenterPointPathAction`), and single-pose TCP motion with `GoalBindingPolicy.Bind_on_start` and optional end-effector collision allowance (`MoveManipulatorAction`).

> **Module docstring:** Actions that move the robot's own body: its torso, grippers, fingers and arms.

## Contents

- **Classes:** [`MoveTorsoAction`](#class-movetorsoaction) (1 methods), [`SetGripperAction`](#class-setgripperaction) (1 methods), [`MoveFingersToWidthAction`](#class-movefingerstowidthaction) (1 methods), [`ParkArmsAction`](#class-parkarmsaction) (2 methods), [`FollowToolCenterPointPathAction`](#class-followtoolcenterpointpathaction) (2 methods), [`MoveManipulatorAction`](#class-movemanipulatoraction) (2 methods)

## Classes

### Class `MoveTorsoAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L56-L63`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L56-L63) | **Bases:** `SequentialAction`, `HasTorsoStateParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 18 prod, 50 test

Move the torso of the robot up and down.

#### `MoveTorsoAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L61-L63`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L61-L63) (3 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `JointPositionList`, `self.robot.get_torso().get_joint_state_by_type`, `self.robot.get_torso`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `SetGripperAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L67-L75`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L67-L75) | **Bases:** `OperatesGripper`, `GoalAction`, `HasGripperConfigurationParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 19 prod, 45 test

Moves a gripper to the given configuration.

#### `SetGripperAction.create_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L72-L75`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L72-L75) (4 LOC)

```python
def create_goal(self) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartNode` — A new node reaching the goal of this action. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self.gripper_goal_type.create_gripper_goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.GoalAction.create_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.GoalAction.create_goal`

### Class `MoveFingersToWidthAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L79-L125`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L79-L125) | **Bases:** `GoalAction`, `HasTwoFingerGripperParameter`, `HasWidthParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 25 test

Closes a two-finger gripper until its fingertips stand a given distance apart,
rather than driving it to a gripper state of its own.

Closing a gripper all the way onto an object that is not centred between the
fingers wedges it sideways instead of holding it, so an object held by contact alone
is better met at its own width. Giskard is given the distance between the fingertips
as the goal and finds the joint positions that realise it.

> **Note:** This only means anything where something pushes back, see
    `coraplex.robot_plans.plan_transformations.CloseFingersToObjectWidth`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `squeeze` | `float` | `0.0` | How far past that width each fingertip is sent, in metres, so the fingers press into an object rather than merely touching it. The object stops them short of that, so fingers squeezing it count as done once they stopped approaching it.  Keep it small, since it is commanded penetration into a body that does not yield. |
| `threshold` | `float` | `0.0005` | How close, in metres, the fingertips have to come to the goal for the action to count as done: well under a squeeze, so the squeeze is not lost to the tolerance. |

#### `MoveFingersToWidthAction.create_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L110-L125`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L110-L125) (16 LOC)

```python
def create_goal(self) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartNode` — A new node reaching the goal of this action. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `MoveGripper`, `max`, `WidthBeyondGripperOpening`
- Raises: `WidthBeyondGripperOpening` (If `width` is wider than the gripper opens.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.GoalAction.create_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.GoalAction.create_goal`

### Class `ParkArmsAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L129-L163`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L129-L163) | **Bases:** `ParallelAction`, `HasMaxJointVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Park the arms of the robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arms` | `list[Arm]` | *(required)* | The arms that should be parked. |

#### `ParkArmsAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L139-L150`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L139-L150) (12 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `JointVelocityLimit`, `list`, `JointPositionList`, `self.park_joint_state`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `ParkArmsAction.park_joint_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L152-L163`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L152-L163) (12 LOC)

```python
def park_joint_state(self) -> JointState
```

**Explanation:** Implementation defined in source.

**Returns:** `JointState` — The joint state that puts every arm this action parks into its park position.

**Implementation Details:**
- Key calls: `JointState`, `arm.get_joint_state_by_type`, `connections.extend`, `target_values.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:140 (ParkArmsAction.create_steps)`

### Class `FollowToolCenterPointPathAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L167-L210`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L167-L210) | **Bases:** `MovesToolCenterPoint`, `ParallelAction`, `HasArmParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 9 test

Represents an action to move a robotic arm's TCP (Tool Center Point) along a path of
poses.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_locations` | `PoseTrajectory` | *(required)* | Path poses for the TCP motion. |
| `position_threshold` | `float` | `CartesianPose.position_threshold` | Distance threshold in meters within which the tool center point passes a waypoint. |
| `orientation_threshold` | `float` | `CartesianPose.orientation_threshold` | Rotation threshold in rad within which the tool center point passes a waypoint. |

#### `FollowToolCenterPointPathAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L190-L196`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L190-L196) (7 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self.keep_base_still`, `Sequence`, `self._waypoint_goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `FollowToolCenterPointPathAction._waypoint_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L198-L210`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L198-L210) (13 LOC)

```python
def _waypoint_goal(self, *, target: Pose) -> CartesianPose
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `target`: `Pose` — The waypoint the tool center point passes through.

**Returns:** `CartesianPose` — The task reaching that waypoint.

**Implementation Details:**
- Key calls: `CartesianPose`, `KinematicChain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:193 (FollowToolCenterPointPathAction.create_steps)`

### Class `MoveManipulatorAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L214-L246`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L214-L246) | **Bases:** `MovesToolCenterPoint`, `GoalAction`, `HasArmParameter`, `HasGoalPoseParameter`, `HasAllowGripperCollisionParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 18 test

Move the end effector of `arm` to `goal_pose`.

#### `MoveManipulatorAction.create_temporary_collision_rules`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L225-L232`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L225-L232) (8 LOC)

```python
def create_temporary_collision_rules(self) -> list[CollisionRule]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CollisionRule]` — An allowance for the end effector of `arm` to touch its surroundings if `allow_gripper_collision`, none otherwise.

**Implementation Details:**
- Key calls: `AllowCollisionForEndEffector`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.Action.create_temporary_collision_rules`

#### `MoveManipulatorAction.create_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:L234-L246`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/robot_body.py#L234-L246) (13 LOC)

```python
def create_goal(self) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartNode` — A new node reaching the goal of this action. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self.keep_base_still`, `goal.add_node`, `CartesianPose`, `KinematicChain`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.GoalAction.create_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.GoalAction.create_goal`
