[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.truncated_multivariate_gaussian`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py) (509 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Implements `TruncatedMultivariateGaussianDistribution` along with `QuadraturePoints` and `MomentIntegration` for correlated multivariate Gaussians confined to a Cartesian box (`SimpleEvent`) and renormalized. Computes box probability, Gibbs-sampled draws after `burn_in_period_length`, exact constrained mode via bounded linear least squares (`scipy.optimize.lsq_linear`), and numerical moments via Gauss-Legendre quadrature.

> **Module docstring:** The multivariate Gaussian distribution restricted to a box and renormalized.

## Contents

- **Classes:** [`QuadraturePoints`](#class-quadraturepoints) (0 methods), [`MomentIntegration`](#class-momentintegration) (1 methods), [`TruncatedMultivariateGaussianDistribution`](#class-truncatedmultivariategaussiandistribution) (18 methods)

## Classes

### Class `QuadraturePoints`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L50-L63`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L50-L63) | **Decorators:** `@dataclasses.dataclass` | **Class references:** 2 prod, 0 test

Where an integrand is evaluated and what each evaluation is weighted with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `values` | `npt.NDArray` | *(required)* | The points to evaluate the integrand at. |
| `weights` | `npt.NDArray` | *(required)* | The weight of the integrand at every point. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MomentIntegration`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L67-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L67-L101) | **Decorators:** `@dataclasses.dataclass(frozen=True)` | **Class references:** 5 prod, 7 test

How the moments of a Gaussian confined to a box are integrated numerically: by
Gauss-Legendre quadrature over panels of equal width.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `deviations_integrated_over` | `float` | `10.0` | How many standard deviations around its mean an unbounded variable is integrated over. |
| `panels` | `int` | `16` | How many panels the interval of a variable is split into. |
| `nodes_per_panel` | `int` | `16` | How many Gauss-Legendre nodes every panel is integrated with. |

#### `MomentIntegration.points_between`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L89-L101`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L89-L101) (13 LOC)

