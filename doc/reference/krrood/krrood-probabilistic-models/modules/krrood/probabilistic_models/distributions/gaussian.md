[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.gaussian`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py) (302 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 26 total functions/methods (24 active, 0 test-only, 2 unreferenced)

## Overview

Implements univariate `GaussianDistribution` and interval-restricted `TruncatedGaussianDistribution` backed by SciPy `norm` and `truncnorm`. Provides closed-form raw and centered moments via binomial expansion, CDF-based interval truncation that promotes to `TruncatedGaussianDistribution` (or `DiracDeltaDistribution` on singletons), sampling, and exact equality checks.

> **Module docstring:** Gaussian and truncated Gaussian distributions over one continuous variable.

## Contents

- **Classes:** [`GaussianDistribution`](#class-gaussiandistribution) (14 methods), [`TruncatedGaussianDistribution`](#class-truncatedgaussiandistribution) (12 methods)

## Classes

### Class `GaussianDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L43-L184`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L43-L184) | **Bases:** `ContinuousDistribution` | **Decorators:** `@dataclass` | **Class references:** 23 prod, 46 test

Class for Gaussian distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `location` | `float` | *(required)* | The mean of the Gaussian distribution. |
| `scale` | `float` | *(required)* | The standard deviation of the Gaussian distribution. |

#### `GaussianDistribution.univariate_support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L59-L60`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L59-L60) (2 LOC)

```python
@property
def univariate_support(self) -> Interval
```

**Explanation:** Read-only property returning `reals()`.

**Returns:** `Interval` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Key calls: `reals`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:113 (test_gaussian_support_is_the_reals)`

#### `GaussianDistribution.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L62-L63`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L62-L63) (2 LOC)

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
- Key calls: `norm.logpdf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 80)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:71 (GaussianDistribution.univariate_log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:124 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:123 (test_rustworkx_circuit_converts_into_the_same_layered_distribution)`, `test/krrood_probabilistic_models_test/test_adapters/test_circuit_representations.py:147 (test_region_graph_circuit_converts_into_the_same_rustworkx_distribution)`, `test/krrood_probabilistic_models_test/test_copying.py:189 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_copying.py:196 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)` (+75 more)

#### `GaussianDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L65-L66`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L65-L66) (2 LOC)

```python
def cumulative_distribution_function(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`):** Calculate the cumulative distribution function at x.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — The cumulative distribution function at x

