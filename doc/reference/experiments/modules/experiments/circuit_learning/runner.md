[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.runner`

- **Source:** [`experiments/src/experiments/circuit_learning/runner.py`](../../../../../../experiments/src/experiments/circuit_learning/runner.py) (656 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 6 classes, 1 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Orchestrates the full multi-process circuit learning benchmark (`BenchmarkRunner`, `RunExecution`, `RunLimits`, `RunInProgress`, CLI `main`). Partitions host CPU cores and GPUs via `krrood_compute_resources.machine.MachineDivision`, spawns isolated subprocesses with process confinement and XLA tuning flags, enforces per-run wall-clock timeouts and RSS memory ceilings via `psutil`, records outcomes in SQLite, and automatically resumes incomplete runs on restart.

> **Module docstring:** Runs the circuit learning benchmark: every method on every dataset in every setting it
supports, and the queries of every circuit learned in a method's first setting, each run
in a process of its own on a share of the GPU or the processor cores.

A restarted benchmark resumes after the runs its database records.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`OutputFile`](#class-outputfile) (0 methods), [`RunLimits`](#class-runlimits) (1 methods), [`RunExecution`](#class-runexecution) (1 methods), [`RunInProgress`](#class-runinprogress) (1 methods), [`BenchmarkRunner`](#class-benchmarkrunner) (11 methods), [`Command`](#class-command) (0 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L585-L652`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L585-L652) (68 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.circuit_learning.runner {run,execute}`) for the circuit learning benchmark suite. Parses output/cache directories, training duration, dataset/method filters, GPU/CPU share counts, and single-run worker parameters, dispatching `execute` directly to `RunExecution.execute()` and `run` to `BenchmarkRunner(...).run()`.

**Contract (Docstring):** Parse the command line and run the benchmark or one of its runs.

**Returns:** `None`

**Implementation Details:**
- Key calls: `BenchmarkRunner(datasets=[DatasetName[name] for name in arguments.datasets], methods=[LearningMethod[name] for name in a`, `BenchmarkRunner`, `MachineDivision`, `Command`, `RunExecution(run=from_json(json.loads(arguments.run)), database=BenchmarkDatabase(path=arguments.output / OutputFile.DAT`, `RunExecution`, `from_json`, `json.loads`, `BenchmarkDatabase`, `TrainedCircuitFiles` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:656 (<module>)`

## Classes

### Class `OutputFile`

**Source:** [`experiments/src/experiments/circuit_learning/runner.py:L75-L82`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L75-L82) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The files and directories of a benchmark's output directory.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RunLimits`

**Source:** [`experiments/src/experiments/circuit_learning/runner.py:L89-L130`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L89-L130) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The limits every run of a benchmark keeps to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `training_duration` | `timedelta` | `timedelta(hours=1)` | The time after which iterative training starts no further epoch. |
| `query_duration` | `timedelta` | `timedelta(hours=1)` | The time after which a run of queries is stopped. |
| `evaluation_allowance` | `timedelta` | `timedelta(minutes=30)` | The time a training run has beyond its training, for building the structure and evaluating the circuit. |
| `training_timeout_factor` | `float` | `2.0` | The multiple of `training_duration` a training run may train before it is stopped, since the epoch that is running when `training_duration` passes still finishes. |
| `memory_budget_bytes` | `int` | `0` | The most memory of its device a training step may allocate. |

#### `RunLimits.training_timeout`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L123-L130`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L123-L130) (8 LOC)

```python
@property
def training_timeout(self) -> timedelta
```

**Explanation:** Read-only property returning `self.training_timeout_factor * self.training_duration + self.evaluation_allowance`.

**Returns:** `timedelta` — The time after which a training run is stopped.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:493 (BenchmarkRunner.start)`

### Class `RunExecution`

**Source:** [`experiments/src/experiments/circuit_learning/runner.py:L137-L204`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L137-L204) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Carries out one run in the current process and stores what it measured.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `run` | `BenchmarkRun` | *(required)* | The run. |
| `database` | `BenchmarkDatabase` | *(required)* | The database of the benchmark. |
| `circuits` | `TrainedCircuitFiles` | *(required)* | The files of the circuits the training runs learned. |
| `cache_directory` | `Path` | *(required)* | The directory of the downloaded and prepared datasets. |
| `limits` | `RunLimits` | *(required)* | The limits of the run. |

#### `RunExecution.execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L167-L204`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L167-L204) (38 LOC)

```python
def execute(self) -> None
```

**Explanation:** Executes a single isolated `BenchmarkRun` inside a worker subprocess after enabling JAX 64-bit precision (`jax_enable_x64=True`). Loads the cached dataset via `PreparedDatasets` and resolves the `BenchmarkMethod`; for `RunKind.QUERIES` it reads the previously trained circuit JSON from `self.circuits` and stores `QueryMeasurement.run()` rows in SQLite, whereas for `RunKind.TRAINING` it executes `TrainingMeasurement.run()`, converts the learned circuit to NumPy host storage, writes its JSON file, and persists the `TrainingResult` row.

**Contract (Docstring):** Measure and store the rows; a training run also writes the circuit it learned to
its file.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.database.store`, `self.circuits.write`, `measured.circuit.to_namespace`, `TrainingMeasurement(dataset=dataset, method=method, setting=self.run.setting, context=TrainingContext(convergence=Conver`, `TrainingMeasurement`, `TrainingContext`, `Convergence`, `QueryMeasurement(dataset=dataset, configuration=BenchmarkConfiguration.from_setting(learning_method=self.run.method, dat`, `QueryMeasurement`, `BenchmarkConfiguration.from_setting` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:631 (main)`

### Class `RunInProgress`

**Source:** [`experiments/src/experiments/circuit_learning/runner.py:L211-L246`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L211-L246) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A run and the process carrying it out.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `run` | `BenchmarkRun` | *(required)* | The run. |
| `process` | `subprocess.Popen` | *(required)* | Its process. |
| `share` | `MachineShare` | *(required)* | The share of the machine it uses. |
| `start` | `float` | *(required)* | When it started, as `time.perf_counter` reads it. |
| `timeout` | `timedelta` | *(required)* | The time after which it is stopped. |

#### `RunInProgress.elapsed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L242-L246`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L242-L246) (5 LOC)

```python
@property
def elapsed(self) -> timedelta
```

**Explanation:** Read-only property returning `timedelta(seconds=time.perf_counter() - self.start)`.

**Returns:** `timedelta` — The time since the run started.

**Implementation Details:**
- Key calls: `timedelta`, `time.perf_counter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:507 (BenchmarkRunner.ended_status)`

### Class `BenchmarkRunner`

**Source:** [`experiments/src/experiments/circuit_learning/runner.py:L250-L570`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L250-L570) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

Runs every run on the shares of the machine, the most informative first.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `datasets` | `list[DatasetName]` | *(required)* | The datasets, smallest first. |
| `methods` | `list[LearningMethod]` | *(required)* | The methods. |
| `output` | `Path` | *(required)* | The output directory. |
| `cache_directory` | `Path` | *(required)* | The directory of the downloaded and prepared datasets. |
| `limits` | `RunLimits` | `field(default_factory=RunLimits)` | The limits of every run, its memory budget replaced by that of the share it runs on. |
| `division` | `MachineDivision` | `field(default_factory=MachineDivision)` | How the machine is divided among the runs. |
| `poll_interval` | `timedelta` | `timedelta(seconds=5)` | How often running runs are checked. |
| `log_tail_characters` | `int` | `3000` | How much of the end of a failed run's output its record keeps. |
| `first_settings_only` | `bool` | `False` | Whether only the trainings in each method's first setting and their queries run. |
| `finished` | `dict[str, RunStatus]` | `field(default_factory=dict)` | The status of every run that ended, by its key. |

#### `BenchmarkRunner.database`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L306-L310`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L306-L310) (5 LOC)

```python
@functools.cached_property
def database(self) -> BenchmarkDatabase
```

**Explanation:** Cached property returning `BenchmarkDatabase(path=self.output / OutputFile.DATABASE)`.

**Returns:** `BenchmarkDatabase` — The database of the output directory.

**Implementation Details:**
- Key calls: `BenchmarkDatabase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:427 (BenchmarkRunner.record)`, `experiments/src/experiments/circuit_learning/runner.py:541 (BenchmarkRunner.run_pending)`

#### `BenchmarkRunner.runs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L312-L375`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L312-L375) (64 LOC)

```python
def runs(self) -> list[BenchmarkRun]
```

**Explanation:** Builds the prioritized schedule of all feasible `BenchmarkRun` objects for the configured datasets, methods, and hardware `division`. Filters query settings (NumPy CPU plus JAX/PyTorch grids) and each method's supported settings to devices present in `self.division`, skips unsupported `(method, dataset)` pairs, and orders runs so every method's primary training runs first, followed by all query runs on those circuits, and finally secondary training settings unless `self.first_settings_only` is enabled.

**Returns:** `list[BenchmarkRun]` — Every run in a setting the shares of the machine can compute in, in the order it is started: the training in each method's first such setting, the queries of those circuits, then every other setting.

**Implementation Details:**
- Key calls: `datasets.load`, `methods.find`, `method.settings`, `self.division.shares_device`, `method.supports`, `first.append`, `BenchmarkRun`, `queries.extend`, `rest.extend`, `query_settings.sort` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:524 (BenchmarkRunner.run)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:68 (test_runs_without_graphics_processor_stay_on_processor_cores)`

#### `BenchmarkRunner.readiness`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L377-L390`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L377-L390) (14 LOC)

```python
def readiness(self, *, run: BenchmarkRun) -> RunStatus | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `BenchmarkRun` — A run that has not started.

**Returns:** `RunStatus | None` — `None` if it can start, `RunStatus.SKIPPED` if it never can, `RunStatus.FINISHED` if it has to wait.

**Implementation Details:**
- Key calls: `self.finished.get`, `run.training_run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:555 (BenchmarkRunner.run_pending)`

#### `BenchmarkRunner.machine`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L392-L407`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L392-L407) (16 LOC)

```python
def machine(self) -> Machine
```

**Explanation:** Implementation defined in source.

**Returns:** `Machine` — The machine the benchmark runs on, with the memory of the first CUDA device if the division has shares of the GPU.

**Implementation Details:**
- Key calls: `Machine.from_current_process`, `TorchDeviceMemory`, `torch.device`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:544 (BenchmarkRunner.run_pending)`

#### `BenchmarkRunner.log_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L409-L414`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L409-L414) (6 LOC)

```python
def log_file(self, *, run: BenchmarkRun) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `run`: `BenchmarkRun` — A run.

**Returns:** `Path` — The file its output is written to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:423 (BenchmarkRunner.record)`, `experiments/src/experiments/circuit_learning/runner.py:463 (BenchmarkRunner.start)`

#### `BenchmarkRunner.record`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L416-L432`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L416-L432) (17 LOC)

```python
def record(self, *, run: BenchmarkRun, status: RunStatus, duration: timedelta) -> None
```

**Explanation:** Store how a run ended.

**Parameters:**
- `run`: `BenchmarkRun`
- `status`: `RunStatus`
- `duration`: `timedelta`

**Returns:** `None`

**Implementation Details:**
- Key calls: `print`, `self.database.store`, `RunRecord`, `log.exists`, `log.read_text`, `self.log_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:558 (BenchmarkRunner.run_pending)`, `experiments/src/experiments/circuit_learning/runner.py:553 (BenchmarkRunner.run_pending)`

#### `BenchmarkRunner.run_environment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L434-L453`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L434-L453) (20 LOC)

```python
def run_environment(self, *, share: MachineShare) -> dict[str, str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `share`: `MachineShare` — The share of the machine a run computes on.

**Returns:** `dict[str, str]` — The environment of the process of the run, whose jax divides the processor cores of a share without the GPU into as many devices as the largest power of two of at most its number of cores.

**Implementation Details:**
- Key calls: `' '.join`, `int`, `math.log2`, `len`, `options.append`, `CompilerOption.HOST_PLATFORM_DEVICE_COUNT.to_flag`, `CompilerOption.GRAPHICS_PROCESSOR_AUTOTUNE_LEVEL.to_flag`, `share.process_environment`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:459 (BenchmarkRunner.start)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:104 (compiler_options_of_share)`

#### `BenchmarkRunner.start`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L455-L497`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L455-L497) (43 LOC)

```python
def start(self, *, run: BenchmarkRun, share: MachineShare) -> RunInProgress
```

**Explanation:** Spawns an isolated child process (`python -m experiments.circuit_learning.runner execute ...`) to run a single `BenchmarkRun` on an allocated `MachineShare`. Configures `XLA_FLAGS` (disabling GPU autotuning and setting power-of-two CPU host device counts) via `self.run_environment`, passes the JSON-serialized run and share memory budget as CLI flags, redirects stdout/stderr to a per-run log file, confines CPU affinity/device visibility with `preexec_fn=share.confine_current_process`, and returns a tracked `RunInProgress` handle.

**Parameters:**
- `run`: `BenchmarkRun`
- `share`: `MachineShare`

**Returns:** `RunInProgress` — The run, started in a process of its own on the share.

**Implementation Details:**
- Key calls: `RunInProgress`, `time.perf_counter`, `subprocess.Popen`, `json.dumps`, `to_json`, `str`, `limits.training_duration.total_seconds`, `log.open`, `log.parent.mkdir`, `self.log_file` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:569 (BenchmarkRunner.run_pending)`

#### `BenchmarkRunner.ended_status`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L499-L518`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L499-L518) (20 LOC)

