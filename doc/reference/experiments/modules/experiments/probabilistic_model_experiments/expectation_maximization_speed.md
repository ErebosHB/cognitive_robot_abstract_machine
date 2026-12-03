[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.probabilistic_model_experiments.expectation_maximization_speed`

- **Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py) (262 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 1 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Benchmarks KRROOD's rustworkx `ExpectationMaximizationLearning` on a factorized Gaussian mixture against scikit-learn's diagonal `GaussianMixture` (`StartingParameters`, `ExpectationMaximizationSpeedComparison`, `main`) initialized from identical random data rows and variance regularization. Evaluates Iris, Wine, and Breast Cancer for 20 fixed EM iterations and reports fit durations and achieved average log-likelihoods in a Typst figure.

> **Module docstring:** Speed of expectation maximization on a mixture of factorized Gaussians compared to
scikit-learn's diagonal Gaussian mixture, both started from the same parameters and run
for the same number of iterations on scikit-learn datasets.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`StartingParameters`](#class-startingparameters) (1 methods), [`ExpectationMaximizationDurationResult`](#class-expectationmaximizationdurationresult) (0 methods), [`ExpectationMaximizationSpeedComparison`](#class-expectationmaximizationspeedcomparison) (2 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L244-L258`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L244-L258) (15 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.probabilistic_model_experiments.expectation_maximization_speed`) that suppresses scikit-learn `ConvergenceWarning` (expected for fixed iteration counts), runs `ExpectationMaximizationSpeedComparison.measure` on `IRIS`, `WINE`, and `BREAST_CANCER`, and prints a captioned Typst figure.

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(ExperimentsTable(results)).render_figure`, `TypstRenderer`, `ExperimentsTable`, `comparison.measure`, `ExpectationMaximizationSpeedComparison`, `warnings.filterwarnings`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:262 (<module>)`

## Classes

### Class `StartingParameters`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L43-L79`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L43-L79) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

The parameters both mixtures start from: equal weights, the means of randomly chosen
rows and the standard deviation of every feature over all rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `means` | `np.ndarray` | *(required)* | The mean of every feature, one row per mixture component. |
| `scales` | `np.ndarray` | *(required)* | The standard deviation of every feature, one row per mixture component. |

#### `StartingParameters.from_random_rows`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L60-L79`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L60-L79) (20 LOC)

```python
@classmethod
def from_random_rows(cls, data: np.ndarray, number_of_components: int, minimum_scale: float, generator: np.random.Generator) -> StartingParameters
```

**Explanation:** Center every component at a distinct random row.

**Parameters:**
- `data`: `np.ndarray` — One row per sample.
- `number_of_components`: `int` — Number of mixture components.
- `minimum_scale`: `float` — Lower bound for every standard deviation, so constant features keep a positive scale.
- `generator`: `np.random.Generator` — The source of the random rows.

**Returns:** `StartingParameters` — The starting parameters.

**Implementation Details:**
- Key calls: `cls`, `np.tile`, `np.maximum`, `np.std`, `generator.choice`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:177 (ExpectationMaximizationSpeedComparison.measure)`

### Class `ExpectationMaximizationDurationResult`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L84-L128`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L84-L128) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Duration and quality of both fits on one dataset.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dataset` | `Dataset` | *(required)* | The dataset both mixtures were fitted on. |
| `number_of_rows` | `int` | *(required)* | Number of rows of the dataset. |
| `number_of_features` | `int` | *(required)* | Number of features of the dataset. |
| `number_of_components` | `int` | *(required)* | Number of mixture components, one per class of the dataset. |
| `expectation_maximization_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of a fit with `ExpectationMaximizationLearning`. |
| `scikit_learn_duration` | `MeanAndStandardDeviation` | *(required)* | Duration of a fit with scikit-learn's `GaussianMixture`. |
| `expectation_maximization_average_log_likelihood` | `float` | *(required)* | Average log-likelihood of the rows under the circuit fitted by expectation maximization. |
| `scikit_learn_average_log_likelihood` | `float` | *(required)* | Average log-likelihood of the rows under scikit-learn's fitted mixture. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExpectationMaximizationSpeedComparison`

**Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L133-L240`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L133-L240) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Fits both mixtures repeatedly on a dataset and measures their durations and average
log-likelihoods.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `iterations` | `int` | `20` | Number of expectation maximization iterations of every fit. |
| `repetitions` | `int` | `5` | Number of timed fits per dataset and method. |
| `warmup_repetitions` | `int` | `1` | Number of untimed fits per dataset and method before the timed ones. |
| `minimum_gaussian_variance` | `float` | `1e-06` | Lower bound for the variances expectation maximization learns; scikit-learn adds it to every variance instead. |
| `generator` | `np.random.Generator` | `field(default_factory=lambda: np.random.default_rng(69))` | The source of the random starting rows. |

#### `ExpectationMaximizationSpeedComparison.measure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L167-L228`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L167-L228) (62 LOC)

```python
def measure(self, dataset: Dataset) -> ExpectationMaximizationDurationResult
```

**Explanation:** Benchmarks KRROOD's `ExpectationMaximizationLearning` on a `factorized_gaussian_mixture` against scikit-learn's diagonal `GaussianMixture` on `dataset` starting from identical `StartingParameters.from_random_rows`, equal component weights, `tol=0.0`, `self.iterations` steps, and matching `minimum_gaussian_variance`. Times both with warmup via `self.timed`, computes average log-likelihoods on the dataset, and returns an `ExpectationMaximizationDurationResult`.

**Contract (Docstring):** Fit both mixtures on a dataset from the same starting parameters.

**Parameters:**
- `dataset`: `Dataset` — A dataset whose target is a class.

**Returns:** `ExpectationMaximizationDurationResult` — The durations and average log-likelihoods of both fits.

**Implementation Details:**
- Key calls: `ExpectationMaximizationDurationResult`, `len`, `float`, `np.mean`, `circuit.log_likelihood`, `circuit_data.to_numpy`, `scikit_learn_mixture.score`, `data.to_numpy`, `self.timed`, `scikit_learn_mixture.fit` (+12 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:248 (main)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:28 (test_every_query_is_measured_once_in_order)`

#### `ExpectationMaximizationSpeedComparison.timed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:L230-L240`](../../../../../../experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py#L230-L240) (11 LOC)

```python
def timed(self, fit: Callable[[], Any]) -> TimedCall
```

**Explanation:** Run a fit untimed `warmup_repetitions` times, then time it
`repetitions` times.

**Parameters:**
- `fit`: `Callable[[], Any]` — The fit to run.

**Returns:** `TimedCall` — The duration of the timed fits and the result of the last one.

**Implementation Details:**
- Key calls: `TimedCall.of`, `range`, `fit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:208 (ExpectationMaximizationSpeedComparison.measure)`, `experiments/src/experiments/probabilistic_model_experiments/expectation_maximization_speed.py:209 (ExpectationMaximizationSpeedComparison.measure)`
