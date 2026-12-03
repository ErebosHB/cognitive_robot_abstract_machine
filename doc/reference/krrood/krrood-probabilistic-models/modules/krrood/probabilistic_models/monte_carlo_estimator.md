[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.monte_carlo_estimator`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py) (54 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (0 active, 1 test-only, 0 unreferenced)

## Overview

Implements `MonteCarloEstimator`, a sampling-based comparison wrapper around any `ProbabilisticModel` that estimates the total variation distance between two distributions via the balance-heuristic multiple importance sampling estimator over equal mixtures of draws from both models.

> **Module docstring:** Estimation of the probability of events from samples of a model.

## Contents

- **Classes:** [`MonteCarloEstimator`](#class-montecarloestimator) (1 methods)

## Classes

### Class `MonteCarloEstimator`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py:L15-L54`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py#L15-L54) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

This is a wrapper class for using monte carlo estimations of a model that can be
sampled from and where the likelihood can be evaluated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel` | *(required)* | The wrapped model. |
| `sample_size` | `int` | `field(default=100)` | The number of samples to use for the estimation. |

#### `MonteCarloEstimator.total_variation_distance`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py:L31-L54`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/monte_carlo_estimator.py#L31-L54) (24 LOC)

```python
def total_variation_distance(self, other: ProbabilisticModel) -> float
```

**Explanation:** Estimate the total variation distance :math:`\frac{1}{2} \int |p(x) - q(x)| dx`
between the model :math:`p` and another model :math:`q`.

The estimate is the importance sampling estimate under the equal mixture
:math:`m = (p + q) / 2`, which draws `sample_size` samples from each model
and averages :math:`|p(x) - q(x)| / (p(x) + q(x))`. This is the balance
heuristic of multiple importance sampling
:cite:p:`veach1995optimally,elvira2019generalized`. It is unbiased and always
lies in :math:`[0, 1]`.

**Parameters:**
- `other`: `ProbabilisticModel` — The other model to compare to.

**Returns:** `float` — The estimated total variation distance between the two models.

**Implementation Details:**
- Key calls: `np.mean`, `np.abs`, `other.likelihood`, `self.model.likelihood`, `np.concatenate`, `self.model.sample`, `other.sample`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/krrood_probabilistic_models_test/test_monte_carlo_estimator.py:29 (test_total_variation_distance_of_nearly_identical_models_is_accurate)`, `test/krrood_probabilistic_models_test/test_monte_carlo_estimator.py:50 (test_total_variation_distance_of_disjoint_models_is_one)`, `test/krrood_probabilistic_models_test/test_monte_carlo_estimator.py:56 (test_total_variation_distance_of_identical_models_is_zero)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:54 (test_total_variation_distance_of_overlapping_models)`, `test/krrood_probabilistic_models_test/test_rx/test_shallow_probabilistic_circuit.py:70 (test_total_variation_distance_of_mixtures)` (+3 more)
