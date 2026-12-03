[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.probabilistic_model_experiments.layered_circuit_speed`

- **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py) (659 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 9 classes, 7 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Core speed-benchmark suite and reusable timing/validation harness (`TimedCall`, `raise_if_answers_disagree`, `speedup_of`, `staircase_of_boxes`, `CircuitsDisagreeError`) comparing rustworkx vs. layered NumPy circuits on a 4-variable correlated-normal `JointProbabilityTree`. Benchmarks non-structural queries before and after truncation (`measure_query_durations`), batched staircase truncation scaling over 5–100 disjoint boxes (`measure_truncation_scaling`), and incremental point conditioning verified against marginal log-likelihood (`measure_conditioning`).

> **Module docstring:** Speed of the layered numpy probabilistic circuit compared to the rustworkx circuit it is
converted from, on a joint probability tree fitted to correlated normal samples: the
non-structural queries, truncating to events with a growing number of simple sets, and
conditioning on a partial point.

## Contents

- **Top-Level Functions:** [`staircase_of_boxes`](#staircase_of_boxes), [`raise_if_answers_disagree`](#raise_if_answers_disagree), [`speedup_of`](#speedup_of), [`measure_query_durations`](#measure_query_durations), [`measure_truncation_scaling`](#measure_truncation_scaling), [`measure_conditioning`](#measure_conditioning), [`main`](#main)
- **Classes:** [`BenchmarkStage`](#class-benchmarkstage) (0 methods), [`CorrelatedNormalTreeFactory`](#class-correlatednormaltreefactory) (1 methods), [`StaircaseTruncation`](#class-staircasetruncation) (1 methods), [`TimedCall`](#class-timedcall) (1 methods), [`CircuitsDisagreeError`](#class-circuitsdisagreeerror) (2 methods), [`QueryDurationResult`](#class-querydurationresult) (1 methods), [`TruncationScalingResult`](#class-truncationscalingresult) (0 methods), [`TruncationScaling`](#class-truncationscaling) (1 methods), [`ConditioningResult`](#class-conditioningresult) (0 methods)

## Top-Level Functions

### `staircase_of_boxes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L132-L170`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L132-L170) (39 LOC)

```python
def staircase_of_boxes(first: Continuous, second: Continuous, first_interval: SimpleInterval, second_interval: SimpleInterval, number_of_boxes: int) -> Event
```

**Explanation:** Constructs an `Event` consisting of `number_of_boxes` diagonally arranged disjoint 2D boxes across `first` and `second` spanning `first_interval` and `second_interval` via `np.linspace`. Because consecutive boxes differ along both dimensions, the product algebra cannot merge them into composite intervals, preserving exactly `number_of_boxes` simple sets for batched truncation benchmarks.

**Contract (Docstring):** Build an event out of `number_of_boxes` disjoint boxes, each with its own window
of both variables, so that the boxes are not merged into composite intervals.

**Parameters:**
- `first`: `Continuous` — The first variable to slice.
- `second`: `Continuous` — The second variable to slice.
- `first_interval`: `SimpleInterval` — The range of the first variable.
- `second_interval`: `SimpleInterval` — The range of the second variable.
- `number_of_boxes`: `int` — The number of boxes.

**Returns:** `Event` — The event.

**Implementation Details:**
- Key calls: `range`, `SimpleEvent.from_data({first: SimpleInterval.from_data(lower=first_edges[index], upper=first_edges[index + 1]).as_compos`, `SimpleEvent.from_data`, `SimpleInterval.from_data(lower=first_edges[index], upper=first_edges[index + 1]).as_composite_set`, `SimpleInterval.from_data`, `SimpleInterval.from_data(lower=second_edges[index], upper=second_edges[index + 1]).as_composite_set`, `np.linspace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:357 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:483 (measure_truncation_scaling)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:40 (test_the_staircase_has_one_simple_set_per_box)`

### `raise_if_answers_disagree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L243-L266`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L243-L266) (24 LOC)

```python
def raise_if_answers_disagree(query: str, rustworkx_answer: Any, layered_answer: Any, absolute_tolerance: float=1e-08)
```

**Explanation:** Make sure a measurement compares two circuits that still answer alike.

**Parameters:**
- `query`: `str` — The query both circuits answered.
- `rustworkx_answer`: `Any` — The answer of the rustworkx circuit.
- `layered_answer`: `Any` — The answer of the layered circuit.
- `absolute_tolerance`: `float` = `1e-08` — The absolute difference allowed between the answers.

**Implementation Details:**
- Key calls: `CircuitsDisagreeError`, `float`, `np.max`, `np.abs`, `np.asarray`, `np.allclose`
- Raises: `CircuitsDisagreeError` (If the answers differ by more than the tolerance.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:296 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:316 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:344 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:370 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:391 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:438 (GaussianMixtureBenchmark.measure_conditioning)` (+3 more)
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:94 (test_agreeing_answers_do_not_raise)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:99 (test_disagreeing_answers_raise_with_the_largest_difference)`

### `speedup_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L269-L278`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L269-L278) (10 LOC)

```python
def speedup_of(rustworkx_duration: MeanAndStandardDeviation, layered_duration: MeanAndStandardDeviation) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rustworkx_duration`: `MeanAndStandardDeviation` — The duration on the rustworkx circuit.
- `layered_duration`: `MeanAndStandardDeviation` — The duration on the layered circuit.

**Returns:** `float` — How many times faster the layered circuit was, by mean duration.

**Implementation Details:**
- Key calls: `round`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:232 (GaussianMixtureBenchmark.result_of)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:333 (QueryDurationResult.of)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:512 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:596 (measure_conditioning)`

### `measure_query_durations`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L337-L387`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L337-L387) (51 LOC)

```python
def measure_query_durations(stage: BenchmarkStage, rustworkx_circuit: RustworkxProbabilisticCircuit, layered: LayeredProbabilisticCircuit) -> list[QueryDurationResult]
```

**Explanation:** Benchmarks `log_likelihood` (for 100, 1,000, and 10,000 sampled events, checked via `raise_if_answers_disagree`), `sample` (1,000 and 10,000 draws), and `probability_of_simple_event` (over the support bounding box) on paired rustworkx and layered circuits, tagging each `QueryDurationResult` with `stage` (`BEFORE_TRUNCATION` or `AFTER_TRUNCATION`).

**Contract (Docstring):** Measure `log_likelihood`, `sample` and `probability_of_simple_event` on both
circuits.

**Parameters:**
- `stage`: `BenchmarkStage` — Whether this is measuring the original or the truncated circuit.
- `rustworkx_circuit`: `RustworkxProbabilisticCircuit` — The rustworkx circuit.
- `layered`: `LayeredProbabilisticCircuit` — The layered circuit it was converted from.

**Returns:** `list[QueryDurationResult]` — One result per query.

**Implementation Details:**
- Key calls: `results.append`, `QueryDurationResult.of`, `TimedCall.of`, `rustworkx_circuit.probability_of_simple_event`, `layered.probability_of_simple_event`, `rustworkx_circuit.support.bounding_box`, `rustworkx_circuit.sample`, `layered.sample`, `rustworkx_circuit.log_likelihood`, `layered.log_likelihood` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:608 (main)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:633 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:51 (test_query_durations_measure_every_query_of_the_stage)`

### `measure_truncation_scaling`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L460-L520`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L460-L520) (61 LOC)

```python
def measure_truncation_scaling(rustworkx_circuit: RustworkxProbabilisticCircuit, layered: LayeredProbabilisticCircuit, truncations: list[StaircaseTruncation]) -> TruncationScaling
```

**Explanation:** Measures batched `truncated()` performance on both rustworkx and layered circuits across a sequence of `StaircaseTruncation` sizes (5, 10, 25, 50, 100 disjoint boxes). Verifies truncated probability agreement, records resulting layered node and layer counts (confirming constant layer depth), and returns a `TruncationScaling` bundle carrying the circuits truncated to the largest staircase for follow-up post-truncation benchmarks.

**Contract (Docstring):** Measure truncating both circuits to staircases of disjoint boxes.

**Parameters:**
- `rustworkx_circuit`: `RustworkxProbabilisticCircuit` — The rustworkx circuit.
- `layered`: `LayeredProbabilisticCircuit` — The layered circuit it was converted from.
- `truncations`: `list[StaircaseTruncation]` — The staircases to truncate to.

**Returns:** `TruncationScaling` — The measurements and the circuits truncated to the most simple sets.

**Implementation Details:**
- Key calls: `TruncationScaling`, `staircase_of_boxes`, `TimedCall.of`, `rustworkx_circuit.truncated`, `event.__deepcopy__`, `layered.truncated`, `raise_if_answers_disagree`, `results.append`, `TruncationScalingResult`, `len` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:620 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:62 (test_the_number_of_layers_does_not_grow_with_the_number_of_simple_sets)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:87 (test_the_largest_number_of_simple_sets_is_the_most_any_truncation_has)`

### `measure_conditioning`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L551-L600`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L551-L600) (50 LOC)

```python
def measure_conditioning(rustworkx_circuit: JointProbabilityTree, layered: LayeredProbabilisticCircuit) -> list[ConditioningResult]
```

**Explanation:** Benchmarks `log_conditional_in_place` on deep-copied rustworkx and layered JPT circuits as the number of conditioned variables grows from 1 to `len(variables)` (5 repeats each). Independently verifies the layered circuit's conditional log-likelihood against `layered.marginal(conditioned_variables).log_likelihood(...)` via `raise_if_answers_disagree` and returns one `ConditioningResult` per cardinality.

**Contract (Docstring):** Measure conditioning on points that fix a growing number of variables.

The probability is checked against the marginal likelihood, since rustworkx reports
a wrong one for circuits with shared subcircuits.

**Parameters:**
- `rustworkx_circuit`: `JointProbabilityTree` — The rustworkx circuit.
- `layered`: `LayeredProbabilisticCircuit` — The layered circuit it was converted from.

**Returns:** `list[ConditioningResult]` — One result per number of conditioned variables.

**Implementation Details:**
- Key calls: `range`, `len`, `list`, `point.keys`, `layered.marginal`, `np.array`, `float`, `marginal_check.log_likelihood`, `TimedCall.of`, `rustworkx_circuit.__deepcopy__().log_conditional_in_place` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:648 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:73 (test_conditioning_is_measured_for_every_number_of_variables)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L603-L655`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L603-L655) (53 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.probabilistic_model_experiments.layered_circuit_speed`) that fits a 4-variable `JointProbabilityTree` via `CorrelatedNormalTreeFactory`, converts it with `RustworkxCircuitToLayeredCircuitConverter`, runs before-truncation queries, staircase truncation scaling, after-truncation queries, and variable-count conditioning, and prints four captioned Typst figures.

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(ExperimentsTable(conditioning_results)).render_figure`, `TypstRenderer`, `ExperimentsTable`, `measure_conditioning`, `TypstRenderer(after_table).render_figure`, `measure_query_durations`, `TypstRenderer(ExperimentsTable(scaling.results)).render_figure`, `measure_truncation_scaling`, `StaircaseTruncation.variants` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:659 (<module>)`

