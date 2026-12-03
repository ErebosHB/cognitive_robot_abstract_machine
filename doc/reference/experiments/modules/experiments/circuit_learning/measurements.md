[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.measurements`

- **Source:** [`experiments/src/experiments/circuit_learning/measurements.py`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py) (510 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 4 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Implements the core measurement harnesses of the circuit learning benchmark: `TrainingMeasurement` (recording training wall-clock time, convergence history, peak CPU/GPU memory across `HostMemory`, JAX, and PyTorch, parameter/edge counts, and train/test log-likelihoods including support coverage) and `QueryMeasurement` (benchmarking first-call vs. steady-state likelihood throughput, sampling throughput, conditioning latency, disjoint-cell truncation latency, and exact query support including support-determinism checks for causal queries).

> **Module docstring:** What the circuit learning benchmark measures: the cost of learning a circuit and how
well it fits, which queries it answers exactly, and how fast it answers likelihood,
sampling, conditioning and truncation queries.

## Contents

- **Classes:** [`MeasuredTraining`](#class-measuredtraining) (0 methods), [`TrainingMeasurement`](#class-trainingmeasurement) (3 methods), [`QueryTiming`](#class-querytiming) (0 methods), [`QueryMeasurement`](#class-querymeasurement) (11 methods)

## Classes

### Class `MeasuredTraining`

**Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L61-L74`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L61-L74) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

The measurements of a training and the circuit it learned.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `result` | `TrainingResult` | *(required)* | The measurements. |
| `circuit` | `LayeredProbabilisticCircuit` | *(required)* | The learned circuit, its parameters stored as the setting it was learned in says. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TrainingMeasurement`

**Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L78-L180`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L78-L180) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Learns a circuit with a method on a dataset in a setting and measures it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `BenchmarkDataset` | *(required)* | The dataset. |
| `method` | `BenchmarkMethod` | *(required)* | The method. |
| `setting` | `ComputationSetting` | *(required)* | The setting to learn in. |
| `context` | `TrainingContext` | *(required)* | The limits of training. |

#### `TrainingMeasurement.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L103-L160`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L103-L160) (58 LOC)

```python
def run(self) -> MeasuredTraining
```

**Explanation:** Executes one full circuit training measurement for `(dataset, method, setting, context)`. Resets host peak memory tracking, times `self.method.learn(...)` via `time.perf_counter()`, captures peak GPU memory (combining JAX `peak_bytes_in_use` and PyTorch `max_memory_allocated`) or host RSS peak, and evaluates chunked train and test log-likelihoods via `ChunkedLogLikelihoodEvaluation`. Computes parameter count, total inner-layer edge count, unsupported test row fraction (`-inf`), and supported-row mean log-likelihood, returning both the populated `TrainingResult` row and the trained `LayeredProbabilisticCircuit` in `MeasuredTraining`.

**Returns:** `MeasuredTraining` — The measurements and the learned circuit.

**Implementation Details:**
- Key calls: `MeasuredTraining`, `TrainingResult`, `BenchmarkConfiguration.from_setting`, `int`, `sum`, `circuit.root.all_layers`, `isinstance`, `float`, `train.mean`, `test.mean` (+13 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:192 (RunExecution.execute)`

#### `TrainingMeasurement.supported_mean`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L163-L170`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L163-L170) (8 LOC)

```python
@staticmethod
def supported_mean(*, log_likelihoods: np.ndarray) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `log_likelihoods`: `np.ndarray` — The log-likelihood of every row.

**Returns:** `float` — The mean over the rows of positive likelihood, minus infinity if there are none.

**Implementation Details:**
- Key calls: `len`, `float`, `supported.mean`, `np.isneginf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:156 (TrainingMeasurement.run)`

#### `TrainingMeasurement.peak_device_memory_bytes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L172-L180`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L172-L180) (9 LOC)

```python
def peak_device_memory_bytes(self) -> int
```

**Explanation:** Implementation defined in source.

**Returns:** `int` — The most GPU memory jax and torch held at once since the process started, summed.

**Implementation Details:**
- Key calls: `int`, `statistics.get`, `torch.cuda.max_memory_allocated`, `jax.devices(Device.GRAPHICS_PROCESSOR)[0].memory_stats`, `jax.devices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:115 (TrainingMeasurement.run)`

### Class `QueryTiming`

**Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L187-L200`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L187-L200) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

