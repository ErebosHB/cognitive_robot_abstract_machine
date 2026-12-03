[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.ros2_nodes.action_servers`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py) (407 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

Defines `SentGoal`, abstract generic `ActionServerTask`, and `NavigateActionServerTask` (`nav2_msgs/NavigateToPose`) for embedding external ROS 2 action server calls directly into motion statecharts with thread-safe lifecycle synchronization (auto-sending on start/unpause and canceling on pause, end, reset, or cleanup).

> **Module docstring:** Motion statechart tasks that send a goal to a ROS 2 action server and end with its
result.

## Contents

- **Classes:** [`SentGoal`](#class-sentgoal) (3 methods), [`ActionServerTask`](#class-actionservertask) (16 methods), [`NavigateActionServerTask`](#class-navigateactionservertask) (4 methods)

## Classes

### Class `SentGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L56-L123`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L56-L123) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 7 test

One goal an `ActionServerTask` sent to its action server.

Once cancelled, the server's responses to it are no longer passed on, and the server
is asked to cancel it as soon as it accepted it. A goal the server answered can no
longer be cancelled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_handle` | `ClientGoalHandle \| None` | `field(init=False, default=None)` | The client's handle of the goal, None until the server accepted it. |
| `is_cancelled` | `bool` | `field(init=False, default=False)` | Whether the task stopped pursuing the goal before the server answered it. |
| `is_answered` | `bool` | `field(init=False, default=False)` | Whether the server sent the goal's result. |
| `_lock` | `Lock` | `field(init=False, default_factory=Lock, repr=False)` | Orders cancelling, which runs on the ticking thread, against the server's responses, which arrive on the ROS executor's thread. |

#### `SentGoal.cancel`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L86-L96`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L86-L96) (11 LOC)

```python
def cancel(self) -> None
```

**Explanation:** Stops pursuing the goal unless the server already answered it, and asks the
server to cancel it if the server accepted it.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.is_cancelled`
- Key calls: `self.goal_handle.cancel_goal_async`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 7)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:261 (ActionServerTask.cancel_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:534 (test_a_goal_cancelled_before_the_server_accepts_it_is_cancelled_once_accepted)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:548 (test_the_responses_to_a_cancelled_goal_are_not_passed_on)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:567 (test_cancelling_a_goal_twice_sends_one_cancel_request)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:568 (test_cancelling_a_goal_twice_sends_one_cancel_request)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:582 (test_a_goal_whose_result_arrived_is_not_cancelled_on_the_server)` (+2 more)

#### `SentGoal.receive_goal_response`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L98-L113`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L98-L113) (16 LOC)

```python
def receive_goal_response(self, *, goal_handle: ClientGoalHandle, record_response: Callable[[], None]) -> None
```

**Explanation:** Calls `record_response` unless the goal is cancelled.

A goal the server accepted after it was cancelled is cancelled on the server.

**Parameters:**
- `goal_handle`: `ClientGoalHandle`
- `record_response`: `Callable[[], None]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.goal_handle`
- Key calls: `record_response`, `goal_handle.cancel_goal_async`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:283 (ActionServerTask.goal_response_callback)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:537 (test_a_goal_cancelled_before_the_server_accepts_it_is_cancelled_once_accepted)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:550 (test_the_responses_to_a_cancelled_goal_are_not_passed_on)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:565 (test_cancelling_a_goal_twice_sends_one_cancel_request)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:579 (test_a_goal_whose_result_arrived_is_not_cancelled_on_the_server)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:595 (test_a_rejected_goal_is_not_cancelled_on_the_server)`

#### `SentGoal.receive_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L115-L123`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L115-L123) (9 LOC)

```python
def receive_result(self, *, store_result: Callable[[], None]) -> None
```

**Explanation:** Marks the goal as answered and calls `store_result` unless the goal is
cancelled.

**Parameters:**
- `store_result`: `Callable[[], None]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.is_answered`
- Key calls: `store_result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:300 (ActionServerTask.goal_result_callback)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:553 (test_the_responses_to_a_cancelled_goal_are_not_passed_on)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:580 (test_a_goal_whose_result_arrived_is_not_cancelled_on_the_server)`

### Class `ActionServerTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L130-L318`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L130-L318) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `ABC`, `Generic[Action, ActionGoal, ActionResult, ActionFeedback]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 3 test

Abstract base class for tasks that call a ROS2 action server.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_topic` | `str` | `field(kw_only=True)` | Topic name for the action server. |
| `message_type` | `type[Action]` | `field(kw_only=True)` | Fully specified goal message that can be send out. |
| `_action_client` | `ActionClient` | `field(init=False)` | ROS action client, is created in `set_up`. |
| `_action_goal` | `ActionGoal \| None` | `field(init=False, default=None)` | Goal to send to the action server. |
| `_result` | `ActionResult \| None` | `field(init=False, default=None)` | The result of the goal last sent, None until it arrived. |
| `_sent_goal` | `SentGoal \| None` | `field(init=False, default=None)` | The goal last sent to the action server, None before the first one. |

#### `ActionServerTask.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L171-L172`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L171-L172) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (RosContextExtension,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `ActionServerTask.build_action_goal`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L175-L179`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L175-L179) (5 LOC)