## Classes

### Class `BenchmarkStage`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L48-L55`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L48-L55) | **Bases:** `enum.Enum` | **Class references:** 5 prod, 3 test

Whether a query benchmark ran on the original circuit or on the circuit truncated to
the most simple sets.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CorrelatedNormalTreeFactory`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L59-L106`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L59-L106) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

Learns a joint probability tree fitted to correlated normal samples, shared by every
measurement in this experiment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_variables` | `int` | `4` | Number of continuous variables of the fitted samples. |
| `number_of_samples` | `int` | `5000` | Number of samples drawn to fit the tree. |
| `minimum_samples_per_leaf` | `float` | `0.02` | Minimum fraction of samples a leaf of the tree must hold. |
| `minimum_samples_per_quantile` | `int` | `50` | Minimum number of samples per quantile when inferring the variables' domains. |

#### `CorrelatedNormalTreeFactory.learn_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L85-L106`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L85-L106) (22 LOC)

```python
def learn_circuit(self) -> JointProbabilityTree
```

**Explanation:** Implementation defined in source.

**Returns:** `JointProbabilityTree` — A joint probability tree fitted to correlated normal samples.

**Implementation Details:**
- Key calls: `JointProbabilityTree(annotated_variables=variables, minimum_samples_per_leaf=self.minimum_samples_per_leaf).fit`, `JointProbabilityTree`, `infer_variables_from_dataframe`, `pd.DataFrame`, `range`, `np.random.multivariate_normal`, `np.zeros`, `np.random.uniform`, `np.random.seed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:604 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:29 (rustworkx_circuit)`

### Class `StaircaseTruncation`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L110-L129`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L110-L129) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Truncating a circuit to a staircase of disjoint boxes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_simple_sets` | `int` | *(required)* | How many disjoint boxes the staircase is made of. |

#### `StaircaseTruncation.variants`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L121-L129`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L121-L129) (9 LOC)