How long a query took the first time and on average after that.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `first_call` | `timedelta` | *(required)* | The time of the first call, which includes any compilation. |
| `later_call` | `timedelta` | *(required)* | The mean time of a call after the first. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QueryMeasurement`

**Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L204-L510`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L204-L510) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Measures the queries of a stored circuit in one setting: the likelihood in every
setting, and sampling, conditioning, truncation and exactness on the host.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `BenchmarkDataset` | *(required)* | The dataset the circuit was learned from. |
| `configuration` | `BenchmarkConfiguration` | *(required)* | The method and dataset of the circuit, in the setting the queries run in. |
| `setting` | `ComputationSetting` | *(required)* | The setting the queries run in. |
| `circuit` | `LayeredProbabilisticCircuit` | *(required)* | The circuit, with host parameters. |
| `likelihood_rows` | `int` | `10000` | The most test rows a likelihood call evaluates. |
| `sampled_rows` | `int` | `1000` | The number of samples a sampling call draws. |
| `minimum_timing` | `timedelta` | `timedelta(seconds=1)` | How long a query is repeated after its first call to measure its speed. |
| `query_sizes` | `tuple[int, ...]` | `(5, 10, 25, 50, 100)` | The numbers of conditioned variables and of simple sets of truncation events. |
| `repetitions` | `int` | `10` | The number of conditionings and truncations per size. |
| `seed` | `int` | `69` | The seed of the observations and events. |
| `random_number_generator` | `np.random.Generator` | `field(init=False, repr=False)` | The generator of the observations and events. |

#### `QueryMeasurement.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L265-L269`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L265-L269) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Seed `random_number_generator`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.random_number_generator`
- Key calls: `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QueryMeasurement.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L271-L284`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L271-L284) (14 LOC)

```python
def run(self) -> list[ExperimentResult]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExperimentResult]` — The rows of every query measured in `setting`.

**Implementation Details:**
- Key calls: `ComputationSetting.host`, `rows.append`, `self.exact_queries`, `rows.extend`, `self.truncation_speeds`, `self.conditioning_speeds`, `self.sampling_speed`, `self.setting.placed`, `self.likelihood_speed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/runner.py:179 (RunExecution.execute)`

#### `QueryMeasurement.timed_calls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L286-L304`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L286-L304) (19 LOC)

```python
def timed_calls(self, *, query: Callable[[], Any]) -> QueryTiming
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Callable[[], Any]` — A function without arguments that answers a query.

**Returns:** `QueryTiming` — The time of its first call and the mean time of the calls after it, repeated for at least `minimum_timing`.

**Implementation Details:**
- Key calls: `QueryTiming`, `timedelta`, `time.perf_counter`, `query`, `self.minimum_timing.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:316 (QueryMeasurement.likelihood_speed)`, `experiments/src/experiments/circuit_learning/measurements.py:332 (QueryMeasurement.sampling_speed)`

#### `QueryMeasurement.likelihood_speed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L306-L323`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L306-L323) (18 LOC)

```python
def likelihood_speed(self) -> LikelihoodSpeedResult
```

**Explanation:** Implementation defined in source.

**Returns:** `LikelihoodSpeedResult` — How fast the circuit computes the likelihood of test rows.

**Implementation Details:**
- Key calls: `LikelihoodSpeedResult`, `timing.later_call.total_seconds`, `self.timed_calls`, `log_likelihoods.compute_chunk_log_likelihoods`, `ChunkedLogLikelihoodEvaluation`, `self.dataset.encoded`, `min`, `len`, `self.setting.placed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:275 (QueryMeasurement.run)`

#### `QueryMeasurement.sampling_speed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L325-L337`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L325-L337) (13 LOC)

```python
def sampling_speed(self, *, circuit: LayeredProbabilisticCircuit) -> SamplingSpeedResult
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — The circuit in `setting`.

**Returns:** `SamplingSpeedResult` — How fast the circuit draws samples.

**Implementation Details:**
- Key calls: `SamplingSpeedResult`, `timing.later_call.total_seconds`, `self.timed_calls`, `circuit.sample`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:279 (QueryMeasurement.run)`

#### `QueryMeasurement.conditioning_speeds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L339-L374`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L339-L374) (36 LOC)

```python
def conditioning_speeds(self, *, circuit: LayeredProbabilisticCircuit) -> list[ConditioningSpeedResult]
```

**Explanation:** Benchmarks conditional circuit construction time (`circuit.log_conditional(point)`) across increasing counts of observed variables from `self.query_sizes` up to `len(circuit.variables)`. For each size, performs `self.repetitions` trials by drawing a random test row and sampling `size` variables without replacement using `self.random_number_generator`, timing each call in milliseconds and aggregating with `MeanAndStandardDeviation.from_measurements` into `ConditioningSpeedResult` rows.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — The circuit in `setting`.

**Returns:** `list[ConditioningSpeedResult]` — How long conditioning on the values of a test row takes, for every number of observed variables up to the number of variables.

