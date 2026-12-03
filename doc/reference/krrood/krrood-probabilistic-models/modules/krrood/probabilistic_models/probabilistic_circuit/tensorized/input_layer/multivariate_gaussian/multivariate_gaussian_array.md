[Master Index](../../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.input_layer.multivariate_gaussian.multivariate_gaussian_array`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py) (223 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines `MultivariateGaussianArray`, encapsulating vectorized NumPy/SciPy operations over a batch of multivariate Gaussians (`mean`, `CovarianceArray`). Computes batched log-densities in one Cholesky whitening `matmul`, evaluates hyperrectangle log-probabilities (exact log-space `log_ndtr` closed form for 1D-bounded boxes, `scipy.stats.multivariate_normal.cdf` for multi-D boxes), and performs closed-form Gaussian marginalization and Schur-complement conditioning (`conditional`).

> **Module docstring:** The means and covariances of the nodes of a multivariate Gaussian layer.

## Contents

- **Classes:** [`MultivariateGaussianArray`](#class-multivariategaussianarray) (9 methods)

## Classes

### Class `MultivariateGaussianArray`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L36-L223`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L36-L223) | **Decorators:** `@dataclass` | **Class references:** 8 prod, 4 test

Gaussians over the same variables, one per node of a layer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mean` | `NodeScopeValues` | *(required)* | The mean of every Gaussian. |
| `covariance` | `CovarianceArray` | *(required)* | The covariance of every Gaussian. |

#### `MultivariateGaussianArray.from_distributions`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L52-L67`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L52-L67) (16 LOC)

```python
@classmethod
def from_distributions(cls, distributions: Sequence[MultivariateGaussianDistribution], variables: Sequence[Variable]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `distributions`: `Sequence[MultivariateGaussianDistribution]` — Gaussians over the same variables, in any order.
- `variables`: `Sequence[Variable]` — Those variables, in the order to lay the parameters out in.

**Returns:** `Self` — The Gaussians, one per distribution.

**Implementation Details:**
- Key calls: `cls`, `np.array`, `CovarianceArray.from_covariances`, `distribution.index_of`, `means.append`, `covariances.append`, `distribution.covariance.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:89 (MultivariateGaussianLayer.from_distributions)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:141 (TruncatedMultivariateGaussianLayer.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:54 (gaussians)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:72 (test_from_distributions_lays_the_parameters_out_in_the_given_order)`

#### `MultivariateGaussianArray.number_of_gaussians`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L70-L74`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L70-L74) (5 LOC)

```python
@property
def number_of_gaussians(self) -> int
```

**Explanation:** Read-only property returning `len(self.mean)`.

**Returns:** `int` — How many Gaussians there are.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:97 (MultivariateGaussianArray.log_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:131 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`

#### `MultivariateGaussianArray.dimension`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L77-L81`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L77-L81) (5 LOC)

```python
@property
def dimension(self) -> int
```

**Explanation:** Read-only property returning `self.mean.shape[1]`.

**Returns:** `int` — How many variables every Gaussian is over.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:93 (MultivariateGaussianArray.log_density)`

#### `MultivariateGaussianArray.log_density`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L83-L106`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L83-L106) (24 LOC)

```python
def log_density(self, values: SampleScopeValues) -> SampleNodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `SampleScopeValues` — Points over the variables of the Gaussians.

**Returns:** `SampleNodeValues` — The log-density of every Gaussian at every point, shape (#points, #Gaussians).

**Implementation Details:**
- Key calls: `np.einsum`, `math.log`, `np.log(np.diagonal(cholesky, axis1=1, axis2=2)).sum`, `np.log`, `np.diagonal`, `(values @ stacked.T - whitened_means).reshape`, `len`, `np.einsum('nij,nj->ni', whitening, self.mean).reshape`, `whitening.reshape`, `np.linalg.inv` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:117 (MultivariateGaussianLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:247 (MultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:226 (TruncatedMultivariateGaussianLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:390 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:94 (test_log_density_is_the_log_likelihood_of_every_distribution)`

#### `MultivariateGaussianArray.probability_of_hyperrectangles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L108-L115`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L108-L115) (8 LOC)