```python
@classmethod
def variants(cls) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Self]` — The truncations the benchmark measures, from the fewest simple sets to the most.

**Implementation Details:**
- Key calls: `list`, `truncations.evaluate`, `EntityQueryLanguageGenerativeBackend`, `a(cls)`, `a`, `variable_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:621 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:61 (test_the_number_of_layers_does_not_grow_with_the_number_of_simple_sets)`

### Class `TimedCall`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L174-L205`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L174-L205) | **Decorators:** `@dataclass` | **Class references:** 34 prod, 0 test

The duration of a function over several runs, and the result of its last run.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `duration` | `MeanAndStandardDeviation` | *(required)* | The duration in milliseconds. |
| `result` | `Any` | *(required)* | The result of the last run. |

#### `TimedCall.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L190-L205`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L190-L205) (16 LOC)

```python
@classmethod
def of(cls, function: Callable[[], Any], repeats: int=3) -> TimedCall
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `function`: `Callable[[], Any]` — The function to time.
- `repeats`: `int` = `3` — How often to run it.

**Returns:** `TimedCall` — The duration over all runs and the result of the last one.

**Implementation Details:**
- Key calls: `cls`, `MeanAndStandardDeviation.from_measurements`, `range`, `time.perf_counter`, `function`, `durations.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (27 sites) (cross-pkg: 0, intra-pkg: 27, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:240 (ExpectationMaximizationSpeedComparison.timed)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:295 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:292 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:305 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:304 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:312 (GaussianMixtureBenchmark.measure_queries_without_truncation)` (+21 more)

### Class `CircuitsDisagreeError`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L209-L240`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L209-L240) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Raised when the two circuits a benchmark compares answer the same query differently.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `str` | *(required)* | The query both circuits answered. |
| `largest_difference` | `float` | *(required)* | The largest absolute difference between the two answers. |
| `absolute_tolerance` | `float` | *(required)* | The absolute difference that was allowed. |

