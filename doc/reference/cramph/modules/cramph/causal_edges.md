[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.causal_edges`

- **Source:** [`cramph/src/cramph/causal_edges.py`](../../../../../cramph/src/cramph/causal_edges.py) (361 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 11 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Constructs causal dependency graphs over recorded node runs (`StatechartRuns`) by inspecting a statechart's hierarchy, transition condition dependencies, and declared world mutations/reads (`WorldAccess`). Defines the `CausalEdge` hierarchy (`ContainmentEdge`, `ConditionEdge`, `WorldStateEdge`), pluggable `CausalEdgeFinder` strategies (`ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`), `WorldAccessOfNodes` caching, and `WorldChange`/`WorldChanges` indexing. Used cross-package by `coraplex` failure diagnosis (`FailureDiagnoser`) and `giskardpy` (`ConflictEdges`) to trace why a node run failed or interacted with earlier runs.

> **Module docstring:** Causal edges between the runs of a statechart's nodes, read from the statechart itself:

its tree, the conditions of its nodes, and what its nodes change and read in the world.

## Contents

- **Classes:** [`WorldAccessOfNodes`](#class-worldaccessofnodes) (2 methods), [`CausalEdge`](#class-causaledge) (2 methods), [`ContainmentEdge`](#class-containmentedge) (1 methods), [`ConditionEdge`](#class-conditionedge) (1 methods), [`WorldStateEdge`](#class-worldstateedge) (1 methods), [`CausalEdgeFinder`](#class-causaledgefinder) (1 methods), [`ContainmentEdges`](#class-containmentedges) (1 methods), [`ConditionEdges`](#class-conditionedges) (1 methods), [`WorldStateEdges`](#class-worldstateedges) (1 methods), [`WorldChange`](#class-worldchange) (0 methods), [`WorldChanges`](#class-worldchanges) (4 methods)

## Classes

### Class `WorldAccessOfNodes`

**Source:** [`cramph/src/cramph/causal_edges.py:L30-L56`](../../../../../cramph/src/cramph/causal_edges.py#L30-L56) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 4 test

What each node that ran does to the world, as it declares it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `runs` | `StatechartRuns` | *(required)* | The runs of the statechart whose nodes are read. |

#### `WorldAccessOfNodes.world_access_of_each_node`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L41-L49`](../../../../../cramph/src/cramph/causal_edges.py#L41-L49) (9 LOC)

```python
@cached_property
def world_access_of_each_node(self) -> dict[StatechartNode, WorldAccess]
```

**Explanation:** Cached property returning `{node: node.compute_world_access() for node, runs in self.runs.runs_by_node.items() if runs}`.

**Returns:** `dict[StatechartNode, WorldAccess]` — What each node that ran does to the world.

**Implementation Details:**
- Key calls: `node.compute_world_access`, `self.runs.runs_by_node.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/causal_edges.py:56 (WorldAccessOfNodes.__getitem__)`

#### `WorldAccessOfNodes.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`cramph/src/cramph/causal_edges.py:L51-L56`](../../../../../cramph/src/cramph/causal_edges.py#L51-L56) (6 LOC)

```python
def __getitem__(self, node: StatechartNode) -> WorldAccess
```

**Explanation:** Retrieves an element or slice by key/index.

**Parameters:**
- `node`: `StatechartNode` — A node of the statechart.

**Returns:** `WorldAccess` — What it does to the world, nothing for a node that never ran.

**Implementation Details:**
- Key calls: `self.world_access_of_each_node.get`, `WorldAccess`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CausalEdge`

**Source:** [`cramph/src/cramph/causal_edges.py:L63-L91`](../../../../../cramph/src/cramph/causal_edges.py#L63-L91) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 16 prod, 0 test

Says that the outcome of `effect` depends on the outcome of `cause`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause` | `NodeRun` | *(required)* | The run whose outcome the outcome of `effect` depends on. |
| `effect` | `NodeRun` | *(required)* | The run whose outcome depends on the outcome of `cause`. |

#### `CausalEdge.describe_relation`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L79-L82`](../../../../../cramph/src/cramph/causal_edges.py#L79-L82) (4 LOC)

```python
@abstractmethod
def describe_relation(self) -> str
```

**Explanation:** Abstract interface returning a human-readable verb phrase describing how `cause` acts upon `effect` (positioned between the cause and effect run labels). Subclasses (`ContainmentEdge`, `ConditionEdge`, `WorldStateEdge`, and external subclasses such as `giskardpy`'s conflict edges) implement this to explain hierarchy containment, condition reads, or shared world-state mutations during failure diagnosis.

**Returns:** `str` — How the cause acts on the effect, as the verb phrase between them.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.causal_edges.ContainmentEdge.describe_relation`, `cramph.causal_edges.ConditionEdge.describe_relation`, `cramph.causal_edges.WorldStateEdge.describe_relation`, `giskardpy.motion_statechart.conflict_edges.ConflictEdge.describe_relation`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:138 (FailureDiagnosis.error_message)`

#### `CausalEdge.join_sorted_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L85-L91`](../../../../../cramph/src/cramph/causal_edges.py#L85-L91) (7 LOC)

```python
@staticmethod
def join_sorted_names(*, entities: Iterable[DegreeOfFreedom | KinematicStructureEntity]) -> str
```

**Explanation:** Formats an iterable of `DegreeOfFreedom` or `KinematicStructureEntity` objects into a comma-separated string sorted lexicographically by each entity's `entity.name.name`. Used by `WorldStateEdge.describe_relation` and external causal edge classes (such as `giskardpy` conflict edges) to produce deterministic, readable summaries of affected DOFs and frames.

**Parameters:**
- `entities`: `Iterable[DegreeOfFreedom | KinematicStructureEntity]`

**Returns:** `str` — The names of `entities`, sorted and joined.

**Implementation Details:**
- Key calls: `', '.join`, `sorted`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/conflict_edges.py:37 (ConflictEdge.describe_relation)`
- Intra-package callers: `cramph/src/cramph/causal_edges.py:138 (WorldStateEdge.describe_relation)`

### Class `ContainmentEdge`

**Source:** [`cramph/src/cramph/causal_edges.py:L95-L102`](../../../../../cramph/src/cramph/causal_edges.py#L95-L102) | **Bases:** `CausalEdge` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 2 test

The effect is a composite node whose outcome is made from that of its child, the
cause.

#### `ContainmentEdge.describe_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L101-L102`](../../../../../cramph/src/cramph/causal_edges.py#L101-L102) (2 LOC)

```python
def describe_relation(self) -> str
```

**Explanation:** Returns the literal relation phrase `"is part of"`, expressing that the `cause` child `NodeRun` contributed to the outcome of its enclosing `effect` composite parent `NodeRun`. Used when rendering causal explanation chains across `cramph` and `coraplex` failure diagnosis.

**Returns:** `str` — How the cause acts on the effect, as the verb phrase between them.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.causal_edges.CausalEdge.describe_relation`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:138 (FailureDiagnosis.error_message)`

### Class `ConditionEdge`

**Source:** [`cramph/src/cramph/causal_edges.py:L106-L117`](../../../../../cramph/src/cramph/causal_edges.py#L106-L117) | **Bases:** `CausalEdge` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 4 prod, 3 test

A transition condition of the effect reads the cause.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `transition_kind` | `TransitionKind` | *(required)* | The kind of the condition of the effect that reads the cause. |

#### `ConditionEdge.describe_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L116-L117`](../../../../../cramph/src/cramph/causal_edges.py#L116-L117) (2 LOC)

```python
def describe_relation(self) -> str
```

**Explanation:** Formats the relation phrase as `"is read by the <kind> condition of"` using `self.transition_kind.name.lower()` (for example `start`, `end`, `pause`, or `reset`). Explains how an observed state or life cycle of the `cause` run directly gated a specific transition of the `effect` run.

**Returns:** `str` — How the cause acts on the effect, as the verb phrase between them.

**Implementation Details:**
- Key calls: `self.transition_kind.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.causal_edges.CausalEdge.describe_relation`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:138 (FailureDiagnosis.error_message)`

### Class `WorldStateEdge`

**Source:** [`cramph/src/cramph/causal_edges.py:L121-L141`](../../../../../cramph/src/cramph/causal_edges.py#L121-L141) | **Bases:** `CausalEdge` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 5 prod, 2 test

The cause was the last run to change degrees of freedom or frames the effect reads,
before the effect started.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degrees_of_freedom` | `frozenset[DegreeOfFreedom]` | `frozenset()` | The degrees of freedom the cause left where the effect read them. |
| `frames` | `frozenset[KinematicStructureEntity]` | `frozenset()` | The frames the cause attached where the effect read them. |

#### `WorldStateEdge.describe_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L137-L141`](../../../../../cramph/src/cramph/causal_edges.py#L137-L141) (5 LOC)

```python
def describe_relation(self) -> str
```

**Explanation:** Collects all affected `degrees_of_freedom` and `frames` on the edge, formats their sorted names via `join_sorted_names`, and returns `"left (<names>) where they were read by"`. Documents indirect data-flow causality through the shared kinematic world state between an earlier mutating run and a later reading run.

**Returns:** `str` — How the cause acts on the effect, as the verb phrase between them.

**Implementation Details:**
- Key calls: `self.join_sorted_names`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.causal_edges.CausalEdge.describe_relation`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/exceptions.py:138 (FailureDiagnosis.error_message)`

### Class `CausalEdgeFinder`

**Source:** [`cramph/src/cramph/causal_edges.py:L144-L157`](../../../../../cramph/src/cramph/causal_edges.py#L144-L157) | **Bases:** `ABC` | **Class references:** 7 prod, 0 test

Finds one kind of causal edge between the runs of a statechart.

#### `CausalEdgeFinder.find_edges`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L150-L157`](../../../../../cramph/src/cramph/causal_edges.py#L150-L157) (8 LOC)

```python
@abstractmethod
def find_edges(self, *, runs: StatechartRuns, access: WorldAccessOfNodes) -> list[CausalEdge]
```

**Explanation:** Abstract strategy method that inspects all recorded `runs` (`StatechartRuns`) together with each node's lazily computed `WorldAccess` (`WorldAccessOfNodes`) and returns all `CausalEdge` instances of its kind. Implemented by `ContainmentEdges`, `ConditionEdges`, `WorldStateEdges`, and cross-package finders such as `giskardpy`'s `ConflictEdges` to assemble unified causal graphs for diagnosis.

**Parameters:**
- `runs`: `StatechartRuns` — The runs of the statechart.
- `access`: `WorldAccessOfNodes` — What each node that ran does to the world.

**Returns:** `list[CausalEdge]` — The edges of this kind.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `cramph.causal_edges.ContainmentEdges.find_edges`, `cramph.causal_edges.ConditionEdges.find_edges`, `cramph.causal_edges.WorldStateEdges.find_edges`, `giskardpy.motion_statechart.conflict_edges.ConflictEdges.find_edges`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:100 (RunCausalGraph.from_statechart)`

### Class `ContainmentEdges`

**Source:** [`cramph/src/cramph/causal_edges.py:L161-L179`](../../../../../cramph/src/cramph/causal_edges.py#L161-L179) | **Bases:** `CausalEdgeFinder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Each run of a child acts on the run of its parent that held it.

#### `ContainmentEdges.find_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L166-L179`](../../../../../cramph/src/cramph/causal_edges.py#L166-L179) (14 LOC)

```python
def find_edges(self, *, runs: StatechartRuns, access: WorldAccessOfNodes) -> list[CausalEdge]
```

**Explanation:** Iterates through every `NodeRun` in `runs.all_runs` whose node has a `parent_node`, looks up the parent's latest run started at or before `run.start_tick` via `runs.latest_run_started_at_or_before`, and emits a `ContainmentEdge(cause=run, effect=parent_run)`. Captures the parent-child aggregation causality between composite nodes and their active children.

**Parameters:**
- `runs`: `StatechartRuns` — The runs of the statechart.
- `access`: `WorldAccessOfNodes` — What each node that ran does to the world.

**Returns:** `list[CausalEdge]` — The edges of this kind.

**Implementation Details:**
- Key calls: `runs.latest_run_started_at_or_before`, `edges.append`, `ContainmentEdge`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `cramph.causal_edges.CausalEdgeFinder.find_edges`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:100 (RunCausalGraph.from_statechart)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:79 (test_the_run_of_a_child_is_part_of_the_run_of_its_parent)`

### Class `ConditionEdges`

**Source:** [`cramph/src/cramph/causal_edges.py:L183-L217`](../../../../../cramph/src/cramph/causal_edges.py#L183-L217) | **Bases:** `CausalEdgeFinder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Each run of a node is acted on by the runs of the other nodes its written conditions
read, except the nodes it holds or is held by: for its start condition the runs that
had started when it started, for any other condition those that had started when it
ended.

#### `ConditionEdges.find_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L191-L217`](../../../../../cramph/src/cramph/causal_edges.py#L191-L217) (27 LOC)

```python
def find_edges(self, *, runs: StatechartRuns, access: WorldAccessOfNodes) -> list[CausalEdge]
```

**Explanation:** Iterates over every node that ran, every `TransitionCondition` on that node, and every distinct `read_node` in `condition.node_dependencies` that is neither an ancestor nor a descendant of the node. For each run of the owning node, finds `read_node`'s latest run started at or before `run.start_tick` (for `TransitionKind.START`) or `run.last_tick` (for pause, end, or reset conditions) and emits a `ConditionEdge` linking `read_run` to `run`.

**Parameters:**
- `runs`: `StatechartRuns` — The runs of the statechart.
- `access`: `WorldAccessOfNodes` — What each node that ran does to the world.

**Returns:** `list[CausalEdge]` — The edges of this kind.

**Implementation Details:**
- Key calls: `runs.runs_by_node.items`, `set`, `node.is_ancestor_or_descendant_of`, `runs.latest_run_started_at_or_before`, `edges.append`, `ConditionEdge`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `cramph.causal_edges.CausalEdgeFinder.find_edges`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:100 (RunCausalGraph.from_statechart)`
- Test references: `test/cramph_test/test_statechart/test_causal_edges.py:104 (test_a_start_condition_reading_another_node_is_a_control_edge)`, `test/cramph_test/test_statechart/test_causal_edges.py:144 (test_an_interrupt_condition_reads_the_run_that_had_started_when_its_node_ended)`

### Class `WorldStateEdges`

**Source:** [`cramph/src/cramph/causal_edges.py:L221-L254`](../../../../../cramph/src/cramph/causal_edges.py#L221-L254) | **Bases:** `CausalEdgeFinder` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Each run reading a degree of freedom or frame is acted on by the last run that
changed it and ended before the reading run started.

#### `WorldStateEdges.find_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L227-L254`](../../../../../cramph/src/cramph/causal_edges.py#L227-L254) (28 LOC)

```python
def find_edges(self, *, runs: StatechartRuns, access: WorldAccessOfNodes) -> list[CausalEdge]
```

**Explanation:** Builds a `WorldChanges` index of all ended runs that moved DOFs or reparented frames, then inspects every `reader` run's `read_degrees_of_freedom` and `read_frames`. For each read entity, queries `last_run_that_moved` or `last_run_that_reparented` to locate the most recent unrelated ended run before `reader.start_tick`, groups all entities shared by each `(mover, reader)` pair, and emits one consolidated `WorldStateEdge` per pair.

**Parameters:**
- `runs`: `StatechartRuns` — The runs of the statechart.
- `access`: `WorldAccessOfNodes` — What each node that ran does to the world.

**Returns:** `list[CausalEdge]` — The edges of this kind.

**Implementation Details:**
- Key calls: `movers.last_run_that_moved`, `left_by.setdefault(last, (set(), set()))[0].add`, `left_by.setdefault`, `set`, `movers.last_run_that_reparented`, `left_by.setdefault(last, (set(), set()))[1].add`, `edges.extend`, `WorldStateEdge`, `frozenset`, `left_by.items` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.causal_edges.CausalEdgeFinder.find_edges`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:100 (RunCausalGraph.from_statechart)`

### Class `WorldChange`

**Source:** [`cramph/src/cramph/causal_edges.py:L258-L276`](../../../../../cramph/src/cramph/causal_edges.py#L258-L276) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

What one ended run changed in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `run` | `NodeRun` | *(required)* | The run. |
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | *(required)* | The degrees of freedom it moved. |
| `frames` | `list[KinematicStructureEntity]` | *(required)* | The frames it attached to a new parent. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldChanges`

**Source:** [`cramph/src/cramph/causal_edges.py:L280-L361`](../../../../../cramph/src/cramph/causal_edges.py#L280-L361) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

The changes the ended runs of a statechart made to the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `changes` | `list[WorldChange]` | *(required)* | What each ended run that changed the world changed, in the order of the runs. |

#### `WorldChanges.from_runs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L291-L312`](../../../../../cramph/src/cramph/causal_edges.py#L291-L312) (22 LOC)

```python
@classmethod
def from_runs(cls, *, runs: StatechartRuns, access: WorldAccessOfNodes) -> WorldChanges
```

**Explanation:** Constructs a `WorldChanges` index by scanning `runs.all_runs` for ended runs (`run.end_tick is not None`), extracting each run's `moved_degrees_of_freedom` and `reparented_frames` from `access[run.node]`, and retaining only `WorldChange` entries that modified at least one DOF or frame. Used by `WorldStateEdges.find_edges` and cross-package causal analyzers to query historical world mutations.

**Parameters:**
- `runs`: `StatechartRuns`
- `access`: `WorldAccessOfNodes`

**Returns:** `WorldChanges` — The changes the ended runs of `runs` made.

**Implementation Details:**
- Key calls: `cls`, `WorldChange`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/causal_graph.py:109 (RunCausalGraph.world_changes)`
- Intra-package callers: `cramph/src/cramph/causal_edges.py:230 (WorldStateEdges.find_edges)`

#### `WorldChanges.last_run_that_moved`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L314-L331`](../../../../../cramph/src/cramph/causal_edges.py#L314-L331) (18 LOC)

```python
def last_run_that_moved(self, *, degree_of_freedom_id: UUID, reader: NodeRun) -> NodeRun | None
```

**Explanation:** Filters `self.changes` to ended runs whose `degrees_of_freedom` contain a DOF matching `degree_of_freedom_id`, then delegates to `latest_unrelated_run_ended_before` to find the most recent such run that ended at or before `reader.start_tick` and is neither an ancestor nor a descendant of `reader.node`. Returns `None` if no earlier unrelated run moved that DOF; used by `WorldStateEdges` and `coraplex` failure diagnosis.

**Parameters:**
- `degree_of_freedom_id`: `UUID`
- `reader`: `NodeRun`

**Returns:** `NodeRun | None` — The last run unrelated to `reader` that moved the degree of freedom with `degree_of_freedom_id` and ended before `reader` started.

**Implementation Details:**
- Key calls: `self.latest_unrelated_run_ended_before`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:356 (RetryFromEarlierPositions.rebuild_for)`, `coraplex/src/coraplex/plans/failure_diagnosis/diagnosis.py:576 (FailureDiagnoser.last_plan_runs_moving)`
- Intra-package callers: `cramph/src/cramph/causal_edges.py:236 (WorldStateEdges.find_edges)`

#### `WorldChanges.last_run_that_reparented`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L333-L343`](../../../../../cramph/src/cramph/causal_edges.py#L333-L343) (11 LOC)

```python
def last_run_that_reparented(self, *, frame: KinematicStructureEntity, reader: NodeRun) -> NodeRun | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `frame`: `KinematicStructureEntity`
- `reader`: `NodeRun`

**Returns:** `NodeRun | None` — The last run unrelated to `reader` that attached `frame` to a new parent and ended before `reader` started.

**Implementation Details:**
- Key calls: `self.latest_unrelated_run_ended_before`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/causal_edges.py:242 (WorldStateEdges.find_edges)`

#### `WorldChanges.latest_unrelated_run_ended_before`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/causal_edges.py:L346-L361`](../../../../../cramph/src/cramph/causal_edges.py#L346-L361) (16 LOC)

```python
@staticmethod
def latest_unrelated_run_ended_before(*, changers: list[NodeRun], reader: NodeRun) -> NodeRun | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `changers`: `list[NodeRun]`
- `reader`: `NodeRun`

**Returns:** `NodeRun | None` — The latest of `changers` unrelated to `reader` that ended before it started, None if there is none.

**Implementation Details:**
- Key calls: `max`, `changer.node.is_ancestor_or_descendant_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/causal_edges.py:321 (WorldChanges.last_run_that_moved)`, `cramph/src/cramph/causal_edges.py:340 (WorldChanges.last_run_that_reparented)`
