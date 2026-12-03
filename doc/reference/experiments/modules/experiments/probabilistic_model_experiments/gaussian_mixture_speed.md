[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.probabilistic_model_experiments.gaussian_mixture_speed`

- **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py) (468 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 5 classes, 1 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Benchmarks query speed and numerical agreement between `RustworkxProbabilisticCircuit` and converted `LayeredProbabilisticCircuit` (`GaussianMixtureBenchmark`, `ClusteredSamplesFactory`, `GaussianMixtureConfiguration`, `main`) on 4-variable correlated Gaussian mixtures with 5, 20, and 80 components. Times log-likelihood, sampling, box probability, single-box and 10-box staircase truncation, post-truncation queries, and 1-variable / (n-1)-variable conditioning while asserting agreement via `raise_if_answers_disagree`.

> **Module docstring:** Speed of the layered numpy circuit compared to the rustworkx circuit that the Gaussian
mixture learning method creates, whose components are multivariate Gaussian leaves: the
queries that leave the circuit as it is, truncation to boxes, the queries of the
truncated circuit, and conditioning on a partial point, for a growing number of
components.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`GaussianMixtureQuery`](#class-gaussianmixturequery) (0 methods), [`GaussianMixtureConfiguration`](#class-gaussianmixtureconfiguration) (1 methods), [`ClusteredSamplesFactory`](#class-clusteredsamplesfactory) (2 methods), [`GaussianMixtureQueryDurationResult`](#class-gaussianmixturequerydurationresult) (0 methods), [`GaussianMixtureBenchmark`](#class-gaussianmixturebenchmark) (9 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L447-L464`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L447-L464) (18 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.probabilistic_model_experiments.gaussian_mixture_speed`) that fits correlated 4-variable Gaussian mixtures for `[5, 20, 80]` components via `ClusteredSamplesFactory`, converts each to a `LayeredProbabilisticCircuit`, runs `GaussianMixtureBenchmark.measure()`, and prints the consolidated Typst figure.

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(ExperimentsTable(results)).render_figure`, `TypstRenderer`, `ExperimentsTable`, `GaussianMixtureConfiguration.variants`, `factory.learn_circuit`, `RustworkxCircuitToLayeredCircuitConverter.convert`, `results.extend`, `GaussianMixtureBenchmark(configuration, rustworkx_circuit, layered).measure`, `GaussianMixtureBenchmark` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:468 (<module>)`

## Classes

### Class `GaussianMixtureQuery`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L53-L67`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L53-L67) | **Bases:** `enum.Enum` | **Class references:** 16 prod, 2 test

The queries measured on both circuits.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GaussianMixtureConfiguration`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L71-L102`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L71-L102) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

The size of one Gaussian mixture the benchmark measures, and how its answers are
compared.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_components` | `int` | *(required)* | How many Gaussians the mixture has. |
| `number_of_boxes` | `int` | `10` | How many disjoint boxes the event of the batched truncation is made of. |
| `numerical_integration_tolerance` | `float` | `0.001` | The absolute difference allowed between two probabilities that `scipy.stats.multivariate_normal` integrated numerically. |

#### `GaussianMixtureConfiguration.variants`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L94-L102`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L94-L102) (9 LOC)

```python
@classmethod
def variants(cls) -> list[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Self]` — The mixtures the benchmark measures, from the fewest components to the most.

**Implementation Details:**
- Key calls: `list`, `configurations.evaluate`, `EntityQueryLanguageGenerativeBackend`, `a(cls)`, `a`, `variable_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:450 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:41 (test_the_variants_differ_only_in_the_number_of_components)`

### Class `ClusteredSamplesFactory`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L106-L151`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L106-L151) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Draws samples from well separated, correlated clusters and fits a Gaussian mixture
to them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_variables` | `int` | `4` | Number of continuous variables of the samples. |
| `number_of_samples` | `int` | `10000` | Number of samples drawn to fit the mixture. |

#### `ClusteredSamplesFactory.samples`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L122-L142`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L122-L142) (21 LOC)

```python
def samples(self, number_of_clusters: int) -> pd.DataFrame
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_clusters`: `int` — How many clusters to draw from.

**Returns:** `pd.DataFrame` — The samples, one column per variable.

**Implementation Details:**
- Key calls: `pd.DataFrame`, `np.concatenate`, `range`, `generator.uniform`, `clusters.append`, `generator.multivariate_normal`, `np.eye`, `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:151 (ClusteredSamplesFactory.learn_circuit)`

#### `ClusteredSamplesFactory.learn_circuit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L144-L151`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L144-L151) (8 LOC)

