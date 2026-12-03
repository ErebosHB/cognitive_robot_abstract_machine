[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.ormatic_experiments.scalability`

- **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py) (419 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 7 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Measures how ORMatic's class-diagram analysis and SQLAlchemy code generation scale with schema size (`build_cram_class_sets`, `ormatic_scalability_experiment`, `run_scalability_experiment`, `plot_scalability`, `main`). Randomly subsamples classes from `coraplex.orm.ormatic_interface` across drop probabilities from 0.9 down to 0.0 (pinning `AlternativeMapping` origins, `StatementNode`, and `Action`), times `ClassDiagram`, `ORMatic.make_all_tables()`, and `to_sqlalchemy_file()`, and outputs Typst tables plus a Plotly mean ± std band chart.

> **Module docstring:** This module provides functions and dataclass definitions for conducting scalability
experiments with the ORMatic library.

It includes tools for collecting mappable classes, alternative mappings, and type
mappings, as well as computing timing and structural statistics across multiple ORMatic
generation runs.

## Contents

- **Top-Level Functions:** [`build_cram_class_sets`](#build_cram_class_sets), [`_silence_ormatic_logger`](#_silence_ormatic_logger), [`ormatic_scalability_experiment`](#ormatic_scalability_experiment), [`_ormatic_scalability_experiment`](#_ormatic_scalability_experiment), [`run_scalability_experiment`](#run_scalability_experiment), [`plot_scalability`](#plot_scalability), [`main`](#main)
- **Classes:** [`ORMaticScalabilityExperimentResult`](#class-ormaticscalabilityexperimentresult) (0 methods), [`ORMaticScalabilityAggregateResult`](#class-ormaticscalabilityaggregateresult) (0 methods)

## Top-Level Functions

### `build_cram_class_sets`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L40-L73`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L40-L73) (34 LOC)

```python
def build_cram_class_sets() -> tuple[set[type], list[type], dict]
```

**Explanation:** Introspects `coraplex.orm.ormatic_interface` via `get_classes_of_ormatic_interface` to harvest all ORM-mapped classes, `AlternativeMapping` subclasses, and `type_mappings`. Augments with all `recursive_subclasses(AlternativeMapping)`, filters `classes` to dataclasses excluding `AlternativeMapping` subclasses while unioning in every mapping's `original_class()`, and returns the consistent `(classes, alternative_mappings, type_mappings)` tuple.

**Contract (Docstring):** Collect all mappable classes, alternative mappings, and type mappings from the
coraplex ORM interface.

Filters out non-dataclasses and AlternativeMapping subclasses from the raw
interface, then augments with the original classes of every registered
AlternativeMapping so the full set is consistent.

**Returns:** `tuple[set[type], list[type], dict]` — Tuple of (classes, alternative_mappings, type_mappings) ready to pass to `run_scalability_experiment`.

**Implementation Details:**
- Key calls: `recursive_subclasses`, `am.original_class`, `is_dataclass`, `issubclass`, `list`, `set`, `get_classes_of_ormatic_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:385 (main)`
- Test references: `test/experiments_test/test_scalability.py:18 (small_class_set)`

### `_silence_ormatic_logger`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L175-L182`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L175-L182) (8 LOC)

```python
@contextmanager
def _silence_ormatic_logger()
```

