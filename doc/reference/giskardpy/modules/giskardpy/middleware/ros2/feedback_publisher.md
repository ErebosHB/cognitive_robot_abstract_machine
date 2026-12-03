[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.feedback_publisher`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py) (215 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ActionFeedbackPublisher` and `MotionStatechartPayloadKey` to stream JSON-encoded motion statechart updates over `JsonAction.Feedback` from Giskard to the action client. It sends the full serialized statechart structure once at compile time (`publish_structure`), emits incremental state snapshots and newly closed structure change blocks whenever state history grows, and periodically re-publishes `waiting_for_child` prompts along with Giskard's published world-sync stream position.

> **Module docstring:** The feedback Giskard sends the action client about the motion statechart of the
running goal.

## Contents

- **Classes:** [`MotionStatechartPayloadKey`](#class-motionstatechartpayloadkey) (0 methods), [`ActionFeedbackPublisher`](#class-actionfeedbackpublisher) (8 methods)

## Classes

### Class `MotionStatechartPayloadKey`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L26-L43`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L26-L43) | **Bases:** `StrEnum` | **Class references:** 6 prod, 5 test

The keys of the motion statechart feedback sent to the action client on top of the
`cramph.reported_statechart.StatechartPayloadKey`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ActionFeedbackPublisher`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L47-L215`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L47-L215) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 9 test

Reports the state of the running motion statechart to the action client.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `executor` | `StatechartExecutor` | *(required)* | The executor holding the motion statechart that is reported on. |
| `action_server` | `ActionServerHandler` | *(required)* | The action server the feedback is sent through. |
| `outgoing_world_updates` | `OutgoingWorldUpdates` | *(required)* | Tells which changes of Giskard's world the running goal published. |
| `node_states_publisher` | `NodeStatesPublisher` | *(required)* | Numbers the node states of every feedback and result, so that the client takes over none older than one it took over. |
| `child_request_repeat_period` | `float` | `0.1` | Seconds after which the feedback is sent again while a node waits for a child, so that a client that could not choose yet is asked again. |
| `last_history_length` | `int` | `field(init=False, default=-1)` | Length of the statechart history at the most recent feedback, used to detect state changes. |
| `sent_change_block_count` | `int` | `field(init=False, default=0)` | How many change blocks of the statechart the feedback covered so far, by sending either the structure or the blocks themselves. |
| `_last_sent_time` | `float` | `field(init=False, default=-float('inf'))` | The `time.monotonic` time the most recent feedback was sent at. |

#### `ActionFeedbackPublisher.publish_structure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L96-L114`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L96-L114) (19 LOC)

```python
def publish_structure(self) -> None
```

**Explanation:** Send the state of the motion statechart together with its structure.

Serializing the structure is expensive, so it is sent once while the goal is
compiled instead of from inside a control cycle.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.last_history_length`, `self.sent_change_block_count`
- Key calls: `self.send`, `len`, `self.executor.statechart.create_structure_copy().to_json`, `self.executor.statechart.create_structure_copy`, `self.create_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:331 (MotionServer.compile_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:719 (statechart_rebuilt_from_the_feedback)`

#### `ActionFeedbackPublisher.publish_if_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L116-L125`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L116-L125) (10 LOC)

```python
def publish_if_changed(self) -> None
```

**Explanation:** Send feedback when the state of the motion statechart changed, and every
`child_request_repeat_period` while a node waits for a child.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.publish`, `self.has_state_changed`, `self._is_child_request_due`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:107 (ControlLoop.run_cycle)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:691 (test_the_running_side_asks_again_while_a_node_waits_for_a_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:692 (test_the_running_side_asks_again_while_a_node_waits_for_a_child)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:702 (test_the_running_side_asks_again_only_once_the_repeat_period_passed)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:703 (test_the_running_side_asks_again_only_once_the_repeat_period_passed)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:785 (test_the_running_side_repeats_nothing_while_no_node_waits_for_a_child)` (+1 more)

#### `ActionFeedbackPublisher._is_child_request_due`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L127-L136`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L127-L136) (10 LOC)

```python
def _is_child_request_due(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether a node waits for a child and `child_request_repeat_period` passed since the most recent feedback.

**Implementation Details:**
- Key calls: `time.monotonic`, `self._nodes_waiting_for_a_child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:123 (ActionFeedbackPublisher.publish_if_changed)`

#### `ActionFeedbackPublisher._nodes_waiting_for_a_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L138-L149`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L138-L149) (12 LOC)

```python
def _nodes_waiting_for_a_child(self) -> list[CompositeNodeChoosingItsChild]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CompositeNodeChoosingItsChild]` — The nodes of the motion statechart waiting for the client to choose their child.

**Implementation Details:**
- Key calls: `self.executor.statechart.get_nodes_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:132 (ActionFeedbackPublisher._is_child_request_due)`, `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:188 (ActionFeedbackPublisher.create_states)`

#### `ActionFeedbackPublisher.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L151-L172`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L151-L172) (22 LOC)

```python
def publish(self) -> None
```

**Explanation:** Send feedback regardless of whether anything changed, with the change blocks the
statechart closed since the structure or the change blocks were sent last.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sent_change_block_count`
- Key calls: `self.send`, `change_block.create_structure_copy().to_json`, `change_block.create_structure_copy`, `len`, `self.create_states`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:125 (ActionFeedbackPublisher.publish_if_changed)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:372 (MotionServer.finish_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:723 (statechart_rebuilt_from_the_feedback)`

#### `ActionFeedbackPublisher.create_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L174-L196`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L174-L196) (23 LOC)

```python
def create_states(self) -> dict[str, Any]
```

**Explanation:** Collect the states of the nodes of the motion statechart, the nodes waiting for
a child, and how far the changes of the goal were published.

**Returns:** `dict[str, Any]` — Returns `states`.

**Implementation Details:**
- Key calls: `to_json`, `self.outgoing_world_updates.published_position_of_goal`, `self.node_states_publisher.report`, `len`, `self._nodes_waiting_for_a_child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:105 (ActionFeedbackPublisher.publish_structure)`, `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:159 (ActionFeedbackPublisher.publish)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:435 (MotionServer.create_states)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:436 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:805 (_run_reporting_the_waiting_nodes)`

#### `ActionFeedbackPublisher.has_state_changed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L198-L206`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L198-L206) (9 LOC)

```python
def has_state_changed(self) -> bool
```

**Explanation:** Whether the statechart history grew since the last feedback.

**Returns:** `bool` — Returns `has_changed`.

**Implementation Details:**
- Mutates state: `self.last_history_length`
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:123 (ActionFeedbackPublisher.publish_if_changed)`

#### `ActionFeedbackPublisher.send`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:L208-L215`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py#L208-L215) (8 LOC)

```python
def send(self, *, data: dict[str, Any]) -> None
```

**Explanation:** Publish the given data as action feedback.

**Parameters:**
- `data`: `dict[str, Any]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._last_sent_time`
- Key calls: `time.monotonic`, `self.action_server.send_feedback`, `json.dumps`, `JsonAction.Feedback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:114 (ActionFeedbackPublisher.publish_structure)`, `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:172 (ActionFeedbackPublisher.publish)`