```python
@abstractmethod
def build_action_goal(self) -> None
```

**Explanation:** Build the goal message this node sends to the action server.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.franka_gripper_tasks.GripperMoveTask.build_action_goal`, `giskardpy.middleware.ros2.franka_gripper_tasks.GripperGraspTask.build_action_goal`, `giskardpy.middleware.ros2.franka_gripper_tasks.GripperHomingTask.build_action_goal`, `giskardpy.motion_statechart.ros2_nodes.action_servers.NavigateActionServerTask.build_action_goal`, `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkPresetActionServerTask.build_action_goal`, `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkFlexActionServerTask.build_action_goal`, `giskardpy.motion_statechart.ros2_nodes.robotiq.RobotiqGripperActionServerTask.build_action_goal`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:192 (ActionServerTask.set_up)`

#### `ActionServerTask.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L181-L194`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L181-L194) (14 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Creates the action client and the message to send.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._action_client`
- Key calls: `self._action_client.wait_for_server`, `logger.info`, `self.build_action_goal`, `ros_context_extension.get_or_create_action_client`, `self.context.require_extension`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `ActionServerTask.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L196-L201`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L196-L201) (6 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Differs from `StatechartNode.on_start` in calling
`align_goal_with_life_cycle`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.align_goal_with_life_cycle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `ActionServerTask.on_pause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L203-L208`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L203-L208) (6 LOC)

```python
def on_pause(self) -> None
```

**Explanation:** Differs from `StatechartNode.on_pause` in calling
`align_goal_with_life_cycle`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.align_goal_with_life_cycle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_pause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_pause`

#### `ActionServerTask.on_unpause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L210-L215`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L210-L215) (6 LOC)

```python
def on_unpause(self) -> None
```

**Explanation:** Differs from `StatechartNode.on_unpause` in calling
`align_goal_with_life_cycle`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.align_goal_with_life_cycle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_unpause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_unpause`

#### `ActionServerTask.on_end`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L217-L222`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L217-L222) (6 LOC)

```python
def on_end(self) -> None
```

**Explanation:** Differs from `StatechartNode.on_end` in calling
`align_goal_with_life_cycle`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.align_goal_with_life_cycle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_end) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_end`

#### `ActionServerTask.on_reset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L224-L229`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L224-L229) (6 LOC)

```python
def on_reset(self) -> None
```

**Explanation:** Differs from `StatechartNode.on_reset` in calling
`align_goal_with_life_cycle`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.align_goal_with_life_cycle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_reset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_reset`

#### `ActionServerTask.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L231-L236`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L231-L236) (6 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Differs from `StatechartNode.cleanup` in cancelling the goal last sent.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.cancel_goal`, `super().cleanup`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.cleanup`

#### `ActionServerTask.align_goal_with_life_cycle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L238-L254`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L238-L254) (17 LOC)

```python
def align_goal_with_life_cycle(self) -> None
```

**Explanation:** Sends a new goal if this task runs and pursues none, cancels the goal last sent
if it does not run, and forgets that goal once it is reset.

