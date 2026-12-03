[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.control_loop_experiments.benchmark`

- **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py) (483 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 5 classes, 4 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

CLI driver and aggregation layer (`python -m experiments.control_loop_experiments.benchmark`) for measuring Giskard's per-cycle control-loop latency. Runs each `(scenario, plotter_mode, repetition)` in an isolated subprocess (`BenchmarkMultiRun._measure_in_subprocess`) to avoid cross-scenario contamination from worlds, symbol graphs, or ROS nodes, aggregates cycle/compile statistics into `ControlLoopBenchmarkResult` and hierarchical `PhaseBreakdownResult` tables, supports optional `cProfile` capture (`--profile-to`), and renders Typst figures.

> **Module docstring:** Measure how long the control loop of Giskard needs per cycle.

Every measurement runs in a subprocess of its own, so that worlds, symbol graphs and ros
nodes of one scenario cannot slow down the next one. Call the module without arguments to
measure everything::

    python -m experiments.control_loop_experiments.benchmark

> **Note:**
    The scenarios need the `iai_pr2_description`, `iai_kitchen` and `iai_apartment`
    packages on the ros package path.

## Contents

- **Top-Level Functions:** [`measure_one_scenario`](#measure_one_scenario), [`run_sweep`](#run_sweep), [`parse_arguments`](#parse_arguments), [`main`](#main)
- **Classes:** [`ControlLoopBenchmarkResult`](#class-controlloopbenchmarkresult) (1 methods), [`NoProfilesMeasuredError`](#class-noprofilesmeasurederror) (2 methods), [`PhaseBreakdownResult`](#class-phasebreakdownresult) (2 methods), [`BenchmarkMultiRun`](#class-benchmarkmultirun) (3 methods), [`MeasurementProcessFailedError`](#class-measurementprocessfailederror) (2 methods)

## Top-Level Functions

### `measure_one_scenario`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L379-L402`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L379-L402) (24 LOC)

```python
def measure_one_scenario(arguments: argparse.Namespace) -> None
```

**Explanation:** Measure a single scenario and write the profile to the requested file.

**Parameters:**
- `arguments`: `argparse.Namespace`

**Returns:** `None`

**Implementation Details:**
- Key calls: `Path(arguments.write_result_to).write_text`, `Path`, `json.dumps`, `profile.to_json`, `print`, `TypstRenderer(PhaseBreakdownResult.table_for(profile)).render_figure`, `TypstRenderer`, `PhaseBreakdownResult.table_for`, `IsolatedBenchmarkSession`, `runner.run` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:477 (main)`

### `run_sweep`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L405-L417`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L405-L417) (13 LOC)

```python
def run_sweep(arguments: argparse.Namespace) -> None
```

**Explanation:** Measure every requested configuration and print the comparison.

**Parameters:**
- `arguments`: `argparse.Namespace`

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `sweep.render_figure`, `sweep.execute`, `BenchmarkMultiRun`, `PlotterMode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:479 (main)`

### `parse_arguments`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L420-L471`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L420-L471) (52 LOC)

```python
def parse_arguments() -> argparse.Namespace
```

**Explanation:** Configures and parses the `argparse` CLI for the Giskard control-loop benchmark, supporting sweep flags (`--scenarios`, `--repeats`, `--plotter-modes`, `--target-frequency`) as well as single-process worker flags (`--scenario`, `--plotter-mode`, `--write-result-to`, `--profile-to`) validated against `BENCHMARK_SCENARIOS` and `PlotterMode`.

**Contract (Docstring):** Describe what the benchmark can measure.

**Returns:** `argparse.Namespace`

**Implementation Details:**
- Key calls: `parser.parse_args`, `parser.add_argument`, `list`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:475 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L474-L479`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L474-L479) (6 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.control_loop_experiments.benchmark`) that parses arguments via `parse_arguments()` and dispatches either to `measure_one_scenario` (when `--scenario` is passed for an isolated worker run or `cProfile` run) or `run_sweep` to benchmark and render Typst figures across all requested scenarios and plotter modes.

**Returns:** `None`

**Implementation Details:**
- Key calls: `run_sweep`, `measure_one_scenario`, `parse_arguments`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:483 (<module>)`

## Classes

### Class `ControlLoopBenchmarkResult`

**Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L51-L139`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L51-L139) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

What the repetitions of one scenario under one plotter mode measured.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scenario_name` | `str` | *(required)* | Which motion was measured. |
| `plotter_mode` | `PlotterMode` | *(required)* | Whether Giskard recorded the trajectory of the motion while it was measured. |
| `control_cycles` | `MeanAndStandardDeviation` | *(required)* | How many cycles the motion took. |
| `cycle_mean` | `MeanAndStandardDeviation` | *(required)* | How long an average control cycle took. |
| `cycle_p95` | `MeanAndStandardDeviation` | *(required)* | How long the slower cycles took, ignoring the worst twentieth. |
| `cycle_maximum` | `MeanAndStandardDeviation` | *(required)* | How long the slowest cycle took. |
| `budget_utilization` | `MeanAndStandardDeviation` | *(required)* | Share of the control budget an average cycle used; `1.0` means the loop is exactly fast enough. |
| `cycles_per_second` | `MeanAndStandardDeviation` | *(required)* | How many cycles the loop sustains per second of cycle time. |
| `compile_duration` | `MeanAndStandardDeviation` | *(required)* | How long turning the motion statechart into a controller took. |

#### `ControlLoopBenchmarkResult.from_profiles`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L103-L139`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L103-L139) (37 LOC)