**Explanation:** Context manager that temporarily raises the `krrood.ormatic` logger level to `logging.CRITICAL` during repeated scalability benchmarks and restores the original level in a `finally` block.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `logger.setLevel`, `logging.getLogger`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:202 (ormatic_scalability_experiment)`

### `ormatic_scalability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L185-L205`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L185-L205) (21 LOC)

```python
def ormatic_scalability_experiment(filtered_classes: set[type], alternative_mappings: list[type], type_mappings: dict) -> ORMaticScalabilityExperimentResult
```

**Explanation:** Run a single ORMatic generation pass over a pre-determined class set and return
timing and structural measurements.

ORMatic log output is suppressed for the duration of the run to keep benchmark
output readable.

**Parameters:**
- `filtered_classes`: `set[type]` — The exact set of classes to map in this run.
- `alternative_mappings`: `list[type]` — AlternativeMapping subclasses to register with ORMatic.
- `type_mappings`: `dict` — Custom type-to-column mappings forwarded to `TypeDict`.

**Returns:** `ORMaticScalabilityExperimentResult` — Timing breakdown and class-diagram statistics for this single run.

**Implementation Details:**
- Key calls: `_silence_ormatic_logger`, `_ormatic_scalability_experiment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:300 (run_scalability_experiment)`
- Test references: `test/experiments_test/test_scalability.py:26 (test_experiment_timings_are_non_negative)`

### `_ormatic_scalability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L208-L260`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L208-L260) (53 LOC)

```python
def _ormatic_scalability_experiment(filtered_classes: set[type], alternative_mappings: list[type], type_mappings: dict) -> ORMaticScalabilityExperimentResult
```

**Explanation:** Times a single ORMatic schema generation pass over `filtered_classes` across three sequential phases: sorting classes and constructing `ClassDiagram`, instantiating `ORMatic` and invoking `make_all_tables()`, and emitting generated SQLAlchemy source to a temporary `.py` file via `to_sqlalchemy_file()`. Returns an `ORMaticScalabilityExperimentResult` with phase durations and class/association/inheritance counts.

**Contract (Docstring):** Inner implementation of a single ORMatic generation pass without logger suppression.

Measures three sequential phases: ClassDiagram construction, ORMatic table reasoning
(`make_all_tables`), and writing the generated SQLAlchemy file to a temp file.

**Parameters:**
- `filtered_classes`: `set[type]` — The exact set of classes to map in this run.
- `alternative_mappings`: `list[type]` — AlternativeMapping subclasses to register with ORMatic.
- `type_mappings`: `dict` — Custom type-to-column mappings forwarded to `TypeDict`.

**Returns:** `ORMaticScalabilityExperimentResult` — Timing breakdown and class-diagram statistics for this single run.

**Implementation Details:**
- Key calls: `ORMaticScalabilityExperimentResult`, `round`, `len`, `time.perf_counter`, `tempfile.NamedTemporaryFile`, `ormatic.to_sqlalchemy_file`, `ormatic.make_all_tables`, `ORMatic`, `OrmaticInterfaceInformation`, `TypeDict` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:203 (ormatic_scalability_experiment)`

### `run_scalability_experiment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L263-L328`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L263-L328) (66 LOC)

```python
def run_scalability_experiment(classes: list[type], alternative_mappings: list[type], type_mappings: dict, class_drop_probability: float=0.3, iterations: int=10, required_classes: list[type] | None=None) -> ORMaticScalabilityAggregateResult
```

**Explanation:** Runs `iterations` randomized ORMatic scalability passes at a given `class_drop_probability`. Each iteration retains every class with probability `1 - class_drop_probability`, unions in all `AlternativeMapping` original classes plus `required_classes` so the graph stays valid, runs `ormatic_scalability_experiment`, and aggregates structural counts and phase durations into an `ORMaticScalabilityAggregateResult`.

**Contract (Docstring):** Repeatedly sample a random subset of classes and run the ORMatic generation
pipeline, then aggregate timing and structural measurements across all runs.

Each iteration independently resamples the class subset so that the reported
standard deviations reflect variability from both class-set composition and runtime
noise.  AlternativeMapping original classes and any `required_classes` are always
present in every iteration's input, regardless of the drop probability.

**Parameters:**
- `classes`: `list[type]` — Full pool of candidate classes to sample from.
- `alternative_mappings`: `list[type]` — AlternativeMapping subclasses to register with ORMatic.
- `type_mappings`: `dict` — Custom type-to-column mappings forwarded to `TypeDict`.
- `class_drop_probability`: `float` = `0.3` — Per-class probability of exclusion in each iteration.
- `iterations`: `int` = `10` — Number of independent generation runs to aggregate.
- `required_classes`: `list[type] | None` = `None` — Classes pinned into every iteration's input set.

**Returns:** `ORMaticScalabilityAggregateResult` — Aggregated mean and standard deviation for all measurements.

**Implementation Details:**
- Key calls: `ORMaticScalabilityAggregateResult`, `MeanAndStandardDeviation.from_measurements`, `range`, `random.uniform`, `alternative_mapping.original_class`, `results.append`, `ormatic_scalability_experiment`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:403 (main)`

### `plot_scalability`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L331-L381`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L331-L381) (51 LOC)

