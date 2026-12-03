[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.action_server`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py) (304 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ActionServerHandler`, `GoalOutcome`, and `GoalAnswer` to bridge `rclpy` action server executor threads with Giskard's dedicated motion server control thread. Incoming goals are queued via bounded single-slot `Queue` handoffs so goal state mutations stay thread-affine on the motion server thread, automatically canceling any currently executing goal when a newer goal arrives.

> **Module docstring:** Hand-over of ROS 2 action goals to the motion server and of its answers back to the
action client.

## Contents

- **Classes:** [`GoalOutcome`](#class-goaloutcome) (1 methods), [`GoalAnswer`](#class-goalanswer) (0 methods), [`ActionServerHandler`](#class-actionserverhandler) (16 methods)

## Classes

### Class `GoalOutcome`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L25-L61`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L25-L61) | **Bases:** `Enum` | **Class references:** 5 prod, 47 test

How a goal ended, in the terms rclpy expects.

#### `GoalOutcome.report_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L45-L61`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L45-L61) (17 LOC)

```python
def report_to(self, *, goal_handle: ServerGoalHandle) -> None
```

**Explanation:** Transition the goal handle into the state matching this outcome.

rclpy allows the canceled transition only for a goal whose client asked to
cancel it. A goal that was superseded by a newer one is therefore aborted in
rclpy's terms; its result still reports the cancellation.

**Parameters:**
- `goal_handle`: `ServerGoalHandle`

**Returns:** `None`

**Implementation Details:**
- Key calls: `goal_handle.succeed`, `goal_handle.abort`, `goal_handle.canceled`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:221 (ActionServerHandler.execute_callback)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server.py:77 (test_succeeded_is_reported_as_success)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:85 (test_aborted_is_reported_as_abort)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:93 (test_a_goal_its_client_asked_to_cancel_is_reported_as_canceled)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:101 (test_a_goal_superseded_by_a_newer_one_is_reported_as_aborted)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:110 (test_every_outcome_reports_exactly_one_transition)`

### Class `GoalAnswer`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L65-L84`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L65-L84) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The motion server's answer to one goal, handed back to the rclpy thread that waits
for it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `goal_id` | `int` | *(required)* | Identifier of the answered goal in logs and feedback. |
| `result_message` | `Any` | *(required)* | Result of the answered goal. |
| `outcome` | `GoalOutcome` | *(required)* | How the answered goal ended. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ActionServerHandler`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L88-L304`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L88-L304) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 18 test

Hands goals from rclpy's executor threads over to the thread that runs the motion
server.

`execute_callback` runs on an rclpy executor thread and blocks on a queue,
while the motion server polls `has_goal` and answers with `send_result`.
Goal execution therefore stays on the motion server's own thread, and so does every
change to the current goal: the motion server resets the handler before it releases
an answer, so the rclpy thread never writes to a goal the motion server may already
have moved on from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action_name` | `str` | *(required)* | Name under which the action is advertised. |
| `action_type` | `Any` | *(required)* | The ROS action type this server offers. |
| `goal_id` | `int` | `field(init=False, default=-1)` | Number of goals accepted so far, used to identify goals in logs and feedback. |
| `goal_msg` | `Any \| None` | `field(init=False, default=None)` | Request of the currently accepted goal. |
| `goal_handle` | `ServerGoalHandle \| None` | `field(init=False, default=None)` | Handle of the currently accepted goal. |
| `cancel_requested` | `bool` | `field(init=False, default=False)` | Set when a new goal arrives while another one is still running. |
| `outcome` | `GoalOutcome \| None` | `field(init=False, default=None)` | How the current goal ended, reported to rclpy once the result was handed back. |
| `goal_queue` | `Queue` | `field(init=False, default_factory=lambda: Queue(1))` | Handover of incoming goals to the motion server thread. |
| `result_queue` | `Queue` | `field(init=False, default_factory=lambda: Queue(1))` | Handover of results back to the rclpy executor thread. |
| `_result_message` | `Any \| None` | `field(init=False, default=None)` | Result of the currently accepted goal. |
| `_action_server` | `ActionServer \| None` | `field(init=False, default=None)` | The rclpy action server this handler wraps, `None` once `close` withdrew it. |

#### `ActionServerHandler.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L156-L164`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L156-L164) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Instantiates the `rclpy.action.ActionServer` on `background_node.get_node()` for `self.action_type` and `self.action_name`, wiring `execute_callback`, `default_goal_callback`, and `cancel_callback` to route ROS 2 action traffic through the handler's thread-safe queues.

**Implementation Details:**
- Mutates state: `self._action_server`
- Key calls: `ActionServer`, `background_node.get_node`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ActionServerHandler.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L166-L176`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L166-L176) (11 LOC)

```python
def close(self) -> None
```

**Explanation:** Withdraw the action from the ROS graph, so that its node can be destroyed and no
client finds a server that nobody answers any more.