```python
@classmethod
def from_profiles(cls, *, plotter_mode: PlotterMode, profiles: list[CallTreeProfile]) -> ControlLoopBenchmarkResult
```

**Explanation:** Aggregates a non-empty list of repeated `CallTreeProfile` runs for one scenario and `plotter_mode` into a single `ControlLoopBenchmarkResult` row, raising `NoProfilesMeasuredError` if `profiles` is empty. Computes `MeanAndStandardDeviation` across repetitions for control cycle count, inclusive mean, 95th percentile, maximum cycle latency (converted from seconds to milliseconds), control budget utilization, sustainable cycles per second, and controller compile duration.

**Contract (Docstring):** Aggregate the repetitions of one configuration into a single row.

**Parameters:**
- `plotter_mode`: `PlotterMode`
- `profiles`: `list[CallTreeProfile]`

**Returns:** `ControlLoopBenchmarkResult`

**Implementation Details:**
- Key calls: `cls`, `MeanAndStandardDeviation.from_measurements`, `MeanAndStandardDeviation.from_measurements([cycle.inclusive_mean for cycle in cycles], unit=Unit.SECONDS).to`, `MeanAndStandardDeviation.from_measurements([cycle.inclusive_percentile(95) for cycle in cycles], unit=Unit.SECONDS).to`, `cycle.inclusive_percentile`, `MeanAndStandardDeviation.from_measurements([cycle.inclusive_maximum for cycle in cycles], unit=Unit.SECONDS).to`, `MeanAndStandardDeviation.from_measurements([profile.compile_duration for profile in profiles], unit=Unit.SECONDS).to`, `NoProfilesMeasuredError`
- Raises: `NoProfilesMeasuredError` (If not a single repetition was measured.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:298 (BenchmarkMultiRun.execute)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:125 (TestRepetitionAggregation.test_measurements_are_aggregated_over_the_repetitions)`, `test/experiments_test/test_control_loop_benchmark.py:155 (TestRepetitionAggregation.test_maximum_of_every_repetition_is_kept)`, `test/experiments_test/test_control_loop_benchmark.py:168 (TestRepetitionAggregation.test_a_configuration_that_was_never_measured_is_rejected)`

### Class `NoProfilesMeasuredError`

**Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L143-L160`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L143-L160) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Raised when a configuration is aggregated that was never measured.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plotter_mode` | `PlotterMode` | *(required)* | The plotter mode whose repetitions are missing. |

#### `NoProfilesMeasuredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L153-L157`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L153-L157) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:224 (TestFailureReporting.test_missing_repetitions_name_the_plotter_mode)`

#### `NoProfilesMeasuredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L159-L160`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L159-L160) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `PhaseBreakdownResult`

**Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L167-L246`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L167-L246) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

What one phase of the control cycle cost, as one row of the call tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `phase` | `str` | *(required)* | Name of the phase, indented by how deep it sits below the control cycle. |
| `calls_per_cycle` | `float` | *(required)* | How often the phase ran in an average cycle. |
| `inclusive_mean_milliseconds` | `float` | *(required)* | How long a call took, including the phases it called. |
| `exclusive_mean_milliseconds` | `float` | *(required)* | How long the phase itself cost per cycle, excluding the phases it called. |
| `inclusive_p95_milliseconds` | `float` | *(required)* | How long the slower calls took, ignoring the worst twentieth. |
| `inclusive_maximum_milliseconds` | `float` | *(required)* | How long the slowest call took. |
| `share_of_cycle` | `float` | *(required)* | Share of the total cycle time that went into this phase. |

#### `PhaseBreakdownResult.table_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L208-L212`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L208-L212) (5 LOC)

```python
@classmethod
def table_for(cls, profile: CallTreeProfile) -> ExperimentsTable
```

**Explanation:** Break one measurement down into its phases, slowest branch first at every level.

**Parameters:**
- `profile`: `CallTreeProfile`

**Returns:** `ExperimentsTable` — Returns `ExperimentsTable(cls._rows_for(profile, (CONTROL_CYCLE_PHASE,)))`.

**Implementation Details:**
- Key calls: `ExperimentsTable`, `cls._rows_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:397 (measure_one_scenario)`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:261 (TestPhaseBreakdown.test_phases_are_reported_below_the_cycle_that_called_them)`, `test/experiments_test/test_control_loop_benchmark.py:268 (TestPhaseBreakdown.test_time_is_split_between_a_phase_and_its_children)`

#### `PhaseBreakdownResult._rows_for`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L215-L246`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L215-L246) (32 LOC)