```python
def probability_of_hyperrectangles(self, hyperrectangles: HyperrectangleArray) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `hyperrectangles`: `HyperrectangleArray` — One hyperrectangle per Gaussian.

**Returns:** `NodeValues` — The probability of every hyperrectangle under its Gaussian.

**Implementation Details:**
- Key calls: `np.exp`, `self.log_probability_of_hyperrectangles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:146 (MultivariateGaussianLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:262 (TruncatedMultivariateGaussianLayer.probability_of_simple_event_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:106 (test_probability_of_hyperrectangles)`

#### `MultivariateGaussianArray.log_probability_of_hyperrectangles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L117-L161`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L117-L161) (45 LOC)

```python
def log_probability_of_hyperrectangles(self, hyperrectangles: HyperrectangleArray) -> NodeValues
```

**Explanation:** Computes exact log-probabilities of per-node `HyperrectangleArray` boxes under each Gaussian in a `MultivariateGaussianArray`, grouping feasible nodes (`lower < upper`) by their boolean pattern of finitely bounded dimensions. Assigns `0.0` for unbounded boxes, evaluates 1D-bounded boxes vectorized in log space via `log_standard_normal_probability_between` to preserve deep-tail accuracy, integrates multi-dimensional boxes via `scipy.stats.multivariate_normal.cdf`, and clamps final results to `<= 0.0`.

**Contract (Docstring):** The probability of an axis-aligned hyperrectangle under a correlated Gaussian
has no closed form, so it is integrated numerically by
`scipy.stats.multivariate_normal` over the variables the hyperrectangle
bounds. A hyperrectangle that bounds only one variable is answered in closed
form for all Gaussians at once, in log space so that hyperrectangles far in the
tails keep a probability above zero.

**Parameters:**
- `hyperrectangles`: `HyperrectangleArray` — One hyperrectangle per Gaussian.

**Returns:** `NodeValues` — The log-probability of every hyperrectangle under its Gaussian.

**Implementation Details:**
- Key calls: `np.minimum`, `np.unique`, `(bounded == pattern).all`, `np.flatnonzero`, `len`, `np.sqrt`, `self.log_standard_normal_probability_between`, `multivariate_normal(self.mean[node, positions], self.covariance.matrices[node][np.ix_(positions, positions)]).cdf`, `multivariate_normal`, `np.ix_` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:115 (MultivariateGaussianArray.probability_of_hyperrectangles)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:228 (MultivariateGaussianLayer.log_truncated_of_hyperrectangle)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:353 (TruncatedMultivariateGaussianLayer.log_truncated_of_hyperrectangle)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:399 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:121 (test_log_probability_of_hyperrectangles_far_in_the_tail)`

#### `MultivariateGaussianArray.log_standard_normal_probability_between`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L164-L189`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L164-L189) (26 LOC)

```python
@staticmethod
def log_standard_normal_probability_between(lower: NodeValues, upper: NodeValues) -> NodeValues
```

**Explanation:** Evaluates `log(Phi(upper) - Phi(lower))` accurately for arrays of standardized Gaussian bounds even deep in the tails. Mirrors positive intervals (`lower > 0`) to `(-upper, -lower)` in the left tail where `scipy.special.log_ndtr` has full precision, then computes `log_upper + log(1 - exp(log_lower - log_upper))` branching at `-log(2)` between `log(-expm1(d))` and `log1p(-exp(d))` to avoid catastrophic cancellation.

**Parameters:**
- `lower`: `NodeValues` — The lower end of one interval per Gaussian, in standard deviations from its mean.
- `upper`: `NodeValues` — The upper end of every interval, greater than its lower end.

**Returns:** `NodeValues` — The log-probability of every interval under the standard normal.

**Implementation Details:**
- Key calls: `np.errstate`, `np.where`, `math.log`, `np.log`, `np.expm1`, `np.log1p`, `np.exp`, `log_ndtr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:146 (MultivariateGaussianArray.log_probability_of_hyperrectangles)`

#### `MultivariateGaussianArray.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L191-L196`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L191-L196) (6 LOC)

```python
def marginal(self, positions: NodeIndices) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `positions`: `NodeIndices` — Positions of variables of the Gaussians.

**Returns:** `Self` — The Gaussians over only those variables.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `self.covariance.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:247 (MultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:256 (MultivariateGaussianLayer.marginal_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:390 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:126 (test_marginal_is_the_marginal_of_every_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:128 (test_marginal_is_the_marginal_of_every_distribution)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_array.py:143 (test_conditional_is_the_conditional_of_every_distribution)`

#### `MultivariateGaussianArray.conditional`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:L198-L223`](../../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py#L198-L223) (26 LOC)

```python
def conditional(self, fixed: NodeIndices, free: NodeIndices, values: ScopeValues) -> Self
```

**Explanation:** Computes the exact closed-form conditional `MultivariateGaussianArray` over `free` variables given `fixed` variables held at `values` for all nodes simultaneously. Solves `Sigma_fixed,fixed * G^T = Sigma_fixed,free` via batched `np.linalg.solve` to obtain the regression gain matrix `gain`, shifts conditional means by `gain @ (values - mean_fixed)`, and computes Schur-complement covariances `Sigma_free,free - gain @ Sigma_fixed,free`.

**Parameters:**
- `fixed`: `NodeIndices` — The positions of the variables held at a value.
- `free`: `NodeIndices` — The positions of the other variables.
- `values`: `ScopeValues` — What the fixed variables are held at.

**Returns:** `Self` — The Gaussians over the free variables, conditioned on the fixed ones.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `np.einsum`, `CovarianceArray.from_matrices`, `self.covariance.between`, `np.swapaxes`, `np.linalg.solve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 19)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_layer.py:251 (MultivariateGaussianLayer.log_conditional_of_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:397 (TruncatedMultivariateGaussianLayer.log_conditional_of_values)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:399 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:411 (TestConditioningOnAValue.test_conditioning_leaves_only_the_free_variables)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:418 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:426 (TestConditioningOnAValue.test_conditioning_an_uncorrelated_variable_leaves_it_alone)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:437 (TestConditioningOnAValue.test_conditioning_always_narrows_a_correlated_variable)` (+14 more)