> **Note:** A task that starts paused therefore sends its goal only once it
    continues, and a task paused after its goal was answered keeps the answer.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._sent_goal`
- Key calls: `self.send_goal`, `self.cancel_goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:201 (ActionServerTask.on_start)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:208 (ActionServerTask.on_pause)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:215 (ActionServerTask.on_unpause)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:222 (ActionServerTask.on_end)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:229 (ActionServerTask.on_reset)`

#### `ActionServerTask.cancel_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L256-L261`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L256-L261) (6 LOC)

```python
def cancel_goal(self) -> None
```

**Explanation:** Stops pursuing the goal last sent, see `SentGoal.cancel`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._sent_goal.cancel`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:236 (ActionServerTask.cleanup)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:254 (ActionServerTask.align_goal_with_life_cycle)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:251 (ActionServerTask.align_goal_with_life_cycle)`

#### `ActionServerTask.send_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L263-L274`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L263-L274) (12 LOC)

```python
def send_goal(self) -> None
```

**Explanation:** Sends `_action_goal` to the action server as a new goal, forgetting the
result of the goal sent before.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._result`, `self._sent_goal`
- Key calls: `future.add_done_callback`, `partial`, `self._action_client.send_goal_async`, `SentGoal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.robotiq.RobotiqGripperActionServerTask.send_goal`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:249 (ActionServerTask.align_goal_with_life_cycle)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:134 (RobotiqGripperActionServerTask.send_goal)`

#### `ActionServerTask.goal_response_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L277-L293`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L277-L293) (17 LOC)

```python
@called_positionally
def goal_response_callback(self, future: Future, *, sent_goal: SentGoal) -> None
```

**Explanation:** Handles the server's response to `sent_goal`, and waits for the goal's result
once the server accepted it, unless the goal is cancelled.

**Parameters:**
- `future`: `Future`
- `sent_goal`: `SentGoal`

**Returns:** `None`

**Implementation Details:**
- Key calls: `goal_handle.get_result_async().add_done_callback`, `goal_handle.get_result_async`, `partial`, `sent_goal.receive_goal_response`, `future.result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:273 (ActionServerTask.send_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:611 (test_the_result_of_a_goal_cancelled_before_acceptance_is_not_requested)`

#### `ActionServerTask.goal_result_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L296-L302`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L296-L302) (7 LOC)

```python
@called_positionally
def goal_result_callback(self, future: Future, *, sent_goal: SentGoal) -> None
```

**Explanation:** Handles the result the server sent for `sent_goal`.

**Parameters:**
- `future`: `Future`
- `sent_goal`: `SentGoal`

**Returns:** `None`

**Implementation Details:**
- Key calls: `sent_goal.receive_result`, `partial`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:292 (ActionServerTask.goal_response_callback)`

#### `ActionServerTask.record_goal_response`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L304-L311`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L304-L311) (8 LOC)

```python
def record_goal_response(self, *, accepted: bool) -> None
```

**Explanation:** Records whether the server accepted the goal last sent.

**Parameters:**
- `accepted`: `bool`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.error`, `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.robotiq.RobotiqGripperActionServerTask.record_goal_response`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:286 (ActionServerTask.goal_response_callback)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:141 (RobotiqGripperActionServerTask.record_goal_response)`

#### `ActionServerTask.result_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L313-L318`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L313-L318) (6 LOC)

```python
def result_callback(self, *, future: Future) -> None
```

**Explanation:** Stores the result of the goal last sent.

**Parameters:**
- `future`: `Future`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._result`
- Key calls: `logger.info`, `future.result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.middleware.ros2.franka_gripper_tasks.FrankaGripperTask.result_callback`, `giskardpy.motion_statechart.ros2_nodes.action_servers.NavigateActionServerTask.result_callback`, `giskardpy.motion_statechart.ros2_nodes.robotiq.RobotiqGripperActionServerTask.result_callback`
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/franka_gripper_tasks.py:45 (FrankaGripperTask.result_callback)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:301 (ActionServerTask.goal_result_callback)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:395 (NavigateActionServerTask.result_callback)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:150 (RobotiqGripperActionServerTask.result_callback)`

### Class `NavigateActionServerTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L322-L407`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L322-L407) | **Bases:** `ActionServerTask[NavigateToPose, NavigateToPose.Goal, NavigateToPose.Result, NavigateToPose.Feedback]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 3 test

Node for calling a Navigation2 ROS2 action server to navigate to a given pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `target_pose` | `Pose` | *(required)* | Target pose to which the robot should navigate. |
| `base_link` | `Body` | *(required)* | Base link of the robot, used for estimating the distance to the goal. |

#### `NavigateActionServerTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L344-L362`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L344-L362) (19 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`):** Build the goal message this node sends to the action server.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `NavigateToPose.Goal`, `ROSPoseStamped`, `Header`, `ROSPose`, `ROSPoint`, `ROSQuaternion`, `root_T_goal.quaternion.to_np`, `root_T_goal.position.to_np`, `self.context.world.transform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`

#### `NavigateActionServerTask.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L364-L387`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L364-L387) (24 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Observes whether the robot is within 1cm of the target pose.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `sm.trinary_logic_and`, `sm.abs`, `root_T_goal.rotation_matrix.rotational_distance`, `root_T_goal.position.euclidean_distance`, `self.context.world.compose_forward_kinematics_expression`, `self.context.world.transform`, `NodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `NavigateActionServerTask.result_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L389-L398`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L389-L398) (10 LOC)

```python
def result_callback(self, *, future: Future) -> None
```

**Explanation:** Differs from `ActionServerTask.result_callback` in logging the navigation
status and error code.

**Parameters:**
- `future`: `Future`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.info`, `super().result_callback`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.result_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.result_callback`

#### `NavigateActionServerTask.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:L400-L407`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py#L400-L407) (8 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — An optional observation state overwrite

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`
