[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.state_history`

- **Source:** [`cramph/src/cramph/state_history.py`](../../../../../cramph/src/cramph/state_history.py) (471 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 5 classes, 0 top-level functions, 28 total functions/methods (23 active, 5 test-only, 0 unreferenced)

## Overview

Records the deduplicated timeline of statechart execution snapshots and extracts per-node execution intervals. Defines `StateHistoryItem` (immutable state snapshots plus optional `cancelled_by`/`cancellation_error`), `RunTicks` and `NodeRun` (interval metadata with `failed`, `last_tick`, `overlaps`, `contains`), the `StateHistoryObserver` subscription protocol, and `StateHistory` (append-with-deduplication, observer notification, tick lookup, latest-change diffs, and `get_runs_of_node`).

> **Module docstring:** The recorded sequence of snapshots of a statechart's life cycle and observation state.

## Contents

- **Classes:** [`StateHistoryItem`](#class-statehistoryitem) (6 methods), [`RunTicks`](#class-runticks) (0 methods), [`NodeRun`](#class-noderun) (5 methods), [`StateHistoryObserver`](#class-statehistoryobserver) (1 methods), [`StateHistory`](#class-statehistory) (16 methods)

## Classes

### Class `StateHistoryItem`

**Source:** [`cramph/src/cramph/state_history.py:L25-L120`](../../../../../cramph/src/cramph/state_history.py#L25-L120) | **Decorators:** `@dataclass(kw_only=True, repr=False, eq=False)` | **Class references:** 17 prod, 4 test

A snapshot of a `cramph.statechart.Statechart`'s life cycle and observation
state at one tick.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tick_count` | `int` | *(required)* | The number of ticks run when the snapshot was taken. |
| `life_cycle_state` | `LifeCycleState` | *(required)* | The life cycle state of every node at that tick. |
| `observation_state` | `ObservationState` | *(required)* | The observation state of every node at that tick. |
| `cancelled_by` | `StatechartNode \| None` | `field(default=None, kw_only=True)` | The `cramph.node.CancelStatechart` whose cancellation ended the statechart with this snapshot, None for a snapshot that did not end it. |
| `cancellation_error` | `Exception \| None` | `field(default=None, kw_only=True)` | The exception `cancelled_by` ended the statechart with, which says why it was cancelled; None for a snapshot that did not end it. |

#### `StateHistoryItem.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state_history.py:L58-L64`](../../../../../cramph/src/cramph/state_history.py#L58-L64) (7 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Snapshots the given states, so later mutation of the live states does not affect
this item.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.life_cycle_state`, `self.observation_state`
- Key calls: `self.observation_state.snapshot`, `self.life_cycle_state.snapshot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StateHistoryItem.records`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L66-L71`](../../../../../cramph/src/cramph/state_history.py#L66-L71) (6 LOC)

```python
def records(self, *, node: StatechartNode) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `bool` — Whether `node` had joined the statechart when this snapshot was taken.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/state_history.py:79 (StateHistoryItem.life_cycle_state_of)`, `cramph/src/cramph/state_history.py:89 (StateHistoryItem.observation_state_of)`, `cramph/src/cramph/state_history.py:118 (StateHistoryItem.__repr__)`, `cramph/src/cramph/state_history.py:327 (StateHistory._life_cycle_changes_of_latest_item)`

#### `StateHistoryItem.life_cycle_state_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L73-L81`](../../../../../cramph/src/cramph/state_history.py#L73-L81) (9 LOC)

```python
def life_cycle_state_of(self, *, node: StatechartNode) -> LifeCycleValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart.

**Returns:** `LifeCycleValue` — The life cycle state of `node` in this snapshot, NOT_STARTED if it had not joined the statechart yet.

**Implementation Details:**
- Key calls: `self.records`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:741 (LifeCyclePredicateVariable.truth_value_at_tick)`

#### `StateHistoryItem.observation_state_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L83-L91`](../../../../../cramph/src/cramph/state_history.py#L83-L91) (9 LOC)

```python
def observation_state_of(self, *, node: StatechartNode) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart.

**Returns:** `ObservationStateValue` — What `node` observed in this snapshot, UNKNOWN if it had not joined the statechart yet.

**Implementation Details:**
- Key calls: `self.records`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:803 (ObservationPredicateVariable.truth_value_at_tick)`

#### `StateHistoryItem.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state_history.py:L93-L105`](../../../../../cramph/src/cramph/state_history.py#L93-L105) (13 LOC)

```python
def __eq__(self, other: StateHistoryItem) -> bool
```

**Explanation:** > **Note:** `tick_count` is not compared.

**Parameters:**
- `other`: `StateHistoryItem` — The item to compare against.

**Returns:** `bool` — True if `other` has the same life cycle and observation state and was ended by the same cancellation, if any.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StateHistoryItem.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state_history.py:L107-L120`](../../../../../cramph/src/cramph/state_history.py#L107-L120) (14 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns an unambiguous developer-oriented string representation of the instance.

**Returns:** `str` — The name of every node this snapshot records, mapped to its observation state and life cycle state name.

**Implementation Details:**
- Key calls: `str`, `self.life_cycle_state.keys`, `self.records`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `RunTicks`

**Source:** [`cramph/src/cramph/state_history.py:L124-L137`](../../../../../cramph/src/cramph/state_history.py#L124-L137) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

The tick a node's run started and, once it has ended, the tick it ended on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `start_tick` | `int` | *(required)* | The tick this run started on. |
| `end_tick` | `int \| None` | *(required)* | The tick this run ended on, None while it is still running. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NodeRun`

**Source:** [`cramph/src/cramph/state_history.py:L141-L200`](../../../../../cramph/src/cramph/state_history.py#L141-L200) | **Bases:** `RunTicks` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 50 prod, 2 test

One run of a statechart node, from the tick it started on to the tick it ended or
was reset on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node that ran. |
| `sequence_number` | `int` | *(required)* | Which run of `node` this is, counted from one. |
| `final_state` | `LifeCycleValue` | *(required)* | The life cycle state this run ended in, or the one it is in while it still runs. |

#### `NodeRun.failed`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/state_history.py:L163-L167`](../../../../../cramph/src/cramph/state_history.py#L163-L167) (5 LOC)

```python
@property
def failed(self) -> bool
```

**Explanation:** Returns `True` if `self.final_state == LifeCycleValue.FAILED`, identifying runs that explicitly failed rather than succeeding, running, or being interrupted.

**Returns:** `bool` — Whether this run ended as FAILED.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:254 (FailureDiagnoser.innermost_failed_runs)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:272 (FailureDiagnoser.failed_runs_below)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:489 (FailureDiagnoser.find_causes_shared_by_candidates)`

#### `NodeRun.last_tick`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/state_history.py:L170-L174`](../../../../../cramph/src/cramph/state_history.py#L170-L174) (5 LOC)

```python
@property
def last_tick(self) -> float
```

**Explanation:** Returns `self.end_tick` when the run has ended, or `float("inf")` while `self.end_tick is None` (still active), enabling uniform interval arithmetic in `overlaps`, `contains`, and `ConditionEdges`.

**Returns:** `float` — The tick this run ended on, infinity while it still runs.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 5, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:526 (FailureDiagnoser.failed_trials_during)`
- Intra-package callers: `cramph/src/cramph/state_history.py:182 (NodeRun.overlaps)`, `cramph/src/cramph/state_history.py:189 (NodeRun.contains)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:812 (test_a_failed_trial_records_the_statement_it_tried_and_when)`

#### `NodeRun.overlaps`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/state_history.py:L176-L182`](../../../../../cramph/src/cramph/state_history.py#L176-L182) (7 LOC)

```python
def overlaps(self, *, other: NodeRun) -> bool
```

**Explanation:** Checks whether two runs were active concurrently (`self.start_tick < other.last_tick and other.start_tick < self.last_tick`), using strict inequality so a run ending on the exact tick another starts does not count as overlapping.

**Parameters:**
- `other`: `NodeRun` — Another run.

**Returns:** `bool` — Whether each run started before the other ended. A run that ends on the tick the other starts ended before it.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:61 (ConflictEdges.find_edges)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:194 (test_runs_that_only_touch_at_one_tick_do_not_overlap)`

#### `NodeRun.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/state_history.py:L184-L189`](../../../../../cramph/src/cramph/state_history.py#L184-L189) (6 LOC)

```python
def contains(self, *, other: NodeRun) -> bool
```

**Explanation:** Returns `True` when `other` started at or after `self.start_tick` and ended at or before `self.last_tick` (`self.start_tick <= other.start_tick and other.last_tick <= self.last_tick`). Used cross-package in `coraplex` failure diagnosis to correlate nested or concurrent runs.

**Parameters:**
- `other`: `NodeRun` — Another run.

**Returns:** `bool` — Whether `other` started and ended while this run was active.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:274 (FailureDiagnoser.failed_runs_below)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:491 (FailureDiagnoser.find_causes_shared_by_candidates)`

#### `NodeRun.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state_history.py:L191-L200`](../../../../../cramph/src/cramph/state_history.py#L191-L200) (10 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Returns a human-readable string representation of the instance.

**Returns:** `str` — The type and name of the node, which run this is, its ticks and its final state.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `StateHistoryObserver`

**Source:** [`cramph/src/cramph/state_history.py:L204-L215`](../../../../../cramph/src/cramph/state_history.py#L204-L215) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 12 test

Observes the snapshots a `StateHistory` records.

#### `StateHistoryObserver.on_state_change`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L210-L215`](../../../../../cramph/src/cramph/state_history.py#L210-L215) (6 LOC)

```python
@abstractmethod
def on_state_change(self, *, history: StateHistory) -> None
```

**Explanation:** Observe the newest snapshot after it has been appended.

**Parameters:**
- `history`: `StateHistory` — The history containing the changed state.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `cramph/src/cramph/state_history.py:271 (StateHistory.append)`

### Class `StateHistory`

**Source:** [`cramph/src/cramph/state_history.py:L219-L471`](../../../../../cramph/src/cramph/state_history.py#L219-L471) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 10 test

The recorded sequence of `StateHistoryItem` snapshots of a
`cramph.statechart.Statechart`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `items` | `list[StateHistoryItem]` | `field(default_factory=list)` | The snapshots in the order in which they were recorded, without consecutive duplicates. |
| `observers` | `list[StateHistoryObserver]` | `field(default_factory=list, init=False, repr=False, compare=False)` | The observers subscribed to newly recorded snapshots. |

#### `StateHistory.add_observer`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/state_history.py:L238-L246`](../../../../../cramph/src/cramph/state_history.py#L238-L246) (9 LOC)

```python
def add_observer(self, *, observer: StateHistoryObserver) -> None
```

**Explanation:** Subscribe an observer once by identity.

**Parameters:**
- `observer`: `StateHistoryObserver` — The observer to notify when a changed state is recorded.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.observers.append`, `any`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (17 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 17)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:649 (test_a_plan_releases_its_trial_copy_even_when_an_observer_fails)`, `test/cramph_test/test_statechart/test_reported_node_states.py:247 (test_the_observers_of_the_copy_learn_the_reported_tick)`, `test/cramph_test/test_statechart/test_reported_node_states.py:301 (test_a_report_taken_over_twice_is_recorded_once)`, `test/cramph_test/test_statechart/test_state_history_observers.py:74 (ObserverReplacement.on_state_change)`, `test/cramph_test/test_statechart/test_state_history_observers.py:112 (test_history_notifies_only_when_a_snapshot_changes)` (+12 more)

#### `StateHistory.remove_observer`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/state_history.py:L248-L256`](../../../../../cramph/src/cramph/state_history.py#L248-L256) (9 LOC)

```python
def remove_observer(self, *, observer: StateHistoryObserver) -> None
```

**Explanation:** Remove an observer's subscription if it is present.

**Parameters:**
- `observer`: `StateHistoryObserver` — The observer whose subscription should end.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/cramph_test/test_statechart/test_state_history_observers.py:73 (ObserverReplacement.on_state_change)`, `test/cramph_test/test_statechart/test_state_history_observers.py:169 (test_history_removes_only_the_owned_observer)`, `test/cramph_test/test_statechart/test_state_history_observers.py:170 (test_history_removes_only_the_owned_observer)`

#### `StateHistory.append`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L258-L271`](../../../../../cramph/src/cramph/state_history.py#L258-L271) (14 LOC)

```python
def append(self, *, next_item: StateHistoryItem) -> None
```

**Explanation:** Appends `next_item` and notifies the observers, unless it is equal to the last
recorded item, in which case it is dropped to avoid storing consecutive
duplicates.

**Parameters:**
- `next_item`: `StateHistoryItem` — The snapshot to append.

**Returns:** `None`

**Implementation Details:**
- Key calls: `tuple`, `observer.on_state_change`, `self.items.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/compiler.py:156 (StatechartCompiler.compile)`, `cramph/src/cramph/reported_statechart.py:137 (ReportedNodeStates.apply_to)`, `cramph/src/cramph/statechart.py:890 (Statechart.tick)`, `cramph/src/cramph/statechart.py:1004 (Statechart._end_if_cancelled)`
- Test references: `test/cramph_test/test_statechart/test_state_history_observers.py:103 (append_snapshot)`

#### `StateHistory.latest_item`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L274-L280`](../../../../../cramph/src/cramph/state_history.py#L274-L280) (7 LOC)

```python
@property
def latest_item(self) -> StateHistoryItem | None
```

**Explanation:** Implementation defined in source.

**Returns:** `StateHistoryItem | None` — The snapshot recorded last, or None while this history is empty.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 17)
- Intra-package callers: `cramph/src/cramph/node_runs.py:50 (StatechartRuns.newest_tick)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:114 (HistoryGanttChartPlotter.total_ticks)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:211 (HistoryGanttChartPlotter.plot_gantt_chart)`, `cramph/src/cramph/state_history.py:266 (StateHistory.append)`, `cramph/src/cramph/state_history.py:319 (StateHistory._life_cycle_changes_of_latest_item)`
- Test references: `test/coraplex_test/test_plan/test_plan_execution.py:262 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/cramph_test/test_orm/test_orm.py:220 (TestStatechartSurvivesRoundTrip.test_cancellation_error_is_read_back_with_a_copy_of_the_node_it_names)`, `test/cramph_test/test_orm/test_orm.py:221 (TestStatechartSurvivesRoundTrip.test_cancellation_error_is_read_back_with_a_copy_of_the_node_it_names)`, `test/cramph_test/test_statechart/test_gantt_plotter_layout.py:193 (test_x_axis_units_ticks_vs_seconds)`, `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:70 (test_the_bars_of_a_late_node_span_the_ticks_it_was_recorded_at)` (+12 more)

#### `StateHistory.item_before_latest`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L283-L290`](../../../../../cramph/src/cramph/state_history.py#L283-L290) (8 LOC)

```python
@property
def item_before_latest(self) -> StateHistoryItem | None
```

**Explanation:** Computes and returns the `item_before_latest` value via `len`.

**Returns:** `StateHistoryItem | None` — The snapshot recorded right before `latest_item`, or None while fewer than two were recorded.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/state_history.py:322 (StateHistory._life_cycle_changes_of_latest_item)`
- Test references: `test/cramph_test/test_statechart/test_state_history_observers.py:127 (test_an_empty_history_has_no_latest_item)`, `test/cramph_test/test_statechart/test_state_history_observers.py:138 (test_item_before_latest_is_the_snapshot_recorded_before_the_latest)`

#### `StateHistory.nodes_started_in_latest_item`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/state_history.py:L292-L301`](../../../../../cramph/src/cramph/state_history.py#L292-L301) (10 LOC)

```python
def nodes_started_in_latest_item(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The nodes the newest snapshot shows running, or past running, that had not started in the snapshot before it, in index order.

**Implementation Details:**
- Key calls: `self._life_cycle_changes_of_latest_item`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/cramph_test/test_statechart/test_state_history_observers.py:461 (test_a_node_that_just_started_is_among_those_started_in_the_newest_snapshot)`

#### `StateHistory.nodes_ended_in_latest_item`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/state_history.py:L303-L312`](../../../../../cramph/src/cramph/state_history.py#L303-L312) (10 LOC)

```python
def nodes_ended_in_latest_item(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — The nodes that reached a terminal life cycle state in the newest snapshot, in index order.

**Implementation Details:**
- Key calls: `self._life_cycle_changes_of_latest_item`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:586 (_FailsWhenThePlanEnds.on_state_change)`, `test/cramph_test/test_statechart/test_state_history_observers.py:462 (test_a_node_that_just_started_is_among_those_started_in_the_newest_snapshot)`, `test/cramph_test/test_statechart/test_state_history_observers.py:477 (test_a_node_that_just_ended_is_among_those_ended_in_the_newest_snapshot)`

#### `StateHistory._life_cycle_changes_of_latest_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L314-L339`](../../../../../cramph/src/cramph/state_history.py#L314-L339) (26 LOC)

```python
def _life_cycle_changes_of_latest_item(self) -> list[LifeCycleChange]
```

**Explanation:** Diffs `self.latest_item` against `self.item_before_latest` across every node in `current.life_cycle_state.keys()`, treating newly joined nodes (unrecorded in `previous`) as transitioning from `LifeCycleValue.NOT_STARTED`, and emits a `LifeCycleChange` for every node whose state changed.

**Returns:** `list[LifeCycleChange]` — Every change of a life cycle state from the snapshot before the newest one to the newest one; a node that joined since changed from not started.

**Implementation Details:**
- Key calls: `current.life_cycle_state.keys`, `previous.records`, `changes.append`, `LifeCycleChange`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/state_history.py:299 (StateHistory.nodes_started_in_latest_item)`, `cramph/src/cramph/state_history.py:310 (StateHistory.nodes_ended_in_latest_item)`

#### `StateHistory.get_life_cycle_history_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/state_history.py:L341-L352`](../../../../../cramph/src/cramph/state_history.py#L341-L352) (12 LOC)

```python
def get_life_cycle_history_of_node(self, *, node: StatechartNode) -> list[LifeCycleValue]
```

**Explanation:** Extracts `[item.life_cycle_state[node] for item in self.items_recording(node=node)]`, returning the ordered sequence of recorded `LifeCycleValue` states for `node` since it joined the statechart.

**Parameters:**
- `node`: `StatechartNode` — The node to fetch the recorded life cycle state for.

**Returns:** `list[LifeCycleValue]` — The recorded life cycle state of `node` at every tick since it joined, in order.

**Implementation Details:**
- Key calls: `self.items_recording`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 25)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:512 (FailureHandlingDemonstration.print_what_happened)`
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:161 (_run_count)`, `test/cramph_test/test_statechart/test_control_structure_node.py:79 (_start_order)`, `test/cramph_test/test_statechart/test_failure_handling.py:172 (_life_cycle_changes_of)`, `test/cramph_test/test_statechart/test_growing_a_compiled_statechart.py:177 (test_the_history_of_an_added_node_starts_when_it_joined)`, `test/cramph_test/test_statechart/test_repeat_until.py:126 (test_repeat_until_puts_the_task_back_to_not_started)` (+20 more)

#### `StateHistory.get_observation_history_of_node`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`cramph/src/cramph/state_history.py:L354-L365`](../../../../../cramph/src/cramph/state_history.py#L354-L365) (12 LOC)

```python
def get_observation_history_of_node(self, *, node: StatechartNode) -> list[ObservationStateValue]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to fetch the recorded observation state for.

**Returns:** `list[ObservationStateValue]` — The recorded observation state of `node` at every tick since it joined, in order.

**Implementation Details:**
- Key calls: `self.items_recording`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (25 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 25)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:877 (TestStatechartLogic.test_statechart)`, `test/cramph_test/test_statechart/test_statechart.py:892 (TestStatechartLogic.test_statechart)`, `test/cramph_test/test_statechart/test_statechart.py:907 (TestStatechartLogic.test_statechart)`, `test/cramph_test/test_statechart/test_statechart.py:922 (TestStatechartLogic.test_statechart)`, `test/cramph_test/test_statechart/test_statechart.py:962 (TestStatechartLogic.test_goal)` (+20 more)

#### `StateHistory.snapshot_at_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L367-L372`](../../../../../cramph/src/cramph/state_history.py#L367-L372) (6 LOC)

```python
def snapshot_at_tick(self, *, tick: int) -> StateHistoryItem
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tick`: `int` — A tick the history covers.

**Returns:** `StateHistoryItem` — The state at `tick`: the last snapshot taken at or before it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:741 (LifeCyclePredicateVariable.truth_value_at_tick)`, `cramph/src/cramph/node.py:803 (ObservationPredicateVariable.truth_value_at_tick)`

#### `StateHistory.last_known_observation_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L374-L390`](../../../../../cramph/src/cramph/state_history.py#L374-L390) (17 LOC)

```python
def last_known_observation_of(self, *, node: StatechartNode, tick: int) -> ObservationStateValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart.
- `tick`: `int` — A tick the history covers.

**Returns:** `ObservationStateValue` — The latest observation other than UNKNOWN `node` took at or before `tick`, UNKNOWN if it took none.

**Implementation Details:**
- Key calls: `item.observation_state_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:807 (ObservationPredicateVariable.truth_value_at_tick)`

#### `StateHistory.items_recording`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L392-L401`](../../../../../cramph/src/cramph/state_history.py#L392-L401) (10 LOC)

```python
def items_recording(self, *, node: StatechartNode) -> list[StateHistoryItem]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `list[StateHistoryItem]` — The snapshots taken since `node` joined the statechart, in order.

**Implementation Details:**
- Key calls: `history_item.records`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/plotters/gantt_chart_plotter.py:129 (HistoryGanttChartPlotter.life_cycle_spans)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:141 (HistoryGanttChartPlotter.observation_spans)`, `cramph/src/cramph/plotters/gantt_chart_plotter.py:348 (HistoryGanttChartPlotter._plot_final_state_column)`, `cramph/src/cramph/state_history.py:351 (StateHistory.get_life_cycle_history_of_node)`, `cramph/src/cramph/state_history.py:364 (StateHistory.get_observation_history_of_node)`, `cramph/src/cramph/state_history.py:410 (StateHistory.get_current_run_ticks_of_node)` (+1 more)
- Test references: `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:80 (test_the_observation_bars_of_a_late_node_start_when_it_joined)`

#### `StateHistory.get_current_run_ticks_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L403-L416`](../../../../../cramph/src/cramph/state_history.py#L403-L416) (14 LOC)

```python
def get_current_run_ticks_of_node(self, *, node: StatechartNode) -> RunTicks | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `RunTicks | None` — The start and, once reached, end tick of `node`'s most recent run since its last reset, or None if it has not started since then (or this history is still empty).

**Implementation Details:**
- Key calls: `self.get_runs_of_node`, `self.items_recording`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `cramph/src/cramph/node.py:1897 (StatechartNode.start_time)`, `cramph/src/cramph/node.py:1909 (StatechartNode.end_time)`, `cramph/src/cramph/plotters/interactive_graph.py:118 (StatechartGraphVisualizer._node_details)`
- Test references: `test/cramph_test/test_statechart/test_composite_node_choosing_its_child.py:549 (_start_tick)`, `test/cramph_test/test_statechart/test_gantt_plotter_of_a_grown_statechart.py:57 (test_the_bars_of_a_late_node_span_the_ticks_it_was_recorded_at)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:843 (test_branches_that_chose_before_they_were_sent_start_together_unasked)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:959 (test_a_branch_handed_its_child_starts_it_with_the_child_of_the_branch_that_asked)`

#### `StateHistory.get_runs_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/state_history.py:L418-L468`](../../../../../cramph/src/cramph/state_history.py#L418-L468) (51 LOC)

```python
def get_runs_of_node(self, *, node: StatechartNode) -> list[NodeRun]
```

**Explanation:** Scans `items_recording(node=node)` chronologically to partition `node`'s history into `NodeRun` intervals: opens a run when `node` leaves `NOT_STARTED` (from a non-terminal prior state), closes it with `end_tick = item.tick_count` either upon reaching any terminal state (`final_state=state`) or upon resetting back to `NOT_STARTED` (`final_state=previous_state`), and emits an open run (`end_tick=None`) if still active at the latest snapshot.

**Parameters:**
- `node`: `StatechartNode` — The node to look up.

**Returns:** `list[NodeRun]` — Every run of `node`, in order: each starts when it leaves NOT_STARTED and ends when it reaches a final state or is reset.

**Implementation Details:**
- Key calls: `runs.append`, `NodeRun`, `len`, `self.items_recording`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `cramph/src/cramph/node_runs.py:34 (StatechartRuns.runs_by_node)`, `cramph/src/cramph/state_history.py:416 (StateHistory.get_current_run_ticks_of_node)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:808 (test_a_failed_trial_records_the_statement_it_tried_and_when)`

#### `StateHistory.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/state_history.py:L470-L471`](../../../../../cramph/src/cramph/state_history.py#L470-L471) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns `len(self.items)`, the number of distinct deduplicated `StateHistoryItem` snapshots currently recorded.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