```python
def learn_circuit(self, number_of_components: int) -> RustworkxProbabilisticCircuit
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_components`: `int` — How many Gaussians the mixture has.

**Returns:** `RustworkxProbabilisticCircuit` — The mixture as the Gaussian mixture learning method creates it.

**Implementation Details:**
- Key calls: `GaussianMixtureModel(model=GaussianMixture(n_components=number_of_components, random_state=0)).fit`, `GaussianMixtureModel`, `GaussianMixture`, `self.samples`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:451 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:17 (benchmark)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:29 (rustworkx_circuit)`

### Class `GaussianMixtureQueryDurationResult`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L155-L184`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L155-L184) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

Wall-clock duration of one query on a Gaussian mixture, rustworkx vs the layered
numpy circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_components` | `int` | *(required)* | How many Gaussians the mixture has. |
| `query` | `GaussianMixtureQuery` | *(required)* | The query. |
| `rustworkx_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of the runs on the rustworkx circuit. |
| `layered_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of the runs on the layered circuit. |
| `speedup` | `float` | *(required)* | How many times faster the layered circuit answered than rustworkx, by mean duration. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GaussianMixtureBenchmark`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L188-L444`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L188-L444) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 3 test

The measurements on one mixture, converted once into a layered circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `configuration` | `GaussianMixtureConfiguration` | *(required)* | The size of the mixture and how its answers are compared. |
| `rustworkx_circuit` | `RustworkxProbabilisticCircuit` | *(required)* | The mixture as the learning method created it. |
| `layered` | `LayeredProbabilisticCircuit` | *(required)* | The same mixture as a layered circuit. |

#### `GaussianMixtureBenchmark.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L209-L213`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L209-L213) (5 LOC)

```python
@property
def variables(self) -> list[Continuous]
```

**Explanation:** Read-only property returning `list(self.layered.variables)`.

**Returns:** `list[Continuous]` — The variables of the mixture, in the order of the circuit.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:240 (GaussianMixtureBenchmark.central_box)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:263 (GaussianMixtureBenchmark.window_of)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:311 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:356 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:432 (GaussianMixtureBenchmark.measure_conditioning)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:427 (GaussianMixtureBenchmark.measure_conditioning)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:37 (test_the_central_box_bounds_the_first_two_variables)`

#### `GaussianMixtureBenchmark.result_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L215-L233`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L215-L233) (19 LOC)

```python
def result_of(self, query: GaussianMixtureQuery, rustworkx_call: TimedCall, layered_call: TimedCall) -> GaussianMixtureQueryDurationResult
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `GaussianMixtureQuery` — The query that was timed.
- `rustworkx_call`: `TimedCall` — The timed query on the rustworkx circuit.
- `layered_call`: `TimedCall` — The timed query on the layered circuit.

**Returns:** `GaussianMixtureQueryDurationResult` — The result.

**Implementation Details:**
- Key calls: `GaussianMixtureQueryDurationResult`, `speedup_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:299 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:302 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:323 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:351 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:377 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:398 (GaussianMixtureBenchmark.measure_truncation)` (+2 more)

#### `GaussianMixtureBenchmark.central_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L235-L246`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L235-L246) (12 LOC)

```python
def central_box(self) -> Event
```

**Explanation:** Implementation defined in source.

**Returns:** `Event` — A box that bounds the first two variables around the middle of the data and leaves the others free.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data({first: self.window_of(first, 0.25, 0.75), second: self.window_of(second, 0.25, 0.75)}).as_composi`, `SimpleEvent.from_data`, `self.window_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:309 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:337 (GaussianMixtureBenchmark.measure_truncation)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:36 (test_the_central_box_bounds_the_first_two_variables)`

#### `GaussianMixtureBenchmark.range_of_samples`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L249-L254`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L249-L254) (6 LOC)

```python
@functools.cached_property
def range_of_samples(self) -> np.ndarray
```

**Explanation:** Cached property returning `np.quantile(self.rustworkx_circuit.sample(2000), [0.01, 0.99], axis=0)`.