#### `CircuitsDisagreeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L229-L234`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L229-L234) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CircuitsDisagreeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L236-L240`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L236-L240) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `QueryDurationResult`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L282-L334`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L282-L334) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Wall-clock duration of one query, rustworkx vs the layered numpy circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stage` | `BenchmarkStage` | *(required)* | Whether this query ran on the original circuit or the one truncated to the most simple sets. |
| `query` | `str` | *(required)* | Name of the query, with its batch size where relevant. |
| `rustworkx_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of the runs on the rustworkx circuit. |
| `layered_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of the runs on the layered circuit. |
| `speedup` | `float` | *(required)* | How many times faster the layered circuit answered than rustworkx, by mean duration. |

#### `QueryDurationResult.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L314-L334`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L314-L334) (21 LOC)

```python
@classmethod
def of(cls, stage: BenchmarkStage, query: str, rustworkx_call: TimedCall, layered_call: TimedCall) -> QueryDurationResult
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `stage`: `BenchmarkStage` — Whether this is measuring the original or the truncated circuit.
- `query`: `str` — Name of the query.
- `rustworkx_call`: `TimedCall` — The timed query on the rustworkx circuit.
- `layered_call`: `TimedCall` — The timed query on the layered circuit.

**Returns:** `QueryDurationResult` — The result.

**Implementation Details:**
- Key calls: `cls`, `speedup_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:362 (measure_query_durations)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:367 (measure_query_durations)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:377 (measure_query_durations)`

### Class `TruncationScalingResult`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L391-L427`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L391-L427) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Cost of truncating a circuit to an event with a growing number of disjoint simple
sets, and the size of the resulting layered circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_simple_sets` | `int` | *(required)* | Number of disjoint simple sets the truncating event is composed of. |
| `rustworkx_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of truncating the rustworkx circuit once per simple set and mixing the results. |
| `layered_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of truncating the layered circuit in a single batched pass. |
| `speedup` | `float` | *(required)* | How many times faster the layered circuit's batched pass is than rustworkx, by mean duration. |
| `result_number_of_nodes` | `int` | *(required)* | Number of nodes of the layered result. |
| `result_number_of_layers` | `int` | *(required)* | Number of layers of the layered result. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TruncationScaling`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L431-L457`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L431-L457) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The measurements of truncating to a growing number of simple sets, and the circuits
truncated to the most of them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `results` | `list[TruncationScalingResult]` | *(required)* | One result per number of simple sets. |
| `rustworkx_truncated` | `RustworkxProbabilisticCircuit` | *(required)* | The rustworkx circuit truncated to the most simple sets. |
| `layered_truncated` | `LayeredProbabilisticCircuit` | *(required)* | The layered circuit truncated to the most simple sets. |

#### `TruncationScaling.largest_number_of_simple_sets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L453-L457`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L453-L457) (5 LOC)

```python
@property
def largest_number_of_simple_sets(self) -> int
```

**Explanation:** Read-only property returning `max((result.number_of_simple_sets for result in self.results))`.

**Returns:** `int` — The most simple sets the circuits were truncated to.

**Implementation Details:**
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:642 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:88 (test_the_largest_number_of_simple_sets_is_the_most_any_truncation_has)`

### Class `ConditioningResult`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:L524-L548`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py#L524-L548) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Wall-clock duration of conditioning on a partial point, rustworkx vs the layered
numpy circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_conditioned_variables` | `int` | *(required)* | Number of variables the point assigns a value to. |
| `rustworkx_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of the runs on the rustworkx circuit. |
| `layered_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of the runs on the layered circuit. |
| `speedup` | `float` | *(required)* | How many times faster the layered circuit answered than rustworkx, by mean duration. |

*No methods defined directly on this class (pure data/enum/marker class).*