**Implementation Details:**
- Key calls: `norm.cdf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.cumulative_distribution_function`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:136 (GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:96 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:166 (test_truncated_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:888 (TestTruncation.test_the_cumulative_distribution_of_variables_that_do_not_co_vary_is_the_product_of_truncated_normals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:897 (TestTruncation.test_the_cumulative_distribution_is_zero_below_and_one_above_the_box)`, `test/krrood_probabilistic_models_test/test_monte_carlo_estimator.py:26 (test_total_variation_distance_of_nearly_identical_models_is_accurate)` (+2 more)

#### `GaussianDistribution.univariate_log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L68-L72`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L68-L72) (5 LOC)

```python
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Implementation defined in source.

**Returns:** `UnivariateLogMode` — The most likely values of the variable and their log-likelihood.

**Implementation Details:**
- Key calls: `UnivariateLogMode`, `singleton`, `self.log_likelihood`, `np.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.univariate_log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:105 (test_mode_is_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:175 (test_truncated_mode_likelihood)`

#### `GaussianDistribution.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L74-L75`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L74-L75) (2 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation:** Draws `amount` independent samples from the univariate normal distribution parameterized by `self.location` and `self.scale` via `scipy.stats.norm.rvs`, returning a 2D array of shape `(amount, 1)` conforming to the `ProbabilisticModel.sample` contract.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Implementation Details:**
- Key calls: `norm.rvs`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 28)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.sample`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:925 (HasSupportingSurface.sample_points_from_surface)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:69 (test_samples_lie_in_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:704 (TestSampling.test_every_sample_carries_one_number_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:707 (TestSampling.test_samples_of_one_variable_are_still_a_column)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:711 (TestSampling.test_samples_fall_where_the_distribution_says_they_should)` (+23 more)

#### `GaussianDistribution.probability_point`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L77-L78`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L77-L78) (2 LOC)

```python
def probability_point(self, value)
```

**Explanation:** Evaluates the percent point function (inverse CDF / quantile function) of the Gaussian distribution at `value` using `scipy.stats.norm.ppf(value, loc=self.location, scale=self.scale)`. Currently unreferenced in production code.

**Parameters:**
- `value`

**Implementation Details:**
- Key calls: `norm.ppf`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GaussianDistribution.raw_moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L80-L105`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L80-L105) (26 LOC)

```python
def raw_moment(self, order: int) -> float
```

**Explanation:** Analytically computes the `order`-th raw moment $E[X^n]$ of the Gaussian distribution by summing the exact combinatorial series over $j = 0 \dots \lfloor n/2 \rfloor$ combining `math.comb(order, 2*j)`, `location**(order - 2*j)`, `scale**(2*j)`, and double-factorial factor `(2j)! / (j! 2^j)`. Called by `GaussianDistribution.moment` to build arbitrary centered moments.

**Contract (Docstring):** Helper method to calculate the raw moment of a Gaussian distribution.

The raw moment is given by:

.. math::

    E(X^n) = \sum_{j=0}^{\lfloor \frac{n}{2}\rfloor}\binom{n}{2j}\dfrac{\mu^{n-2j}\sigma^{2j}(2j)!}{j!2^j}.

**Parameters:**
- `order`: `int`

**Returns:** `float`

**Implementation Details:**
- Key calls: `range`, `math.floor`, `math.comb`, `math.factorial`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:119 (GaussianDistribution.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:118 (test_gaussian_raw_moments)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:119 (test_gaussian_raw_moments)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:120 (test_gaussian_raw_moments)`

#### `GaussianDistribution.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L107-L131`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L107-L131) (25 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation:** Computes the centered moment $E[(X - c)^n]$ of a univariate `GaussianDistribution` for the `order` and `center` entries keyed by `self.variable`. It precomputes raw moments $E[X^0] \dots E[X^n]$ via `self.raw_moment`, applies the binomial expansion $\sum_{k=0}^n \binom{n}{k} E[X^k] (-c)^{n-k}$, and returns the result in a `VariableMap`.

**Contract (Docstring):** Calculate the moment of the distribution using Alessandro's (made up) Equation:

.. math::

    E(X-center)^i = \sum_{i=0}^{order} \binom{order}{i} E[X^i] * (- center)^{(order-i)}

**Parameters:**
- `order`: `OrderType` — The orders of the moment as a variable map for every continuous and integer variable.
- `center`: `CenterType` — The center of the moment as a variable map for every continuous and integer variable.

**Returns:** `MomentType` — The moments of the variables in `order`.

**Implementation Details:**
- Key calls: `VariableMap`, `range`, `math.comb`, `self.raw_moment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 22)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:252 (TruncatedGaussianDistribution.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:124 (test_gaussian_expectation_is_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:131 (test_gaussian_moment_around_the_expectation)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:137 (test_gaussian_moment_around_another_center)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:182 (test_truncated_expectation)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:211 (test_truncated_first_moment_around_the_location)` (+17 more)

#### `GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L133-L159`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L133-L159) (27 LOC)

```python
def log_conditional_from_simple_interval_if_not_singleton(self, interval: SimpleInterval) -> LogTruncation[ContinuousDistribution]
```

**Explanation:** Truncates a `GaussianDistribution` to a non-singleton `SimpleInterval` by computing its mass `cdf(upper) - cdf(lower)` via `cumulative_distribution_function`. If the mass is non-positive it returns `LogTruncation.impossible()`; if the interval equals the entire real line (`reals()`) it returns a fresh `GaussianDistribution`; otherwise it returns a `TruncatedGaussianDistribution` paired with `np.log(probability)`.

**Inherited Contract (`krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`):** Calculate the truncated distribution given a simple interval that is not a
singleton.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval

**Returns:** `LogTruncation[ContinuousDistribution]` — The truncated distribution and the log-probability of the interval.

**Implementation Details:**
- Key calls: `LogTruncation`, `TruncatedGaussianDistribution`, `np.log`, `interval.as_composite_set`, `reals`, `GaussianDistribution`, `LogTruncation.impossible`, `self.cumulative_distribution_function`, `simple_interval_as_array(interval).reshape`, `simple_interval_as_array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.log_conditional_from_simple_interval_if_not_singleton`

#### `GaussianDistribution.representation`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L162-L163`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L162-L163) (2 LOC)

```python
@property
def representation(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`):** The symbol used to represent this distribution.

Read-only property returning `f'N({self.variable.name} | {self.location}, {self.scale})'`.

**Returns:** Returns `f'N({self.variable.name} | {self.location}, {self.scale})'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.representation`

#### `GaussianDistribution.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L165-L166`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L165-L166) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns the concise notation `N(<variable_name>)` identifying a univariate Gaussian distribution by its variable name.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GaussianDistribution.abbreviated_symbol`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L169-L170`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L169-L170) (2 LOC)

```python
@property
def abbreviated_symbol(self) -> str
```

**Explanation:** Property overriding `UnivariateDistribution.abbreviated_symbol` to return `'N'` for normal distributions. Currently unreferenced in production code.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.abbreviated_symbol`

#### `GaussianDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L172-L176`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L172-L176) (5 LOC)

```python
def apply_translation(self, *, translation: VariableMap[Variable, float]) -> None
```

**Explanation:** Moves the `location` by the translation of the variable.

**Parameters:**
- `translation`: `VariableMap[Variable, float]` — The variable value pairs to translate the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.location`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.apply_translation`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:294 (TruncatedGaussianDistribution.apply_translation)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:656 (TestTranslationAndScaling.test_translating_moves_the_mean_and_leaves_the_covariance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:678 (TestTranslationAndScaling.test_a_translation_of_a_variable_it_is_not_over_is_ignored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:725 (TestCopying.test_a_copy_moves_without_moving_the_original)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:382 (TestMarginalAndTranslation.test_translating_the_circuit_moves_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:85 (test_translation_moves_the_probability_along)` (+1 more)

#### `GaussianDistribution.apply_scaling`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L178-L184`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L178-L184) (7 LOC)

```python
def apply_scaling(self, *, scaling: VariableMap[Variable, float]) -> None
```

**Explanation:** Multiplies the `location` and the `scale` by the scaling of the
variable.

**Parameters:**
- `scaling`: `VariableMap[Variable, float]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.location`, `self.scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.apply_scaling`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:302 (TruncatedGaussianDistribution.apply_scaling)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:664 (TestTranslationAndScaling.test_scaling_multiplies_the_mean_and_squares_into_the_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:672 (TestTranslationAndScaling.test_scaling_carries_into_a_covariance_once_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:686 (TestTranslationAndScaling.test_a_scaling_of_a_variable_it_is_not_over_is_ignored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:694 (TestTranslationAndScaling.test_a_variable_left_out_of_a_scaling_keeps_its_size)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:741 (TestCopying.test_a_deep_copy_moves_without_moving_the_original)` (+1 more)

### Class `TruncatedGaussianDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L188-L302`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L188-L302) | **Bases:** `ContinuousDistributionWithConstrainedSupport`, `GaussianDistribution` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 15 test

Class for Truncated Gaussian distributions.

The computations are delegated to `scipy.stats.truncnorm`.

#### `TruncatedGaussianDistribution.standardized_bounds`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L198-L206`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L198-L206) (9 LOC)

```python
@property
def standardized_bounds(self) -> tuple[float, float]
```

**Explanation:** Read-only property returning `((self.lower - self.location) / self.scale, (self.upper - self.location) / self.scale)`.

**Returns:** `tuple[float, float]` — The bounds of the interval in standard deviations from the location, as `scipy.stats.truncnorm` expects them.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:213 (TruncatedGaussianDistribution.truncated_normal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:251 (TruncatedGaussianDistribution.moment)`

#### `TruncatedGaussianDistribution.truncated_normal`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L209-L214`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L209-L214) (6 LOC)

```python
@property
def truncated_normal(self) -> rv_frozen
```

**Explanation:** Read-only property returning `truncnorm(lower, upper, loc=self.location, scale=self.scale)`.

**Returns:** `rv_frozen` — This distribution as a frozen `scipy.stats.truncnorm` distribution.

**Implementation Details:**
- Key calls: `truncnorm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:217 (TruncatedGaussianDistribution.log_likelihood_without_bounds_check)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:220 (TruncatedGaussianDistribution.cumulative_distribution_function)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:239 (TruncatedGaussianDistribution.sample)`

#### `TruncatedGaussianDistribution.log_likelihood_without_bounds_check`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L216-L217`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L216-L217) (2 LOC)

```python
def log_likelihood_without_bounds_check(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.log_likelihood_without_bounds_check`):** Evaluate the logarithmic likelihood function at `x` without checking the
inclusion into the interval.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `npt.NDArray` — x where p(x) > 0

**Returns:** `npt.NDArray` — log(p(x))

**Implementation Details:**
- Key calls: `self.truncated_normal.logpdf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.log_likelihood_without_bounds_check`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:235 (TruncatedGaussianDistribution.univariate_log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:176 (test_truncated_mode_likelihood)`

#### `TruncatedGaussianDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L219-L220`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L219-L220) (2 LOC)

```python
def cumulative_distribution_function(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`):** Calculate the cumulative distribution function at x.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — The cumulative distribution function at x

**Implementation Details:**
- Key calls: `self.truncated_normal.cdf`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function, krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:96 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:166 (test_truncated_cumulative_distribution_function)`

#### `TruncatedGaussianDistribution.univariate_log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L222-L236`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L222-L236) (15 LOC)

```python
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Implementation defined in source.

**Returns:** `UnivariateLogMode` — The most likely values of the variable and their log-likelihood.

**Implementation Details:**
- Key calls: `UnivariateLogMode`, `singleton`, `self.log_likelihood_without_bounds_check`, `np.array`, `self.interval.contains`, `nextafter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.univariate_log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:105 (test_mode_is_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:175 (test_truncated_mode_likelihood)`

#### `TruncatedGaussianDistribution.sample`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L238-L239`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L238-L239) (2 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Implementation Details:**
- Key calls: `self.truncated_normal.rvs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample, krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.sample) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.sample`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:69 (test_samples_lie_in_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:310 (test_truncated_samples_average_to_the_expectation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1336 (test_log_likelihood_of_a_learned_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1367 (test_samples_of_a_learned_circuit_lie_in_its_support)` (+3 more)

#### `TruncatedGaussianDistribution.moment`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L241-L259`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L241-L259) (19 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation:** Calculate the moment about the center as the raw moment of the distribution
shifted by the center. This avoids expanding it into raw moments of the
unshifted distribution, whose differences cancel far in the tails.

**Parameters:**
- `order`: `OrderType` — The order of the moment for the variable of this distribution.
- `center`: `CenterType` — The center of the moment for the variable of this distribution.

**Returns:** `MomentType` — The moment for the variable of this distribution.

**Implementation Details:**
- Key calls: `VariableMap`, `truncnorm.moment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment, krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.moment) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.moment`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:124 (test_gaussian_expectation_is_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:131 (test_gaussian_moment_around_the_expectation)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:137 (test_gaussian_moment_around_another_center)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:182 (test_truncated_expectation)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:211 (test_truncated_first_moment_around_the_location)` (+6 more)

#### `TruncatedGaussianDistribution.log_conditional_from_simple_interval_if_not_singleton`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L261-L277`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L261-L277) (17 LOC)

```python
def log_conditional_from_simple_interval_if_not_singleton(self, interval: SimpleInterval) -> LogTruncation[ContinuousDistribution]
```

**Explanation:** Truncate this distribution to the intersection of its interval and the given
one.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval, which is not a singleton.

**Returns:** `LogTruncation[ContinuousDistribution]` — The truncated distribution and the log-probability of the interval.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().log_conditional_from_simple_interval_if_not_singleton`, `super`, `intersection.is_empty`, `LogTruncation.impossible`, `self.interval.intersection_with`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton`

#### `TruncatedGaussianDistribution.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L279-L280`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L279-L280) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `TruncatedGaussianDistribution` instances for equality by combining the parent `GaussianDistribution.__eq__` check (type, variable, location, scale) with exact equality of their support intervals (`self.interval == other.interval`).

**Parameters:**
- `other`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__eq__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TruncatedGaussianDistribution.representation`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L283-L286`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L283-L286) (4 LOC)

```python
@property
def representation(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`):** The symbol used to represent this distribution.

Read-only property returning `f'N({self.variable.name} | {self.location}, {self.scale}, {self.interval})'`.

**Returns:** Returns `f'N({self.variable.name} | {self.location}, {self.scale}, {self.interval})'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.representation`

#### `TruncatedGaussianDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L288-L294`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L288-L294) (7 LOC)

```python
def apply_translation(self, *, translation: VariableMap[Variable, float]) -> None
```

**Explanation:** Moves the `interval` and the `location` by the translation of the
variable.

**Parameters:**
- `translation`: `VariableMap[Variable, float]`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `GaussianDistribution.apply_translation`, `super().apply_translation`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.apply_translation, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation, krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.apply_translation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.apply_translation`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.apply_translation`

#### `TruncatedGaussianDistribution.apply_scaling`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:L296-L302`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py#L296-L302) (7 LOC)

```python
def apply_scaling(self, *, scaling: VariableMap[Variable, float]) -> None
```

**Explanation:** Multiplies the `interval`, the `location` and the `scale` by
the scaling of the variable.

**Parameters:**
- `scaling`: `VariableMap[Variable, float]`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `GaussianDistribution.apply_scaling`, `super().apply_scaling`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.apply_scaling, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling, krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.apply_scaling) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.apply_scaling`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.apply_scaling`
