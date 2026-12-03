[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.reported_statechart`

- **Source:** [`cramph/src/cramph/reported_statechart.py`](../../../../../cramph/src/cramph/reported_statechart.py) (302 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 5 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements cross-process statechart synchronization using `krrood_synchronization` streams (`StatechartPayloadKey`, `ReportedNodeStates`, `NodeStatesPublisher`, `NodeStatesReceiver`, `ReportedStatechart`). Encodes per-tick life-cycle, observation, and last-observation vectors keyed by stable `_node_id` values with monotonic `StreamPosition` sequence numbers, protects concurrent ROS feedback/result application with thread locks and duplicate/stale-message filtering, and incrementally replays structure `CHANGE_BLOCKS` into a remote copy (used by `statechart_inspector.py`, `giskardpy` ROS bridges, and `coraplex`).

> **Module docstring:** The copy of a statechart a server runs, rebuilt from the payloads it reports the
statechart in, see `StatechartPayloadKey`.

## Contents

- **Classes:** [`StatechartPayloadKey`](#class-statechartpayloadkey) (0 methods), [`ReportedNodeStates`](#class-reportednodestates) (3 methods), [`NodeStatesPublisher`](#class-nodestatespublisher) (3 methods), [`NodeStatesReceiver`](#class-nodestatesreceiver) (2 methods), [`ReportedStatechart`](#class-reportedstatechart) (1 methods)

## Classes

### Class `StatechartPayloadKey`

**Source:** [`cramph/src/cramph/reported_statechart.py:L31-L57`](../../../../../cramph/src/cramph/reported_statechart.py#L31-L57) | **Bases:** `StrEnum` | **Class references:** 19 prod, 19 test

The keys of the payloads that report on a statechart a server runs for a goal, and
of the messages a client answers them with.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReportedNodeStates`

**Source:** [`cramph/src/cramph/reported_statechart.py:L64-L159`](../../../../../cramph/src/cramph/reported_statechart.py#L64-L159) | **Bases:** `Message` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

The states of the nodes of a statechart at one tick, naming every node by its id, so
that a copy holding the nodes at other indices takes them over. Its position tells a
receiver whether it is older than a report it already took over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tick_count` | `int` | *(required)* | The tick the states were taken at. |
| `node_ids` | `list[str]` | *(required)* | The id of every reported node, in the order of the values. |
| `life_cycle_values` | `list[float]` | *(required)* | The life cycle value of every node of `node_ids`. |
| `observation_values` | `list[float]` | *(required)* | The observation value of every node of `node_ids`. |
| `last_observation_values` | `list[float]` | *(required)* | The observation every node of `node_ids` took most recently. |

#### `ReportedNodeStates.from_statechart`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L97-L119`](../../../../../cramph/src/cramph/reported_statechart.py#L97-L119) (23 LOC)

```python
@classmethod
def from_statechart(cls, *, statechart: Statechart, tick_count: int, position: StreamPosition) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statechart`: `Statechart` — The statechart whose states are reported.
- `tick_count`: `int` — The tick the states are taken at.
- `position`: `StreamPosition` — Where the report sits in the stream of its publisher.

**Returns:** `Self` — The states of every node of `statechart`, or of no node if `statechart` `cramph.statechart.Statechart.is_broken`, since it may hold nodes of a change block no receiver was sent.

**Implementation Details:**
- Key calls: `cls`, `statechart.life_cycle_state.data[indices].tolist`, `statechart.observation_state.data[indices].tolist`, `statechart.last_observation_state.data[indices].tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:196 (NodeStatesPublisher.report)`

#### `ReportedNodeStates.apply_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L121-L143`](../../../../../cramph/src/cramph/reported_statechart.py#L121-L143) (23 LOC)

```python
def apply_to(self, *, statechart: Statechart) -> None
```

**Explanation:** Write the reported states into the nodes of `statechart` with the same ids, and
record them in its history, which tells its observers. A node of `statechart`
that is not reported keeps its state.

**Parameters:**
- `statechart`: `Statechart`

**Returns:** `None`

**Implementation Details:**
- Key calls: `statechart.state_history.append`, `StateHistoryItem`, `self._indices_in`
- Raises: `ReportedNodeNotInStatechartError` (If a reported node is not in `statechart`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 36)
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:231 (NodeStatesReceiver.take_over)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:332 (setup_multi_robot_apartment)`, `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:444 (physically_simulated_block_context)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:666 (tracy_turning_its_tool)`, `test/cramph_test/test_statechart/test_reported_node_states.py:154 (test_the_reported_states_reach_the_nodes_of_the_copy)`, `test/cramph_test/test_statechart/test_reported_node_states.py:187 (test_a_node_at_another_index_on_the_server_takes_over_its_own_state)` (+31 more)

#### `ReportedNodeStates._indices_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L145-L159`](../../../../../cramph/src/cramph/reported_statechart.py#L145-L159) (15 LOC)

```python
def _indices_in(self, *, statechart: Statechart) -> list[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statechart`: `Statechart`

**Returns:** `list[int]` — The index every node of `node_ids` has in `statechart`.

**Implementation Details:**
- Key calls: `ReportedNodeNotInStatechartError`, `zip`, `statechart.find_node_by_id`
- Raises: `ReportedNodeNotInStatechartError` (If a reported node is not in `statechart`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:130 (ReportedNodeStates.apply_to)`

### Class `NodeStatesPublisher`

**Source:** [`cramph/src/cramph/reported_statechart.py:L163-L202`](../../../../../cramph/src/cramph/reported_statechart.py#L163-L202) | **Bases:** `StreamPublisher` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 15 test

Reports the node states of the statecharts a process runs, numbering every report
by its position in one stream.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sender` | `Sender` | *(required)* | The node of the process that sends the reports. |
| `_origin` | `MessageOrigin` | `field(init=False, repr=False)` | The publisher every report comes from. |

#### `NodeStatesPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/reported_statechart.py:L179-L183`](../../../../../cramph/src/cramph/reported_statechart.py#L179-L183) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Names `sender` as the publisher of a stream of its own.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._origin`
- Key calls: `MessageOrigin`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NodeStatesPublisher.origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L186-L187`](../../../../../cramph/src/cramph/reported_statechart.py#L186-L187) (2 LOC)

```python
@property
def origin(self) -> MessageOrigin
```

**Explanation (Inherited from `krrood_synchronization.stream_participants.StreamPublisher.origin`):** The publisher every message of this stream comes from.

Read-only property returning `self._origin`.

**Returns:** `MessageOrigin` — Returns `self._origin`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood_synchronization.stream_participants.StreamPublisher.origin`
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:199 (NodeStatesPublisher.report)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:278 (PublicationProgressMimic.latest_published_position)`

#### `NodeStatesPublisher.report`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L189-L202`](../../../../../cramph/src/cramph/reported_statechart.py#L189-L202) (14 LOC)

```python
def report(self, *, statechart: Statechart, tick_count: int) -> ReportedNodeStates
```

**Explanation:** Snapshots every node's life-cycle, observation, and last-observation states from `statechart` at `tick_count` via `ReportedNodeStates.from_statechart`, assigns the next monotonic sequence number on `self.origin` via `assign_next_sequence_number`, and returns the sequenced `ReportedNodeStates` message for ROS or IPC transmission. Used by `giskardpy` action servers.

**Parameters:**
- `statechart`: `Statechart` — The statechart whose states are reported.
- `tick_count`: `int` — The tick the states are taken at.

**Returns:** `ReportedNodeStates` — The states of every node of `statechart`, at the position after the report numbered last.

**Implementation Details:**
- Key calls: `self.assign_next_sequence_number`, `ReportedNodeStates.from_statechart`, `StreamPosition`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 16)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:182 (ActionFeedbackPublisher.create_states)`
- Test references: `test/cramph_test/test_statechart/test_reported_node_states.py:86 (ServerAndCopy.report)`, `test/cramph_test/test_statechart/test_reported_node_states.py:154 (test_the_reported_states_reach_the_nodes_of_the_copy)`, `test/cramph_test/test_statechart/test_reported_node_states.py:187 (test_a_node_at_another_index_on_the_server_takes_over_its_own_state)`, `test/cramph_test/test_statechart/test_reported_node_states.py:204 (test_a_node_the_server_does_not_report_keeps_its_state)`, `test/cramph_test/test_statechart/test_reported_node_states.py:218 (test_a_reported_node_the_copy_does_not_hold_is_rejected)` (+11 more)

### Class `NodeStatesReceiver`

**Source:** [`cramph/src/cramph/reported_statechart.py:L206-L247`](../../../../../cramph/src/cramph/reported_statechart.py#L206-L247) | **Bases:** `StreamReceiver` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 7 test

Takes over the reported node states into a copy of the statechart, each report at
most once and never one older than a report it took over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_take_over_lock` | `threading.Lock` | `field(default_factory=threading.Lock, init=False, repr=False)` | Keeps a report taken over on one thread from overwriting a later one taken over on another, such as the feedback and the result of a goal. |

#### `NodeStatesReceiver.take_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L220-L232`](../../../../../cramph/src/cramph/reported_statechart.py#L220-L232) (13 LOC)

```python
def take_over(self, *, report: ReportedNodeStates, statechart: Statechart) -> None
```

**Explanation:** Applies `report` to `statechart`, see `ReportedNodeStates.apply_to`,
unless this receiver took over `report` or a later report of its publisher.

**Parameters:**
- `report`: `ReportedNodeStates`
- `statechart`: `Statechart`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.contains`, `report.apply_to`, `self.record_applied`
- Raises: `ReportedNodeNotInStatechartError` (If a reported node is not in `statechart`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:244 (NodeStatesReceiver.take_over_node_states)`
- Test references: `test/cramph_test/test_statechart/test_reported_node_states.py:285 (test_a_report_older_than_one_taken_over_is_skipped)`, `test/cramph_test/test_statechart/test_reported_node_states.py:286 (test_a_report_older_than_one_taken_over_is_skipped)`, `test/cramph_test/test_statechart/test_reported_node_states.py:305 (test_a_report_taken_over_twice_is_recorded_once)`, `test/cramph_test/test_statechart/test_reported_node_states.py:306 (test_a_report_taken_over_twice_is_recorded_once)`

#### `NodeStatesReceiver.take_over_node_states`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L234-L247`](../../../../../cramph/src/cramph/reported_statechart.py#L234-L247) (14 LOC)

```python
def take_over_node_states(self, *, payload: dict[str, Any], statechart: Statechart) -> None
```

**Explanation:** Deserializes `payload[StatechartPayloadKey.NODE_STATES]` via `from_json` into a `ReportedNodeStates` message and delegates to `take_over`, which atomically acquires `_take_over_lock`, skips already-seen or older stream positions (`contains`), applies states into `statechart` by `_node_id`, and records the stream position. Used by `ReportedStatechart` and cross-package ROS clients.

**Contract (Docstring):** Takes over the report `payload` carries under
`StatechartPayloadKey.NODE_STATES`, see `take_over`.

**Parameters:**
- `payload`: `dict[str, Any]`
- `statechart`: `Statechart`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.take_over`, `from_json`
- Raises: `ReportedNodeNotInStatechartError` (If a reported node is not in `statechart`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:224 (GiskardClientExecutor.execute)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:268 (GiskardClientExecutor._send_action_goal_choosing_children.answer)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:294 (GiskardClientExecutor._take_over_result)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:302 (GiskardClientExecutor._take_over_result)`
- Intra-package callers: `cramph/src/cramph/reported_statechart.py:300 (ReportedStatechart.take_over)`
- Test references: `test/cramph_test/test_statechart/test_reported_node_states.py:320 (test_the_node_states_of_a_payload_are_taken_over)`, `test/giskardpy_test/test_ros2_stuff/test_state_updates.py:126 (ClientFollowingTheStates._follow)`

### Class `ReportedStatechart`

**Source:** [`cramph/src/cramph/reported_statechart.py:L254-L302`](../../../../../cramph/src/cramph/reported_statechart.py#L254-L302) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 8 test

A copy of the statechart a server reports on, holding the structure and the states
of the payloads it took over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart \| None` | `None` | The copy, None until a payload carried the structure of a statechart. |
| `goal_id` | `int \| None` | `field(default=None, init=False)` | The goal of the server whose structure `statechart` was built from. |
| `node_states_receiver` | `NodeStatesReceiver` | `field(default_factory=NodeStatesReceiver, init=False, repr=False)` | Takes over the reported node states into `statechart`. |

#### `ReportedStatechart.take_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/reported_statechart.py:L277-L302`](../../../../../cramph/src/cramph/reported_statechart.py#L277-L302) (26 LOC)

```python
def take_over(self, *, payload: dict[str, Any]) -> None
```

**Explanation:** Synchronizes `self.statechart` from a server feedback `payload`: when `GOAL_ID` changes, ignores the payload unless `STATECHART` is present, otherwise deserializes a fresh `Statechart` into a blank `World`, updates `self.goal_id`, and resets `self.node_states_receiver`. Replays any `CHANGE_BLOCKS` via `apply_change_block_from_json`, refreshes transition graph edges via `compiler.add_transitions()`, and applies `NODE_STATES` through `node_states_receiver.take_over_node_states`.

**Contract (Docstring):** Take over the structure, the changes to it and the states `payload` reports.

A payload of a goal whose structure this copy did not receive is ignored, since
its states belong to nodes this copy does not know. A structure repeated for the
goal of this copy is ignored too.

**Parameters:**
- `payload`: `dict[str, Any]` — A payload of the server.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.goal_id`, `self.node_states_receiver`, `self.statechart`
- Key calls: `self.node_states_receiver.take_over_node_states`, `self.statechart.compiler.add_transitions`, `payload.get`, `self.statechart.apply_change_block_from_json`, `Statechart.from_json`, `StatechartContext`, `World`, `NodeStatesReceiver`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 8)
- Intra-package callers: `cramph/src/cramph/plotters/statechart_inspector.py:265 (DotGraphViewer.handle_new_message)`
- Test references: `test/cramph_test/test_statechart/test_reported_statechart.py:95 (test_states_reported_before_any_structure_are_ignored)`, `test/cramph_test/test_statechart/test_reported_statechart.py:115 (test_states_of_a_goal_whose_structure_was_not_received_are_ignored)`, `test/cramph_test/test_statechart/test_reported_statechart.py:123 (test_states_of_a_goal_whose_structure_was_not_received_are_ignored)`, `test/cramph_test/test_statechart/test_reported_statechart.py:148 (test_a_structure_received_twice_keeps_the_states_taken_over)`, `test/cramph_test/test_statechart/test_reported_statechart.py:149 (test_a_structure_received_twice_keeps_the_states_taken_over)` (+3 more)
