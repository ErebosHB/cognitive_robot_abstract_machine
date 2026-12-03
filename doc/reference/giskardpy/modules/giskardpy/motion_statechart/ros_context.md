[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.ros_context`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros_context.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/ros_context.py) (77 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `RosContextExtension` (`ContextExtension`) and `RosNodeAccess` (`ExecutorExtension`) to expose a ROS 2 `Node` and a topic-keyed, type-checked cache of reusable `rclpy.action.ActionClient` instances to ROS-enabled motion statechart nodes.

## Contents

- **Classes:** [`RosContextExtension`](#class-roscontextextension) (1 methods), [`RosNodeAccess`](#class-rosnodeaccess) (1 methods)

## Classes

### Class `RosContextExtension`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros_context.py:L20-L61`](../../../../../../giskardpy/src/giskardpy/motion_statechart/ros_context.py#L20-L61) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 3 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node` | `Node` | *(required)* |  |
| `_action_clients` | `dict[str, ActionClient]` | `field(default_factory=dict, init=False, repr=False)` | Action clients keyed by action topic.  Reused across every task that targets the same topic instead of constructing (and waiting on) a new client per task build.  Safe to share between multiple tasks that are active at the same time: each `send_goal_async`/`get_result_async` call returns its own future tracking that specific goal, and callers (`giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask`) keep their own goal message and result on the task instance, not on the client. No state on the client itself is mutated per-goal. |

#### `RosContextExtension.get_or_create_action_client`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros_context.py:L38-L61`](../../../../../../giskardpy/src/giskardpy/motion_statechart/ros_context.py#L38-L61) (24 LOC)

```python
def get_or_create_action_client(self, *, message_type: type, action_topic: str) -> ActionClient
```

**Explanation:** Returns the cached action client for `action_topic`, creating and caching one
the first time it is requested.

**Parameters:**
- `message_type`: `type` — the action message type to construct the client with.
- `action_topic`: `str` — the action server topic, used as the cache key.

**Returns:** `ActionClient` — the (possibly newly created) action client for this topic.

**Implementation Details:**
- Key calls: `ActionClient`, `ActionClientTypeMismatchError`, `self._action_clients.get`
- Raises: `ActionClientTypeMismatchError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:189 (ActionServerTask.set_up)`

### Class `RosNodeAccess`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros_context.py:L65-L77`](../../../../../../giskardpy/src/giskardpy/motion_statechart/ros_context.py#L65-L77) | **Bases:** `ExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 17 test

Gives the nodes of the executed statecharts access to a ROS2 node through a
`RosContextExtension`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ros_node` | `Node` | *(required)* | The ROS2 node the statechart nodes communicate through. |

#### `RosNodeAccess.extend_context`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros_context.py:L76-L77`](../../../../../../giskardpy/src/giskardpy/motion_statechart/ros_context.py#L76-L77) (2 LOC)

```python
def extend_context(self, *, context: StatechartContext) -> None
```

**Explanation (Inherited from `cramph.executor.ExecutorExtension.extend_context`):** Called once when the executor is created, before a `StatechartExecutor`
lets its pacer read the tick duration of `context`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `context`: `StatechartContext` — The context handed to every node of the executed statecharts.

**Returns:** `None`

**Implementation Details:**
- Key calls: `context.ensure_extension`, `RosContextExtension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.extend_context) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `cramph.executor.ExecutorExtension.extend_context`
- Test references: `test/giskardpy_test/motion_control_context.py:36 (create_context_with_motion_control)`, `test/giskardpy_test/test_ros2_stuff/test_node_json_round_trips.py:219 (sending_context)`
