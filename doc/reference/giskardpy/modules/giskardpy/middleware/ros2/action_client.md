[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.action_client`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py) (344 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GiskardActionClient`, a single-flight ROS 2 action client wrapper used by `GiskardClientExecutor` to dispatch motion goals and wait for results. It tracks goal generations with a mutex to cancel superseded or timed-out goals accepted late, propagates exceptions raised inside feedback callbacks by canceling the active goal, and reconstructs serialized server-side `DataclassException` instances from aborted JSON result payloads.

> **Module docstring:** An action client that waits for the result of a Giskard goal and rebuilds the error an
aborted goal carries.

## Contents

- **Classes:** [`GiskardActionClient`](#class-giskardactionclient) (9 methods)

## Classes

### Class `GiskardActionClient`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L39-L344`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L39-L344) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 24 test

Sends goals to a Giskard action server one at a time and waits for their results.

Only the goal sent last is followed; results and acceptances of earlier goals are
ignored. An aborted goal carries its error as JSON in the result, which
`create_abort_exception` turns back into the exception.

Building it blocks until a server of the action is found.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_handle` | `Node` | *(required)* | The node the action client is created on. |
| `action_type` | `Any` | *(required)* | The ROS action type of the action. |
| `action_name` | `str` | *(required)* | The name of the action goals are sent to. |
| `goal_response_timeout` | `timedelta` | `field(default=timedelta(seconds=30), kw_only=True)` | How long `send_goal` waits for a server to accept or reject a goal. |
| `result` | `Any \| None` | `field(init=False, default=None)` | The result of the goal sent last, until `get_result` takes it. |
| `_goal_counter` | `int` | `field(init=False, default=-1)` | Identifier of the goal sent last. |
| `_current_goal_id` | `int \| None` | `field(init=False, default=None)` | Identifier of the goal that is still awaited, `None` once its result arrived. |
| `_goal_handle` | `ClientGoalHandle \| None` | `field(init=False, default=None)` | Handle of the accepted goal that has not ended yet. |
| `_result_future` | `Future \| None` | `field(init=False, default=None)` | Resolves with the result of the accepted goal. |
| `_feedback_error` | `Exception \| None` | `field(init=False, default=None)` | The first error the feedback callback of the current goal raised. |
| `_client` | `ActionClient \| None` | `field(init=False, default=None)` | The rclpy action client, `None` once `close` withdrew it. |
| `_current_goal_lock` | `threading.Lock` | `field(init=False, default_factory=threading.Lock)` | Keeps a goal from being given up while its acceptance makes it the current one. |

#### `GiskardActionClient.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L114-L123`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L114-L123) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Creates the underlying `rclpy.action.ActionClient` on `self.node_handle` for `self.action_type` and `self.action_name`, then blocks in a 2-second polling loop calling `wait_for_server(timeout_sec=2)` while logging wait messages until a matching ROS 2 action server becomes discoverable.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._client`
- Key calls: `self._client.wait_for_server`, `self.node_handle.get_logger().info`, `self.node_handle.get_logger`, `ActionClient`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GiskardActionClient.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L125-L135`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L125-L135) (11 LOC)

```python
def close(self) -> None
```

**Explanation:** Withdraw the action client from the ROS graph, so that its node can be
destroyed.

Closing a client that is already closed does nothing.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._client`
- Key calls: `self._client.destroy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:361 (GiskardClientExecutor.close)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:316 (client_of_server_never_answering)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:345 (client_of_server_accepting_late)`, `test/giskardpy_test/test_ros2_stuff/test_closing_action_endpoints.py:141 (test_a_closed_action_client_no_longer_uses_its_action)`, `test/giskardpy_test/test_ros2_stuff/test_closing_action_endpoints.py:165 (test_a_closed_action_client_refuses_to_send_a_goal)`

#### `GiskardActionClient.send_goal_async`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L137-L162`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L137-L162) (26 LOC)

```python
def send_goal_async(self, *, goal: Any, feedback_callback: Callable[[Any], None] | None=None) -> Future
```

**Explanation:** Validates that the client has not been closed (raising `ActionClientClosedError` if `self._client is None`), increments `_goal_counter`, sets `_current_goal_id`, and clears `_feedback_error`. If `feedback_callback` is provided, it wraps it via `partial` with `_receive_feedback` bound to the goal ID, dispatches the goal asynchronously via `self._client.send_goal_async`, and attaches `_receive_goal_response` as a done callback on the returned future.

**Contract (Docstring):** Send `goal` without waiting for it to be accepted.

**Parameters:**
- `goal`: `Any` — The goal to send.
- `feedback_callback`: `Callable[[Any], None] | None` = `None` — Receives every feedback of the goal, see `_receive_feedback`.

**Returns:** `Future` — The future that resolves once the server accepted or rejected the goal.

**Implementation Details:**
- Mutates state: `self._current_goal_id`, `self._feedback_error`, `self._goal_counter`
- Key calls: `future.add_done_callback`, `partial`, `self._client.send_goal_async`, `ActionClientClosedError`
- Raises: `ActionClientClosedError` (If the client was closed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:206 (GiskardActionClient.send_goal)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:198 (GiskardClientExecutor.execute_async)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:443 (test_a_late_acceptance_does_not_take_the_place_of_the_goal_sent_after_it)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:463 (test_the_feedback_of_a_goal_given_up_does_not_cancel_the_goal_sent_after_it)`

#### `GiskardActionClient._receive_feedback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L165-L189`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L165-L189) (25 LOC)

```python
@called_positionally
def _receive_feedback(self, feedback_callback: Callable[[Any], None], feedback_message: Any, goal_id: int) -> None
```

**Explanation:** Guards incoming action feedback against stale goals (`goal_id != self._current_goal_id`) and prior callback failures (`self._feedback_error is not None`) before invoking `feedback_callback(feedback_message)`. If the user callback raises an exception, it stores the first error on `self._feedback_error` and requests asynchronous goal cancellation if `_goal_handle` is already available so `get_result` can re-raise it.

**Contract (Docstring):** Hand `feedback_message` to `feedback_callback`, unless the goal `goal_id` is
no longer awaited, such as a goal given up whose server accepted it late.

The first error the callback raises cancels the goal and is raised by
`get_result`; the feedback that follows it is dropped.

**Parameters:**
- `feedback_callback`: `Callable[[Any], None]` — The callback given with the goal.
- `feedback_message`: `Any` — One feedback of the goal `goal_id`.
- `goal_id`: `int` — Identifier of the goal the feedback belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._feedback_error`
- Key calls: `feedback_callback`, `self._goal_handle.cancel_goal_async`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:156 (GiskardActionClient.send_goal_async)`

#### `GiskardActionClient.send_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L191-L220`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L191-L220) (30 LOC)

```python
def send_goal(self, *, goal: Any, feedback_callback: Callable[[Any], None] | None=None) -> Any
```

**Explanation:** Sends `goal` via `send_goal_async` and waits on a `threading.Event` up to `self.goal_response_timeout` for the server to accept or reject the request. Under `_current_goal_lock`, if the goal response future has not finished in time, it clears `_current_goal_id` (so any late acceptance is canceled in `_receive_goal_response`) and raises `GoalRequestNotAnsweredError`; otherwise it blocks on `get_event_loop().run_until_complete(self.get_result())` and returns the goal result.

**Contract (Docstring):** Send `goal` and wait for its result.

**Parameters:**
- `goal`: `Any` — The goal to send.
- `feedback_callback`: `Callable[[Any], None] | None` = `None` — Receives every feedback of the goal, see `_receive_feedback`.

**Returns:** `Any` — The result of the goal, see `get_result`.

**Implementation Details:**
- Mutates state: `self._current_goal_id`
- Key calls: `get_event_loop().run_until_complete`, `get_event_loop`, `self.get_result`, `GoalRequestNotAnsweredError`, `goal_response.done`, `answered.wait`, `self.goal_response_timeout.total_seconds`, `goal_response.add_done_callback`, `answered.set`, `threading.Event` (+1 more)
- Raises: `ActionClientClosedError` (If the client was closed.); `GoalRequestNotAnsweredError` (If no server accepts or rejects the goal within `goal_response_timeout`. The goal is given up, so a server that accepts it later has it canceled.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 7)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:221 (GiskardClientExecutor.execute)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:275 (GiskardClientExecutor._send_action_goal_choosing_children)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_action_client.py:376 (test_an_error_of_the_feedback_callback_is_raised_to_the_sender_of_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:392 (test_a_goal_whose_feedback_callback_failed_is_canceled)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:408 (test_a_goal_request_nobody_answers_raises_once_the_response_timeout_passed)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:422 (test_a_goal_accepted_after_its_response_timeout_is_canceled)`, `test/giskardpy_test/test_ros2_stuff/test_action_client.py:440 (test_a_late_acceptance_does_not_take_the_place_of_the_goal_sent_after_it)` (+2 more)

#### `GiskardActionClient.get_result`

- **Kind:** `async_method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L222-L252`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L222-L252) (31 LOC)

```python
async def get_result(self)
```

**Explanation:** Coroutinely awaits `self.result` becoming non-`None` via `wait_until_not_none`, consumes and resets `self.result`, and re-raises `self._feedback_error` if the feedback callback failed during execution. For `GoalStatus.STATUS_SUCCEEDED` or `STATUS_ABORTED` it returns the result object (allowing callers like `GiskardClientExecutor` to apply final state before reconstructing an abort error), whereas `STATUS_CANCELED` raises `ExecutionCanceledException` and any other status raises `UnexpectedGoalStatusError`.

**Contract (Docstring):** Wait for the result of the goal sent last.

An aborted goal is returned like a succeeded one, so that the caller can take
over its final state before raising the error it carries, see
`create_abort_exception`.

**Implementation Details:**
- Mutates state: `self.result`
- Key calls: `ExecutionCanceledException`, `UnexpectedGoalStatusError`, `wait_until_not_none`
- Raises: `Exception` (The error the feedback callback of the goal raised, see `_receive_feedback`.); `ExecutionCanceledException` (If the goal was canceled.); `UnexpectedGoalStatusError` (If the goal ended in a status a finished goal cannot have.); `self._feedback_error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:220 (GiskardActionClient.send_goal)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:348 (GiskardClientExecutor.get_result)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:429 (TestActionServerEvents.test_cancel_with_new_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:456 (TestActionServerEvents.test_interrupt)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:495 (TestActionServerEvents.test_a_goal_whose_client_stops_announcing_itself_is_aborted)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:539 (TestActionServerEvents.test_world_model_modification_terminates_the_motion)`

#### `GiskardActionClient.create_abort_exception`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L255-L277`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L255-L277) (23 LOC)

```python
@staticmethod
def create_abort_exception(*, result: Any, **kwargs: Any) -> Exception
```

**Explanation:** Rebuild the exception that made the server abort the goal.

The action status alone cannot tell a caller whether sending the goal again
would help, so the error itself travels in the result payload.

An error that cannot be rebuilt, because the client does not know its class or
cannot construct it, is reported as a plain abort; the original failure is worth
less than a caller that keeps working.

**Parameters:**
- `result`: `Any` — The result of the aborted goal.
- `**kwargs`: `Any` — Handed to the deserialization of the error.

**Returns:** `Exception` — The rebuilt exception.

**Implementation Details:**
- Key calls: `from_json`, `ExecutionAbortedException`, `payload.get`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:297 (GiskardClientExecutor._take_over_result)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_abort_exceptions.py:83 (test_a_reported_error_is_rebuilt)`, `test/giskardpy_test/test_ros2_stuff/test_abort_exceptions.py:96 (test_an_error_about_a_body_is_rebuilt_with_the_body_of_the_client_world)`, `test/giskardpy_test/test_ros2_stuff/test_abort_exceptions.py:113 (test_a_rebuilt_error_keeps_its_fields)`, `test/giskardpy_test/test_ros2_stuff/test_abort_exceptions.py:123 (test_an_error_that_could_not_be_serialized_arrives_with_its_message)`, `test/giskardpy_test/test_ros2_stuff/test_abort_exceptions.py:132 (test_a_failure_without_a_reported_error_is_a_plain_abort)` (+2 more)

#### `GiskardActionClient._receive_goal_response`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L280-L320`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L280-L320) (41 LOC)

```python
@called_positionally
def _receive_goal_response(self, future: Future, goal_id: int) -> None
```

**Explanation:** Handles the resolved goal-response `Future` from `rclpy`: if rejected, logs and returns; otherwise checks under `_current_goal_lock` whether `goal_id` still matches `_current_goal_id` and cancels the goal immediately if it was timed out or superseded. For an accepted current goal, it cancels immediately if a feedback error already occurred, and registers `_receive_result` on `self._goal_handle.get_result_async()`.

**Contract (Docstring):** Start waiting for the result of the goal `goal_id` if its server accepted it.

A goal that is accepted after it was given up or superseded by a newer goal is
canceled, so that it does not run although nobody waits for it.

**Parameters:**
- `future`: `Future` — Resolved with the handle of the goal the server answered.
- `goal_id`: `int` — Identifier of the goal the answer belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._goal_handle`, `self._result_future`
- Key calls: `self._result_future.add_done_callback`, `self._receive_result`, `self._goal_handle.get_result_async`, `goal_handle.cancel_goal_async`, `self.node_handle.get_logger().info`, `self.node_handle.get_logger`, `future.result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:160 (GiskardActionClient.send_goal_async)`

#### `GiskardActionClient._receive_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/action_client.py:L322-L344`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/action_client.py#L322-L344) (23 LOC)

```python
def _receive_result(self, *, future: Future, goal_id: int) -> None
```

**Explanation:** Keep the result of the goal `goal_id` for `get_result`, unless a newer
goal was sent since.

**Parameters:**
- `future`: `Future` — Resolved with the result of the goal.
- `goal_id`: `int` — Identifier of the goal the result belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._current_goal_id`, `self._goal_handle`, `self._result_future`, `self.result`
- Key calls: `future.result`, `self.node_handle.get_logger().info`, `self.node_handle.get_logger`, `self.node_handle.get_logger().debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:317 (GiskardActionClient._receive_goal_response)`
