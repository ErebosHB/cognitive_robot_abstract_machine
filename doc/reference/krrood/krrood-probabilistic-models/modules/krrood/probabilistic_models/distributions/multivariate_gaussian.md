[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.multivariate_gaussian`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py) (506 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 31 total functions/methods (28 active, 3 test-only, 0 unreferenced)

## Overview

Implements `Covariance` (stored as a validated Cholesky lower-triangular factor) and `MultivariateGaussianDistribution` over tuples of continuous variables. Supports closed-form marginalization, Schur-complement conditioning (`log_conditional`), Bayesian/Kalman-like Gaussian density multiplication (`product_with_gaussian_likelihood`), box truncation into `TruncatedMultivariateGaussianDistribution`, and exact moments.

> **Module docstring:** The multivariate Gaussian distribution over several continuous variables.

## Contents

- **Classes:** [`Covariance`](#class-covariance) (9 methods), [`MultivariateGaussianDistribution`](#class-multivariategaussiandistribution) (22 methods)

## Classes

### Class `Covariance`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L46-L139`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L46-L139) | **Decorators:** `@dataclass` | **Class references:** 9 prod, 38 test

A covariance matrix.

A covariance matrix is symmetric, so only the entries on and below its diagonal are
stored. Every row and column is addressed by its index.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_triangle` | `npt.NDArray` | *(required)* | The entries of the covariance matrix on and below its diagonal, row by row.  Its shape is `(n * (n + 1) // 2,)` for an `n` by `n` matrix. |

#### `Covariance.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L61-L63`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L61-L63) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that coerces `self.lower_triangle` into a floating-point NumPy array via `np.asarray(..., dtype=float)` and immediately invokes `self.validate()` to enforce square lower-triangular positive-diagonal structure.

**Implementation Details:**
- Mutates state: `self.lower_triangle`
- Key calls: `self.validate`, `np.asarray`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Covariance.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L65-L72`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L65-L72) (8 LOC)

```python
def validate(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `ShapeMismatchError`
- Raises: `ShapeMismatchError` (If the entries are not the lower triangle of a square matrix.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:63 (Covariance.__post_init__)`

#### `Covariance.from_matrix`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L75-L86`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L75-L86) (12 LOC)

```python
@classmethod
def from_matrix(cls, matrix: npt.ArrayLike) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `matrix`: `npt.ArrayLike` — A covariance matrix, of which only the entries on and below the diagonal are read.

**Returns:** `Self` — The covariance.

**Implementation Details:**
- Key calls: `cls`, `np.tril_indices`, `ShapeMismatchError`, `len`, `np.atleast_2d`, `np.asarray`
- Raises: `ShapeMismatchError` (If the matrix is not square.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 3, tests: 28)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:128 (Covariance.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:387 (MultivariateGaussianDistribution._conditional_over_variable_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:417 (MultivariateGaussianDistribution.product_with_gaussian_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/gaussian_mixture_learning_method.py:101 (GaussianMixtureLearningMethod._circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:134 (model)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:61 (independent)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:74 (correlated)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:116 (one_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:127 (TestCovariance.test_only_the_lower_triangle_of_the_matrix_is_stored)` (+23 more)

#### `Covariance.dimension`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L89-L93`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L89-L93) (5 LOC)

```python
@property
def dimension(self) -> int
```

**Explanation:** Read-only property returning `int((math.isqrt(8 * len(self.lower_triangle) + 1) - 1) // 2)`.

**Returns:** `int` — How many rows, and columns, the matrix has.

**Implementation Details:**
- Key calls: `int`, `math.isqrt`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:70 (Covariance.validate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:100 (Covariance.matrix)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:101 (Covariance.matrix)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:111 (Covariance.variances)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:136 (Covariance.scaled)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:190 (MultivariateGaussianDistribution.validate)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:137 (TestCovariance.test_its_dimension_is_the_size_of_the_matrix)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:52 (test_matrices_are_the_full_symmetric_matrices)`

#### `Covariance.matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L96-L104`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L96-L104) (9 LOC)

```python
@property
def matrix(self) -> npt.NDArray
```

**Explanation:** Read-only property returning `matrix`.

**Returns:** `npt.NDArray` — The full, symmetric matrix.

**Implementation Details:**
- Key calls: `np.empty`, `np.tril_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 1, tests: 29)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:128 (Covariance.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:200 (MultivariateGaussianDistribution.precision)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:211 (MultivariateGaussianDistribution.scipy_distribution)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:381 (MultivariateGaussianDistribution._conditional_over_variable_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:388 (MultivariateGaussianDistribution._conditional_over_variable_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:409 (MultivariateGaussianDistribution.product_with_gaussian_likelihood)` (+2 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:127 (TestCovariance.test_only_the_lower_triangle_of_the_matrix_is_stored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:128 (TestCovariance.test_only_the_lower_triangle_of_the_matrix_is_stored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:129 (TestCovariance.test_only_the_lower_triangle_of_the_matrix_is_stored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:133 (TestCovariance.test_the_matrix_is_mirrored_from_the_lower_triangle)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:132 (TestCovariance.test_the_matrix_is_mirrored_from_the_lower_triangle)` (+24 more)

#### `Covariance.variances`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L107-L112`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L107-L112) (6 LOC)

```python
@property
def variances(self) -> npt.NDArray
```

**Explanation:** Read-only property returning `self.lower_triangle[indices * (indices + 1) // 2 + indices]`.

**Returns:** `npt.NDArray` — The diagonal of the matrix.

**Implementation Details:**
- Key calls: `np.arange`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:145 (TestCovariance.test_the_variances_are_the_diagonal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:58 (test_variances_are_the_diagonals)`

#### `Covariance.between`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L114-L121`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L114-L121) (8 LOC)

```python
def between(self, first: int, second: int) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `first`: `int` — The index of a row.
- `second`: `int` — The index of a column.

**Returns:** `float` — The entry at that row and column.

**Implementation Details:**
- Key calls: `float`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:239 (MultivariateGaussianDistribution.covariance_between)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:470 (MultivariateGaussianDistribution.moment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:413 (TruncatedMultivariateGaussianDistribution.moments_about_zero_of)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:141 (TestCovariance.test_an_entry_is_read_in_either_direction)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:142 (TestCovariance.test_an_entry_is_read_in_either_direction)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:88 (test_between_reads_the_entries_at_rows_and_columns)`

#### `Covariance.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L123-L128`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L123-L128) (6 LOC)

```python
def marginal(self, indices: list[int]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `list[int]` — The rows and columns to keep, in the order to keep them in.

**Returns:** `Self` — The covariance of only those.

**Implementation Details:**
- Key calls: `self.from_matrix`, `np.ix_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 26)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:325 (MultivariateGaussianDistribution._marginal_over_variable_indices)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:150 (TestCovariance.test_a_marginal_keeps_the_rows_and_columns_asked_for)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:403 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:420 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:602 (TestMarginal.test_a_marginal_keeps_the_mean_and_covariance_of_what_it_kept)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:608 (TestMarginal.test_a_marginal_over_none_of_its_variables_is_nothing)` (+21 more)

#### `Covariance.scaled`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L130-L139`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L130-L139) (10 LOC)

```python
def scaled(self, factors: npt.NDArray) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `factors`: `npt.NDArray` — What to multiply each index by.

**Returns:** `Self` — The covariance after every index is multiplied by its factor, which scales each entry once per index it relates.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `np.tril_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:499 (MultivariateGaussianDistribution.apply_scaling)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:155 (TestCovariance.test_scaling_multiplies_each_entry_once_per_index_it_relates)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:102 (test_scaled_multiplies_every_entry_once_per_index)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:92 (test_scaled_multiplies_both_ends_of_every_interval)`

### Class `MultivariateGaussianDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L146-L506`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L146-L506) | **Bases:** `ProbabilisticModel`, `DataclassDeepcopyMixin` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 38 test

A multivariate Gaussian distribution over continuous random variables.

Every tractable query is answered by `scipy.stats.multivariate_normal`, the
same way `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution`
answers its own through `scipy.stats.norm`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `tuple[Continuous, ...]` | *(required)* | The variables of the distribution. |
| `mean` | `npt.NDArray` | *(required)* | The mean.  Its shape is `(n,)` for `n` variables, laid out in the order of the variables. |
| `covariance` | `Covariance` | *(required)* | The covariance.  Its matrix has the shape `(n, n)` for `n` variables, with rows and columns laid out in the order of the variables. |

#### `MultivariateGaussianDistribution.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L175-L178`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L175-L178) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that normalizes `self.variables` to a tuple, converts `self.mean` to a float NumPy array, and runs `self.validate()` to verify continuous variables and matching mean/covariance dimensions.

**Implementation Details:**
- Mutates state: `self.mean`, `self.variables`
- Key calls: `self.validate`, `np.asarray`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MultivariateGaussianDistribution.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L180-L192`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L180-L192) (13 LOC)

```python
def validate(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `ShapeMismatchError`, `len`
- Raises: `ShapeMismatchError` (If the mean or the covariance is not laid out by this distribution's variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:178 (MultivariateGaussianDistribution.__post_init__)`

#### `MultivariateGaussianDistribution.precision`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L195-L200`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L195-L200) (6 LOC)

```python
@property
def precision(self) -> npt.NDArray
```

**Explanation:** Read-only property returning `np.linalg.inv(self.covariance.matrix)`.

**Returns:** `npt.NDArray` — The inverse of the covariance matrix, with rows and columns laid out in the order of the variables.

**Implementation Details:**
- Key calls: `np.linalg.inv`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:237 (TruncatedMultivariateGaussianDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:488 (TruncatedMultivariateGaussianDistribution.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:369 (TestPrecision.test_the_precision_is_the_inverse_of_the_covariance)`

#### `MultivariateGaussianDistribution.support`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L203-L204`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L203-L204) (2 LOC)

```python
@property
def support(self) -> Event
```

**Explanation:** Read-only property returning `self.universal_simple_event().as_composite_set()`.

**Returns:** `Event` — The support of the model.

**Implementation Details:**
- Key calls: `self.universal_simple_event().as_composite_set`, `self.universal_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:235 (AbstractMultivariateGaussianLayer.support_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:245 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:288 (TestProbabilityOfABox.test_the_whole_support_is_certain)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:908 (TestTruncation.test_the_truncated_distribution_is_certain_of_its_own_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1029 (TestTruncation.test_every_sample_falls_inside_the_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1068 (TestTruncation.test_a_box_the_distribution_almost_never_lands_in_is_still_sampled)` (+7 more)

#### `MultivariateGaussianDistribution.scipy_distribution`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L207-L211`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L207-L211) (5 LOC)

```python
@property
def scipy_distribution(self) -> multivariate_normal_frozen
```

**Explanation:** Read-only property returning `multivariate_normal(mean=self.mean, cov=self.covariance.matrix)`.

**Returns:** `multivariate_normal_frozen` — The scipy distribution every tractable query is answered by.

**Implementation Details:**
- Key calls: `multivariate_normal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:244 (MultivariateGaussianDistribution.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:247 (MultivariateGaussianDistribution.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:260 (MultivariateGaussianDistribution.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:504 (MultivariateGaussianDistribution.sample)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:186 (TruncatedMultivariateGaussianDistribution.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:210 (TruncatedMultivariateGaussianDistribution._cumulative_probability_at)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:252 (TestBuildingADistribution.test_every_tractable_query_is_answered_by_one_scipy_distribution)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1271 (TestMomentsOfATruncatedDistribution.test_correlated_variables_have_the_moments_of_the_density_over_the_box)`

#### `MultivariateGaussianDistribution.index_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L215-L226`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L215-L226) (12 LOC)

```python
def index_of(self, variable: Continuous) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Continuous` — The variable to locate.

**Returns:** `int` — Its index in the mean and in the covariance.

**Implementation Details:**
- Key calls: `self.variables.index`, `VariableNotInDistributionError`, `list`
- Raises: `VariableNotInDistributionError` (If this distribution is not over it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:239 (MultivariateGaussianDistribution.covariance_between)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:343 (MultivariateGaussianDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:408 (MultivariateGaussianDistribution.product_with_gaussian_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:466 (MultivariateGaussianDistribution.moment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:178 (TruncatedMultivariateGaussianDistribution.box_contains)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:386 (TruncatedMultivariateGaussianDistribution.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:140 (TestReadingTheColumnsOfTheLeaf.test_samples_land_in_the_columns_of_their_own_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:206 (test_the_parameters_are_laid_out_by_the_variables_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:347 (test_expectation_next_to_another_leaf)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:346 (test_expectation_next_to_another_leaf)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:403 (test_samples_have_the_covariance_of_the_gaussian)` (+1 more)

#### `MultivariateGaussianDistribution.covariance_between`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L228-L239`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L228-L239) (12 LOC)

```python
def covariance_between(self, first: Continuous, second: Continuous) -> float
```

**Explanation:** The covariance of two variables is an integral over both of them, and this
distribution is one of the few for which it is tractable in closed form.

**Parameters:**
- `first`: `Continuous` — One of the variables.
- `second`: `Continuous` — The other one.

**Returns:** `float` — Their covariance.

**Implementation Details:**
- Key calls: `self.covariance.between`, `self.index_of`
- Raises: `VariableNotInDistributionError` (If this distribution is not over either of them.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:186 (TestBuildingADistribution.test_a_covariance_is_read_in_either_direction)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:187 (TestBuildingADistribution.test_a_covariance_is_read_in_either_direction)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:316 (TestProbabilityOfABox.test_a_quadrant_of_correlated_variables_follows_the_orthant_formula)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:468 (TestConditioningOnAValue.test_the_conditioned_covariance_is_exactly_symmetric)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:466 (TestConditioningOnAValue.test_the_conditioned_covariance_is_exactly_symmetric)` (+2 more)

#### `MultivariateGaussianDistribution.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L243-L244`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L243-L244) (2 LOC)

```python
def log_likelihood(self, *, events: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`):** Calculate the log-likelihood of an event.

Check the documentation of `likelihood` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `npt.NDArray` — The full evidence event with shape (#events, #variables)

**Returns:** `npt.NDArray` — The log-likelihood of the event with shape (#events).

**Implementation Details:**
- Key calls: `np.atleast_1d`, `self.scipy_distribution.logpdf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 61)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:295 (MultivariateGaussianDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:354 (MultivariateGaussianDistribution.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:189 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_copying.py:196 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:275 (TestLikelihood.test_every_point_is_scored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:278 (TestLikelihood.test_the_mean_is_the_most_likely_point)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:279 (TestLikelihood.test_the_mean_is_the_most_likely_point)` (+56 more)

#### `MultivariateGaussianDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L246-L247`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L246-L247) (2 LOC)

```python
def cumulative_distribution_function(self, events: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`):** Calculate the cumulative distribution function of an event-array.

The event belongs to the class of full evidence queries.

> **Note:** The cdf only exists if all variables are continuous or integers.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `npt.NDArray` — The array of full evidence events. The shape of the array has to be (n, len(self.variables)).

**Returns:** `npt.NDArray` — The cumulative distribution function of the event as an array of shape (n,).

**Implementation Details:**
- Key calls: `np.atleast_1d`, `self.scipy_distribution.cdf`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:888 (TestTruncation.test_the_cumulative_distribution_of_variables_that_do_not_co_vary_is_the_product_of_truncated_normals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:897 (TestTruncation.test_the_cumulative_distribution_is_zero_below_and_one_above_the_box)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:280 (test_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:604 (test_queries_of_a_truncated_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:603 (test_queries_of_a_truncated_circuit)`

#### `MultivariateGaussianDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L249-L263`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L249-L263) (15 LOC)

```python
def probability_of_simple_event(self, event: SimpleEvent) -> float
```

**Explanation:** The probability of an axis-aligned box under a correlated Gaussian has no closed
form, so it is integrated numerically. A variable confined to several intervals
makes several boxes, and their probabilities add.

**Parameters:**
- `event`: `SimpleEvent` — The box, or boxes, to measure.

**Returns:** `float` — How probable it is.

**Implementation Details:**
- Key calls: `float`, `sum`, `max`, `self.scipy_distribution.cdf`, `self._bounds_of_boxes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 13)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:445 (MultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:162 (TruncatedMultivariateGaussianDistribution.normalizing_constant)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:298 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:296 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:299 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:317 (TestProbabilityOfABox.test_a_quadrant_of_correlated_variables_follows_the_orthant_formula)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:334 (TestProbabilityOfABox.test_correlation_changes_the_probability_of_a_quadrant)` (+8 more)

#### `MultivariateGaussianDistribution._bounds_of_boxes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L265-L280`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L265-L280) (16 LOC)

```python
def _bounds_of_boxes(self, event: SimpleEvent) -> Iterator[tuple[npt.NDArray, npt.NDArray]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `event`: `SimpleEvent` — The event to split into boxes.

**Returns:** `Iterator[tuple[npt.NDArray, npt.NDArray]]` — The lower and the upper bounds of each box the event makes, laid out by this distribution's variables.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `itertools.product`, `np.array`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:261 (MultivariateGaussianDistribution.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:222 (TruncatedMultivariateGaussianDistribution.probability_of_simple_event)`

#### `MultivariateGaussianDistribution.log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L282-L296`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L282-L296) (15 LOC)

```python
def log_mode(self) -> LogMode
```

**Explanation:** A Gaussian is most dense exactly at its mean.

**Returns:** `LogMode` — The mean, and the log-density there.

**Implementation Details:**
- Key calls: `LogMode`, `float`, `self.log_likelihood`, `self.mean.reshape`, `SimpleEvent.from_data({variable: singleton(float(value)) for variable, value in zip(self.variables, self.mean)}).as_comp`, `SimpleEvent.from_data`, `singleton`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:942 (TestTruncation.test_the_mode_is_on_the_boundary_once_the_mean_is_cut_away)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:971 (TestTruncation.test_no_point_of_the_box_is_more_likely_than_the_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:988 (TestTruncation.test_the_mode_of_an_open_box_is_a_point_the_box_still_allows)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:384 (test_mode_is_the_mean)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:626 (test_mode_of_a_truncated_gaussian)` (+1 more)

#### `MultivariateGaussianDistribution.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L300-L314`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L300-L314) (15 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`):** Calculate the marginal distribution of a set of variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep. They are kept in this distribution's own order, whatever order they are asked for in, and those it is not over are ignored.

**Returns:** `Self | None` — The Gaussian over only those variables, or nothing if none of them is one of this distribution's.

**Implementation Details:**
- Key calls: `self._marginal_over_variable_indices`, `enumerate`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 24)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/multivariate_gaussian_array.py:66 (MultivariateGaussianArray.from_distributions)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:403 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:420 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:602 (TestMarginal.test_a_marginal_keeps_the_mean_and_covariance_of_what_it_kept)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:608 (TestMarginal.test_a_marginal_over_none_of_its_variables_is_nothing)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:613 (TestMarginal.test_a_marginal_is_laid_out_in_the_distribution_s_own_order)` (+19 more)

#### `MultivariateGaussianDistribution._marginal_over_variable_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L316-L326`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L316-L326) (11 LOC)

```python
def _marginal_over_variable_indices(self, indices: list[int]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `indices`: `list[int]` — The indices of the variables to keep, in this distribution's own order.

**Returns:** `Self` — The Gaussian over those variables.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `tuple`, `self.covariance.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:314 (MultivariateGaussianDistribution.marginal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:354 (MultivariateGaussianDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:380 (MultivariateGaussianDistribution._conditional_over_variable_indices)`

#### `MultivariateGaussianDistribution.log_conditional`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L330-L364`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L330-L364) (35 LOC)

```python
def log_conditional(self, point: dict[Variable, Any]) -> LogConditioning[Self]
```

**Explanation:** Computes the exact point-conditioned multivariate Gaussian distribution over the unconditioned variables given observed values in `point`, along with the marginal log-density of the observed point. It resolves `fixed_indices` and `free_indices` (raising `ProbabilisticCircuitRequiredError` if every variable is fixed, since the result would be a product of Diracs), evaluates the observed marginal log-density via `_marginal_over_variable_indices`, and delegates parameter updates to `_conditional_over_variable_indices`.

**Contract (Docstring):** Fix some of the variables at the values given and answer with the distribution
over the rest, which stays Gaussian.

**Parameters:**
- `point`: `dict[Variable, Any]` — What each fixed variable is known to be.

**Returns:** `LogConditioning[Self]` — The distribution over whatever is left, and the log-density of the values given.

**Implementation Details:**
- Key calls: `LogConditioning`, `self._conditional_over_variable_indices`, `float`, `self._marginal_over_variable_indices(fixed_indices).log_likelihood`, `self._marginal_over_variable_indices`, `fixed_at.reshape`, `np.array`, `ProbabilisticCircuitRequiredError`, `range`, `len` (+2 more)
- Raises: `ProbabilisticCircuitRequiredError` (If every variable is fixed, which leaves a product of Dirac impulses rather than a Gaussian.); `VariableNotInDistributionError` (If a fixed variable is not one of this distribution's.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 19)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:323 (TruncatedMultivariateGaussianDistribution.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1018 (TestTruncation.test_the_burn_in_period_length_carries_over_to_a_conditional)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1154 (TestConditioningATruncatedDistribution.test_the_density_returned_is_what_splits_the_joint_into_the_two_halves)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1165 (TestConditioningATruncatedDistribution.test_a_value_the_box_rules_out_leaves_nothing)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1175 (TestConditioningATruncatedDistribution.test_fixing_every_variable_needs_a_circuit)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1376 (TestMomentsOfATruncatedDistribution.test_the_way_to_integrate_survives_what_the_distribution_becomes)` (+14 more)

#### `MultivariateGaussianDistribution._conditional_over_variable_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L366-L390`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L366-L390) (25 LOC)

```python
def _conditional_over_variable_indices(self, free_indices: list[int], fixed_indices: list[int], fixed_at: npt.NDArray) -> Self
```

**Explanation:** Applies the closed-form Gaussian Schur-complement conditioning equations over `free_indices` given `fixed_indices` held at `fixed_at`. It extracts the marginal over `free_indices`, forms the cross-covariance block and linear gain `explained = Sigma_AB @ inv(Sigma_BB)`, and returns a new distribution with conditional mean `mu_A + explained @ (x_B - mu_B)` and conditional covariance `Covariance.from_matrix(Sigma_AA - explained @ Sigma_AB.T)`.

**Parameters:**
- `free_indices`: `list[int]` — The indices of the variables the answer is over, in this distribution's order.
- `fixed_indices`: `list[int]` — The indices of the variables held at a value, in the order `fixed_at` uses.
- `fixed_at`: `npt.NDArray` — What those variables are held at.

**Returns:** `Self` — The Gaussian over the free variables, conditioned on the fixed ones.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `Covariance.from_matrix`, `np.linalg.inv`, `np.ix_`, `self._marginal_over_variable_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:360 (MultivariateGaussianDistribution.log_conditional)`

#### `MultivariateGaussianDistribution.product_with_gaussian_likelihood`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L392-L418`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L392-L418) (27 LOC)

```python
def product_with_gaussian_likelihood(self, other: MultivariateGaussianDistribution) -> Self
```

**Explanation:** Multiplies this multivariate Gaussian density by another `MultivariateGaussianDistribution` (`other`) defined over a subset of `self.variables` and returns the normalized Gaussian product. Using Kalman-update algebra, it maps `other.variables` to `indices`, computes the gain `Sigma[:, I] @ inv(Sigma[I, I] + Sigma_other)`, and constructs the fused Gaussian with updated mean `mu + gain @ (mu_other - mu[I])` and reduced covariance `Sigma - gain @ Sigma[:, I].T`.

**Contract (Docstring):** Multiply this density by the density of another Gaussian over some of the same
variables, and normalize the product.

The product of two Gaussian densities is again a Gaussian density, over the
variables of this distribution.

**Parameters:**
- `other`: `MultivariateGaussianDistribution` — The Gaussian to multiply by. Its variables must all be this distribution's.

**Returns:** `Self` — The normalized product.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `Covariance.from_matrix`, `np.linalg.inv`, `np.ix_`, `self.index_of`
- Raises: `VariableNotInDistributionError` (If `other` is over a variable this distribution is not over.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (8 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:508 (TestProductWithAGaussianLikelihood.test_the_density_is_the_product_of_the_two_densities_up_to_normalization)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:527 (TestProductWithAGaussianLikelihood.test_a_density_over_fewer_variables_multiplies_only_those)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:540 (TestProductWithAGaussianLikelihood.test_the_mean_moves_toward_the_other_mean)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:548 (TestProductWithAGaussianLikelihood.test_the_product_is_more_certain_than_either_factor)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:558 (TestProductWithAGaussianLikelihood.test_two_equally_certain_densities_meet_halfway)` (+3 more)

#### `MultivariateGaussianDistribution.log_truncated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L422-L451`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L422-L451) (30 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[TruncatedMultivariateGaussianDistribution]
```

**Explanation:** Truncates a `MultivariateGaussianDistribution` to a Cartesian box `event` and returns a `LogTruncation[TruncatedMultivariateGaussianDistribution]`. It fills missing variables in `event`, rejects non-box events with `EventIsNotABoxError`, computes exact box probability via `probability_of_simple_event`, returns `LogTruncation.impossible()` if zero, and otherwise wraps `(self, box)` in `TruncatedMultivariateGaussianDistribution` with `math.log(probability)`.

**Contract (Docstring):** Confine this Gaussian to a box.

A Gaussian confined to anything other than the whole space is no longer a
Gaussian, so this answers with a
`TruncatedMultivariateGaussianDistribution` rather than with one of its
own kind.

**Parameters:**
- `event`: `Event` — The box to confine it to.
- `singleton_allowed`: `bool` = `False` — Ignored, since a Gaussian gives every single point probability zero.

**Returns:** `LogTruncation[TruncatedMultivariateGaussianDistribution]` — The confined distribution and the log-probability of the box, or nothing at all if it cannot happen.

**Implementation Details:**
- Key calls: `LogTruncation`, `TruncatedMultivariateGaussianDistribution`, `math.log`, `LogTruncation.impossible`, `self.probability_of_simple_event`, `event.is_box`, `EventIsNotABoxError`, `event.fill_missing_variables`, `set`
- Raises: `EventIsNotABoxError` (If the event is not one simple interval per variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:328 (TruncatedMultivariateGaussianDistribution.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:251 (TestConditioningATruncatedLeaf.truncated_circuit)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:329 (TestTruncatingTheLeaf.test_an_event_of_several_boxes_is_the_mixture_of_the_boxes)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:356 (TestTruncatingTheLeaf.test_an_event_of_one_box_confines_the_leaf)`

#### `MultivariateGaussianDistribution.moment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L455-L473`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L455-L473) (19 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation:** Every moment asked for here is of one variable on its own, so each is answered
by that variable's own marginal, through `scipy.stats.norm`.

**Parameters:**
- `order`: `OrderType` — The order of the moment of each variable to answer for.
- `center`: `CenterType` — What to take each of those moments about.

**Returns:** `MomentType` — The moment of each variable asked for.

**Implementation Details:**
- Key calls: `self.index_of`, `float`, `norm(loc=self.mean[index] - center[variable], scale=math.sqrt(self.covariance.between(index, index))).moment`, `norm`, `math.sqrt`, `self.covariance.between`, `VariableMap`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:641 (TestMoments.test_a_higher_moment_matches_the_variable_s_own_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:640 (TestMoments.test_a_higher_moment_matches_the_variable_s_own_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1315 (TestMomentsOfATruncatedDistribution.test_a_second_moment_about_a_center_follows_from_the_mean_and_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1331 (TestMomentsOfATruncatedDistribution.test_a_higher_moment_matches_the_truncated_normal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1334 (TestMomentsOfATruncatedDistribution.test_a_higher_moment_matches_the_truncated_normal)` (+7 more)

#### `MultivariateGaussianDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L477-L485`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L477-L485) (9 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, float]) -> None
```

**Explanation:** Move the mean, leaving the covariance as it is.

**Parameters:**
- `translation`: `dict[Variable, float]` — How far to move each variable; one left out does not move, and one this distribution is not over is ignored.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `translation.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:656 (TestTranslationAndScaling.test_translating_moves_the_mean_and_leaves_the_covariance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:678 (TestTranslationAndScaling.test_a_translation_of_a_variable_it_is_not_over_is_ignored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:725 (TestCopying.test_a_copy_moves_without_moving_the_original)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:382 (TestMarginalAndTranslation.test_translating_the_circuit_moves_the_leaf)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:888 (test_translation_moves_the_density)`

#### `MultivariateGaussianDistribution.apply_scaling`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L487-L499`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L487-L499) (13 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, float]) -> None
```

**Explanation:** Scale the variables, which scales the mean once and the covariance once per
variable it relates.

**Parameters:**
- `scaling`: `dict[Variable, float]` — What to multiply each variable by; one left out keeps its size, and one this distribution is not over is ignored.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.covariance`, `self.mean`
- Key calls: `self.covariance.scaled`, `np.array`, `scaling.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:664 (TestTranslationAndScaling.test_scaling_multiplies_the_mean_and_squares_into_the_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:672 (TestTranslationAndScaling.test_scaling_carries_into_a_covariance_once_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:686 (TestTranslationAndScaling.test_a_scaling_of_a_variable_it_is_not_over_is_ignored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:694 (TestTranslationAndScaling.test_a_variable_left_out_of_a_scaling_keeps_its_size)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:741 (TestCopying.test_a_deep_copy_moves_without_moving_the_original)` (+1 more)

#### `MultivariateGaussianDistribution.sample`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:L503-L506`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py#L503-L506) (4 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Implementation Details:**
- Key calls: `self.scipy_distribution.rvs(size=amount).reshape`, `self.scipy_distribution.rvs`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 23)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:704 (TestSampling.test_every_sample_carries_one_number_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:707 (TestSampling.test_samples_of_one_variable_are_still_a_column)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:711 (TestSampling.test_samples_fall_where_the_distribution_says_they_should)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1027 (TestTruncation.test_every_sample_falls_inside_the_event)` (+18 more)
