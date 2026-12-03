[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.ormatic_experiments.reliability`

- **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py) (378 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 8 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Benchmarks end-to-end ORMatic serialization and SQLite round-trip reliability (`reliability_experiment`, `run_reliability_experiment`, `plot_reliability`, `main`) on simulated HSRB navigation plans inside `iai_apartment`. Measures world construction, kinematic plan execution of underspecified `NavigateAction` sequences grounded via `ProbabilisticBackend`, `to_dao()`, SQLite commit, `selectin_loading` read-back, and `from_dao()` reconstruction, rendering Typst tables and grouped Plotly violin plots.

> **Module docstring:** This module provides functionality to build an HSRB robot world, create robot action
plans, execute plans in a simulated environment, and measure the performance of data
operations, such as serialization and database storage.

It includes tools for running experiments to evaluate the reliability and performance of
robotic action plans and data operations.

## Contents

- **Top-Level Functions:** [`_build_hsrb_world`](#_build_hsrb_world), [`build_cram_world`](#build_cram_world), [`_random_navigate_action`](#_random_navigate_action), [`create_plan`](#create_plan), [`reliability_experiment`](#reliability_experiment), [`run_reliability_experiment`](#run_reliability_experiment), [`plot_reliability`](#plot_reliability), [`main`](#main)
- **Classes:** [`ORMaticReliabilityExperimentResult`](#class-ormaticreliabilityexperimentresult) (0 methods), [`ORMaticReliabilityAggregateResult`](#class-ormaticreliabilityaggregateresult) (0 methods)

## Top-Level Functions

### `_build_hsrb_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L50-L67`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L50-L67) (18 LOC)

```python
def _build_hsrb_world() -> World
```

**Explanation:** Constructs an HSRB `World` from `HSRB.get_ros_file_path()` via `URDFParser`, registers the `HSRB` semantic robot annotation, and inserts `map -> odom_combined` (`Connection6DoF`) and `odom_combined -> base` (`OmniDrive`, hardware interface enabled on active DoFs) connections inside `world.modify_world()`.

**Returns:** `World`

**Implementation Details:**
- Key calls: `world.modify_world`, `Body`, `PrefixedName`, `Connection6DoF.create_with_dofs`, `world.add_connection`, `OmniDrive.create_with_dofs`, `world.set_dofs_has_hardware_interface`, `HSRB.from_world`, `urdf_parser.create_world`, `URDFParser.from_file` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:75 (build_cram_world)`

### `build_cram_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L70-L86`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L70-L86) (17 LOC)

```python
def build_cram_world()
```

**Explanation:** Build an HSRB+apartment world and return `(world, hsrb, extensions)`, the
extensions being what its plans read from their context.

**Returns:** Returns `(hsrb_world, hsrb, extensions)`.

**Implementation Details:**
- Key calls: `RobotAccess`, `StatementGrounding`, `ProbabilisticBackend`, `hsrb_world.get_semantic_annotations_by_type`, `hsrb_world.get_body_by_name`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `hsrb_world.merge_world`, `URDFParser.from_file(_APARTMENT_URDF).create_world`, `URDFParser.from_file`, `_build_hsrb_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:287 (run_reliability_experiment)`

### `_random_navigate_action`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L89-L99`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L89-L99) (11 LOC)

```python
def _random_navigate_action(world: World)
```

**Explanation:** Return an underspecified `NavigateAction` with randomised pose.

**Parameters:**
- `world`: `World`

**Returns:** Returns `action`.

**Implementation Details:**
- Key calls: `action.limit`, `a(NavigateAction)`, `a`, `a(Pose2D.from_xy_yaw)`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:108 (create_plan)`

### `create_plan`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L102-L111`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L102-L111) (10 LOC)

```python
def create_plan(world: World, n_actions: int) -> Sequence
```

**Explanation:** Create a sequential plan with *n_actions* random `NavigateAction` instances.

**Parameters:**
- `world`: `World`
- `n_actions`: `int`

**Returns:** `Sequence` — Returns `Sequence(nodes=[StatementNode(statement=_random_navigate_action(world)) for _ in range(n_actions)])`.

**Implementation Details:**
- Key calls: `Sequence`, `StatementNode`, `_random_navigate_action`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:217 (reliability_experiment)`

### `reliability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L198-L265`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L198-L265) (68 LOC)

```python
def reliability_experiment(plan_size: int, world: World, extensions: list[ContextExtension], world_building_duration: float) -> ORMaticReliabilityExperimentResult
```

**Explanation:** Executes one timed ORMatic round-trip cycle for a sequential plan of `plan_size` underspecified `NavigateAction` steps on `world`. Runs `KinematicallySimulatedPlanExecutor` with `StatechartContext`, converts the executed plan to SQLAlchemy DAOs via `to_dao(plan)`, creates an in-memory SQLite schema from `coraplex.orm.ormatic_interface.Base`, commits the DAO, reloads the `SequenceDAO` under `selectin_loading(session)`, reconstructs the plan via `fetched.from_dao()`, tears down the database, and returns an `ORMaticReliabilityExperimentResult`.

**Contract (Docstring):** Run a single reliability iteration: create and execute a plan, then write it to an
in-memory SQLite database, measuring each phase separately.

**Parameters:**
- `plan_size`: `int` — Number of actions to include in the random plan.
- `world`: `World` — The pre-built world to create the plan in.
- `extensions`: `list[ContextExtension]` — What the plan reads from its context.
- `world_building_duration`: `float` — Pre-measured world building time (s).

**Returns:** `ORMaticReliabilityExperimentResult` — Timing breakdown for this single run.

**Implementation Details:**
- Key calls: `ORMaticReliabilityExperimentResult`, `round`, `engine.dispose`, `session.close`, `drop_database`, `selectin_loading`, `time.perf_counter`, `session.scalars(select(SequenceDAO).where(SequenceDAO.database_id == dao.database_id)).one`, `session.scalars`, `select(SequenceDAO).where` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:290 (run_reliability_experiment)`

