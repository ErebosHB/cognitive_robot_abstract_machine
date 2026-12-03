[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.rows`

- **Source:** [`experiments/src/experiments/circuit_learning/rows.py`](../../../../../../experiments/src/experiments/circuit_learning/rows.py) (286 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 8 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the ORM-mapped `ExperimentResult` row dataclasses written to the benchmark SQLite database: `BenchmarkConfiguration`, `TrainingResult`, `ExactQueriesResult` (with `Query` enum), `LikelihoodSpeedResult`, `SamplingSpeedResult`, `ConditioningSpeedResult`, and `TruncationSpeedResult`.

> **Module docstring:** Rows of the circuit learning benchmark: one row type per table, each holding the
configuration it was measured in.

## Contents

- **Classes:** [`Query`](#class-query) (0 methods), [`BenchmarkConfiguration`](#class-benchmarkconfiguration) (1 methods), [`TrainingResult`](#class-trainingresult) (0 methods), [`ExactQueriesResult`](#class-exactqueriesresult) (0 methods), [`LikelihoodSpeedResult`](#class-likelihoodspeedresult) (0 methods), [`SamplingSpeedResult`](#class-samplingspeedresult) (0 methods), [`ConditioningSpeedResult`](#class-conditioningspeedresult) (0 methods), [`TruncationSpeedResult`](#class-truncationspeedresult) (0 methods)

## Classes

### Class `Query`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L30-L39`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L30-L39) | **Bases:** `StrEnum` | **Class references:** 5 prod, 0 test

A query a circuit may answer exactly.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BenchmarkConfiguration`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L46-L106`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L46-L106) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

The method, dataset and computation setting one measurement was taken in.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `learning_method` | `LearningMethod` | *(required)* | The method that learned the circuit. |
| `dataset` | `DatasetName` | *(required)* | The dataset the circuit was learned from and evaluated on. |
| `array_library` | `ArrayLibrary` | *(required)* | The array library the measured computation ran with. |
| `device` | `Device` | *(required)* | The device the measured computation ran on. |
| `floating_point_type` | `FloatingPointType` | *(required)* | The floating point type of the measured computation. |
| `edge_representation` | `EdgeRepresentation` | *(required)* | How the circuit stored its edges during the measured computation. |
| `seed` | `int` | *(required)* | The seed of the structure, of the initial parameters and of the row order. |

#### `BenchmarkConfiguration.from_setting`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/rows.py:L87-L106`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L87-L106) (20 LOC)

```python
@classmethod
def from_setting(cls, *, learning_method: LearningMethod, dataset: DatasetName, setting: ComputationSetting, seed: int) -> BenchmarkConfiguration
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `learning_method`: `LearningMethod`
- `dataset`: `DatasetName`
- `setting`: `ComputationSetting`
- `seed`: `int`

**Returns:** `BenchmarkConfiguration` — The configuration of a method and dataset in a setting.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:128 (TrainingMeasurement.run)`, `experiments/src/experiments/circuit_learning/runner.py:181 (RunExecution.execute)`

### Class `TrainingResult`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L113-L180`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L113-L180) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

What learning a circuit cost, how large the circuit is and how well it fits.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `BenchmarkConfiguration` | *(required)* | The setting the circuit was learned in. |
| `training_duration` | `timedelta` | *(required)* | Wall-clock time of learning, structure and compilation included. |
| `epochs_until_convergence` | `int \| None` | *(required)* | Number of passes over the training rows, `None` for methods without iterations. |
| `average_epoch_duration` | `timedelta \| None` | *(required)* | Mean wall-clock time of an epoch after the first, which also compiles the training step, `None` for methods without iterations. |
| `converged` | `bool \| None` | *(required)* | Whether training stopped by convergence rather than by the epoch or time limit, `None` for methods without iterations. |
| `peak_memory_bytes` | `int` | *(required)* | Largest memory use during learning, on the device it trained on. |
| `number_of_parameters` | `int` | *(required)* | Number of parameters of the learned circuit. |
| `number_of_edges` | `int` | *(required)* | Number of edges of the learned circuit. |
| `average_train_log_likelihood` | `float` | *(required)* | Mean log-likelihood per training row. |
| `average_test_log_likelihood` | `float` | *(required)* | Mean log-likelihood per test row. |
| `fraction_of_test_rows_without_support` | `float` | *(required)* | Fraction of the test rows the circuit gives likelihood zero, which make the mean test log-likelihood minus infinity. |
| `average_test_log_likelihood_of_supported_rows` | `float` | *(required)* | Mean log-likelihood of the test rows of positive likelihood, minus infinity if there are none. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExactQueriesResult`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L184-L197`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L184-L197) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The queries a learned circuit answers exactly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `BenchmarkConfiguration` | *(required)* | The setting the circuit was learned in. |
| `exact_queries` | `list[Query]` | *(required)* | The queries the learned circuit answers exactly. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LikelihoodSpeedResult`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L201-L219`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L201-L219) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

How fast a learned circuit computes the likelihood of test rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `BenchmarkConfiguration` | *(required)* | The setting the likelihood was computed in. |
| `first_call_duration` | `timedelta` | *(required)* | Time of the first likelihood call, including any compilation. |
| `rows_per_second` | `float` | *(required)* | Test rows evaluated per second after the first call. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SamplingSpeedResult`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L223-L241`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L223-L241) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

How fast a learned circuit draws samples.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `BenchmarkConfiguration` | *(required)* | The setting the samples were drawn in. |
| `first_call_duration` | `timedelta` | *(required)* | Time of the first sampling call. |
| `samples_per_second` | `float` | *(required)* | Samples drawn per second after the first call. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ConditioningSpeedResult`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L245-L264`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L245-L264) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

How long a learned circuit takes to condition on observed values of some variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `BenchmarkConfiguration` | *(required)* | The setting the conditioning ran in. |
| `number_of_conditioned_variables` | `int` | *(required)* | Number of variables whose values are observed. |
| `conditioning_time` | `MeanAndStandardDeviation` | *(required)* | Time to build the conditional circuit, over the test rows the observations come from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TruncationSpeedResult`

**Source:** [`experiments/src/experiments/circuit_learning/rows.py:L268-L286`](../../../../../../experiments/src/experiments/circuit_learning/rows.py#L268-L286) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

How long a learned circuit takes to truncate to an event.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `BenchmarkConfiguration` | *(required)* | The setting the truncation ran in. |
| `number_of_simple_sets` | `int` | *(required)* | Number of disjoint simple sets the event is made of. |
| `truncation_time` | `MeanAndStandardDeviation` | *(required)* | Time to build the truncated circuit, over the events of this size. |

*No methods defined directly on this class (pure data/enum/marker class).*
