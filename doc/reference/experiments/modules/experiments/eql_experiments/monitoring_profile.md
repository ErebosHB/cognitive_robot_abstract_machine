[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.eql_experiments.monitoring_profile`

- **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py) (531 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 5 classes, 15 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Benchmarks and line-profiles the runtime overhead of KRROOD EQL's two monitoring layers: Layer 1 call-stack capture (`@monitored` / `MonitoredRegistry.disabled`) and Layer 2 evaluation observers (`EvaluationTracker`, `SatisfiedConditionTracker`, `InferenceRecorder`). Defines four self-contained EQL workloads (`filter`, `multi_source`, `aggregation`, `inference`), executes an A/B wall-clock comparison across `BOTH_OFF`, `MONITORING_OFF`, and `FULL`, profiles hot monitoring methods with `LineProfiler`, and writes Markdown, CSV, and Typst reports.

> **Module docstring:** Profile the runtime overhead of EQL's monitoring machinery.

EQL adds two independent monitoring layers around query construction and evaluation:

- **Layer 1 - call-stack capture** (the `@monitored` decorator in
  `krrood.entity_query_language._monitoring`). On every monitored object's
  `__post_init__` it runs `inspect.stack`, builds a
  `krrood.entity_query_language._stack.StackFrame` per frame and filters out
  site-packages. It fires for `Variable`, `InstantiatedVariable` and `Query` both at
  construction time and during evaluation when inferred instances are created. It is globally
  toggleable through `krrood.entity_query_language._monitoring.MonitoredRegistry.disabled`.
- **Layer 2 - evaluation observers** (`krrood.entity_query_language.evaluation`). The
  default evaluation context attaches `EvaluationTracker`, `SatisfiedConditionTracker` and
  `InferenceRecorder`, which are invoked for every `on_evaluate_enter` / `on_result_yielded`
  / `on_conclusions_processed` event dispatched from the hot wrapper
  `SymbolicExpression._evaluate_`.

This module measures both layers two ways:

1. An A/B wall-clock stress test across three monitoring levels
   (`MonitoringLevel`) that reports mean +- standard deviation per iteration and the
   overhead of each level relative to the fully-disabled baseline.
2. A `line_profiler.LineProfiler` pass over every hot monitoring method, giving per-line
   timings so the most expensive lines are visible.

Both a console summary and a saved markdown + CSV report are produced. No `krrood` source is
modified - the monitoring levels are realised purely through the existing public
`MonitoredRegistry.disabled` and
`krrood.entity_query_language.evaluation_context.set_evaluation_context` APIs.

Run with (the `experiments` package must be importable, e.g. installed editable or with
`experiments/src` on `PYTHONPATH`)::

    python -m experiments.eql_experiments.monitoring_profile

This module deliberately does not use `from __future__ import annotations`: the
`experiments.experiment_definitions.ExperimentResult` introspector requires the dataclass
field annotations to be real classes rather than strings.

## Contents

- **Top-Level Functions:** [`_build_gadgets`](#_build_gadgets), [`_build_owners`](#_build_owners), [`_workload_filter`](#_workload_filter), [`_workload_multi_source`](#_workload_multi_source), [`_workload_aggregation`](#_workload_aggregation), [`_workload_inference`](#_workload_inference), [`build_workloads`](#build_workloads), [`apply_monitoring_level`](#apply_monitoring_level), [`measure_level`](#measure_level), [`run_ab_comparison`](#run_ab_comparison), [`monitoring_target_functions`](#monitoring_target_functions), [`profile_lines`](#profile_lines), [`_markdown_ab_table`](#_markdown_ab_table), [`write_report`](#write_report), [`main`](#main)
- **Classes:** [`Gadget`](#class-gadget) (0 methods), [`Owner`](#class-owner) (0 methods), [`Workload`](#class-workload) (0 methods), [`MonitoringLevel`](#class-monitoringlevel) (0 methods), [`MonitoringLevelResult`](#class-monitoringlevelresult) (0 methods)

## Top-Level Functions

### `_build_gadgets`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L124-L134`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L124-L134) (11 LOC)

```python
def _build_gadgets(count: int) -> list[Gadget]
```

**Explanation:** Construct a deterministic list of `Gadget` instances.

**Parameters:**
- `count`: `int` — Number of gadgets to create.

**Returns:** `list[Gadget]` — The freshly created gadgets.

**Implementation Details:**
- Key calls: `Gadget`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:169 (_workload_filter)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:178 (_workload_multi_source)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:189 (_workload_aggregation)`

### `_build_owners`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L137-L144`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L137-L144) (8 LOC)

```python
def _build_owners(count: int) -> list[Owner]
```

**Explanation:** Construct a deterministic list of `Owner` instances.

