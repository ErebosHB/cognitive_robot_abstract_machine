[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.conflict_edges`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py) (99 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ConflictEdge` and `ConflictEdges` (`cramph.causal_edges.CausalEdgeFinder`) to identify symmetric concurrency conflicts between overlapping runs of motion tasks belonging to distinct outer goals that simultaneously move or hold at least one common `DegreeOfFreedom`. Subclassed cross-package by `coraplex` (`PlanConflictEdges`) for causal failure diagnosis.

> **Module docstring:** Causal edges between runs of motion tasks of different goals that drive a common degree
of freedom at the same time.

## Contents

- **Classes:** [`ConflictEdge`](#class-conflictedge) (1 methods), [`ConflictEdges`](#class-conflictedges) (3 methods)

## Classes

### Class `ConflictEdge`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:L22-L39`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py#L22-L39) | **Bases:** `CausalEdge` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 4 prod, 2 test

The cause drove degrees of freedom the effect drives, while both ran.

It is symmetric and concurrent, so it is kept beside the acyclic causal graph rather
than in it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degrees_of_freedom` | `frozenset[DegreeOfFreedom]` | *(required)* | The degrees of freedom both drove at the same time. |

#### `ConflictEdge.describe_relation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:L35-L39`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py#L35-L39) (5 LOC)

```python
def describe_relation(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — How the cause acts on the effect, as the verb phrase between them.

**Implementation Details:**
- Key calls: `self.join_sorted_names`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.causal_edges.CausalEdge.describe_relation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.causal_edges.CausalEdge.describe_relation`

### Class `ConflictEdges`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:L43-L99`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py#L43-L99) | **Bases:** `CausalEdgeFinder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Two runs of tasks of different goals that drive a common degree of freedom while
both run act on each other.

#### `ConflictEdges.find_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:L49-L77`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py#L49-L77) (29 LOC)

```python
def find_edges(self, *, runs: StatechartRuns, access: WorldAccessOfNodes) -> list[CausalEdge]
```

**Explanation:** Collects all node runs whose `WorldAccess` records non-empty `moved_or_held_degrees_of_freedom` and iterates over every pair `(first, second)` via `combinations`. For overlapping runs belonging to different outermost goal nodes (per `outermost_goal_node_of`) that share at least one moved/held DOF, appends symmetric `ConflictEdge` entries in both directions.

**Parameters:**
- `runs`: `StatechartRuns` — The runs of the statechart.
- `access`: `WorldAccessOfNodes` — What each node that ran does to the world.

**Returns:** `list[CausalEdge]` — The edges of this kind.

**Implementation Details:**
- Key calls: `combinations`, `self.outermost_goal_node_of`, `first.overlaps`, `edges.append`, `ConflictEdge`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.causal_edges.CausalEdgeFinder.find_edges`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:100 (RunCausalGraph.from_statechart)`

#### `ConflictEdges.outermost_goal_node_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:L79-L91`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py#L79-L91) (13 LOC)

```python
def outermost_goal_node_of(self, *, node: StatechartNode) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `StatechartNode` — A node.

**Returns:** `StatechartNode` — The outermost node above `node` that `belongs_to_a_goal`, the node itself if there is none: the goal its task works towards together with the other tasks of that goal.

**Implementation Details:**
- Key calls: `self.belongs_to_a_goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:61 (ConflictEdges.find_edges)`, `giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:59 (ConflictEdges.find_edges)`

#### `ConflictEdges.belongs_to_a_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:L93-L99`](../../../../../../giskardpy/src/giskardpy/motion_statechart/conflict_edges.py#L93-L99) (7 LOC)

```python
def belongs_to_a_goal(self, *, node: StatechartNode) -> bool
```

**Explanation:** Returns `True` if `node` is an instance of `MotionStatechartNode` or `HasGoal`, distinguishing goal-grouping nodes from generic `cramph` control-flow composites when climbing `node.path` in `outermost_goal_node_of`. Overridden/extended cross-package by `coraplex` (`PlanConflictEdges.belongs_to_a_goal`).

**Parameters:**
- `node`: `StatechartNode` — A node above a task.

**Returns:** `bool` — Whether `node` is a motion node or takes a goal, and so belongs to the goal of the tasks below it.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `coraplex.plans.failure_diagnosis.causal_graph.PlanConflictEdges.belongs_to_a_goal`
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:45 (PlanConflictEdges.belongs_to_a_goal)`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:88 (ConflictEdges.outermost_goal_node_of)`
