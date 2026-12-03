[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.node_runs`

- **Source:** [`cramph/src/cramph/node_runs.py`](../../../../../cramph/src/cramph/node_runs.py) (68 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Provides `StatechartRuns`, a lightweight cached index over a `Statechart`'s `StateHistory` mapping every node to its chronological list of `NodeRun` intervals (`runs_by_node`, `all_runs`, `newest_tick`, `latest_run_started_at_or_before`, `latest_run_of_node`). Used by `causal_edges.py`, `coraplex` failure diagnosis (`FailureDiagnoser`), and `giskardpy` (`ConflictEdges`) to query execution intervals cleanly without rescanning snapshots.

> **Module docstring:** The runs of a statechart's nodes, indexed by node, as its state history recorded them.

## Contents

- **Classes:** [`StatechartRuns`](#class-statechartruns) (5 methods)

## Classes

### Class `StatechartRuns`

**Source:** [`cramph/src/cramph/node_runs.py:L18-L68`](../../../../../cramph/src/cramph/node_runs.py#L18-L68) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 8 test

Every run of every node of a statechart, as its state history recorded them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `statechart` | `Statechart` | *(required)* | The statechart whose history is read. |

#### `StatechartRuns.runs_by_node`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node_runs.py:L29-L36`](../../../../../cramph/src/cramph/node_runs.py#L29-L36) (8 LOC)

```python
@cached_property
def runs_by_node(self) -> dict[StatechartNode, list[NodeRun]]
```

**Explanation:** Cached property returning `{node: self.statechart.state_history.get_runs_of_node(node=node) for node in self.statechart.nodes}`.

**Returns:** `dict[StatechartNode, list[NodeRun]]` — The runs of each node of the statechart, in the order they started.

**Implementation Details:**
- Key calls: `self.statechart.state_history.get_runs_of_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 2)
- Intra-package callers: `cramph/src/cramph/causal_edges.py:47 (WorldAccessOfNodes.world_access_of_each_node)`, `cramph/src/cramph/causal_edges.py:195 (ConditionEdges.find_edges)`, `cramph/src/cramph/node_runs.py:43 (StatechartRuns.all_runs)`, `cramph/src/cramph/node_runs.py:60 (StatechartRuns.latest_run_started_at_or_before)`, `cramph/src/cramph/node_runs.py:68 (StatechartRuns.latest_run_of_node)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:56 (test_a_node_that_ran_once_has_one_run_ending_in_its_final_state)`, `test/cramph_test/test_statechart/test_causal_edges.py:83 (test_the_run_of_a_child_is_part_of_the_run_of_its_parent)`

#### `StatechartRuns.all_runs`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node_runs.py:L39-L43`](../../../../../cramph/src/cramph/node_runs.py#L39-L43) (5 LOC)

```python
@cached_property
def all_runs(self) -> list[NodeRun]
```

**Explanation:** Cached property flattening `self.runs_by_node.values()` into a single list containing every recorded `NodeRun` across all nodes in the statechart. Queried across `causal_edges.py`, `coraplex` `FailureDiagnoser`, and `giskardpy` `ConflictEdges`.

**Returns:** `list[NodeRun]` — Every run of every node.

**Implementation Details:**
- Key calls: `self.runs_by_node.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 3, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:253 (FailureDiagnoser.innermost_failed_runs)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:271 (FailureDiagnoser.failed_runs_below)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:290 (FailureDiagnoser.active_runs_moving)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:488 (FailureDiagnoser.find_causes_shared_by_candidates)`, `giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:54 (ConflictEdges.find_edges)`
- Intra-package callers: `cramph/src/cramph/causal_edges.py:170 (ContainmentEdges.find_edges)`, `cramph/src/cramph/causal_edges.py:232 (WorldStateEdges.find_edges)`, `cramph/src/cramph/causal_edges.py:303 (WorldChanges.from_runs)`

#### `StatechartRuns.newest_tick`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node_runs.py:L46-L50`](../../../../../cramph/src/cramph/node_runs.py#L46-L50) (5 LOC)

```python
@property
def newest_tick(self) -> int
```

**Explanation:** Returns `self.statechart.state_history.latest_item.tick_count`, exposing the tick index of the most recent recorded snapshot for open-run duration queries and diagnosis.

**Returns:** `int` — The tick of the newest snapshot of the statechart.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:291 (FailureDiagnoser.active_runs_moving)`

#### `StatechartRuns.latest_run_started_at_or_before`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/node_runs.py:L52-L61`](../../../../../cramph/src/cramph/node_runs.py#L52-L61) (10 LOC)

```python
def latest_run_started_at_or_before(self, *, node: StatechartNode, tick: float) -> NodeRun | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart.
- `tick`: `float` — A tick.

**Returns:** `NodeRun | None` — The last run of `node` that started at or before `tick`, None if none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/causal_edges.py:174 (ContainmentEdges.find_edges)`, `cramph/src/cramph/causal_edges.py:201 (ConditionEdges.find_edges)`

#### `StatechartRuns.latest_run_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/node_runs.py:L63-L68`](../../../../../cramph/src/cramph/node_runs.py#L63-L68) (6 LOC)

```python
def latest_run_of_node(self, *, node: StatechartNode) -> NodeRun
```

**Explanation:** Returns the most recent `NodeRun` in `self.runs_by_node[node]` (`[-1]`) for a node that has executed at least once. Used across `coraplex` failure diagnosis and tests to inspect a node's latest attempt.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart that ran.

**Returns:** `NodeRun` — Its most recent run.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 8)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:202 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:223 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:235 (FailureDiagnoser._)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:244 (FailureDiagnoser.diagnose_node)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:254 (FailureDiagnoser.innermost_failed_runs)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:876 (test_unwinding_a_joint_that_does_not_block_the_turn_leaves_it_stalled)`, `test/cramph_test/test_statechart/test_causal_edges.py:85 (test_the_run_of_a_child_is_part_of_the_run_of_its_parent)`, `test/cramph_test/test_statechart/test_causal_edges.py:109 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:108 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:149 (test_an_interrupt_condition_reads_the_run_that_had_started_when_its_node_ended)` (+3 more)