**Parameters:**
- `count`: `int` — Number of owners to create.

**Returns:** `list[Owner]` — The freshly created owners.

**Implementation Details:**
- Key calls: `Owner`, `range`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:179 (_workload_multi_source)`

### `_workload_filter`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L166-L172`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L166-L172) (7 LOC)

```python
def _workload_filter() -> int
```

**Explanation:** Single-source query with a conjunctive numeric/string filter.

**Returns:** `int` — Returns `len(list(query.evaluate()))`.

**Implementation Details:**
- Key calls: `len`, `list`, `query.evaluate`, `an`, `entity(g).where`, `entity`, `and_`, `variable`, `_build_gadgets`, `SymbolGraph().clear` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:209 (build_workloads)`

### `_workload_multi_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L175-L183`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L175-L183) (9 LOC)

```python
def _workload_multi_source() -> int
```

**Explanation:** Two-source (cross-product) query with conditions on both sources.

**Returns:** `int` — Returns `len(list(query.evaluate()))`.

**Implementation Details:**
- Key calls: `len`, `list`, `query.evaluate`, `an`, `set_of(g, o).where`, `set_of`, `and_`, `variable`, `_build_owners`, `_build_gadgets` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:210 (build_workloads)`

### `_workload_aggregation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L186-L192`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L186-L192) (7 LOC)

```python
def _workload_aggregation() -> int
```

**Explanation:** Aggregation query (count + max) over a filtered domain.

**Returns:** `int` — Returns `len(list(query.evaluate()))`.

**Implementation Details:**
- Key calls: `len`, `list`, `query.evaluate`, `an`, `set_of(eql.count(g), eql.max(g.weight, default=0)).where`, `set_of`, `eql.count`, `eql.max`, `variable`, `_build_gadgets` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:211 (build_workloads)`

### `_workload_inference`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L195-L200`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L195-L200) (6 LOC)

```python
def _workload_inference() -> int
```

**Explanation:** Generative inference query that creates a new instance (exercises `InferenceRecorder`).

**Returns:** `int` — Returns `len(list(query.evaluate()))`.

**Implementation Details:**
- Key calls: `len`, `list`, `query.evaluate`, `entity`, `make_gadget`, `inference`, `SymbolGraph().clear`, `SymbolGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:212 (build_workloads)`

### `build_workloads`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L203-L213`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L203-L213) (11 LOC)

```python
def build_workloads() -> list[Workload]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Workload]` — The standard set of workloads exercising filtering, multi-source joins, aggregation and generative inference.

**Implementation Details:**
- Key calls: `Workload`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:508 (main)`

### `apply_monitoring_level`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L231-L252`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L231-L252) (22 LOC)

```python
@contextmanager
def apply_monitoring_level(level: MonitoringLevel) -> Iterator[None]
```

**Explanation:** Activate the given monitoring *level* for the duration of the `with` block.

For `MonitoringLevel.BOTH_OFF` an empty `EvaluationContext` is installed; because
`SymbolicExpression._evaluate_` only builds the default observer context when none is
present, this suppresses all observer work for nested evaluations.

**Parameters:**
- `level`: `MonitoringLevel` — The monitoring configuration to activate.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `monitored.disabled`, `set_evaluation_context`, `EvaluationContext`, `_evaluation_context_var.reset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:288 (measure_level)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:404 (profile_lines)`

### `measure_level`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L272-L296`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L272-L296) (25 LOC)

```python
def measure_level(level: MonitoringLevel, workloads: list[Workload], iterations: int, warmups: int) -> list[float]
```

**Explanation:** Measures per-iteration wall-clock durations (in seconds) for executing every `Workload` in `workloads` sequentially under a given `MonitoringLevel`. Activates the requested level with `apply_monitoring_level(level)`, runs `warmups + iterations` full passes timed via `time.perf_counter()`, discards the leading `warmups` passes, and returns the remaining `iterations` durations.

**Contract (Docstring):** Time `iterations` passes over all *workloads* at the given monitoring *level*.

**Parameters:**
- `level`: `MonitoringLevel` — The monitoring configuration to measure.
- `workloads`: `list[Workload]` — The workloads to run, in order, once per iteration.
- `iterations`: `int` — Number of measured iterations.
- `warmups`: `int` — Number of leading iterations to discard before measuring.

**Returns:** `list[float]` — Per-iteration durations in seconds (length `iterations`).

**Implementation Details:**
- Key calls: `apply_monitoring_level`, `range`, `time.perf_counter`, `workload.run`, `durations_seconds.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:320 (run_ab_comparison)`

### `run_ab_comparison`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L299-L341`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L299-L341) (43 LOC)

