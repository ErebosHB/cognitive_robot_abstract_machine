[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.franka_gripper_tasks`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py) (144 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines Franka Panda gripper motion statechart nodes (`FrankaGripperTask`, `GripperMoveTask`, `GripperGraspTask`, `GripperHomingTask`) built on `ActionServerTask` and `franka_msgs.action` (`Move`, `Grasp`, `Homing`). Each concrete task constructs its corresponding Franka action goal, logs driver failure reasons in `result_callback`, and maps gripper `success` to `ObservationStateValue.TRUE` or `FALSE` on tick.

> **Module docstring:** Motion statechart nodes calling the action servers of a Franka gripper driver.

> **Note:** Importing this module needs `franka_msgs`.

## Contents

- **Classes:** [`FrankaGripperTask`](#class-frankagrippertask) (2 methods), [`GripperMoveTask`](#class-grippermovetask) (1 methods), [`GripperGraspTask`](#class-grippergrasptask) (1 methods), [`GripperHomingTask`](#class-gripperhomingtask) (1 methods)

## Classes

### Class `FrankaGripperTask`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L32-L59`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L32-L59) | **Bases:** `ActionServerTask[Action, ActionGoal, ActionResult, ActionFeedback]`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 2 test

Calls an action server of a Franka gripper, whose results report `success` and
`error`.

#### `FrankaGripperTask.result_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L40-L49`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L40-L49) (10 LOC)

```python
def result_callback(self, *, future: Future) -> None
```

**Explanation:** Differs from `ActionServerTask.result_callback` in logging the error a
failed gripper action reports.

**Parameters:**
- `future`: `Future`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.error`, `super().result_callback`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.result_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.result_callback`

#### `FrankaGripperTask.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L51-L59`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L51-L59) (9 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — Whether the gripper reported success, unknown until it reports.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_franka_gripper_tasks.py:145 (test_task_observes_the_success_the_gripper_reports)`

### Class `GripperMoveTask`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L63-L82`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L63-L82) | **Bases:** `FrankaGripperTask[Move, Move.Goal, Move.Result, Move.Feedback]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 6 test

Moves the fingers of a Franka gripper to a width without checking for a grasped
object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type` | `type[Move]` | `field(default=Move, init=False)` |  |
| `width` | `float` | *(required)* | Distance between the fingers to move to, in meters. |
| `speed` | `float` | *(required)* | Speed of the fingers, in meters per second. |

#### `GripperMoveTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L81-L82`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L81-L82) (2 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`):** Build the goal message this node sends to the action server.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `Move.Goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`

### Class `GripperGraspTask`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L86-L130`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L86-L130) | **Bases:** `FrankaGripperTask[Grasp, Grasp.Goal, Grasp.Result, Grasp.Feedback]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 8 test

Closes a Franka gripper on an object and succeeds if the grasped width lies within
the tolerance of `width`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type` | `type[Grasp]` | `field(default=Grasp, init=False)` |  |
| `width` | `float` | *(required)* | Expected width of the grasped object, in meters. |
| `speed` | `float` | *(required)* | Speed of the fingers, in meters per second. |
| `force` | `float` | *(required)* | Grasping force, in newtons. |
| `inner_tolerance` | `float` | *(required)* | Largest accepted amount by which the grasped width falls below `width`, in meters. |
| `outer_tolerance` | `float` | *(required)* | Largest accepted amount by which the grasped width exceeds `width`, in meters. |

#### `GripperGraspTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L122-L130`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L122-L130) (9 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`):** Build the goal message this node sends to the action server.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `Grasp.Goal`, `GraspEpsilon`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`

### Class `GripperHomingTask`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L134-L144`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L134-L144) | **Bases:** `FrankaGripperTask[Homing, Homing.Goal, Homing.Result, Homing.Feedback]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 4 test

Homes a Franka gripper, which calibrates its maximum width.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type` | `type[Homing]` | `field(default=Homing, init=False)` |  |

#### `GripperHomingTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:L143-L144`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py#L143-L144) (2 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`):** Build the goal message this node sends to the action server.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `Homing.Goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`
