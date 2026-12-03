[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.joint_tasks`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py) (139 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements direct joint-space tasks: `JointPositionList` (a `ConvergingTask` driving a `JointState` mapping to limit-clamped positions using shortest angular distance for unlimited revolute joints and reporting max-norm error) and `JointVelocityLimit` (a high-weight `Task` capping per-joint speeds via velocity inequality constraints).

> **Module docstring:** Tasks that act on joints directly: moving them to goal positions and limiting their
velocity.

## Contents

- **Classes:** [`JointPositionList`](#class-jointpositionlist) (2 methods), [`JointVelocityLimit`](#class-jointvelocitylimit) (1 methods)

## Classes

### Class `JointPositionList`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:L28-L88`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py#L28-L88) | **Bases:** `ConvergingTask`, `HasGoalStateParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 15 prod, 50 test

Moves the robot to a given joint position.

Its error is the largest joint position error, in rad or m.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cruise_velocity` | `float` | `2.0` | How fast the joints approach the goal, in rad/s or m/s; not strictly enforced.  A joint never moves faster than its velocity limit. |

#### `JointPositionList.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:L44-L79`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py#L44-L79) (36 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Validates `goal_state` is non-empty (raising `EmptyGoalStateError` otherwise), clamps each target to joint position limits via `apply_limits_to_target`, computes shortest angular distance for unlimited revolute joints (or linear difference otherwise), adds one equality constraint per joint scaled by `min(dof_vel_limit, VelocityScale.JOINT)`, and sets `artifacts.error` to the infinity-norm (`sm.max`) of absolute errors.

**Contract (Docstring):** Build one equality constraint per joint of the goal state.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the largest absolute joint position error, so the task succeeds only once every joint is within the threshold.

**Implementation Details:**
- Key calls: `sm.max`, `sm.Vector`, `self.goal_state.items`, `self.apply_limits_to_target`, `isinstance`, `connection.dof.has_position_limits`, `sm.shortest_angular_distance`, `artifacts.constraints.add_equality_constraint`, `str`, `min` (+5 more)
- Raises: `EmptyGoalStateError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `JointPositionList.apply_limits_to_target`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:L81-L88`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py#L81-L88) (8 LOC)

```python
def apply_limits_to_target(self, *, target: float, connection: ActiveConnection1DOF) -> sm.Scalar
```

**Explanation:** Checks whether `connection.dof.limits.lower.position` is defined and, if so, clamps `target` into `[lower.position, upper.position]` via `sm.limit`, preventing unreachable targets from generating persistent residual error.

**Parameters:**
- `target`: `float`
- `connection`: `ActiveConnection1DOF`

**Returns:** `sm.Scalar`

**Implementation Details:**
- Key calls: `sm.limit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:59 (JointPositionList.build_artifacts)`

### Class `JointVelocityLimit`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:L92-L139`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py#L92-L139) | **Bases:** `Task`, `HasMaxJointVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 17 test

Limits the velocity of a set of joints to a maximum value.

Unlike a cruise velocity, which sets how fast a goal is approached, the limit holds
whatever moves the joints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connections` | `list[ActiveConnection1DOF]` | *(required)* | The joints whose velocity is constrained. |
| `max_joint_velocity` | `float` | `0.1` | Never None, as capping the joints is what this task is for. |
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Optimization weight determining how strongly the velocity limit is enforced.  A velocity limit is a physical constraint like a joint limit, so it is weighted above collision avoidance, unlike goal tasks such as `JointPositionList`. |

#### `JointVelocityLimit.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:L118-L139`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py#L118-L139) (22 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — Artifacts keeping the velocity of every connection within `max_joint_velocity`, and observing whether all of them are.

**Implementation Details:**
- Key calls: `sm.logic_all`, `sm.abs`, `sm.Vector`, `artifacts.constraints.add_velocity_constraint`, `str`, `velocities.append`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
