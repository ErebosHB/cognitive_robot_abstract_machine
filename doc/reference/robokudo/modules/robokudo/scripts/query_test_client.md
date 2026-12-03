[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.scripts.query_test_client`

- **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py) (364 lines)
- **Package / Subpackage:** `robokudo`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 4 classes, 2 top-level functions, 13 total functions/methods (11 active, 1 test-only, 1 unreferenced)

## Overview

Provides `RoboKudoActionClient`, `PrettyResultPrinter`, the `main_cli` CLI entry point, and the isolated-context programmatic `main` driver for sending `Query` action goals (with optional preemption timers) to RoboKudo's `QueryActionServer`.

> **Module docstring:** Action client that sends test queries to the RoboKudo query action server.

## Contents

- **Top-Level Functions:** [`main_cli`](#main_cli), [`main`](#main)
- **Classes:** [`ResultQueue`](#class-resultqueue) (1 methods), [`ReadinessSignal`](#class-readinesssignal) (1 methods), [`PrettyResultPrinter`](#class-prettyresultprinter) (1 methods), [`RoboKudoActionClient`](#class-robokudoactionclient) (8 methods)

## Top-Level Functions

### `main_cli`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L274-L305`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L274-L305) (32 LOC)

```python
def main_cli(args: list[str] | None=None) -> None
```

**Explanation:** Interactive CLI entry point for sending a test `Query` goal (`goal_type="test"`) to a running RoboKudo `QueryActionServer`. Parses an optional `--preempt_timer` flag, initializes `rclpy` and registers a `robokudo_query_test_client` node in `ROSNodeRegistry`, dispatches the goal through `RoboKudoActionClient`, spins until `action_client.done` or interrupt, and closes/destroys the client and ROS context on exit.

**Parameters:**
- `args`: `list[str] | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `action_client.send_goal`, `rclpy.ok`, `rclpy.spin_once`, `action_client.close`, `node_registry.clear`, `node.destroy_node`, `rclpy.shutdown`, `RoboKudoActionClient`, `node_registry.register`, `Node` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:364 (<module>)`

### `main`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L308-L360`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L308-L360) (53 LOC)

```python
def main(timeout_seconds: float=20.0, result: ResultQueue | None=None, readiness: ReadinessSignal | None=None) -> None
```

**Explanation:** Programmatic, isolated-context query test driver used by integration tests to send a single `"test"` query goal with bounded execution time (`timeout_seconds`). Creates an isolated `rclpy.Context`, `Node`, and `SingleThreadedExecutor`, optionally signals `readiness.set()`, spins until `action_client.done` or `timeout_deadline` elapses, and pushes a result dictionary (`timed_out`, `last_feedback`, `goal_status`, `goal_result`, `cancel_response`) onto `result_queue` before tearing down the isolated ROS context.

**Contract (Docstring):** Send one query and report its result.

**Parameters:**
- `timeout_seconds`: `float` = `20.0` — Maximum query duration.
- `result`: `ResultQueue | None` = `None` — Destination for the query result.
- `readiness`: `ReadinessSignal | None` = `None` — Notification that the client can begin server discovery.

**Returns:** `None`

**Implementation Details:**
- Key calls: `action_client.send_goal`, `rclpy.ok`, `time.monotonic`, `executor.spin_once`, `result_queue.put`, `action_client.close`, `executor.remove_node`, `executor.shutdown`, `node_registry.clear`, `node.destroy_node` (+12 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_query_test_client.py:144 (test_main_reports_client_readiness)`

## Classes

### Class `ResultQueue`

**Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L37-L47`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L37-L47) | **Bases:** `Protocol` | **Class references:** 1 prod, 0 test

Queue-like object receiving the action client's final result dictionary.

#### `ResultQueue.put`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L43-L47`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L43-L47) (5 LOC)

```python
@called_positionally
def put(self, item: dict[str, Any]) -> None
```

**Explanation:** Store one result dictionary.

**Parameters:**
- `item`: `dict[str, Any]`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ReadinessSignal`

**Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L50-L59`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L50-L59) | **Bases:** `Protocol` | **Class references:** 1 prod, 0 test

Signal that the action client is ready to discover its server.

#### `ReadinessSignal.set`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L55-L59`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L55-L59) (5 LOC)

```python
def set(self) -> None
```

**Explanation:** Report that client construction has completed.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:331 (main)`

### Class `PrettyResultPrinter`

**Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L62-L72`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L62-L72) | **Class references:** 1 prod, 0 test

Formats a query result for the console.

#### `PrettyResultPrinter.pretty_print_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L67-L72`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L67-L72) (6 LOC)

```python
def pretty_print_result(self, *, result: Query_Result) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Query_Result`

**Returns:** `str` — *result* as indented JSON.

**Implementation Details:**
- Key calls: `json.dumps`, `message_to_ordereddict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/scripts/query_test_client.py:246 (RoboKudoActionClient.result_callback)`

### Class `RoboKudoActionClient`

**Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L76-L271`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L76-L271) | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 3 test

Send dynamic goals to the RoboKudo query action server.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | *(required)* | ROS node providing communication and timer resources.  Make sure to spin it externally. |
| `preempt_timer` | `float \| None` | `None` | Delay before automatically cancelling an active goal. |
| `_action_client` | `ActionClient` | `field(init=False)` | ROS client communicating with the query action server. |
| `_cancel_timer` | `Timer \| None` | `field(init=False, default=None)` | Timer for cancellation of the active goal. |
| `_goal_handle` | `ClientGoalHandle \| None` | `field(init=False, default=None)` | Handle of the active goal. |
| `done` | `bool` | `field(init=False, default=False)` | Whether processing of the current goal has finished. |
| `last_feedback` | `Query_FeedbackMessage \| None` | `field(init=False, default=None)` | Most recently received feedback. |
| `goal_status` | `int \| None` | `field(init=False, default=None)` | Final status of the current goal. |
| `goal_result` | `Query_Result \| None` | `field(init=False, default=None)` | Final result of the current goal. |
| `cancel_response` | `Future \| None` | `field(init=False, default=None)` | Response to the latest cancellation request. |

#### `RoboKudoActionClient.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L133-L139`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L133-L139) (7 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Create the ROS action client associated with the supplied node.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_client`
- Key calls: `ActionClient`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RoboKudoActionClient.send_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L141-L162`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L141-L162) (22 LOC)

```python
def send_goal(self, *, goal_type: str) -> None
```

**Explanation:** Waits for the action server and sends a dynamic goal.

**Parameters:**
- `goal_type`: `str` — Content of the type field in the goal sent to the action server.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.done`
- Key calls: `send_goal_future.add_done_callback`, `self._action_client.send_goal_async`, `logger.info`, `Query.Goal`, `self._action_client.wait_for_server`, `logger.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:293 (main_cli)`, `robokudo/src/robokudo/scripts/query_test_client.py:337 (main)`

#### `RoboKudoActionClient.goal_response_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L165-L188`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L165-L188) (24 LOC)

```python
@called_positionally
def goal_response_callback(self, future: Future) -> None
```

**Explanation:** Handles the response from the action server regarding goal acceptance.

**Parameters:**
- `future`: `Future` — The future of the async goal task returned by the action client upon sending a goal.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._cancel_timer`, `self._goal_handle`, `self.done`
- Key calls: `result_future.add_done_callback`, `self._goal_handle.get_result_async`, `self.node.create_timer`, `logger.info`, `logger.error`, `future.result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:162 (RoboKudoActionClient.send_goal)`

#### `RoboKudoActionClient.feedback_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L191-L199`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L191-L199) (9 LOC)

```python
@called_positionally
def feedback_callback(self, feedback_msg: Query_FeedbackMessage) -> None
```

**Explanation:** Processes feedback messages from the action server.

**Parameters:**
- `feedback_msg`: `Query_FeedbackMessage` — The feedback message returned by the action client.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.last_feedback`
- Key calls: `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:160 (RoboKudoActionClient.send_goal)`

#### `RoboKudoActionClient.cancel_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L201-L215`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L201-L215) (15 LOC)

```python
def cancel_goal(self) -> None
```

**Explanation:** Sends a cancel request for the active goal.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._cancel_timer.cancel`, `cancel_future.add_done_callback`, `self._goal_handle.cancel_goal_async`, `logger.info`, `logger.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:183 (RoboKudoActionClient.goal_response_callback)`, `robokudo/src/robokudo/scripts/query_test_client.py:270 (RoboKudoActionClient.close)`

#### `RoboKudoActionClient.cancel_done_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L218-L230`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L218-L230) (13 LOC)

```python
@called_positionally
def cancel_done_callback(self, future: Future) -> None
```

**Explanation:** Handles the response from the action server regarding goal cancellation.

**Parameters:**
- `future`: `Future` — The future of the async goal task returned by the action client upon cancelling a goal.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cancel_response`
- Key calls: `len`, `logger.info`, `logger.warning`, `future.result`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:211 (RoboKudoActionClient.cancel_goal)`

#### `RoboKudoActionClient.result_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L233-L263`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L233-L263) (31 LOC)

```python
@called_positionally
def result_callback(self, future: Future) -> None
```

**Explanation:** Asynchronous ROS 2 action result callback invoked when a `Query` goal reaches a terminal state. Unpacks `future.result()` into `status` and `result`, stores them on `self.goal_status` and `self.goal_result`, formats the result with `PrettyResultPrinter.pretty_print_result`, logs whether the goal succeeded, was canceled, or ended with another `GoalStatus` code, and unconditionally sets `self.done = True` in `finally` to release the client's spin loop.

**Contract (Docstring):** Processes the result from the action server.

**Parameters:**
- `future`: `Future` — The future of the async goal task returned by the action client upon getting the goal result.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.done`, `self.goal_result`, `self.goal_status`
- Key calls: `future.result`, `PrettyResultPrinter`, `prp.pretty_print_result`, `logger.info`, `logger.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:188 (RoboKudoActionClient.goal_response_callback)`

#### `RoboKudoActionClient.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/query_test_client.py:L265-L271`](../../../../../../robokudo/src/robokudo/scripts/query_test_client.py#L265-L271) (7 LOC)

```python
def close(self) -> None
```

**Explanation:** Release owned ROS resources without destroying the associated node.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._action_client.destroy`, `self.cancel_goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/query_test_client.py:301 (main_cli)`, `robokudo/src/robokudo/scripts/query_test_client.py:354 (main)`
