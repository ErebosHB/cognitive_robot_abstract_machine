[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.records`

- **Source:** [`experiments/src/experiments/circuit_learning/records.py`](../../../../../../experiments/src/experiments/circuit_learning/records.py) (116 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 4 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines execution metadata types for the circuit learning benchmark: `RunKind` (`TRAINING`, `QUERIES`), `RunStatus` (`FINISHED`, `FAILED`, `TIMED_OUT`, `OUT_OF_MEMORY`, `SKIPPED`), immutable `BenchmarkRun` identifiers (with deterministic filesystem keys and `training_run()` dependency resolution), and `RunRecord` log entries persisted to SQLite.

> **Module docstring:** The records of the circuit learning benchmark besides its measured rows: the runs it
consists of and how each run ended.

## Contents

- **Classes:** [`RunKind`](#class-runkind) (0 methods), [`RunStatus`](#class-runstatus) (0 methods), [`BenchmarkRun`](#class-benchmarkrun) (2 methods), [`RunRecord`](#class-runrecord) (0 methods)

## Classes

### Class `RunKind`

**Source:** [`experiments/src/experiments/circuit_learning/records.py:L20-L26`](../../../../../../experiments/src/experiments/circuit_learning/records.py#L20-L26) | **Bases:** `StrEnum` | **Class references:** 9 prod, 6 test

What a run measures.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RunStatus`

**Source:** [`experiments/src/experiments/circuit_learning/records.py:L29-L38`](../../../../../../experiments/src/experiments/circuit_learning/records.py#L29-L38) | **Bases:** `StrEnum` | **Class references:** 15 prod, 0 test

How a run ended.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BenchmarkRun`

**Source:** [`experiments/src/experiments/circuit_learning/records.py:L45-L89`](../../../../../../experiments/src/experiments/circuit_learning/records.py#L45-L89) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 19 prod, 6 test

One run of the benchmark.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `RunKind` | *(required)* | What the run measures. |
| `dataset` | `DatasetName` | *(required)* | The dataset. |
| `method` | `LearningMethod` | *(required)* | The method that learns, or learned, the circuit. |
| `setting` | `ComputationSetting` | *(required)* | The setting the run computes in. |

#### `BenchmarkRun.key`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/records.py:L71-L77`](../../../../../../experiments/src/experiments/circuit_learning/records.py#L71-L77) (7 LOC)

```python
@property
def key(self) -> str
```

**Explanation:** Read-only property returning `f'{self.kind}.{self.dataset}.{self.method.name.lower()}.{self.setting.key}'`.

**Returns:** `str` — A name of the run unique within a benchmark, usable as a file name.

**Implementation Details:**
- Key calls: `self.method.name.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 3, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/database.py:108 (TrainedCircuitFiles.path)`, `experiments/src/experiments/circuit_learning/runner.py:385 (BenchmarkRunner.readiness)`, `experiments/src/experiments/circuit_learning/runner.py:414 (BenchmarkRunner.log_file)`, `experiments/src/experiments/circuit_learning/runner.py:422 (BenchmarkRunner.record)`, `experiments/src/experiments/circuit_learning/runner.py:432 (BenchmarkRunner.record)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:84 (test_every_training_run_has_a_file_named_after_it)`

#### `BenchmarkRun.training_run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/records.py:L79-L89`](../../../../../../experiments/src/experiments/circuit_learning/records.py#L79-L89) (11 LOC)

```python
def training_run(self) -> BenchmarkRun
```

**Explanation:** Implementation defined in source.

**Returns:** `BenchmarkRun` — The training run whose circuit a query run measures: the training of the same method on the same dataset in the method's first setting.

**Implementation Details:**
- Key calls: `BenchmarkRun`, `BenchmarkMethods().find(name=self.method).settings`, `BenchmarkMethods().find`, `BenchmarkMethods`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:188 (RunExecution.execute)`, `experiments/src/experiments/circuit_learning/runner.py:385 (BenchmarkRunner.readiness)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:105 (test_a_query_run_reads_the_circuit_of_its_training_run)`

### Class `RunRecord`

**Source:** [`experiments/src/experiments/circuit_learning/records.py:L93-L116`](../../../../../../experiments/src/experiments/circuit_learning/records.py#L93-L116) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

How a run of the benchmark ended.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `run` | `BenchmarkRun` | *(required)* | The run. |
| `status` | `RunStatus` | *(required)* | How it ended. |
| `duration` | `timedelta` | *(required)* | The wall-clock time from its start to its end. |
| `log_tail` | `str \| None` | `None` | The end of the output of a run that did not finish, `None` for one that did. |

*No methods defined directly on this class (pure data/enum/marker class).*
