[Master Index](../../../README.md) / [Package Guide (`cramph`)](../../README.md)

# Module `cramph.run_start_positions`

- **Source:** [`cramph/src/cramph/run_start_positions.py`](../../../../../cramph/src/cramph/run_start_positions.py) (148 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Records the world's degree-of-freedom positions immediately prior to each node run so post-hoc failure diagnosis can inspect where joints stood when a run began. Provides `RunStart`, the `RunStartPositions` `ContextExtension` (`position_at_start_of`), and the `RunStartPositionRecording` `TickingExecutorExtension`, which snapshots `world.state.positions` before every tick and stores initial positions for every DOF in `node.compute_world_access().moved_degrees_of_freedom` whenever a node leaves `NOT_STARTED`.

> **Module docstring:** Where the degrees of freedom a node moves were when each run of that node started, so
that a later diagnosis can ask where a run found them.

## Contents

- **Classes:** [`RunStart`](#class-runstart) (0 methods), [`RunStartPositions`](#class-runstartpositions) (1 methods), [`RunStartPositionRecording`](#class-runstartpositionrecording) (6 methods)

## Classes

### Class `RunStart`

**Source:** [`cramph/src/cramph/run_start_positions.py:L22-L35`](../../../../../cramph/src/cramph/run_start_positions.py#L22-L35) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

The start of one run of a node: the node, and the tick its run started on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `StatechartNode` | *(required)* | The node that ran. |
| `tick` | `int` | *(required)* | The tick the run started on. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RunStartPositions`

**Source:** [`cramph/src/cramph/run_start_positions.py:L39-L63`](../../../../../cramph/src/cramph/run_start_positions.py#L39-L63) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

The positions the degrees of freedom a node moves had when each run of that node
started.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `positions_at_run_start` | `dict[RunStart, dict[DegreeOfFreedom, float]]` | `field(default_factory=dict)` | For the start of each run of a node that moves something, the position of each degree of freedom the node moves, from before the tick the run started on. |

#### `RunStartPositions.position_at_start_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/run_start_positions.py:L53-L63`](../../../../../cramph/src/cramph/run_start_positions.py#L53-L63) (11 LOC)

```python
def position_at_start_of(self, *, run: NodeRun, degree_of_freedom: DegreeOfFreedom) -> float | None
```

**Explanation:** Looks up `RunStart(node=run.node, tick=run.start_tick)` in `self.positions_at_run_start` and returns the recorded numeric position of `degree_of_freedom` before that run started, or `None` if no position was recorded. Queried by `coraplex` failure diagnosis to evaluate whether a failed run made progress.

**Parameters:**
- `run`: `NodeRun` — A run of a statechart in the context holding this extension.
- `degree_of_freedom`: `DegreeOfFreedom` — A degree of freedom the node of `run` moves.

**Returns:** `float | None` — Its position when `run` started, None if none was recorded.

**Implementation Details:**
- Key calls: `self.positions_at_run_start.get(RunStart(node=run.node, tick=run.start_tick), {}).get`, `self.positions_at_run_start.get`, `RunStart`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/plans/failure_diagnosis/counterfactual.py:361 (RetryFromEarlierPositions.rebuild_for)`
- Test references: `test/cramph_test/test_statechart/test_run_start_positions.py:93 (test_each_run_records_where_it_found_what_it_moves)`

### Class `RunStartPositionRecording`

**Source:** [`cramph/src/cramph/run_start_positions.py:L70-L148`](../../../../../cramph/src/cramph/run_start_positions.py#L70-L148) | **Bases:** `TickingExecutorExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Records into the `RunStartPositions` of the executor's context where the
degrees of freedom a node moves were before the tick its run starts on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_positions_before_tick` | `dict[UUID, float]` | `field(default_factory=dict, init=False, repr=False)` | The position of every degree of freedom of the world before the current tick, by its id. |
| `_running` | `set[StatechartNode]` | `field(default_factory=set, init=False, repr=False)` | The nodes whose run had started by the end of the previous tick. |

#### `RunStartPositionRecording.extend_context`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/run_start_positions.py:L89-L93`](../../../../../cramph/src/cramph/run_start_positions.py#L89-L93) (5 LOC)

```python
def extend_context(self, *, context: StatechartContext) -> None
```

**Explanation:** Gives `context` a `RunStartPositions` to record into.

**Parameters:**
- `context`: `StatechartContext` — The context handed to every node of the executed statecharts.

**Returns:** `None`

**Implementation Details:**
- Key calls: `context.ensure_extension`, `RunStartPositions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `cramph.executor.ExecutorExtension.extend_context`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:338 (Executor.__post_init__)`
- Test references: `test/giskardpy_test/motion_control_context.py:36 (create_context_with_motion_control)`

#### `RunStartPositionRecording.after_compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cramph/src/cramph/run_start_positions.py:L95-L101`](../../../../../cramph/src/cramph/run_start_positions.py#L95-L101) (7 LOC)

```python
def after_compile(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Forgets which nodes ran, since a new statechart was compiled, and remembers
where every degree of freedom is before the tick that compiling runs.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._running`
- Key calls: `self._remember_positions`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.executor.ExecutorExtension.after_compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_compile`

#### `RunStartPositionRecording.before_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/run_start_positions.py:L103-L109`](../../../../../cramph/src/cramph/run_start_positions.py#L103-L109) (7 LOC)

```python
def before_tick(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Records the runs the previous tick started, then remembers where every degree of
freedom is before anything moves it this tick.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._remember_positions`, `self._record_started_runs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.executor.TickingExecutorExtension.before_tick`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:518 (StatechartExecutor.tick)`

#### `RunStartPositionRecording.after_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/run_start_positions.py:L111-L115`](../../../../../cramph/src/cramph/run_start_positions.py#L111-L115) (5 LOC)

```python
def after_run(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Records the runs the last tick started.

**Parameters:**
- `executor`: `StatechartExecutor` — The executor this extension belongs to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._record_started_runs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `cramph.executor.ExecutorExtension.after_run`
- Polymorphic/dynamic production references: `cramph/src/cramph/executor.py:397 (Executor.finish_run)`

#### `RunStartPositionRecording._remember_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/run_start_positions.py:L117-L124`](../../../../../cramph/src/cramph/run_start_positions.py#L117-L124) (8 LOC)

```python
def _remember_positions(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Keep where every degree of freedom of the world is now.

**Parameters:**
- `executor`: `StatechartExecutor`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._positions_before_tick`
- Key calls: `dict`, `zip`, `state.positions.tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/run_start_positions.py:101 (RunStartPositionRecording.after_compile)`, `cramph/src/cramph/run_start_positions.py:109 (RunStartPositionRecording.before_tick)`

#### `RunStartPositionRecording._record_started_runs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/run_start_positions.py:L126-L148`](../../../../../cramph/src/cramph/run_start_positions.py#L126-L148) (23 LOC)

```python
def _record_started_runs(self, *, executor: StatechartExecutor) -> None
```

**Explanation:** Record, for each node whose run the latest tick started, where the degrees of
freedom it moves were before that tick.

**Parameters:**
- `executor`: `StatechartExecutor`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._running.discard`, `self._running.add`, `node.compute_world_access`, `RunStart`, `executor.context.require_extension`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/run_start_positions.py:108 (RunStartPositionRecording.before_tick)`, `cramph/src/cramph/run_start_positions.py:115 (RunStartPositionRecording.after_run)`