```python
def ended_status(self, *, running: RunInProgress) -> RunStatus | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `running`: `RunInProgress`

**Returns:** `RunStatus | None` — How the run ended, stopping it if it ran out of time or memory, `None` while it keeps running.

**Implementation Details:**
- Key calls: `psutil.Process(running.process.pid).memory_info`, `psutil.Process`, `running.process.kill`, `running.process.wait`, `running.process.poll`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:548 (BenchmarkRunner.run_pending)`

#### `BenchmarkRunner.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L520-L524`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L520-L524) (5 LOC)

```python
def run(self) -> None
```

**Explanation:** Run every run that has not ended in an earlier start.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.run_pending`, `self.runs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:641 (main)`

#### `BenchmarkRunner.run_pending`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/runner.py:L526-L570`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L526-L570) (45 LOC)

```python
def run_pending(self, *, runs: list[BenchmarkRun]) -> None
```

**Explanation:** Main polling scheduler loop for executing a list of `BenchmarkRun` jobs across available `MachineShare` slots with full crash/restart resumability. Validates that every run's target device exists in `self.division` (raising `NoShareForRunError` otherwise), loads already-completed keys from `self.database.run_records()`, and loops until `pending` and `running` are empty—reaping completed, timed-out, or RSS-over-limit processes, marking query runs `SKIPPED` if their prerequisite training run failed, and dispatching ready runs whenever a matching device share is free.

**Parameters:**
- `runs`: `list[BenchmarkRun]` — The runs, in the order they are started; those that ended in an earlier start are left out.

**Returns:** `None`

**Implementation Details:**
- Key calls: `list`, `self.ended_status`, `running.remove`, `free.append`, `self.record`, `self.readiness`, `pending.remove`, `timedelta`, `next`, `free.remove` (+10 more)
- Raises: `NoShareForRunError` (If a run is in a setting no share of the machine can compute in.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:524 (BenchmarkRunner.run)`
- Test references: `test/experiments_test/circuit_learning_test/test_runner.py:86 (test_run_without_a_share_fails)`

### Class `Command`

**Source:** [`experiments/src/experiments/circuit_learning/runner.py:L576-L582`](../../../../../../experiments/src/experiments/circuit_learning/runner.py#L576-L582) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The commands of the command line.

*No methods defined directly on this class (pure data/enum/marker class).*