```python
@classmethod
def _rows_for(cls, profile: CallTreeProfile, path: PhasePath) -> list[PhaseBreakdownResult]
```

**Explanation:** Recursively traverses a `CallTreeProfile` call tree starting at `path` to build indented `PhaseBreakdownResult` table rows. For the current phase, computes average calls per cycle, inclusive mean, per-cycle exclusive mean, inclusive p95, inclusive maximum (in milliseconds), and fraction of total control-cycle time, then recurses into `profile.children_of(path)` ordered by descending `inclusive_total`.

**Contract (Docstring):** The row of the phase at the given path, followed by everything it called.

**Parameters:**
- `profile`: `CallTreeProfile`
- `path`: `PhasePath`

**Returns:** `list[PhaseBreakdownResult]`

**Implementation Details:**
- Recursive implementation.
- Key calls: `rows.extend`, `cls._rows_for`, `sorted`, `profile.children_of`, `cls`, `len`, `round`, `samples.inclusive_percentile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:212 (PhaseBreakdownResult.table_for)`

### Class `BenchmarkMultiRun`

**Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L253-L344`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L253-L344) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Runs every requested configuration in a subprocess and collects the results.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scenario_names` | `list[str]` | *(required)* | The motions that are measured. |
| `plotter_modes` | `list[PlotterMode]` | *(required)* | The plotter modes every motion is measured under. |
| `repeats` | `int` | *(required)* | How often every configuration is measured. |
| `target_frequency` | `float` | *(required)* | Frequency the controller is discretized for, in hertz. |
| `results` | `list[ControlLoopBenchmarkResult]` | `field(default_factory=list)` | The configurations measured so far. |

#### `BenchmarkMultiRun.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L283-L301`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L283-L301) (19 LOC)

```python
def execute(self) -> None
```

**Explanation:** Measure every configuration and aggregate its repetitions.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._measure_in_subprocess`, `range`, `self.results.append`, `ControlLoopBenchmarkResult.from_profiles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:415 (run_sweep)`

#### `BenchmarkMultiRun._measure_in_subprocess`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L303-L335`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L303-L335) (33 LOC)

```python
def _measure_in_subprocess(self, *, scenario_name: str, plotter_mode: PlotterMode, repetition: int) -> CallTreeProfile
```

**Explanation:** Executes a single `(scenario_name, plotter_mode, repetition)` benchmark in a clean child Python process (`python -m experiments.control_loop_experiments.benchmark --scenario ... --write-result-to <tempfile>`) so ROS nodes, symbol graphs, and loaded worlds cannot interfere across runs. Raises `MeasurementProcessFailedError` on non-zero exit status, and deserializes the child's JSON output back into a `CallTreeProfile`.

**Contract (Docstring):** Run one measurement in a process of its own and read its result.

**Parameters:**
- `scenario_name`: `str`
- `plotter_mode`: `PlotterMode`
- `repetition`: `int`

**Returns:** `CallTreeProfile`

**Implementation Details:**
- Key calls: `tempfile.NamedTemporaryFile`, `str`, `print`, `subprocess.run`, `MeasurementProcessFailedError`, `CallTreeProfile.from_json`, `json.loads`, `Path(result_file.name).read_text`, `Path`
- Raises: `MeasurementProcessFailedError` (If the measuring process did not finish.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:290 (BenchmarkMultiRun.execute)`

#### `BenchmarkMultiRun.render_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L337-L344`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L337-L344) (8 LOC)

```python
def render_figure(self) -> str
```

**Explanation:** Render every configuration as one row, so the spread between them is visible.

**Returns:** `str` — Returns `TypstRenderer(ExperimentsTable(self.results)).render_figure(f'Control cycle time per scenario, as mean and standard deviation over {self.repeats} repetitions.')`.

**Implementation Details:**
- Key calls: `TypstRenderer(ExperimentsTable(self.results)).render_figure`, `TypstRenderer`, `ExperimentsTable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/control_loop_experiments/benchmark.py:417 (run_sweep)`

### Class `MeasurementProcessFailedError`

**Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L348-L373`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L348-L373) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Raised when the subprocess measuring a scenario did not finish successfully.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scenario_name` | `str` | *(required)* | The motion whose measurement was attempted. |
| `return_code` | `int` | *(required)* | The code the measuring process exited with. |

#### `MeasurementProcessFailedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L363-L367`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L363-L367) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:231 (TestFailureReporting.test_failed_measurement_names_the_scenario_and_the_return_code)`, `test/experiments_test/test_control_loop_benchmark.py:245 (TestFailureReporting.test_the_suggestion_is_part_of_what_is_raised)`

#### `MeasurementProcessFailedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/control_loop_experiments/benchmark.py:L369-L373`](../../../../../../experiments/src/experiments/control_loop_experiments/benchmark.py#L369-L373) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Test references: `test/experiments_test/test_control_loop_benchmark.py:245 (TestFailureReporting.test_the_suggestion_is_part_of_what_is_raised)`
