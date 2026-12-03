[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.overwrite_state_monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py) (143 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines state-overwriting statechart nodes (`SetSeedConfiguration` and `SetOdometry`, implementing `MobileBasePoseGoal`) used primarily in simulation/standalone workflows to teleport joint configurations or base `OmniDrive` odometry poses upon `on_start` while immediately observing `True`.

> **Module docstring:** Nodes that overwrite the state of the world, such as the seed configuration or the
odometry of a mobile base.

## Contents

- **Classes:** [`SetSeedConfiguration`](#class-setseedconfiguration) (2 methods), [`SetOdometry`](#class-setodometry) (5 methods)

## Classes

### Class `SetSeedConfiguration`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L29-L50`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L29-L50) | **Bases:** `MotionStatechartNode`, `SucceedsOnObservingTrue` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 19 test

Overwrite the configuration of the world to allow starting the planning from a
different state.

CAUTION! don't use this to overwrite the robot's state outside standalone mode!

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `seed_configuration` | `JointState` | *(required)* |  |

#### `SetSeedConfiguration.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L42-L47`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L42-L47) (6 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Applying the configuration is what this node is for and it cannot fail, so it
counts as succeeded from the moment it runs.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `SetSeedConfiguration.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L49-L50`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L49-L50) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.seed_configuration.apply_to`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_start`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:709 (TestCartesianPositionTrajectory.test_cartesian_position_trajectory_spiral_pr2)`

### Class `SetOdometry`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L54-L143`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L54-L143) | **Bases:** `MotionStatechartNode`, `SucceedsOnObservingTrue`, `MobileBasePoseGoal` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 25 test

Sets the odometry of the robot to the given pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `base_pose` | `HomogeneousTransformationMatrix` | *(required)* | The pose of the robot base. |
| `odom_connection` | `OmniDrive \| None` | `None` | The odometry connection to use.  If it is None and there is only one drive in the world, it will be used. |
| `_odom_joints` | `tuple[type[Connection], ...]` | `field(default=(OmniDrive,), init=False)` | The kinds of drive searched for when `odom_connection` is None. |

#### `SetOdometry.moving_base_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L77-L88`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L77-L88) (12 LOC)

```python
@classmethod
def moving_base_of(cls, *, robot: AbstractRobot, goal_pose: Pose, threshold: float) -> Self
```

**Explanation:** Factory classmethod implementing `MobileBasePoseGoal.moving_base_of` for `SetOdometry`: returns a `SetOdometry` node targeting `goal_pose.homogeneous_matrix` on `robot.root.parent_connection` (ignoring `threshold` since odometry assignment teleports instantaneously).

**Contract (Docstring):** Differs from `MobileBasePoseGoal.moving_base_of` in setting the odometry
of the drive attaching `robot` to its parent, which puts the base exactly at
`goal_pose` at once, so `threshold` is ignored.

**Parameters:**
- `robot`: `AbstractRobot` — The robot whose base is put at `goal_pose`.
- `goal_pose`: `Pose` — Where the root of `robot` should end up.
- `threshold`: `float` — How far the base may be from `goal_pose`, in meters and in radians, to count as arrived.

**Returns:** `Self` — A new node putting the base of `robot` at `goal_pose`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.MobileBasePoseGoal.moving_base_of`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:87 (NavigateAction.create_goal)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:193 (PathPlanningNavigateAction.create_steps)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:82 (test_a_drive_goal_cannot_move_a_robot_without_a_mobile_base)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:95 (test_setting_the_odometry_writes_the_connection_above_the_robot)`

#### `SetOdometry.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L90-L92`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L90-L92) (3 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Mutates state: `self.odom_connection`
- Key calls: `NodeArtifacts`, `sm.Scalar.const_true`, `self._current_odom_connection`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `SetOdometry.compute_world_access`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L94-L107`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L94-L107) (14 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldAccess` — What `cramph.node.StatechartNode.compute_world_access` returns, with the degrees of freedom of the drive it sets moved.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compute_world_access().union_with`, `super().compute_world_access`, `super`, `WorldAccess`, `frozenset`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.MotionStatechartNode.compute_world_access, cramph.node.StatechartNode.compute_world_access) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.compute_world_access`, `cramph.node.StatechartNode.compute_world_access`
- Test references: `test/coraplex_test/test_plan/test_world_access.py:78 (test_setting_the_odometry_moves_the_degrees_of_freedom_of_the_drive)`, `test/coraplex_test/test_plan/test_world_access.py:90 (test_holding_the_base_holds_and_does_not_move_its_degrees_of_freedom)`, `test/coraplex_test/test_plan/test_world_access.py:103 (test_a_goal_bound_relative_to_the_robot_reads_where_the_base_stands)`, `test/coraplex_test/test_plan/test_world_access.py:118 (test_moving_a_branch_reattaches_its_root)`

#### `SetOdometry._current_odom_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L109-L133`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L109-L133) (25 LOC)

```python
def _current_odom_connection(self) -> OmniDrive
```

**Explanation:** Resolves the live `OmniDrive` connection to overwrite: if `self.odom_connection` was explicitly passed, re-fetches `self.odom_connection.child.parent_connection` in case reparenting replaced the connection object; otherwise looks up all `_odom_joints` in the world and raises `UnexpectedWorldEntityCountError` unless exactly one exists.

**Contract (Docstring):** The drive that moves the body this node sets the odometry of, as the world holds
it now.

A drive given at construction time is re-read from its child body, because a
world model change between then and now (re-parenting the body onto a carrier,
say) replaces the connection object while keeping the body.

**Returns:** `OmniDrive` — The drive to write the odometry into.

**Implementation Details:**
- Key calls: `len`, `UnexpectedWorldEntityCountError`, `self.context.world.get_connections_by_type`
- Raises: `UnexpectedWorldEntityCountError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:91 (SetOdometry.build_artifacts)`

#### `SetOdometry.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:L135-L143`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py#L135-L143) (9 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `self.context.world.compute_forward_kinematics_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_start`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:1052 (TurnToAGoalSetOnStart.on_start)`