```python
def plot_scalability(table: ExperimentsTable) -> go.Figure
```

**Explanation:** Builds a Plotly `go.Figure` band chart plotting mean `number_of_classes` on the x-axis against mean `total_duration` on the y-axis with a translucent `±1 std` shaded polygon band.

**Contract (Docstring):** Produce a band plot of number of classes (x) vs mean total runtime (y).

The shaded band covers mean ± 1 standard deviation of the total duration. The x-axis
uses the mean number of classes from each `ORMaticScalabilityAggregateResult`
row in `table`.

**Parameters:**
- `table`: `ExperimentsTable` — An `ExperimentsTable` whose rows are `ORMaticScalabilityAggregateResult` instances, typically produced by calling `run_scalability_experiment` at several different drop probabilities.

**Returns:** `go.Figure` — A Plotly figure ready for display or export.

**Implementation Details:**
- Key calls: `fig.update_layout`, `go.Figure`, `go.Scatter`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:415 (main)`
- Test references: `test/experiments_test/test_scalability.py:53 (test_plot_returns_figure)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L384-L415`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L384-L415) (32 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.ormatic_experiments.scalability`) that loads the CRAM class pool via `build_cram_class_sets()`, pins `[StatementNode, Action]`, sweeps `class_drop_probability` from 0.9 to 0.0 in steps of 0.1 (10 iterations each), prints a Typst table, and displays the Plotly scalability band chart.

**Implementation Details:**
- Key calls: `plot_scalability(table).show`, `plot_scalability`, `print`, `TypstRenderer(table).render_table`, `TypstRenderer`, `ExperimentsTable`, `tqdm.tqdm`, `results.append`, `run_scalability_experiment`, `build_cram_class_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:419 (<module>)`

## Classes

### Class `ORMaticScalabilityExperimentResult`

**Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L77-L118`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L77-L118) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Raw measurements from a single ORMatic generation run.

All durations are in seconds, rounded to two decimal places. Structural counts
reflect the class diagram that was actually built for the given filtered class set.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `total_duration` | `float` | *(required)* | Wall-clock time from ClassDiagram creation to file write completion. |
| `class_diagram_creation_duration` | `float` | *(required)* | Time spent constructing the ClassDiagram. |
| `ormatic_reasoning_duration` | `float` | *(required)* | Time spent in ORMatic.make_all_tables(). |
| `writing_to_file_duration` | `float` | *(required)* | Time spent serialising the generated SQLAlchemy code to a temp file. |
| `number_of_classes` | `int` | *(required)* | Number of classes in the filtered input set. |
| `number_of_associations` | `int` | *(required)* | Number of association edges in the resulting class diagram. |
| `number_of_inheritances` | `int` | *(required)* | Number of inheritance edges in the resulting class diagram. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ORMaticScalabilityAggregateResult`

**Source:** [`experiments/src/experiments/ormatic_experiments/scalability.py:L122-L171`](../../../../../../experiments/src/experiments/ormatic_experiments/scalability.py#L122-L171) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Aggregated statistics over multiple ORMatic generation runs at a fixed drop
probability.

Every numeric field is a `MeanAndStandardDeviation` computed across all
iterations of `run_scalability_experiment`.  Structural counts (classes,
associations, inheritances) vary between iterations because the class subset is
resampled each time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_drop_probability` | `float` | *(required)* | Fraction of classes randomly excluded from each iteration's input set. |
| `number_of_classes` | `MeanAndStandardDeviation` | *(required)* | Statistics over the size of the filtered class set across iterations. |
| `number_of_associations` | `MeanAndStandardDeviation` | *(required)* | Statistics over association edge count across iterations. |
| `number_of_inheritances` | `MeanAndStandardDeviation` | *(required)* | Statistics over inheritance edge count across iterations. |
| `total_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over total generation time (s) across iterations. |
| `class_diagram_creation_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over ClassDiagram construction time (s) across iterations. |
| `ormatic_reasoning_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over ORMatic reasoning time (s) across iterations. |
| `writing_to_file_duration` | `MeanAndStandardDeviation` | *(required)* | Statistics over file serialisation time (s) across iterations. |

*No methods defined directly on this class (pure data/enum/marker class).*