```python
def run_ab_comparison(workloads: list[Workload], iterations: int, warmups: int) -> ExperimentsTable
```

**Explanation:** Runs the three-level A/B overhead comparison (`BOTH_OFF`, `MONITORING_OFF`, `FULL`) over `workloads` and aggregates results into an `ExperimentsTable` of `MonitoringLevelResult` rows. Converts each level's `measure_level` seconds into milliseconds via `MeanAndStandardDeviation.from_measurements(...).to(Unit.MILLISECONDS)`, takes `BOTH_OFF` as the baseline mean, and computes rounded absolute (`overhead_vs_baseline_ms`) and percentage (`overhead_vs_baseline_percent`) overheads.

**Contract (Docstring):** Run the A/B stress test across all three monitoring levels and aggregate the results.

**Parameters:**
- `workloads`: `list[Workload]` — The workloads to run each iteration.
- `iterations`: `int` — Number of measured iterations per level.
- `warmups`: `int` — Number of leading iterations to discard per level.

**Returns:** `ExperimentsTable` — A table with one `MonitoringLevelResult` row per monitoring level, ordered `both_off`, `monitoring_off`, `full`.

**Implementation Details:**
- Key calls: `ExperimentsTable`, `round`, `rows.append`, `MonitoringLevelResult`, `MeanAndStandardDeviation.from_measurements(measure_level(level, workloads, iterations, warmups), unit=Unit.SECONDS).to`, `MeanAndStandardDeviation.from_measurements`, `measure_level`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:510 (main)`

### `monitoring_target_functions`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L347-L380`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L347-L380) (34 LOC)

```python
def monitoring_target_functions() -> list[Callable]
```

**Explanation:** Assembles the complete list of hot KRROOD EQL monitoring callables for line-by-line profiling. Collects static Layer 1 stack-capture functions (`StackFrame.*`, `CallStack.*`, `MonitoredRegistry.is_monitored`), Layer 2 observer hooks (`EvaluationTracker.*`, `SatisfiedConditionTracker.*`, `InferenceRecorder.on_result_yielded`, `is_condition_participant`, `SymbolicExpression._evaluate_`), and dynamically discovers the per-class wrapped `__post_init__` closures from `monitored.monitored_classes`.

**Contract (Docstring):** Collect every hot monitoring function to feed to `line_profiler.LineProfiler`.

Layer 1 contributes the wrapped `__post_init__` of each monitored class (where
`inspect.stack` is called) plus the stack-building helpers. Layer 2 contributes the
observer callbacks and the dispatch/wrapper that invokes them.

**Returns:** `list[Callable]` — The functions to profile line by line.

**Implementation Details:**
- Key calls: `monitored_class.__dict__.get`, `targets.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:396 (profile_lines)`

### `profile_lines`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L383-L409`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L383-L409) (27 LOC)

```python
def profile_lines(workloads: list[Workload], repetitions: int) -> str
```

**Explanation:** Runs `line_profiler.LineProfiler` over all callables returned by `monitoring_target_functions()` under `MonitoringLevel.FULL` for `repetitions` passes over `workloads`. Suppresses `UserWarning` from profiling `@functools.wraps`-decorated `__post_init__` wrappers so call-stack capture lines are attributed directly, runs the nested `driver` function via `profiler.runcall`, and returns the formatted stats text from a `StringIO` buffer.

**Contract (Docstring):** Run a line-by-line profile of the monitoring functions under `MonitoringLevel.FULL`.

**Parameters:**
- `workloads`: `list[Workload]` — The workloads to drive the profiler.
- `repetitions`: `int` — Number of full passes over the workloads to profile.

**Returns:** `str` — The formatted `line_profiler` statistics as text.

**Implementation Details:**
- Key calls: `buffer.getvalue`, `profiler.print_stats`, `io.StringIO`, `apply_monitoring_level`, `profiler.runcall`, `warnings.catch_warnings`, `warnings.simplefilter`, `monitoring_target_functions`, `profiler.add_function`, `LineProfiler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:511 (main)`

#### `profile_lines.<locals>.driver`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L399-L402`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L399-L402) (4 LOC)

```python
def driver() -> None
```

**Explanation:** Local execution closure passed to `LineProfiler.runcall` inside `profile_lines` that invokes every `workload.run()` in `workloads` sequentially for `repetitions` passes so per-line monitoring costs are accumulated across all four EQL workloads.

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `workload.run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `profile_lines` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_markdown_ab_table`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L415-L431`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L415-L431) (17 LOC)

```python
def _markdown_ab_table(table: ExperimentsTable) -> str
```

**Explanation:** Render the A/B comparison as a GitHub-flavoured markdown table.

**Parameters:**
- `table`: `ExperimentsTable` — The table produced by `run_ab_comparison`.

**Returns:** `str` — The markdown table as a string.

**Implementation Details:**
- Key calls: `'\n'.join`, `lines.append`, `' | '.join`, `str`, `row.get_column_values`, `h.replace`, `MonitoringLevelResult.get_column_names`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:487 (write_report)`, `experiments/src/experiments/eql_experiments/monitoring_profile.py:524 (main)`

