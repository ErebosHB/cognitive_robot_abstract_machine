[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.database`

- **Source:** [`experiments/src/experiments/circuit_learning/database.py`](../../../../../../experiments/src/experiments/circuit_learning/database.py) (127 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides SQLite-backed persistence (`BenchmarkDatabase`) and JSON serialization storage (`TrainedCircuitFiles`) shared across worker processes in the circuit learning benchmark. Uses KRROOD ORMatic DAOs (`to_dao`, `eql_to_sql`) with a configurable SQLite lock timeout to store experiment rows and retrieve ordered `RunRecord` histories for resumable benchmark execution, while writing learned `LayeredProbabilisticCircuit` instances to per-run JSON files.

> **Module docstring:** The database a run of the circuit learning benchmark keeps its records and measured rows
in, shared by every process of the run.

## Contents

- **Classes:** [`BenchmarkDatabase`](#class-benchmarkdatabase) (3 methods), [`TrainedCircuitFiles`](#class-trainedcircuitfiles) (3 methods)

## Classes

### Class `BenchmarkDatabase`

**Source:** [`experiments/src/experiments/circuit_learning/database.py:L31-L85`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L31-L85) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

An SQLite database of the runs, circuits and rows of one benchmark.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The file of the database, created with its tables on first use. |
| `lock_timeout` | `timedelta` | `timedelta(minutes=10)` | How long a process waits for another one to finish writing. |
| `session_maker` | `sessionmaker` | `field(init=False)` | The maker of the sessions on the database. |

#### `BenchmarkDatabase.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/circuit_learning/database.py:L51-L64`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L51-L64) (14 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Create the tables that do not exist yet.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.session_maker`
- Key calls: `sessionmaker`, `Base.metadata.create_all`, `create_engine`, `self.lock_timeout.total_seconds`, `self.path.parent.mkdir`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BenchmarkDatabase.store`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/database.py:L66-L73`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L66-L73) (8 LOC)

```python
def store(self, *, records: list[Any]) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `records`: `list[Any]` — Objects the ORM of the experiments maps, written in one transaction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.session_maker`, `session.add_all`, `to_dao`, `session.commit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:178 (RunExecution.execute)`, `experiments/src/experiments/circuit_learning/runner.py:204 (RunExecution.execute)`, `experiments/src/experiments/circuit_learning/runner.py:427 (BenchmarkRunner.record)`

#### `BenchmarkDatabase.run_records`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/database.py:L75-L85`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L75-L85) (11 LOC)

```python
def run_records(self) -> list[RunRecord]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[RunRecord]` — Every run that ended, in the order they were stored.

**Implementation Details:**
- Key calls: `self.session_maker`, `eql_to_sql(an(entity(record)), session).evaluate`, `eql_to_sql`, `an`, `entity`, `dao.from_dao`, `sorted`, `variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:541 (BenchmarkRunner.run_pending)`

### Class `TrainedCircuitFiles`

**Source:** [`experiments/src/experiments/circuit_learning/database.py:L92-L127`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L92-L127) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 4 test

The circuits training runs learned, one JSON file per run, kept for the runs that
measure their queries.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | *(required)* | The directory of the files. |

#### `TrainedCircuitFiles.path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/database.py:L103-L108`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L103-L108) (6 LOC)

```python
def path(self, *, training_run: BenchmarkRun) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `training_run`: `BenchmarkRun` — A training run.

**Returns:** `Path` — The file of the circuit it learned.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/circuit_learning/database.py:118 (TrainedCircuitFiles.write)`, `experiments/src/experiments/circuit_learning/database.py:126 (TrainedCircuitFiles.read)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:83 (test_every_training_run_has_a_file_named_after_it)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:84 (test_every_training_run_has_a_file_named_after_it)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:85 (test_every_training_run_has_a_file_named_after_it)`

#### `TrainedCircuitFiles.write`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/database.py:L110-L119`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L110-L119) (10 LOC)

```python
def write(self, *, training_run: BenchmarkRun, circuit: LayeredProbabilisticCircuit) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `training_run`: `BenchmarkRun` — The training run that learned the circuit.
- `circuit`: `LayeredProbabilisticCircuit` — The learned circuit, with host parameters.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.path(training_run=training_run).open`, `self.path`, `json.dump`, `to_json`, `self.directory.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:201 (RunExecution.execute)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:65 (test_a_written_circuit_is_read_back_with_the_same_likelihoods)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:81 (test_every_training_run_has_a_file_named_after_it)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:96 (test_a_query_run_reads_the_circuit_of_its_training_run)`

#### `TrainedCircuitFiles.read`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/database.py:L121-L127`](../../../../../../experiments/src/experiments/circuit_learning/database.py#L121-L127) (7 LOC)

```python
def read(self, *, training_run: BenchmarkRun) -> LayeredProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `training_run`: `BenchmarkRun` — A training run that finished.

**Returns:** `LayeredProbabilisticCircuit` — The circuit it learned.

**Implementation Details:**
- Key calls: `self.path(training_run=training_run).open`, `self.path`, `from_json`, `json.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:188 (RunExecution.execute)`
- Test references: `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:66 (test_a_written_circuit_is_read_back_with_the_same_likelihoods)`, `test/experiments_test/circuit_learning_test/test_trained_circuit_files.py:105 (test_a_query_run_reads_the_circuit_of_its_training_run)`
