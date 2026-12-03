[Master Index](../../../../../README.md) / [Package Guide (`coraplex`)](../../../../README.md)

# Module `coraplex.plans.failure_diagnosis.causal_graph`

- **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py) (137 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Constructs the causal execution graph (`RunCausalGraph`) over the `NodeRun` history of a statechart to support root-cause analysis after plan failures. It combines `cramph.causal_edges` finders (`ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`) with `PlanConflictEdges` (a `ConflictEdges` subclass ensuring `Action` nodes are never treated as part of a motion goal) and models causal chains with the immutable `RootCause` dataclass.

> **Module docstring:** The causal graph whose vertices are the runs of a plan's nodes: the edges
`cramph.causal_edges` reads from the statechart and the conflicts between motion
tasks.

## Contents

- **Classes:** [`PlanConflictEdges`](#class-planconflictedges) (1 methods), [`RunCausalGraph`](#class-runcausalgraph) (3 methods), [`RootCause`](#class-rootcause) (0 methods)

## Classes

### Class `PlanConflictEdges`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L34-L45`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L34-L45) | **Bases:** `ConflictEdges` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

`giskardpy.motion_statechart.conflict_edges.ConflictEdges` in a plan, where
a goal ends below the action that holds it.

#### `PlanConflictEdges.belongs_to_a_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L40-L45`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L40-L45) (6 LOC)

```python
def belongs_to_a_goal(self, *, node: StatechartNode) -> bool
```

**Explanation:** Differs from `ConflictEdges.belongs_to_a_goal` in that an action is never
part of a goal, even one that takes a goal pose.

**Parameters:**
- `node`: `StatechartNode` — A node above a task.

**Returns:** `bool` — Whether `node` is a motion node or takes a goal, and so belongs to the goal of the tasks below it.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `isinstance`, `super().belongs_to_a_goal`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.conflict_edges.ConflictEdges.belongs_to_a_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.conflict_edges.ConflictEdges.belongs_to_a_goal`

### Class `RunCausalGraph`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L52-L116`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L52-L116) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

The causal graph whose vertices are the runs of a statechart's nodes, with the edges
that say how the outcome of one run can decide that of another.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `runs` | `StatechartRuns` | *(required)* | The runs the vertices stand for. |
| `world_access_of_nodes` | `WorldAccessOfNodes` | *(required)* | What each node that ran does to the world. |
| `edges` | `list[CausalEdge]` | *(required)* | Every edge found. |

#### `RunCausalGraph.from_statechart`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L74-L102`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L74-L102) (29 LOC)

```python
@classmethod
def from_statechart(cls, *, statechart: Statechart, sources: Iterable[CausalEdgeFinder] | None=None) -> RunCausalGraph
```

**Explanation:** Builds a `RunCausalGraph` from a statechart's execution history by constructing `StatechartRuns` and computing `WorldAccessOfNodes` for every run. When `sources` is `None`, it collects causal edges from all four default finders—`ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`, and `PlanConflictEdges`—flattening every discovered `CausalEdge` into the returned graph for downstream root-cause traversal.

**Parameters:**
- `statechart`: `Statechart` — A statechart that ran, at least in part.
- `sources`: `Iterable[CausalEdgeFinder] | None` = `None` — The sources of edges, every kind of edge if None.

**Returns:** `RunCausalGraph` — Its causal graph.

**Implementation Details:**
- Key calls: `cls`, `source.find_edges`, `ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`, `PlanConflictEdges`, `WorldAccessOfNodes`, `StatechartRuns`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:132 (FailureDiagnoser.from_statechart)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:543 (FailureDiagnoser.find_causes_of_trial)`
- Test references: `test/coraplex_test/test_plan/test_failure_diagnosis.py:382 (test_tasks_on_different_joints_at_once_are_not_in_conflict)`, `test/coraplex_test/test_plan/test_failure_diagnosis.py:636 (test_a_place_depends_on_the_pick_up_that_attached_its_object)`

#### `RunCausalGraph.world_changes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L105-L109`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L105-L109) (5 LOC)

```python
@cached_property
def world_changes(self) -> WorldChanges
```

**Explanation:** Cached property returning `WorldChanges.from_runs(runs=self.runs, access=self.world_access_of_nodes)`.

**Returns:** `WorldChanges` — The changes the ended runs made to the world.

**Implementation Details:**
- Key calls: `WorldChanges.from_runs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:142 (FailureDiagnoser.from_statechart)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:573 (FailureDiagnoser.last_plan_runs_moving)`

#### `RunCausalGraph.edges_into_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L111-L116`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L111-L116) (6 LOC)

```python
def edges_into_run(self, *, run: NodeRun) -> list[CausalEdge]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `NodeRun` — A run.

**Returns:** `list[CausalEdge]` — The edges whose effect is `run`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:356 (FailureDiagnoser.edges_from_conditions_that_ended)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:375 (FailureDiagnoser.find_causes_of_stall)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:449 (FailureDiagnoser.find_causes_of_observation)`

### Class `RootCause`

**Source:** [`coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:L123-L137`](../../../../../../../coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py#L123-L137) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 16 prod, 0 test

A run that caused a failure, and the edges from it to the run where the failure
started.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `causing_run` | `NodeRun` | *(required)* | The run that caused the failure. |
| `edges_to_origin` | `tuple[CausalEdge, ...]` | *(required)* | The edges from `causing_run` to the run where the failure started, in order. |

*No methods defined directly on this class (pure data/enum/marker class).*