### `write_report`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L434-L496`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L434-L496) (63 LOC)

```python
def write_report(table: ExperimentsTable, line_stats: str, iterations: int, warmups: int, line_repetitions: int, output_dir: Path) -> Path
```

**Explanation:** Persists the EQL monitoring profile outputs to `monitoring_profile_report.md` and `monitoring_profile_timings.csv` inside `output_dir`. Writes CSV columns (`level`, `mean_ms`, `std_ms`, `overhead_vs_baseline_ms`, `overhead_vs_baseline_percent`) for each row in `table` and generates a Markdown report containing platform/Python metadata, the rendered A/B Markdown table, and the verbatim `line_profiler` attribution output.

**Contract (Docstring):** Write the markdown report and CSV of A/B timings.

**Parameters:**
- `table`: `ExperimentsTable` — The A/B comparison table.
- `line_stats`: `str` — The per-line profiler output.
- `iterations`: `int` — Measured iterations per level (recorded in the report header).
- `warmups`: `int` — Discarded warm-up iterations per level.
- `line_repetitions`: `int` — Number of passes used for the line-profiled run.
- `output_dir`: `Path` — Directory to write `monitoring_profile_report.md` and `.csv` into.

**Returns:** `Path` — Path to the markdown report.

**Implementation Details:**
- Key calls: `report_path.write_text`, `platform.platform`, `platform.python_version`, `_markdown_ab_table`, `csv_path.open`, `csv.writer`, `writer.writerow`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:514 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L502-L527`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L502-L527) (26 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.eql_experiments.monitoring_profile`) that builds the four EQL workloads, executes `run_ab_comparison` (30 iterations, 5 warmups) and `profile_lines` (20 repetitions), writes the Markdown and CSV reports next to the module via `write_report`, and prints both a Markdown table and a `TypstRenderer` table to stdout.

**Contract (Docstring):** Run the A/B stress test and per-line profile, print a summary and write the report.

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(table).render_table`, `TypstRenderer`, `_markdown_ab_table`, `write_report`, `Path`, `profile_lines`, `run_ab_comparison`, `build_workloads`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/eql_experiments/monitoring_profile.py:531 (<module>)`

## Classes

### Class `Gadget`

**Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L92-L108`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L92-L108) | **Bases:** `Symbol` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 6 prod, 0 test

A small symbol with a few attributes used to exercise filters and aggregations.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the gadget. |
| `weight` | `int` | *(required)* | The weight of the gadget. |
| `category` | `str` | *(required)* | The category of the gadget. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Owner`

**Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L112-L118`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L112-L118) | **Bases:** `Symbol` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 3 prod, 0 test

A symbol used as a second source to exercise multi-source (cross-product) queries.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the owner. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Workload`

**Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L151-L163`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L151-L163) | **Decorators:** `@dataclass` | **Class references:** 8 prod, 0 test

A single, self-contained unit of EQL work.

Each workload rebuilds its query and domain on every call so that both
construction-time and evaluation-time monitoring overhead are measured, and clears the
`krrood.symbol_graph.symbol_graph.SymbolGraph` first so repeated runs stay bounded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Human-readable identifier shown in reports. |
| `run` | `Callable[[], int]` | *(required)* | Builds and fully consumes the query, returning the number of results produced. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MonitoringLevel`

**Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L219-L227`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L219-L227) | **Bases:** `Enum` | **Class references:** 9 prod, 0 test

The three monitoring configurations compared by the A/B stress test.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MonitoringLevelResult`

**Source:** [`experiments/src/experiments/eql_experiments/monitoring_profile.py:L259-L269`](../../../../../../experiments/src/experiments/eql_experiments/monitoring_profile.py#L259-L269) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

One row of the A/B comparison table: timing for a single monitoring level.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `level` | `str` | *(required)* | The `MonitoringLevel` value this row reports. |
| `duration_per_iteration` | `MeanAndStandardDeviation` | *(required)* | Mean +- standard deviation of the wall-clock time for one pass over all workloads. |
| `overhead_vs_baseline_ms` | `float` | *(required)* | Mean milliseconds added relative to the `both_off` baseline (0.0 for the baseline). |
| `overhead_vs_baseline_percent` | `float` | *(required)* | Overhead relative to the `both_off` baseline as a percentage (0.0 for the baseline). |

*No methods defined directly on this class (pure data/enum/marker class).*