### `run_reliability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L268-L316`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L268-L316) (49 LOC)

```python
def run_reliability_experiment(plan_size: int, iterations: int=10) -> tuple[ORMaticReliabilityAggregateResult, list[ORMaticReliabilityExperimentResult]]
```

**Explanation:** Runs `iterations` independent repetitions of `reliability_experiment` for plans of `plan_size` actions, rebuilding the full HSRB + `iai_apartment` world from scratch (`build_cram_world`) on each iteration so `world_building_duration` is measured alongside execution and database phases. Aggregates all six timing phases with `MeanAndStandardDeviation.from_measurements` into an `ORMaticReliabilityAggregateResult` and returns `(aggregate, raw)`.

**Contract (Docstring):** Run *iterations* reliability experiment cycles for plans of *plan_size* actions and
aggregate the results.

The world is rebuilt from scratch on every iteration so that
`world_building_duration` is measured repeatedly and yields a meaningful
mean and standard deviation.

**Parameters:**
- `plan_size`: `int` — Number of actions per plan.
- `iterations`: `int` = `10` — Number of independent iterations to aggregate.

**Returns:** `tuple[ORMaticReliabilityAggregateResult, list[ORMaticReliabilityExperimentResult]]` — Tuple of (aggregate result, raw per-iteration results).

**Implementation Details:**
- Key calls: `ORMaticReliabilityAggregateResult`, `MeanAndStandardDeviation.from_measurements`, `range`, `time.perf_counter`, `build_cram_world`, `reliability_experiment`, `raw.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:368 (main)`

### `plot_reliability`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L319-L356`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L319-L356) (38 LOC)

```python
def plot_reliability(raw_results: list[ORMaticReliabilityExperimentResult]) -> go.Figure
```

**Explanation:** Generates a grouped Plotly `go.Figure` violin plot (with inner box plots and mean lines) comparing duration distributions across plan sizes for five phases: `Plan Execution`, `to_dao()`, `Write to DB`, `Read from DB`, and `from_dao()`.

**Contract (Docstring):** Produce a grouped violin plot of plan size vs duration for each timing phase.

**Parameters:**
- `raw_results`: `list[ORMaticReliabilityExperimentResult]` — All per-iteration `ORMaticReliabilityExperimentResult` instances across every plan size.

**Returns:** `go.Figure` — A Plotly figure ready for display or export.

**Implementation Details:**
- Key calls: `fig.update_layout`, `go.Figure`, `traces.append`, `go.Violin`, `str`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:374 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L359-L374`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L359-L374) (16 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.ormatic_experiments.reliability`) that sweeps `plan_size` over `[1, 3]` with 10 iterations each via `run_reliability_experiment`, prints the aggregated `ExperimentsTable` using `TypstRenderer`, and opens the interactive Plotly violin figure.

**Implementation Details:**
- Key calls: `plot_reliability(all_raw).show`, `plot_reliability`, `print`, `TypstRenderer(table).render_table`, `TypstRenderer`, `ExperimentsTable`, `tqdm.tqdm`, `run_reliability_experiment`, `aggregate_results.append`, `all_raw.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:378 (<module>)`

## Classes

### Class `ORMaticReliabilityExperimentResult`

**Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L115-L153`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L115-L153) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Raw timings from a single plan-creation, execution and DB-write cycle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_size` | `int` | *(required)* | Number of actions in the plan. |
| `world_building_duration` | `float` | *(required)* | Seconds to build the PR2+apartment world. |
| `plan_execution_duration` | `float` | *(required)* | Seconds to execute the plan with a simulated executor. |
| `to_data_access_object_duration` | `float` | *(required)* | Seconds for to_dao() to serialise the plan to a DAO. |
| `writing_to_database_duration` | `float` | *(required)* | Combined seconds for session.add(dao) + session.commit(). |
| `reading_from_database_duration` | `float` | *(required)* | Seconds for reading the stored plan back with session.scalars(...).one(). |
| `reconstruction_duration` | `float` | *(required)* | Seconds for fetched_plan.from_dao(). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ORMaticReliabilityAggregateResult`

**Source:** [`experiments/src/experiments/ormatic_experiments/reliability.py:L157-L195`](../../../../../../experiments/src/experiments/ormatic_experiments/reliability.py#L157-L195) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Aggregated timings across multiple reliability experiment runs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plan_size` | `int` | *(required)* | Number of actions in each plan in this aggregate. |
| `world_building_duration` | `MeanAndStandardDeviation` | *(required)* | Mean and standard deviation of world-building time across runs (seconds). |
| `plan_execution_duration` | `MeanAndStandardDeviation` | *(required)* | Mean and standard deviation of plan execution time in simulation (seconds). |
| `to_data_access_object_duration` | `MeanAndStandardDeviation` | *(required)* | Mean and standard deviation of to_dao() serialisation time (seconds). |
| `writing_to_database_duration` | `MeanAndStandardDeviation` | *(required)* | Mean and standard deviation of session.add() + session.commit() time (seconds). |
| `reading_from_database_duration` | `MeanAndStandardDeviation` | *(required)* | Mean and standard deviation of the time reading the stored plan back (seconds). |
| `reconstruction_duration` | `MeanAndStandardDeviation` | *(required)* | Mean and standard deviation of from_dao() reconstruction time (seconds). |

*No methods defined directly on this class (pure data/enum/marker class).*