```python
def points_between(self, lower: float, upper: float) -> QuadraturePoints
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `lower`: `float` — The lower end of the interval to integrate over.
- `upper`: `float` — The upper end of the interval to integrate over.

**Returns:** `QuadraturePoints` — The points and weights that integrate a function over the interval.

**Implementation Details:**
- Key calls: `QuadraturePoints`, `(edges[:-1, None] + half_widths + half_widths * nodes).ravel`, `(half_widths * node_weights).ravel`, `np.polynomial.legendre.leggauss`, `np.diff`, `np.linspace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:415 (TruncatedMultivariateGaussianDistribution.moments_about_zero_of)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1388 (TestMomentIntegration.test_the_points_integrate_a_polynomial_exactly)`

### Class `TruncatedMultivariateGaussianDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L108-L509`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L108-L509) | **Bases:** `ProbabilisticModel`, `DataclassDeepcopyMixin` | **Decorators:** `@dataclasses.dataclass` | **Class references:** 9 prod, 7 test

A Gaussian confined to a box, which is what is left of one once part of the space is
ruled out.

It is not itself a Gaussian: cutting a correlated Gaussian along an axis leaves a
shape no Gaussian has. What it keeps is the shape of the original inside the box,
scaled up so that the box is certain.

A box is one simple interval per variable, which is as far as one such shape
reaches: ruling out a hole in the middle of the space leaves several of them, which
is a circuit rather than a distribution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `untruncated` | `MultivariateGaussianDistribution` | *(required)* | The Gaussian before anything was ruled out. |
| `box` | `SimpleEvent` | *(required)* | Everything still considered possible, one simple interval per variable. |
| `burn_in_period_length` | `int` | `100` | How many times each chain draws every variable before its last state becomes a sample. |
| `moment_integration` | `MomentIntegration` | `dataclasses.field(default_factory=MomentIntegration)` | How the moments are integrated numerically. |

#### `TruncatedMultivariateGaussianDistribution.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L148-L149`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L148-L149) (2 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Property implementing `ProbabilisticModel.variables` by delegating to `self.untruncated.variables`, preserving the exact variable tuple and ordering of the underlying multivariate Gaussian.

**Returns:** `tuple[Variable, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 22, tests: 13)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:205 (TruncatedMultivariateGaussianDistribution._cumulative_probability_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:241 (TruncatedMultivariateGaussianDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:262 (TruncatedMultivariateGaussianDistribution._most_likely_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:296 (TruncatedMultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:324 (TruncatedMultivariateGaussianDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:362 (TruncatedMultivariateGaussianDistribution.marginal)` (+6 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:197 (TestBuildingADistribution.test_a_distribution_about_one_variable_needs_no_layout)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:232 (TestBuildingADistribution.test_the_variables_keep_the_layout_order)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:412 (TestConditioningOnAValue.test_conditioning_leaves_only_the_free_variables)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:534 (TestProductWithAGaussianLikelihood.test_a_density_over_fewer_variables_multiplies_only_those)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:603 (TestMarginal.test_a_marginal_keeps_the_mean_and_covariance_of_what_it_kept)` (+8 more)

#### `TruncatedMultivariateGaussianDistribution.support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L152-L153`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L152-L153) (2 LOC)

```python
@property
def support(self) -> Event
```

**Explanation:** Read-only property returning `self.box.as_composite_set()`.

**Returns:** `Event` — The support of the model.

**Implementation Details:**
- Key calls: `self.box.as_composite_set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:245 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:288 (TestProbabilityOfABox.test_the_whole_support_is_certain)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:908 (TestTruncation.test_the_truncated_distribution_is_certain_of_its_own_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1029 (TestTruncation.test_every_sample_falls_inside_the_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1068 (TestTruncation.test_a_box_the_distribution_almost_never_lands_in_is_still_sampled)` (+2 more)

#### `TruncatedMultivariateGaussianDistribution.normalizing_constant`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L156-L162`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L156-L162) (7 LOC)

```python
@functools.cached_property
def normalizing_constant(self) -> float
```

**Explanation:** Cached property returning `self.untruncated.probability_of_simple_event(self.box)`.

**Returns:** `float` — How probable the box was before it was the only thing left, which is what every density here is scaled up by. It is a numerical integral, so it is computed once.

**Implementation Details:**
- Key calls: `self.untruncated.probability_of_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:187 (TruncatedMultivariateGaussianDistribution.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:213 (TruncatedMultivariateGaussianDistribution._cumulative_probability_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:224 (TruncatedMultivariateGaussianDistribution.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:336 (TruncatedMultivariateGaussianDistribution.log_conditional)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:752 (TestCopying.test_a_deep_copy_of_a_truncated_distribution_keeps_its_box)`

#### `TruncatedMultivariateGaussianDistribution.interval_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L164-L169`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L164-L169) (6 LOC)

```python
def interval_of(self, variable: Variable) -> SimpleInterval
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable`: `Variable` — The variable to read.

**Returns:** `SimpleInterval` — The one simple interval the box leaves it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:205 (TruncatedMultivariateGaussianDistribution._cumulative_probability_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:262 (TruncatedMultivariateGaussianDistribution._most_likely_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:411 (TruncatedMultivariateGaussianDistribution.moments_about_zero_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:444 (TruncatedMultivariateGaussianDistribution.probability_of_the_other_variables_given)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:484 (TruncatedMultivariateGaussianDistribution.sample)`

#### `TruncatedMultivariateGaussianDistribution.box_contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L171-L181`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L171-L181) (11 LOC)

```python
def box_contains(self, point: npt.NDArray) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `point`: `npt.NDArray` — A point, laid out by the variables.

**Returns:** `bool` — Whether the box allows the point.

**Implementation Details:**
- Key calls: `self.box.contains`, `tuple`, `self.untruncated.index_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:185 (TruncatedMultivariateGaussianDistribution.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:260 (TruncatedMultivariateGaussianDistribution._most_likely_point)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:868 (TestTruncation.test_the_box_reads_a_point_laid_out_in_the_order_of_the_variables)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:869 (TestTruncation.test_the_box_reads_a_point_laid_out_in_the_order_of_the_variables)`

#### `TruncatedMultivariateGaussianDistribution.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L183-L189`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L183-L189) (7 LOC)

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
- Key calls: `np.where`, `self.box_contains`, `np.atleast_1d`, `self.untruncated.scipy_distribution.logpdf`, `math.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 15)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:245 (TruncatedMultivariateGaussianDistribution.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:275 (TestLikelihood.test_every_point_is_scored)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:278 (TestLikelihood.test_the_mean_is_the_most_likely_point)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:279 (TestLikelihood.test_the_mean_is_the_most_likely_point)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:513 (TestProductWithAGaussianLikelihood.test_the_density_is_the_product_of_the_two_densities_up_to_normalization)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:511 (TestProductWithAGaussianLikelihood.test_the_density_is_the_product_of_the_two_densities_up_to_normalization)` (+10 more)

#### `TruncatedMultivariateGaussianDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L191-L198`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L191-L198) (8 LOC)

```python
def cumulative_distribution_function(self, events: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`):** Calculate the cumulative distribution function of an event-array.

The event belongs to the class of full evidence queries.

> **Note:** The cdf only exists if all variables are continuous or integers.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `npt.NDArray` — The points to evaluate at, one row per point.

**Returns:** `npt.NDArray` — For each point, how probable it is that every variable is at most its value there, through `scipy.stats.multivariate_normal`'s `cdf` confined to the box.

**Implementation Details:**
- Key calls: `np.array`, `self._cumulative_probability_at`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:888 (TestTruncation.test_the_cumulative_distribution_of_variables_that_do_not_co_vary_is_the_product_of_truncated_normals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:897 (TestTruncation.test_the_cumulative_distribution_is_zero_below_and_one_above_the_box)`

#### `TruncatedMultivariateGaussianDistribution._cumulative_probability_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L200-L213`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L200-L213) (14 LOC)

```python
def _cumulative_probability_at(self, event: npt.NDArray) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `event`: `npt.NDArray` — One point.

**Returns:** `float` — How probable it is that every variable is at most its value there.

**Implementation Details:**
- Key calls: `max`, `float`, `self.untruncated.scipy_distribution.cdf`, `np.minimum`, `np.any`, `np.array`, `self.interval_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:198 (TruncatedMultivariateGaussianDistribution.cumulative_distribution_function)`

#### `TruncatedMultivariateGaussianDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L215-L224`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L215-L224) (10 LOC)

```python
def probability_of_simple_event(self, event: SimpleEvent) -> float
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`):** Calculate the probability of a simple event.

The event belongs to the class of marginal queries.

> **Note:** You can read more about queries of this class in Definition 11 in :cite:p:`choi2020probabilistic`
    or watch the `video tutorial <https://youtu.be/2RAG5-L9R70?si=8aEGIqmoDTiUR2u6&t=1089>`_.
    :cite:p:`youtube2020probabilistic`

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `SimpleEvent` — The event.

**Returns:** `float` — The probability of the event.

**Implementation Details:**
- Key calls: `sum`, `max`, `float`, `scipy_distribution.cdf`, `self.untruncated._bounds_of_boxes`, `surviving.is_empty`, `event.intersection_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:301 (TruncatedMultivariateGaussianDistribution.log_truncated)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:298 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:296 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:299 (TestProbabilityOfABox.test_a_box_over_independent_variables_is_the_product_of_the_marginals)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:317 (TestProbabilityOfABox.test_a_quadrant_of_correlated_variables_follows_the_orthant_formula)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:334 (TestProbabilityOfABox.test_correlation_changes_the_probability_of_a_quadrant)` (+4 more)

#### `TruncatedMultivariateGaussianDistribution.log_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L228-L246`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L228-L246) (19 LOC)

```python
def log_mode(self) -> LogMode
```

**Explanation:** The density falls away from the untruncated mean in every direction and the box
is convex, so there is exactly one most likely point: the mean itself while the
box still contains it, and otherwise the point of the box nearest to it in the
distribution's own metric.

**Returns:** `LogMode` — That point and its log-density.

**Implementation Details:**
- Key calls: `LogMode`, `float`, `self.log_likelihood`, `most_likely.reshape`, `SimpleEvent.from_data({variable: singleton(value) for variable, value in zip(self.variables, most_likely)}).as_composite`, `SimpleEvent.from_data`, `singleton`, `zip`, `self._most_likely_point`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:276 (TruncatedMultivariateGaussianLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:773 (mode_point_of)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:942 (TestTruncation.test_the_mode_is_on_the_boundary_once_the_mean_is_cut_away)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:971 (TestTruncation.test_no_point_of_the_box_is_more_likely_than_the_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:988 (TestTruncation.test_the_mode_of_an_open_box_is_a_point_the_box_still_allows)`

#### `TruncatedMultivariateGaussianDistribution._most_likely_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L248-L278`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L248-L278) (31 LOC)

```python
def _most_likely_point(self, precision: npt.NDArray) -> npt.NDArray
```

**Explanation:** Computes the exact mode of a box-truncated multivariate Gaussian by solving the Mahalanobis-distance minimization problem $\min_{x \in B} \|W(x - \mu)\|_2^2$, where $W^T W$ is `precision`. If `self.untruncated.mean` already lies inside the box it returns it directly; otherwise it computes the upper-triangular whitening factor `np.linalg.cholesky(precision).T`, solves the box-constrained linear least squares problem via `scipy.optimize.lsq_linear(..., method='bvls')`, and nudges any solution on an open boundary just inside via `interval.nearest_contained_value`.

**Contract (Docstring):** The point of the box nearest to the mean in the distribution's own metric
minimises :math:`\lVert W (x - \mu) \rVert^2` over the box, where
:math:`W^T W` is the inverse of the covariance. That is a bounded linear least
squares problem, which `scipy.optimize.lsq_linear` solves exactly.

**Parameters:**
- `precision`: `npt.NDArray` — The untruncated distribution's precision matrix.

**Returns:** `npt.NDArray` — Where the density is greatest within the box, moved just inside an interval that excludes its own end.

**Implementation Details:**
- Key calls: `np.array`, `interval.nearest_contained_value`, `float`, `zip`, `lsq_linear`, `np.linalg.cholesky`, `self.interval_of`, `self.box_contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:237 (TruncatedMultivariateGaussianDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:491 (TruncatedMultivariateGaussianDistribution.sample)`

#### `TruncatedMultivariateGaussianDistribution.log_truncated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L282-L307`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L282-L307) (26 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation:** Further restricts a `TruncatedMultivariateGaussianDistribution` to a box `event`, returning a `LogTruncation[Self]`. It fills missing variables, validates that `event.is_box()` (raising `EventIsNotABoxError` otherwise), intersects the new box with `self.box`, evaluates the surviving probability under the current truncated density, returns `LogTruncation.impossible()` if zero, and otherwise replaces `box=surviving` paired with `math.log(probability)`.

**Contract (Docstring):** Rule out more of the space.

**Parameters:**
- `event`: `Event` — What is still to be considered possible.
- `singleton_allowed`: `bool` = `False` — Ignored, since every single point has probability zero.

**Returns:** `LogTruncation[Self]` — The further confined distribution and the log-probability of the event under this one, or nothing at all if nothing is left.

**Implementation Details:**
- Key calls: `LogTruncation`, `dataclasses.replace`, `math.log`, `LogTruncation.impossible`, `self.probability_of_simple_event`, `box.intersection_with`, `event.is_box`, `EventIsNotABoxError`, `event.fill_missing_variables`, `set`
- Raises: `EventIsNotABoxError` (If the event is not one simple interval per variable.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:328 (TruncatedMultivariateGaussianDistribution.log_conditional)`

#### `TruncatedMultivariateGaussianDistribution.log_conditional`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L309-L348`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L309-L348) (40 LOC)

```python
def log_conditional(self, point: dict[Variable, Any]) -> LogConditioning[Self]
```

**Explanation:** Point-conditions a subset of variables in `point` on a `TruncatedMultivariateGaussianDistribution`, returning the box-truncated conditional multivariate Gaussian over remaining free variables and the conditional log-density of `point`. It first conditions `self.untruncated` via `log_conditional`, slices `self.box` onto the free variables and confines the resulting Gaussian via `log_truncated`, verifies that every value in `point` falls inside `self.box`, and adjusts the log-likelihood by subtracting `math.log(self.normalizing_constant)` (returning `LogConditioning.impossible()` if outside the box or zero mass).

**Contract (Docstring):** Fix some of the variables at the values given and answer with the distribution
over the rest, which is the Gaussian conditional confined to the slice the box
makes at those values.

**Parameters:**
- `point`: `dict[Variable, Any]` — What each fixed variable is known to be.

**Returns:** `LogConditioning[Self]` — That distribution and the log-likelihood of the values given, or nothing at all if the box rules them out.

**Implementation Details:**
- Key calls: `LogConditioning`, `dataclasses.replace`, `LogConditioning.impossible`, `math.log`, `all`, `self.box[variable].contains`, `point.items`, `conditioning.distribution.log_truncated`, `SimpleEvent.from_data({variable: self.box[variable] for variable in free}).as_composite_set`, `SimpleEvent.from_data` (+1 more)
- Raises: `ProbabilisticCircuitRequiredError` (If every variable is fixed, which leaves a product of Dirac impulses.); `VariableNotInDistributionError` (If a fixed variable is not one of this distribution's.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1018 (TestTruncation.test_the_burn_in_period_length_carries_over_to_a_conditional)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1154 (TestConditioningATruncatedDistribution.test_the_density_returned_is_what_splits_the_joint_into_the_two_halves)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1165 (TestConditioningATruncatedDistribution.test_a_value_the_box_rules_out_leaves_nothing)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1175 (TestConditioningATruncatedDistribution.test_fixing_every_variable_needs_a_circuit)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1376 (TestMomentsOfATruncatedDistribution.test_the_way_to_integrate_survives_what_the_distribution_becomes)`

#### `TruncatedMultivariateGaussianDistribution.marginal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L352-L367`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L352-L367) (16 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`):** Calculate the marginal distribution of a set of variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to keep.

**Returns:** `Self | None` — A copy of this distribution if all of its variables are kept, or nothing if none of them is.

**Implementation Details:**
- Key calls: `copy.deepcopy`, `len`, `NoClosedFormError`, `type`, `sum`, `set`
- Raises: `NoClosedFormError` (If only some of its variables are kept. Integrating a variable out of a correlated Gaussian confined to a box does not leave a Gaussian confined to a box.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:403 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:420 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:602 (TestMarginal.test_a_marginal_keeps_the_mean_and_covariance_of_what_it_kept)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:608 (TestMarginal.test_a_marginal_over_none_of_its_variables_is_nothing)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:613 (TestMarginal.test_a_marginal_is_laid_out_in_the_distribution_s_own_order)` (+3 more)

#### `TruncatedMultivariateGaussianDistribution.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L369-L397`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L369-L397) (29 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation:** Computes arbitrary univariate centered moments $E[(X_i - c_i)^n]$ for each variable requested in `order` about `center`. After verifying every requested order is a non-negative integer (raising `InvalidMomentOrderError` otherwise), it obtains raw moments $E[X_i^0] \dots E[X_i^n]$ via `moments_about_zero_of` and applies the binomial expansion $\sum_{k=0}^n \binom{n}{k} (-c_i)^{n-k} E[X_i^k]$ to populate the returned `VariableMap`.

**Contract (Docstring):** Every moment asked for here is of one variable on its own, and is answered by
integrating the density of that variable numerically.

**Parameters:**
- `order`: `OrderType` — The order of the moment of each variable to answer for.
- `center`: `CenterType` — What to take each of those moments about.

**Returns:** `MomentType` — The moment of each variable asked for.

**Implementation Details:**
- Key calls: `int`, `InvalidMomentOrderError`, `self.moments_about_zero_of`, `self.untruncated.index_of`, `float`, `sum`, `math.comb`, `range`, `VariableMap`
- Raises: `InvalidMomentOrderError` (If an order is not a whole number or is negative.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:468 (MultivariateGaussianDistribution.moment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/truncated_multivariate_gaussian_layer.py:299 (TruncatedMultivariateGaussianLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:641 (TestMoments.test_a_higher_moment_matches_the_variable_s_own_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:640 (TestMoments.test_a_higher_moment_matches_the_variable_s_own_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1315 (TestMomentsOfATruncatedDistribution.test_a_second_moment_about_a_center_follows_from_the_mean_and_variance)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1331 (TestMomentsOfATruncatedDistribution.test_a_higher_moment_matches_the_truncated_normal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1334 (TestMomentsOfATruncatedDistribution.test_a_higher_moment_matches_the_truncated_normal)` (+1 more)

#### `TruncatedMultivariateGaussianDistribution.moments_about_zero_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L399-L429`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L399-L429) (31 LOC)

```python
def moments_about_zero_of(self, index: int, highest_order: int) -> npt.NDArray
```

**Explanation:** Numerically integrates raw moments $E[X_i^0] \dots E[X_i^k]$ for variable `index` using Cartinhour's (1990) factorization of the truncated marginal density. It bounds the integration window to within `deviations_integrated_over` standard deviations clipped by the variable's interval, generates Gauss-Legendre `QuadraturePoints` via `self.moment_integration.points_between`, weights `norm.pdf` by `probability_of_the_other_variables_given`, and normalizes the weighted power sums by the integrated total density.

**Contract (Docstring):** The density of one variable on its own is its Gaussian density times the
probability that the other variables stay inside the box given its value
(Cartinhour, 1990). It is integrated over the interval of the variable as
`moment_integration` says.

**Parameters:**
- `index`: `int` — The index of a variable.
- `highest_order`: `int` — The highest order to answer.

**Returns:** `npt.NDArray` — The moments of that variable about zero, the entry at `k` being the moment of order `k`.

**Implementation Details:**
- Key calls: `np.array`, `np.sum`, `range`, `norm.pdf`, `self.probability_of_the_other_variables_given`, `self.moment_integration.points_between`, `max`, `min`, `math.sqrt`, `self.untruncated.covariance.between` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:385 (TruncatedMultivariateGaussianDistribution.moment)`

#### `TruncatedMultivariateGaussianDistribution.probability_of_the_other_variables_given`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L431-L464`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L431-L464) (34 LOC)

```python
def probability_of_the_other_variables_given(self, index: int, values: npt.NDArray) -> npt.NDArray
```

**Explanation:** Computes, for each candidate value in `values` of variable `index`, the untruncated conditional probability that all remaining variables stay inside their box intervals. It computes conditional means and Schur-complement conditional covariance for `others`, evaluates the exact 1D Gaussian interval mass with `scipy.special.ndtr` when one other variable exists (or `multivariate_normal.cdf` clipped to `[0, 1]` for higher dimensions), and returns an array of ones if the distribution is univariate.

**Parameters:**
- `index`: `int` — The index of a variable.
- `values`: `npt.NDArray` — Values of that variable.

**Returns:** `npt.NDArray` — For each value, how probable it is under the untruncated Gaussian that every other variable is inside its interval given that the variable takes the value.

**Implementation Details:**
- Key calls: `np.clip`, `np.atleast_1d`, `multivariate_normal(mean=np.zeros(len(others)), cov=conditional_covariance).cdf`, `multivariate_normal`, `np.zeros`, `len`, `math.sqrt`, `ndtr`, `np.ix_`, `np.outer` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:422 (TruncatedMultivariateGaussianDistribution.moments_about_zero_of)`

#### `TruncatedMultivariateGaussianDistribution.sample`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:L468-L509`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py#L468-L509) (42 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation:** Draws `amount` approximate independent samples inside `self.box` using parallel-chain Gibbs sampling initialized at the exact constrained mode `_most_likely_point(precision)`. Across `self.burn_in_period_length` sweeps it iterates over every coordinate, computes the full conditional normal mean from the precision matrix row and standard deviation `1 / sqrt(precision[i, i])`, and resamples coordinate `i` from `scipy.stats.truncnorm.rvs` confined to `[lower[i], upper[i]]`.

**Contract (Docstring):** Draw by Gibbs sampling: every sweep draws each variable from
`scipy.stats.truncnorm`, the Gaussian of that variable given the current
values of the others, confined to the variable's interval. Each sample ends a
chain of its own that starts at the mode, so the samples are independent of each
other.

> **Note:**
    The samples follow this distribution only approximately, closer the more
    sweeps each chain makes. Variables that do not co-vary do not depend on each
    other, so for them the first sweep is already exact.

**Parameters:**
- `amount`: `int` — How many samples to draw.

**Returns:** `npt.NDArray` — That many samples, all of them inside the box.

**Implementation Details:**
- Key calls: `range`, `len`, `truncnorm.rvs`, `np.tile`, `self._most_likely_point`, `np.sqrt`, `np.diag`, `np.array`, `self.interval_of`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:704 (TestSampling.test_every_sample_carries_one_number_per_variable)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:707 (TestSampling.test_samples_of_one_variable_are_still_a_column)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:711 (TestSampling.test_samples_fall_where_the_distribution_says_they_should)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1027 (TestTruncation.test_every_sample_falls_inside_the_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1051 (TestTruncation.test_samples_of_correlated_variables_follow_the_truncated_distribution)` (+2 more)