**Implementation Details:**
- Key calls: `len`, `range`, `int`, `self.random_number_generator.integers`, `self.random_number_generator.choice`, `time.perf_counter`, `circuit.log_conditional`, `milliseconds.append`, `results.append`, `ConditioningSpeedResult` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:280 (QueryMeasurement.run)`

#### `QueryMeasurement.truncation_speeds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L376-L401`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L376-L401) (26 LOC)

```python
def truncation_speeds(self, *, circuit: LayeredProbabilisticCircuit) -> list[TruncationSpeedResult]
```

**Explanation:** Benchmarks event truncation latency (`circuit.log_truncated(event)`) for composite events composed of `size` disjoint simple sets across `self.query_sizes`. For each repetition, constructs a disjoint grid-cell event from actual test rows via `self.cells_of_test_rows(circuit=circuit, number_of_cells=size)`, times the truncation in milliseconds, and returns one `TruncationSpeedResult` per event size.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — The circuit in `setting`.

**Returns:** `list[TruncationSpeedResult]` — How long truncating to an event of disjoint simple sets takes, for every number of simple sets.

**Implementation Details:**
- Key calls: `range`, `self.cells_of_test_rows`, `time.perf_counter`, `circuit.log_truncated`, `milliseconds.append`, `results.append`, `TruncationSpeedResult`, `MeanAndStandardDeviation.from_measurements`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:281 (QueryMeasurement.run)`

#### `QueryMeasurement.cells_of_test_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L403-L431`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L403-L431) (29 LOC)

```python
def cells_of_test_rows(self, *, circuit: LayeredProbabilisticCircuit, number_of_cells: int, bins: int=4) -> Event
```

**Explanation:** Constructs a composite `Event` consisting of up to `number_of_cells` disjoint grid cells populated by real test rows. Iterates over circuit variables in a randomly permuted order, incrementally expanding the grid via `self.distinct_cells(variables=chosen, bins=bins)` until at least `number_of_cells` distinct occupied cells exist, then randomly samples cells without replacement and combines them with `Event.from_simple_sets`.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — The circuit.
- `number_of_cells`: `int` — The number of simple sets of the event.
- `bins`: `int` = `4` — The number of quantile bins of a continuous variable.

**Returns:** `Event` — The union of the cells of distinct test rows in a grid over randomly chosen variables, a symbolic variable split by its values and a continuous one by the quantiles of the training rows, with as few variables as give enough distinct cells.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `int`, `self.random_number_generator.choice`, `len`, `min`, `list`, `self.random_number_generator.permutation`, `chosen.append`, `self.distinct_cells`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:388 (QueryMeasurement.truncation_speeds)`

#### `QueryMeasurement.distinct_cells`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L433-L472`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L433-L472) (40 LOC)

```python
def distinct_cells(self, *, variables: list, bins: int) -> dict[tuple, SimpleEvent]
```

**Explanation:** Partitions test rows across the specified `variables` into a dictionary mapping grid coordinate tuples to disjoint `SimpleEvent` cells. Symbolic variables partition directly by distinct category values, whereas continuous variables are discretized into `bins` intervals using unique quantiles computed on `self.dataset.train` (`closed_open` intervals bounded by `-inf` and `+inf`), returning one `SimpleEvent` per unique occupied cell key.

**Parameters:**
- `variables`: `list` — The variables of the grid.
- `bins`: `int` — The number of quantile bins of a continuous variable.

**Returns:** `dict[tuple, SimpleEvent]` — The cell of every distinct test row in the grid, by its key.

**Implementation Details:**
- Key calls: `zip`, `SimpleEvent.from_data`, `self.dataset.test[variable.name].to_numpy`, `isinstance`, `keys.append`, `assignments.append`, `set`, `np.unique`, `np.quantile`, `self.dataset.train[variable.name].to_numpy` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:424 (QueryMeasurement.cells_of_test_rows)`

#### `QueryMeasurement.exact_queries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L474-L488`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L474-L488) (15 LOC)

```python
def exact_queries(self) -> ExactQueriesResult
```

**Explanation:** Implementation defined in source.

**Returns:** `ExactQueriesResult` — The queries the circuit answers exactly.

**Implementation Details:**
- Key calls: `ExactQueriesResult`, `circuit.is_deterministic`, `queries.append`, `circuit.root.is_decomposable`, `queries.extend`, `self.is_support_deterministic_over_first_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:283 (QueryMeasurement.run)`

#### `QueryMeasurement.is_support_deterministic_over_first_variable`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/circuit_learning/measurements.py:L491-L510`](../../../../../../experiments/src/experiments/circuit_learning/measurements.py#L491-L510) (20 LOC)

```python
@staticmethod
def is_support_deterministic_over_first_variable(*, circuit: LayeredProbabilisticCircuit) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `circuit`: `LayeredProbabilisticCircuit` — The circuit with host parameters.

**Returns:** `bool` — Whether the children of every sum unit whose scope holds the first variable have disjoint supports over it, which a backdoor adjustment with that variable as the cause needs.

**Implementation Details:**
- Key calls: `isinstance`, `layer.component_supports`, `support.marginal`, `len`, `SumLayer.are_pairwise_disjoint`, `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/circuit_learning/measurements.py:482 (QueryMeasurement.exact_queries)`