**Returns:** `np.ndarray` — The 1% and 99% quantile of every variable in samples of the mixture, shape (2, #variables).

**Implementation Details:**
- Key calls: `np.quantile`, `self.rustworkx_circuit.sample`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:263 (GaussianMixtureBenchmark.window_of)`

#### `GaussianMixtureBenchmark.window_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L256-L264`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L256-L264) (9 LOC)

```python
def window_of(self, variable: Continuous, lower: float, upper: float) -> Interval
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Continuous` — A variable of the circuit.
- `lower`: `float` — Where the window starts, as a fraction of the range of samples.
- `upper`: `float` — Where the window ends, as a fraction of the range of samples.

**Returns:** `Interval` — The window.

**Implementation Details:**
- Key calls: `closed`, `self.variables.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:244 (GaussianMixtureBenchmark.central_box)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:243 (GaussianMixtureBenchmark.central_box)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:361 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:360 (GaussianMixtureBenchmark.measure_truncation)`

#### `GaussianMixtureBenchmark.measure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L266-L274`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L266-L274) (9 LOC)

```python
def measure(self) -> list[GaussianMixtureQueryDurationResult]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GaussianMixtureQueryDurationResult]` — One result per query.

**Implementation Details:**
- Key calls: `self.measure_queries_without_truncation`, `self.measure_truncation`, `self.measure_conditioning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:454 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:28 (test_every_query_is_measured_once_in_order)`

#### `GaussianMixtureBenchmark.measure_queries_without_truncation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L276-L327`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L276-L327) (52 LOC)

```python
def measure_queries_without_truncation(self) -> list[GaussianMixtureQueryDurationResult]
```

**Explanation:** Times non-structural queries on both the rustworkx and layered NumPy Gaussian mixture circuits: `log_likelihood` on 1,000 and 10,000 sampled events, drawing 1,000 samples, and `probability_of_simple_event` on a central 2D quantile box. Verifies numerical agreement via `raise_if_answers_disagree` (using `numerical_integration_tolerance` for SciPy-integrated box probability) and returns `GaussianMixtureQueryDurationResult` rows.

**Contract (Docstring):** Time the likelihood, sampling and probability of a box on both circuits, which
leave the circuit as it is.

**Returns:** `list[GaussianMixtureQueryDurationResult]` — One result per query.

**Implementation Details:**
- Key calls: `results.append`, `self.result_of`, `raise_if_answers_disagree`, `TimedCall.of`, `layered.probability_of_simple_event`, `rustworkx_circuit.probability_of_simple_event`, `box.fill_missing_variables`, `set`, `box.__deepcopy__`, `self.central_box` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:271 (GaussianMixtureBenchmark.measure)`

#### `GaussianMixtureBenchmark.measure_truncation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L329-L411`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L329-L411) (83 LOC)

```python
def measure_truncation(self) -> list[GaussianMixtureQueryDurationResult]
```

**Explanation:** Times single-box truncation (`central_box()`), batched multi-box truncation on a `staircase_of_boxes` with `configuration.number_of_boxes` disjoint boxes (1 repeat), and post-truncation `log_likelihood` and `sample` (1,000 events) on both rustworkx and layered circuits. Checks truncated event probabilities and post-truncation log-likelihoods for agreement with `raise_if_answers_disagree` and returns four `GaussianMixtureQueryDurationResult` rows.

**Contract (Docstring):** Time truncating both circuits to one box and to several boxes, and the
likelihood and sampling of the circuit truncated to one box.

**Returns:** `list[GaussianMixtureQueryDurationResult]` — One result per query.

**Implementation Details:**
- Key calls: `results.append`, `self.result_of`, `TimedCall.of`, `rustworkx_truncated.sample`, `layered_truncated.sample`, `raise_if_answers_disagree`, `layered_truncated.log_likelihood`, `rustworkx_truncated.log_likelihood`, `layered.truncated`, `staircase.__deepcopy__` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:272 (GaussianMixtureBenchmark.measure)`

#### `GaussianMixtureBenchmark.measure_conditioning`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:L413-L444`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py#L413-L444) (32 LOC)

```python
def measure_conditioning(self) -> list[GaussianMixtureQueryDurationResult]
```

**Explanation:** Draws a single sample point and benchmarks `log_conditional` on both rustworkx and layered Gaussian mixtures when conditioning on 1 variable and on `n - 1` variables. Verifies that both circuits return matching conditional `log_likelihood` values via `raise_if_answers_disagree` and returns two `GaussianMixtureQueryDurationResult` rows.

**Contract (Docstring):** Time conditioning both circuits on a sample of one variable and of all but one
variable.

**Returns:** `list[GaussianMixtureQueryDurationResult]` — One result per query.

**Implementation Details:**
- Key calls: `len`, `enumerate`, `TimedCall.of`, `rustworkx_circuit.log_conditional`, `layered.log_conditional`, `raise_if_answers_disagree`, `results.append`, `self.result_of`, `rustworkx_circuit.sample`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:273 (GaussianMixtureBenchmark.measure)`
