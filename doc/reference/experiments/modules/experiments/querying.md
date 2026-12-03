[Master Index](../../../README.md) / [Package Guide (`experiments`)](../../README.md)

# Module `experiments.querying`

- **Source:** [`experiments/src/experiments/querying.py`](../../../../../experiments/src/experiments/querying.py) (601 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 20 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

End-to-end experiment comparing in-memory KRROOD EQL evaluation against ORMatic `eql_to_sql` SQLite execution over a completed robot manipulation plan trace. Replicates the PR2 bullet-world demo (`build_executor`, `build_plan`: park arms, lift torso, recover via `TryInOrder` from an injected `PlanFailure`, and transport milk, bowl, and spoon), persists the executed `StatechartNode` tree to SQLite (`persist_plan`), and evaluates 12 natural-language `BehaviourQuery` questions (`run_experiment`, `main`) rendered as a Typst table.

> **Module docstring:** Queries about a robot's past execution behaviour, expressed in the KRROOD Entity Query
Language.

The plan mirrors the structure of the bullet-world demo
(coraplex/demos/coraplex_bullet_world_demo/demo.py): a PR2 parks its arms, raises its
torso, then transports three objects (milk, bowl, spoon) to a table.

Each `BehaviourQuery` pairs a natural-language question with the EQL object that
answers it. `run_experiment` evaluates all queries against a completed plan execution
and returns an `experiments.experiment_definitions.ExperimentsTable` suitable for
scientific reporting.

Run with (the `experiments` package must be importable)::

    python -m experiments.querying

> **Note:**
    This module deliberately does not use `from __future__ import annotations`: the
    `experiments.experiment_definitions.ExperimentResult` introspector requires
    dataclass field annotations to be real classes rather than strings.

## Contents

- **Top-Level Functions:** [`build_executor`](#build_executor), [`build_plan`](#build_plan), [`_nodes_of`](#_nodes_of), [`_q_what_did_you_do`](#_q_what_did_you_do), [`_q_walk_through_in_order`](#_q_walk_through_in_order), [`_q_total_duration`](#_q_total_duration), [`_q_duration_per_step`](#_q_duration_per_step), [`_q_did_anything_go_wrong`](#_q_did_anything_go_wrong), [`_q_why_did_you_fail`](#_q_why_did_you_fail), [`_q_how_many_retries`](#_q_how_many_retries), [`_q_which_fallback`](#_q_which_fallback), [`_q_longest_step`](#_q_longest_step), [`_q_status_breakdown`](#_q_status_breakdown), [`_q_world_modifications`](#_q_world_modifications), [`_q_world_state_at_end`](#_q_world_state_at_end), [`build_queries`](#build_queries), [`_count_results`](#_count_results), [`run_experiment`](#run_experiment), [`persist_plan`](#persist_plan), [`main`](#main)
- **Classes:** [`BehaviourQuery`](#class-behaviourquery) (2 methods), [`BehaviourQueryResult`](#class-behaviourqueryresult) (0 methods)

## Top-Level Functions

### `build_executor`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L145-L208`](../../../../../experiments/src/experiments/querying.py#L145-L208) (64 LOC)

```python
def build_executor() -> KinematicallySimulatedPlanExecutor
```

**Explanation:** Constructs the PR2 bullet-world simulation scene and `KinematicallySimulatedPlanExecutor` mirroring `coraplex/demos/coraplex_bullet_world_demo/demo.py`. Initializes the base kitchen via `setup_world()`, loads `spoon.stl` and `bowl.stl` via `STLParser`, places the bowl in world coordinates and attaches the spoon inside `cabinet10_drawer_top` with a `FixedConnection`, optionally initializes a ROS 2 `VizMarkerPublisher`, wraps `PR2.from_world(world)` in `StatechartContext` with `RobotAccess`, and runs `WorldReasoner` before adding `Bowl`, `Spoon`, and recursive `Drawer`/`Handle` semantic annotations.

**Contract (Docstring):** Set up the bullet-world scene the plan runs in.

The scene mirrors `coraplex/demos/coraplex_bullet_world_demo/demo.py` exactly.

**Returns:** `KinematicallySimulatedPlanExecutor` — The executor running plans of the PR2 in the scene.

**Implementation Details:**
- Key calls: `world.modify_world`, `WorldReasoner`, `world_reasoner.reason`, `Bowl`, `world.get_body_by_name`, `Spoon`, `world.add_semantic_annotations`, `world.add_semantic_annotation_recursively`, `Drawer`, `Handle` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:588 (main)`

### `build_plan`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L211-L269`](../../../../../experiments/src/experiments/querying.py#L211-L269) (59 LOC)

```python
def build_plan(executor: KinematicallySimulatedPlanExecutor) -> StatechartNode
```

**Explanation:** Builds, compiles, and kinematically executes the PR2 table-setting `Statechart` plan using `executor`, returning the completed root `Sequence` node for retrospective querying. Executes `ParkArmsAction`, `MoveTorsoAction(TorsoState.HIGH)`, a `TryInOrder` fallback block containing an intentional failing `FunctionCall` (`_failing_step`) followed by `TransportAction` for `Milk`, and subsequent `TransportAction` steps for `Bowl` and `Spoon` using closest grasps.

**Contract (Docstring):** Execute the plan in simulation and return it, completed.

The action sequence mirrors `coraplex/demos/coraplex_bullet_world_demo/demo.py`
exactly: the PR2 parks its arms, raises its torso, then transports milk, bowl, and
spoon to the dining table.

**Parameters:**
- `executor`: `KinematicallySimulatedPlanExecutor` — The executor running the plan.

**Returns:** `StatechartNode` — The fully executed plan, ready for EQL queries.

**Implementation Details:**
- Key calls: `executor.execute`, `executor.compile`, `statechart.add_node`, `Statechart`, `Sequence`, `ParkArmsAction`, `MoveTorsoAction`, `TryInOrder`, `FunctionCall`, `TransportAction.from_graspable_by_closest_grasps` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:589 (main)`

#### `build_plan.<locals>._failing_step`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L225-L226`](../../../../../experiments/src/experiments/querying.py#L225-L226) (2 LOC)

```python
def _failing_step()
```

**Explanation:** Deliberately raises `PlanFailure()` inside the first branch of `TryInOrder` in `build_plan` so the executed statechart trace contains a genuine node failure, retry count, failure reason, and successful fallback transition for retrospective behaviour queries to detect.

**Implementation Details:**
- Key calls: `PlanFailure`
- Raises: `PlanFailure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_plan` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_nodes_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L272-L276`](../../../../../experiments/src/experiments/querying.py#L272-L276) (5 LOC)

```python
def _nodes_of(plan: StatechartNode) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `list[StatechartNode]` — Every node the performed plan ran, its root first.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:283 (_q_what_did_you_do)`, `experiments/src/experiments/querying.py:299 (_q_walk_through_in_order)`, `experiments/src/experiments/querying.py:312 (_q_total_duration)`, `experiments/src/experiments/querying.py:326 (_q_duration_per_step)`, `experiments/src/experiments/querying.py:339 (_q_did_anything_go_wrong)`, `experiments/src/experiments/querying.py:350 (_q_why_did_you_fail)` (+4 more)

### `_q_what_did_you_do`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L279-L292`](../../../../../experiments/src/experiments/querying.py#L279-L292) (14 LOC)

```python
def _q_what_did_you_do(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an(eql.entity(n).where(n.life_cycle_state == LifeCycleValue.SUCCEEDED)).ordered_by`, `eql.an`, `eql.entity(n).where`, `eql.entity`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:449 (build_queries)`

### `_q_walk_through_in_order`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L295-L305`](../../../../../experiments/src/experiments/querying.py#L295-L305) (11 LOC)

```python
def _q_walk_through_in_order(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an(eql.entity(n).where(n.life_cycle_state == LifeCycleValue.SUCCEEDED)).ordered_by`, `eql.an`, `eql.entity(n).where`, `eql.entity`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:450 (build_queries)`

### `_q_total_duration`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L308-L319`](../../../../../experiments/src/experiments/querying.py#L308-L319) (12 LOC)

```python
def _q_total_duration(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.set_of((min_start := eql.min(n.start_time)), (max_end := eql.max(n.end_time))).where`, `eql.set_of`, `eql.min`, `eql.max`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:451 (build_queries)`

### `_q_duration_per_step`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L322-L332`](../../../../../experiments/src/experiments/querying.py#L322-L332) (11 LOC)

```python
def _q_duration_per_step(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an(eql.entity(n).where(n.end_time != None)).ordered_by`, `eql.an`, `eql.entity(n).where`, `eql.entity`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:452 (build_queries)`

### `_q_did_anything_go_wrong`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L335-L343`](../../../../../experiments/src/experiments/querying.py#L335-L343) (9 LOC)

```python
def _q_did_anything_go_wrong(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an`, `eql.entity(n).where`, `eql.entity`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:453 (build_queries)`

### `_q_why_did_you_fail`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L346-L354`](../../../../../experiments/src/experiments/querying.py#L346-L354) (9 LOC)

```python
def _q_why_did_you_fail(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an`, `eql.entity`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:454 (build_queries)`

### `_q_how_many_retries`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L357-L369`](../../../../../experiments/src/experiments/querying.py#L357-L369) (13 LOC)

```python
def _q_how_many_retries(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.set_of((c := eql.count_all())).where`, `eql.set_of`, `eql.count_all`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:455 (build_queries)`

### `_q_which_fallback`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L372-L386`](../../../../../experiments/src/experiments/querying.py#L372-L386) (15 LOC)

```python
def _q_which_fallback(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an`, `eql.entity(n).where`, `eql.entity`, `eql.exists`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:456 (build_queries)`

### `_q_longest_step`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L389-L400`](../../../../../experiments/src/experiments/querying.py#L389-L400) (12 LOC)

```python
def _q_longest_step(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an(eql.entity(n).where(n.end_time != None)).ordered_by(variable=n.end_time, descending=True).limit`, `eql.an(eql.entity(n).where(n.end_time != None)).ordered_by`, `eql.an`, `eql.entity(n).where`, `eql.entity`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:457 (build_queries)`

### `_q_status_breakdown`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L403-L415`](../../../../../experiments/src/experiments/querying.py#L403-L415) (13 LOC)

```python
def _q_status_breakdown(plan: StatechartNode) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `StatechartNode`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.set_of((status := n.life_cycle_state), (c := eql.count(n))).grouped_by(status).ordered_by`, `eql.set_of((status := n.life_cycle_state), (c := eql.count(n))).grouped_by`, `eql.set_of`, `eql.count`, `eql.variable`, `_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:458 (build_queries)`

### `_q_world_modifications`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L418-L426`](../../../../../experiments/src/experiments/querying.py#L418-L426) (9 LOC)

```python
def _q_world_modifications(world: World) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an`, `eql.entity`, `eql.variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:459 (build_queries)`

### `_q_world_state_at_end`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L429-L437`](../../../../../experiments/src/experiments/querying.py#L429-L437) (9 LOC)

```python
def _q_world_state_at_end(world: World) -> BehaviourQuery
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World`

**Returns:** `BehaviourQuery` — The query answering the question it carries.

**Implementation Details:**
- Key calls: `BehaviourQuery`, `eql.an`, `eql.entity`, `eql.variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:460 (build_queries)`

### `build_queries`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L440-L461`](../../../../../experiments/src/experiments/querying.py#L440-L461) (22 LOC)

```python
def build_queries(plan: StatechartNode, world: World) -> list[BehaviourQuery]
```

**Explanation:** Construct all behaviour queries for a completed plan execution.

**Parameters:**
- `plan`: `StatechartNode` — The plan whose execution history the queries will inspect.
- `world`: `World` — The world the plan was executed in.

**Returns:** `list[BehaviourQuery]` — All behaviour queries, in presentation order.

**Implementation Details:**
- Key calls: `_q_what_did_you_do`, `_q_walk_through_in_order`, `_q_total_duration`, `_q_duration_per_step`, `_q_did_anything_go_wrong`, `_q_why_did_you_fail`, `_q_how_many_retries`, `_q_which_fallback`, `_q_longest_step`, `_q_status_breakdown` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:499 (run_experiment)`

### `_count_results`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L469-L480`](../../../../../experiments/src/experiments/querying.py#L469-L480) (12 LOC)

```python
def _count_results(raw: Any) -> int
```

**Explanation:** Count the number of results returned by an EQL evaluation.

**Parameters:**
- `raw`: `Any` — The raw value returned by `BehaviourQuery.evaluate()`.

**Returns:** `int` — Number of items for iterable results, 1 for a single value, 0 for `None`.

**Implementation Details:**
- Key calls: `hasattr`, `len`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:529 (run_experiment)`, `experiments/src/experiments/querying.py:503 (run_experiment)`

### `run_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L483-L544`](../../../../../experiments/src/experiments/querying.py#L483-L544) (62 LOC)

```python
def run_experiment(plan: StatechartNode, world: World, session: Session) -> ExperimentsTable
```

**Explanation:** Benchmarks all 12 natural-language `BehaviourQuery` instances from `build_queries(plan, world)` via both in-memory EQL evaluation and ORMatic SQL translation/execution (`eql_to_sql(query.query, session)`). Times EQL evaluation, SQL translation, and SQL execution in milliseconds with `time.perf_counter()`, counts returned items with `_count_results`, records `-1` / `-1.0` sentinels on any exception so untranslatable queries do not abort the run, and returns an `ExperimentsTable` of `BehaviourQueryResult` rows.

**Contract (Docstring):** Evaluate all behaviour queries both via in-memory EQL and via SQL, collecting
timings and result counts for each approach in a single row per query.

EQL or SQL failures are recorded as `-1` / `-1.0` sentinels so a single failing
query does not abort the experiment.

**Parameters:**
- `plan`: `StatechartNode` — The fully executed plan to query.
- `world`: `World` — The world the plan was executed in.
- `session`: `Session` — An open SQLAlchemy session connected to the persisted plan database.

**Returns:** `ExperimentsTable` — A table with one `BehaviourQueryResult` row per query.

**Implementation Details:**
- Key calls: `ExperimentsTable`, `build_queries`, `time.perf_counter`, `_count_results`, `query.evaluate`, `round`, `eql_to_sql`, `rows.append`, `BehaviourQueryResult`, `translator.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:592 (main)`

### `persist_plan`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L552-L575`](../../../../../experiments/src/experiments/querying.py#L552-L575) (24 LOC)

```python
def persist_plan(plan: StatechartNode) -> tuple[Session, Engine]
```

**Explanation:** Serialise *plan* to a SQLite database at `_DATABASE_PATH` via ORMatic.

Any pre-existing database is dropped first so each run starts from a clean slate.
Returns the open session and engine so the caller can run SQL queries against the
same database and close them when done.

**Parameters:**
- `plan`: `StatechartNode` — The fully executed plan to persist.

**Returns:** `tuple[Session, Engine]` — Tuple of `(session, engine)` pointing at the populated database.

**Implementation Details:**
- Key calls: `print`, `session.commit`, `session.add`, `sessionmaker(engine)`, `sessionmaker`, `to_dao`, `Base.metadata.create_all`, `drop_database`, `create_engine`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:590 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/querying.py:L583-L597`](../../../../../experiments/src/experiments/querying.py#L583-L597) (15 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.querying`) that runs the full end-to-end plan-and-query pipeline: builds the PR2 scene (`build_executor`), executes the manipulation plan (`build_plan`), persists the statechart tree into SQLite via ORMatic (`persist_plan`), benchmarks all 12 EQL vs. SQL behaviour queries (`run_experiment`), closes database resources in a `finally` block, and prints the Typst table via `TypstRenderer`.

**Contract (Docstring):** Run the bullet-world plan, persist it to a database, evaluate all behaviour queries
both via EQL and via SQL, and print the combined result table.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(table).render_table`, `TypstRenderer`, `run_experiment`, `session.close`, `engine.dispose`, `persist_plan`, `build_plan`, `build_executor`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/querying.py:601 (<module>)`

## Classes

### Class `BehaviourQuery`

**Source:** [`experiments/src/experiments/querying.py:L76-L100`](../../../../../experiments/src/experiments/querying.py#L76-L100) | **Decorators:** `@dataclass` | **Class references:** 25 prod, 0 test

A natural-language question paired with the EQL query that answers it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `question` | `str` | *(required)* | The natural-language question posed to the robot. |
| `query` | `Any` | *(required)* | The EQL expression whose evaluation answers the question. |

#### `BehaviourQuery.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/querying.py:L91-L97`](../../../../../experiments/src/experiments/querying.py#L91-L97) (7 LOC)

```python
def evaluate(self) -> Any
```

**Explanation:** Evaluate the EQL query and return its raw result.

**Returns:** `Any` — Whatever the EQL engine yields for this query.

**Implementation Details:**
- Key calls: `self.query.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:529 (run_experiment)`, `experiments/src/experiments/querying.py:503 (run_experiment)`

#### `BehaviourQuery.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/querying.py:L99-L100`](../../../../../experiments/src/experiments/querying.py#L99-L100) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns a concise developer-facing string representation `BehaviourQuery(<question>)` showing the natural-language question without dumping the underlying EQL expression tree.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `BehaviourQueryResult`

**Source:** [`experiments/src/experiments/querying.py:L104-L142`](../../../../../experiments/src/experiments/querying.py#L104-L142) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

One row of the behaviour-query experiment table.

Each row evaluates one query both via in-memory EQL and via SQL so the two
approaches can be compared side-by-side.  Untranslatable SQL queries report `-1` /
`-1.0` sentinel values.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `question` | `str` | *(required)* | The natural-language question posed to the robot. |
| `eql_number_of_results` | `int` | *(required)* | Number of results from in-memory EQL evaluation, or -1 on error. |
| `eql_duration_ms` | `float` | *(required)* | Wall-clock time in milliseconds for in-memory EQL evaluation. |
| `sql_translation_duration_ms` | `float` | *(required)* | Wall-clock time in milliseconds for EQL-to-SQL translation, or -1.0 on failure. |
| `sql_number_of_results` | `int` | *(required)* | Number of results returned by the SQL query, or -1 on error. |
| `sql_execution_duration_ms` | `float` | *(required)* | Wall-clock time in milliseconds for SQL execution against the database, or -1.0 on failure. |

*No methods defined directly on this class (pure data/enum/marker class).*