Closing a handler that is already closed does nothing.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_server`
- Key calls: `self._action_server.destroy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:385 (Giskard.close_world_model_ros_interface)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:289 (giskard_command_server)`, `test/giskardpy_test/test_ros2_stuff/test_closing_action_endpoints.py:97 (test_a_closed_action_server_no_longer_serves_its_action)`, `test/giskardpy_test/test_ros2_stuff/test_closing_action_endpoints.py:122 (closed_client_action_server)`

#### `ActionServerHandler.loginfo`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L178-L187`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L178-L187) (10 LOC)

```python
def loginfo(self, *, message: str, goal_id: int | None=None) -> None
```

**Explanation:** Log a message tagged with the action name and a goal id, the current goal's
unless another is given.

**Parameters:**
- `message`: `str`
- `goal_id`: `int | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `background_node.get_node().get_logger().info`, `background_node.get_node().get_logger`, `background_node.get_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:195 (ActionServerHandler.default_goal_callback)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:207 (ActionServerHandler.cancel_callback)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:220 (ActionServerHandler.execute_callback)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:234 (ActionServerHandler.accept_goal)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:130 (ControlLoop.raise_if_canceled)`, `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:142 (ControlLoop.raise_if_client_disconnected)`

#### `ActionServerHandler.default_goal_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L190-L200`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L190-L200) (11 LOC)

```python
@called_positionally
def default_goal_callback(self, goal_request: Any) -> GoalResponse
```

**Explanation:** Accept every goal and cancel a running one to make room for the new goal.

**Parameters:**
- `goal_request`: `Any`

**Returns:** `GoalResponse` — Returns `GoalResponse.ACCEPT`.

**Implementation Details:**
- Mutates state: `self.cancel_requested`
- Key calls: `self.loginfo`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:162 (ActionServerHandler.__post_init__)`

#### `ActionServerHandler.cancel_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L203-L208`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L203-L208) (6 LOC)

```python
@called_positionally
def cancel_callback(self, goal_handle: ServerGoalHandle) -> CancelResponse
```

**Explanation:** Accept every cancel request.

**Parameters:**
- `goal_handle`: `ServerGoalHandle`

**Returns:** `CancelResponse` — Returns `CancelResponse.ACCEPT`.

**Implementation Details:**
- Key calls: `self.loginfo`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:163 (ActionServerHandler.__post_init__)`

#### `ActionServerHandler.execute_callback`

- **Kind:** `async_method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L211-L222`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L211-L222) (12 LOC)

```python
@called_positionally
async def execute_callback(self, goal_handle: ServerGoalHandle) -> Any
```

**Explanation:** Queue the goal for the motion server thread, wait for its answer and tell rclpy
how it ended.

**Parameters:**
- `goal_handle`: `ServerGoalHandle`

**Returns:** `Any` — Returns `answer.result_message`.

**Implementation Details:**
- Key calls: `answer.outcome.report_to`, `self.loginfo`, `self.result_queue.get`, `self.goal_queue.put`, `sleep`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:161 (ActionServerHandler.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server.py:215 (test_the_callback_returns_the_result_and_reports_the_outcome_of_its_goal)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:238 (test_a_goal_accepted_while_the_previous_one_is_being_answered_is_kept)`

#### `ActionServerHandler.accept_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L224-L234`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L224-L234) (11 LOC)

```python
def accept_goal(self) -> None
```

**Explanation:** Take the next queued goal and make it the current one.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.goal_handle`, `self.goal_id`, `self.goal_msg`
- Key calls: `self.loginfo`, `self.goal_queue.get_nowait`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:229 (MotionServer.run_idle_cycle)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:87 (ServerAnsweringOneGoal._serve)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:180 (answer_the_next_goal)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:192 (test_answering_a_goal_resets_the_handler_before_the_answer_is_released)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:245 (test_a_goal_accepted_while_the_previous_one_is_being_answered_is_kept)`

#### `ActionServerHandler.result_message`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L237-L247`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L237-L247) (11 LOC)

```python
@property
def result_message(self) -> Any
```

**Explanation:** The result built for the current goal.

**Returns:** `Any` — Returns `self._result_message`.

**Implementation Details:**
- Key calls: `MissingActionResultError`
- Raises: `MissingActionResultError` (If no result was set for the current goal.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 9)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:290 (ActionServerHandler.send_result)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:295 (ActionServerHandler.send_result)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:374 (MotionServer.finish_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:100 (ServerAnsweringOneGoal._serve)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:123 (test_answering_a_goal_without_an_outcome_reports_which_goal_it_was)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:139 (test_reading_an_unset_result_reports_which_goal_it_was)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:150 (test_a_set_result_is_returned_unchanged)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:152 (test_a_set_result_is_returned_unchanged)` (+4 more)

#### `ActionServerHandler.result_message[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L250-L251`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L250-L251) (2 LOC)

```python
@result_message.setter
def result_message(self, value: Any | None) -> None
```

**Explanation:** Stores the prepared ROS action result payload in `self._result_message` (or clears it to `None` during reset in `send_result`) before `send_result()` hands a `GoalAnswer` back to the waiting `rclpy` executor thread.

**Parameters:**
- `value`: `Any | None`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._result_message`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 9)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_server.py:290 (ActionServerHandler.send_result)`, `giskardpy/src/giskardpy/middleware/ros2/action_server.py:295 (ActionServerHandler.send_result)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:374 (MotionServer.finish_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:100 (ServerAnsweringOneGoal._serve)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:123 (test_answering_a_goal_without_an_outcome_reports_which_goal_it_was)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:139 (test_reading_an_unset_result_reports_which_goal_it_was)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:150 (test_a_set_result_is_returned_unchanged)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:152 (test_a_set_result_is_returned_unchanged)` (+4 more)

#### `ActionServerHandler.has_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L253-L257`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L253-L257) (5 LOC)

```python
def has_goal(self) -> bool
```

**Explanation:** Whether a goal is waiting to be accepted.

**Returns:** `bool` — Returns `not self.goal_queue.empty()`.

**Implementation Details:**
- Key calls: `self.goal_queue.empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:227 (MotionServer.run_idle_cycle)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server.py:178 (answer_the_next_goal)`

#### `ActionServerHandler.send_feedback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L259-L263`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L259-L263) (5 LOC)

```python
def send_feedback(self, *, message: Any) -> None
```

**Explanation:** Publish feedback for the current goal.

**Parameters:**
- `message`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.goal_handle.publish_feedback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:214 (ActionFeedbackPublisher.send)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:90 (ServerAnsweringOneGoal._serve)`

#### `ActionServerHandler.set_canceled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L265-L266`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L265-L266) (2 LOC)

```python
def set_canceled(self) -> None
```

**Explanation:** Sets `self.outcome` to `GoalOutcome.CANCELED` so that `send_result()` instructs `GoalOutcome.report_to` to mark the ROS 2 `ServerGoalHandle` canceled (or aborted if superseded rather than client-canceled).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.outcome`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:388 (MotionServer.create_result)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_server.py:194 (test_answering_a_goal_resets_the_handler_before_the_answer_is_released)`

#### `ActionServerHandler.set_aborted`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L268-L269`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L268-L269) (2 LOC)

```python
def set_aborted(self) -> None
```

**Explanation:** Sets `self.outcome` to `GoalOutcome.ABORTED` so that `send_result()` transitions the ROS 2 `ServerGoalHandle` to the aborted terminal state when goal execution or compilation fails.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.outcome`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:396 (MotionServer.create_result)`

#### `ActionServerHandler.set_succeeded`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L271-L272`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L271-L272) (2 LOC)

```python
def set_succeeded(self) -> None
```

**Explanation:** Sets `self.outcome` to `GoalOutcome.SUCCEEDED` so that `send_result()` marks the ROS 2 `ServerGoalHandle` succeeded after a motion statechart finishes normally.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.outcome`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:393 (MotionServer.create_result)`

#### `ActionServerHandler.send_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L274-L298`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L274-L298) (25 LOC)

```python
def send_result(self) -> None
```

**Explanation:** Verifies `self.outcome` is set (raising `MissingGoalOutcomeError` otherwise) and bundles `goal_id`, `self.result_message` (raising `MissingActionResultError` if unset), and `outcome` into a `GoalAnswer`. It clears all per-goal fields (`goal_msg`, `goal_handle`, `result_message`, `cancel_requested`, `outcome`) BEFORE putting `answer` into `self.result_queue`, preventing race conditions with the next incoming goal on the `rclpy` thread.

**Contract (Docstring):** Hand the result back to the waiting rclpy executor thread and forget the goal.

The handler is reset before the answer is released, so that the next goal can be
accepted the moment this one is answered.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cancel_requested`, `self.goal_handle`, `self.goal_msg`, `self.outcome`, `self.result_message`
- Key calls: `self.result_queue.put`, `GoalAnswer`, `MissingGoalOutcomeError`
- Raises: `MissingActionResultError` (If the goal is answered without a result.); `MissingGoalOutcomeError` (If the goal is answered without an outcome.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:375 (MotionServer.finish_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:101 (ServerAnsweringOneGoal._serve)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:126 (test_answering_a_goal_without_an_outcome_reports_which_goal_it_was)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:183 (answer_the_next_goal)`, `test/giskardpy_test/test_ros2_stuff/test_action_server.py:197 (test_answering_a_goal_resets_the_handler_before_the_answer_is_released)`

#### `ActionServerHandler.is_cancel_requested`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_server.py:L300-L304`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_server.py#L300-L304) (5 LOC)

```python
def is_cancel_requested(self) -> bool
```

**Explanation:** Whether the current goal was canceled by the client or superseded by a new goal.

**Returns:** `bool` — Returns `self.cancel_requested or self.goal_handle.is_cancel_requested`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:128 (ControlLoop.raise_if_canceled)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:94 (ServerAnsweringOneGoal._serve)`
