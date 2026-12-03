[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.distributions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py) (809 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 7 classes, 0 top-level functions, 74 total functions/methods (71 active, 1 test-only, 2 unreferenced)

## Overview

Defines the univariate distribution hierarchy rooted at `UnivariateDistribution` (subclass of `ProbabilisticModel`): `ContinuousDistribution`, `ContinuousDistributionWithConstrainedSupport`, `DiscreteDistribution`, `SymbolicDistribution`, `IntegerDistribution`, and `DiracDeltaDistribution`. Implements log-likelihood, CDF, interval/composite-set conditioning, sampling, moments, Plotly visualization, and JSON serialization shared by all univariate leaves in probabilistic circuits.

> **Module docstring:** Univariate distributions: continuous, discrete, symbolic, integer and Dirac delta
distributions.

## Contents

- **Classes:** [`UnivariateDistribution`](#class-univariatedistribution) (8 methods), [`ContinuousDistribution`](#class-continuousdistribution) (7 methods), [`ContinuousDistributionWithConstrainedSupport`](#class-continuousdistributionwithconstrainedsupport) (10 methods), [`DiscreteDistribution`](#class-discretedistribution) (12 methods), [`SymbolicDistribution`](#class-symbolicdistribution) (9 methods), [`IntegerDistribution`](#class-integerdistribution) (13 methods), [`DiracDeltaDistribution`](#class-diracdeltadistribution) (15 methods)

## Classes

### Class `UnivariateDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L61-L121`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L61-L121) | **Bases:** `ProbabilisticModel`, `DataclassDeepcopyMixin` | **Decorators:** `@dataclass` | **Class references:** 14 prod, 4 test

Abstract Base class for Univariate distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* |  |

#### `UnivariateDistribution.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L69-L70`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L69-L70) (2 LOC)

```python
@property
def variables(self) -> tuple[Variable, ...]
```

**Explanation:** Property implementing `ProbabilisticModel.variables` for all univariate distributions by returning a single-element tuple `(self.variable,)`. Provides uniform scope access across univariate and multivariate models.

**Returns:** `tuple[Variable, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 73, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:212 (Root.variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:115 (UnivariateDistribution.composite_set_from_event)`

#### `UnivariateDistribution.support`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L73-L76`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L73-L76) (4 LOC)

```python
@property
def support(self) -> Event
```

**Explanation:** Read-only property returning `SimpleEvent.from_data({self.variable: self.univariate_support}).as_composite_set()`.

**Returns:** `Event` — The support of the model.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data({self.variable: self.univariate_support}).as_composite_set`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.support`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2293 (ShallowProbabilisticCircuit.cells_of_constant_density)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:250 (UnivariateInputLayer.support_of_nodes)`

#### `UnivariateDistribution.univariate_support`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L80-L84`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L80-L84) (5 LOC)

```python
@property
@abstractmethod
def univariate_support(self) -> AbstractCompositeSet
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `AbstractCompositeSet` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.univariate_support`, `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.univariate_support`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.univariate_support`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:75 (UnivariateDistribution.support)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:207 (test_integer_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:258 (test_symbolic_support)`

#### `UnivariateDistribution.log_mode`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L86-L93`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L86-L93) (8 LOC)

```python
def log_mode(self) -> LogMode
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`):** Calculate the mode of the model.

Check the documentation of `mode` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `LogMode` — The mode and its log-likelihood.

**Implementation Details:**
- Key calls: `LogMode`, `SimpleEvent.from_data({self.variable: univariate_mode.assignment}).as_composite_set`, `SimpleEvent.from_data`, `self.univariate_log_mode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_mode`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1399 (ProbabilisticCircuit.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:259 (UnivariateInputLayer.log_mode_of_nodes)`

#### `UnivariateDistribution.univariate_log_mode`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L96-L100`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L96-L100) (5 LOC)

```python
@abstractmethod
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `UnivariateLogMode` — The most likely values of the variable and their log-likelihood.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.univariate_log_mode`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.univariate_log_mode`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.univariate_log_mode`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.univariate_log_mode`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.univariate_log_mode`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:87 (UnivariateDistribution.log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:376 (test_dirac_delta_mode)`

#### `UnivariateDistribution.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L102-L106`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L102-L106) (5 LOC)

```python
def marginal(self, variables: Iterable[Variable]) -> Self | None
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`):** Calculate the marginal distribution of a set of variables.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to calculate the marginal distribution on.

**Returns:** `Self | None` — The marginal distribution over the variables.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.marginal`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1549 (ProbabilisticCircuit.restrict_to_variables_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1777 (ProbabilisticCircuit._mixtures_of_unit_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:959 (LayeredProbabilisticCircuit._mixtures_of_layer_over)`

#### `UnivariateDistribution.composite_set_from_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L108-L117`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L108-L117) (10 LOC)

```python
def composite_set_from_event(self, event: Event) -> AbstractCompositeSet
```

**Explanation:** Extract the composite set from the event that is relevant for this distribution.

**Parameters:**
- `event`: `Event` — The event

**Returns:** `AbstractCompositeSet` — The composite set

**Implementation Details:**
- Key calls: `event.marginal`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:159 (ContinuousDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:421 (DiscreteDistribution.log_truncated)`

#### `UnivariateDistribution.abbreviated_symbol`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L120-L121`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L120-L121) (2 LOC)

```python
@property
def abbreviated_symbol(self) -> str
```

**Explanation:** Property returning the default short mathematical notation symbol `'P'` for a univariate distribution (overridden by subclasses such as `'N'` for Gaussian and `'δ'` for Dirac delta). Currently unreferenced in production code.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.abbreviated_symbol`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.abbreviated_symbol`

### Class `ContinuousDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L125-L223`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L125-L223) | **Bases:** `UnivariateDistribution` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 10 prod, 0 test

Abstract base class for continuous distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Continuous` | `field(kw_only=True)` |  |

#### `ContinuousDistribution.univariate_support`

- **Kind:** `abstract_property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L134-L135`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L134-L135) (2 LOC)

```python
@property
@abstractmethod
def univariate_support(self) -> Interval
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Interval` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support`
- Overridden by: `krrood.probabilistic_models.distributions.distributions.ContinuousDistributionWithConstrainedSupport.univariate_support`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.univariate_support`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.univariate_support`

#### `ContinuousDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L137-L144`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L137-L144) (8 LOC)

```python
def cumulative_distribution_function(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Calculate the cumulative distribution function at x.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — The cumulative distribution function at x

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.cumulative_distribution_function`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:149 (ContinuousDistribution.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:150 (ContinuousDistribution.probability_of_simple_event)`

#### `ContinuousDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L146-L151`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L146-L151) (6 LOC)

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
- Key calls: `(upper_bound_cdf - lower_bound_cdf).sum`, `self.cumulative_distribution_function`, `interval_as_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.probability_of_simple_event`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.probability_of_simple_event`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1389 (ProbabilisticCircuit.probability_of_simple_event)`

#### `ContinuousDistribution.log_truncated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L153-L166`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L153-L166) (14 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[ContinuousDistribution]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`):** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[ContinuousDistribution]` — The truncated distribution and the log-probability of the event.

**Implementation Details:**
- Key calls: `len`, `self.log_conditional_from_simple_interval`, `UndefinedOperationError`, `self.composite_set_from_event`, `event.is_empty`, `LogTruncation.impossible`
- Raises: `UndefinedOperationError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.log_truncated`

#### `ContinuousDistribution.log_conditional`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L168-L184`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L168-L184) (17 LOC)

```python
def log_conditional(self, point: dict[Variable, Any]) -> LogConditioning[DiracDeltaDistribution]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`):** Calculate the conditioned distribution P(*| point) and the probability of the
event. Check the documentation of `conditional` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `dict[Variable, Any]` — A partial point to calculate the conditioned distribution on.

**Returns:** `LogConditioning[DiracDeltaDistribution]` — The conditioned distribution and the log-likelihood of the point.

**Implementation Details:**
- Key calls: `LogConditioning`, `DiracDeltaDistribution`, `np.exp`, `LogConditioning.impossible`, `self.log_likelihood`, `np.array`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`

#### `ContinuousDistribution.log_conditional_from_simple_interval`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L186-L211`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L186-L211) (26 LOC)

```python
def log_conditional_from_simple_interval(self, interval: SimpleInterval, singleton_allowed: bool=False) -> LogTruncation[ContinuousDistribution]
```

**Explanation:** Computes the truncated distribution and log-probability of a `ContinuousDistribution` restricted to a `SimpleInterval`. When `singleton_allowed` is `True` and `interval.is_singleton()`, it evaluates the point log-density via `self.log_likelihood` and returns either `LogTruncation.impossible()` (if `-inf`) or a `DiracDeltaDistribution` at `interval.lower` weighted by that log-density; otherwise it delegates to `log_conditional_from_simple_interval_if_not_singleton`.

**Contract (Docstring):** Calculate the truncated distribution given a simple interval.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval
- `singleton_allowed`: `bool` = `False` — Whether the simple interval is allowed to be a singleton.

**Returns:** `LogTruncation[ContinuousDistribution]` — The truncated distribution and the log-probability of the interval.

**Implementation Details:**
- Key calls: `interval.is_singleton`, `self.log_likelihood`, `np.array`, `LogTruncation.impossible`, `LogTruncation`, `DiracDeltaDistribution`, `self.log_conditional_from_simple_interval_if_not_singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:162 (ContinuousDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2403 (UnivariateContinuousLeaf.univariate_log_truncated_of_simple_event_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2410 (UnivariateContinuousLeaf.univariate_log_truncated_of_simple_event_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:461 (test_uniform_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:488 (test_a_singleton_turns_every_uniform_node_into_a_dirac_delta)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:681 (test_gaussian_layer_agrees_with_the_scalar_truncation)`

#### `ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L214-L223`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L214-L223) (10 LOC)

```python
@abstractmethod
def log_conditional_from_simple_interval_if_not_singleton(self, interval: SimpleInterval) -> LogTruncation[ContinuousDistribution]
```

**Explanation:** Calculate the truncated distribution given a simple interval that is not a
singleton.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval

**Returns:** `LogTruncation[ContinuousDistribution]` — The truncated distribution and the log-probability of the interval.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.log_conditional_from_simple_interval_if_not_singleton`, `krrood.probabilistic_models.distributions.distributions.DiracDeltaDistribution.log_conditional_from_simple_interval_if_not_singleton`, `krrood.probabilistic_models.distributions.gaussian.GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton`, `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.log_conditional_from_simple_interval_if_not_singleton`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:211 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:275 (TruncatedGaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`

### Class `ContinuousDistributionWithConstrainedSupport`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L227-L326`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L227-L326) | **Bases:** `ContinuousDistribution` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

Abstract base class for continuous distributions with constrained support.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interval` | `SimpleInterval` | *(required)* | The interval of the distribution. |

#### `ContinuousDistributionWithConstrainedSupport.lower`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L238-L239`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L238-L239) (2 LOC)

```python
@property
def lower(self) -> float
```

**Explanation:** Property exposing the lower endpoint `self.interval.lower` of a continuous distribution's bounded support interval. Used throughout `UniformDistribution` and `TruncatedGaussianDistribution` density, CDF, and moment calculations.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:204 (TruncatedGaussianDistribution.standardized_bounds)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:226 (TruncatedGaussianDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:225 (TruncatedGaussianDistribution.univariate_log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:283 (test_truncated_variance_is_precise_far_in_the_tail)`

#### `ContinuousDistributionWithConstrainedSupport.upper`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L242-L243`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L242-L243) (2 LOC)

```python
@property
def upper(self) -> float
```

**Explanation:** Property exposing the upper endpoint `self.interval.upper` of a continuous distribution's bounded support interval. Used alongside `lower` to compute interval width, CDF clamping, and integration limits.

**Returns:** `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:205 (TruncatedGaussianDistribution.standardized_bounds)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:230 (TruncatedGaussianDistribution.univariate_log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:283 (test_truncated_variance_is_precise_far_in_the_tail)`

#### `ContinuousDistributionWithConstrainedSupport.univariate_support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L246-L247`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L246-L247) (2 LOC)

```python
@property
def univariate_support(self) -> Interval
```

**Explanation:** Read-only property returning `self.interval.as_composite_set()`.

**Returns:** `Interval` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Key calls: `self.interval.as_composite_set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support`

#### `ContinuousDistributionWithConstrainedSupport.left_included_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L249-L260`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L249-L260) (12 LOC)

```python
def left_included_condition(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Check if x is included in the left bound of the interval.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — A boolean array

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:282 (ContinuousDistributionWithConstrainedSupport.included_condition)`

#### `ContinuousDistributionWithConstrainedSupport.right_included_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L262-L273`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L262-L273) (12 LOC)

```python
def right_included_condition(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Check if x is included in the right bound of the interval.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — A boolean array

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:282 (ContinuousDistributionWithConstrainedSupport.included_condition)`

#### `ContinuousDistributionWithConstrainedSupport.included_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L275-L282`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L275-L282) (8 LOC)

```python
def included_condition(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Check if x is included in interval.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — A boolean array

**Implementation Details:**
- Key calls: `self.left_included_condition`, `self.right_included_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:286 (ContinuousDistributionWithConstrainedSupport.log_likelihood)`

#### `ContinuousDistributionWithConstrainedSupport.log_likelihood`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L284-L291`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L284-L291) (8 LOC)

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
- Key calls: `self.log_likelihood_without_bounds_check`, `events[include_condition].reshape`, `self.included_condition`, `np.full`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`

#### `ContinuousDistributionWithConstrainedSupport.log_likelihood_without_bounds_check`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L294-L302`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L294-L302) (9 LOC)

```python
@abstractmethod
def log_likelihood_without_bounds_check(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Evaluate the logarithmic likelihood function at `x` without checking the
inclusion into the interval.

**Parameters:**
- `x`: `npt.NDArray` — x where p(x) > 0

**Returns:** `npt.NDArray` — log(p(x))

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.log_likelihood_without_bounds_check`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:288 (ContinuousDistributionWithConstrainedSupport.log_likelihood)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:176 (test_truncated_mode_likelihood)`

#### `ContinuousDistributionWithConstrainedSupport.apply_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L304-L314`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L304-L314) (11 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, float]) -> None
```

**Explanation:** Moves the `interval` by the translation of the variable.

**Parameters:**
- `translation`: `dict[Variable, float]` — The variable value pairs to translate the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.interval`
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.apply_translation`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:293 (TruncatedGaussianDistribution.apply_translation)`

#### `ContinuousDistributionWithConstrainedSupport.apply_scaling`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L316-L326`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L316-L326) (11 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, float]) -> None
```

**Explanation:** Multiplies the bounds of the `interval` by the scaling of the variable.

**Parameters:**
- `scaling`: `dict[Variable, float]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.interval`
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Overridden by: `krrood.probabilistic_models.distributions.gaussian.TruncatedGaussianDistribution.apply_scaling`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:301 (TruncatedGaussianDistribution.apply_scaling)`

### Class `DiscreteDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L330-L466`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L330-L466) | **Bases:** `UnivariateDistribution` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 17 prod, 0 test

Abstract base class for univariate discrete distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Symbolic \| Integer` | `field(kw_only=True)` |  |
| `probabilities` | `MissingDict` | `field(kw_only=True, default_factory=lambda: MissingDict(float))` | A dict that maps from integers (hash(symbol) for symbols) to probabilities. |

#### `DiscreteDistribution.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L344-L346`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L344-L346) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook ensuring `self.probabilities` is always wrapped in a `MissingDict(float, ...)` so lookups for unsupported discrete outcomes safely default to `0.0` instead of raising `KeyError`.

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `isinstance`, `MissingDict`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.__post_init__`

#### `DiscreteDistribution.key_in_probabilities`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L349-L354`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L349-L354) (6 LOC)

```python
@abstractmethod
def key_in_probabilities(self, *, value: Any) -> int
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `value`: `Any` — A value of the variable.

**Returns:** `int` — The key of the value in `probabilities`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.key_in_probabilities`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.key_in_probabilities`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:358 (DiscreteDistribution.log_likelihood)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:379 (DiscreteDistribution.fit)`

#### `DiscreteDistribution.log_likelihood`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L356-L363`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L356-L363) (8 LOC)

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
- Key calls: `self.probabilities.items`, `np.log`, `np.full`, `len`, `np.array`, `self.key_in_probabilities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:940 (SumUnit.subcircuit_index_of_samples)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1350 (ProbabilisticCircuit.log_likelihood)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:301 (test_symbolic_likelihood_survives_a_category_whose_hash_exceeds_the_modulus)`

#### `DiscreteDistribution.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L365-L381`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L365-L381) (17 LOC)

```python
def fit(self, *, data: npt.NDArray) -> Self
```

**Explanation:** Fit the distribution to the data.

The probabilities are set equal to the frequencies in the data. The data
contains the indices of the domain elements (if symbolic) or the values (if
integer).

**Parameters:**
- `data`: `npt.NDArray` — The data.

**Returns:** `Self` — The fitted distribution

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `zip`, `self.key_in_probabilities`, `len`, `MissingDict`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.fit`, `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.fit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:118 (StepMixModel.fit)`

#### `DiscreteDistribution.probabilities_for_plotting`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L384-L388`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L384-L388) (5 LOC)

```python
@abstractmethod
def probabilities_for_plotting(self) -> dict[int | str, float]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `dict[int | str, float]` — The probabilities as dict that can be plotted.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.probabilities_for_plotting`, `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.probabilities_for_plotting`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:394 (DiscreteDistribution.plot)`

#### `DiscreteDistribution.plot`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L390-L407`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L390-L407) (18 LOC)

```python
def plot(self, **kwargs) -> list[go.Bar]
```

**Explanation:** Plot the distribution.

**Parameters:**
- `**kwargs`

**Returns:** `list[go.Bar]` — The traces.

**Implementation Details:**
- Key calls: `traces.append`, `go.Bar`, `len`, `probabilities.items`, `list`, `non_mode_trace.keys`, `non_mode_trace.values`, `max`, `probabilities.values`, `self.probabilities_for_plotting`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot`
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.plot`

#### `DiscreteDistribution.normalize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L409-L415`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L409-L415) (7 LOC)

```python
def normalize(self)
```

**Explanation:** Normalize the distribution.

**Implementation Details:**
- Key calls: `sum`, `self.probabilities.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:421 (ExpectationMaximization._fit_discrete)`

#### `DiscreteDistribution.log_truncated`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L417-L422`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L417-L422) (6 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[Self]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`):** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[Self]` — The truncated distribution and the log-probability of the event.

**Implementation Details:**
- Key calls: `self.log_conditional_of_composite_set`, `self.composite_set_from_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`
- Overridden by: `krrood.probabilistic_models.distributions.distributions.IntegerDistribution.log_truncated`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:425 (DiscreteDistribution.log_conditional)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:588 (IntegerDistribution.log_truncated)`

#### `DiscreteDistribution.log_conditional`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L424-L430`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L424-L430) (7 LOC)

```python
def log_conditional(self, point: dict[Variable, Any]) -> LogConditioning[Self]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`):** Calculate the conditioned distribution P(*| point) and the probability of the
event. Check the documentation of `conditional` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `dict[Variable, Any]` — A partial point to calculate the conditioned distribution on.

**Returns:** `LogConditioning[Self]` — The conditioned distribution and the log-likelihood of the point.

**Implementation Details:**
- Key calls: `LogConditioning`, `self.log_truncated`, `SimpleEvent.from_data({self.variable: point[self.variable]}).as_composite_set`, `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_conditional`

#### `DiscreteDistribution.log_conditional_of_composite_set`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L432-L454`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L432-L454) (23 LOC)

```python
def log_conditional_of_composite_set(self, *, event: AbstractCompositeSet) -> LogTruncation[Self]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `event`: `AbstractCompositeSet` — The values to keep.

**Returns:** `LogTruncation[Self]` — The distribution restricted to the values of the event and renormalized, and the log-probability of the event; impossible where the event has none.

**Implementation Details:**
- Key calls: `LogTruncation`, `np.log`, `result.normalize`, `self.__class__`, `LogTruncation.impossible`, `sum`, `new_probabilities.values`, `self.probabilities.items`, `MissingDict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.log_conditional_of_composite_set`, `krrood.probabilistic_models.distributions.distributions.SymbolicDistribution.log_conditional_of_composite_set`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:422 (DiscreteDistribution.log_truncated)`

#### `DiscreteDistribution.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L456-L457`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L456-L457) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns the concise string representation `P(<variable_name>)` for discrete distributions (`SymbolicDistribution`, `IntegerDistribution`, and subclasses).

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DiscreteDistribution.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L459-L466`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L459-L466) (8 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Implementation Details:**
- Key calls: `np.random.choice`, `np.array`, `self.probabilities.values`, `list`, `self.probabilities.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1848 (ProbabilisticCircuit.sample)`

### Class `SymbolicDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L470-L569`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L470-L569) | **Bases:** `DiscreteDistribution` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 28 prod, 50 test

Class for symbolic (categorical) distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Symbolic` | `field(kw_only=True)` |  |

#### `SymbolicDistribution.key_in_probabilities`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L477-L478`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L477-L478) (2 LOC)

```python
def key_in_probabilities(self, *, value: Any) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value of the variable.

**Returns:** `int` — The key of the value in `probabilities`.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.key_in_probabilities) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.key_in_probabilities`

#### `SymbolicDistribution.univariate_log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L480-L490`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L480-L490) (11 LOC)

```python
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Implementation defined in source.

**Returns:** `UnivariateLogMode` — The most likely values of the variable and their log-likelihood.

**Implementation Details:**
- Key calls: `UnivariateLogMode`, `np.log`, `self.variable.make_value`, `self.probabilities.items`, `max`, `self.probabilities.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:376 (test_dirac_delta_mode)`

#### `SymbolicDistribution.log_conditional_of_composite_set`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L492-L512`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L492-L512) (21 LOC)

```python
def log_conditional_of_composite_set(self, *, event: AbstractCompositeSet) -> LogTruncation[Self]
```

**Explanation:** Like `DiscreteDistribution.log_conditional_of_composite_set`, reading the
event as a set of domain elements.

**Parameters:**
- `event`: `AbstractCompositeSet` — The values to keep.

**Returns:** `LogTruncation[Self]` — The distribution restricted to the values of the event and renormalized, and the log-probability of the event; impossible where the event has none.

**Implementation Details:**
- Key calls: `LogTruncation`, `np.log`, `result.normalize`, `self.__class__`, `LogTruncation.impossible`, `sum`, `new_probabilities.values`, `hash`, `MissingDict`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_conditional_of_composite_set) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_conditional_of_composite_set`

#### `SymbolicDistribution.probabilities_for_plotting`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L514-L518`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L514-L518) (5 LOC)

```python
def probabilities_for_plotting(self) -> dict[int | str, float]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[int | str, float]` — The probabilities as dict that can be plotted.

**Implementation Details:**
- Key calls: `str`, `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.probabilities_for_plotting) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.probabilities_for_plotting`

#### `SymbolicDistribution.univariate_support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L521-L527`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L521-L527) (7 LOC)

```python
@property
def univariate_support(self) -> Set
```

**Explanation:** Read-only property returning `self.variable.make_value(value=[hash_map[key] for key, value in self.probabilities.items() if value > 0])`.

**Returns:** `Set` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Key calls: `self.variable.make_value`, `self.probabilities.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:207 (test_integer_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:258 (test_symbolic_support)`, `test/krrood_probabilistic_models_test/test_rx/test_distribution.py:52 (test_truncation_to_an_interval)`

#### `SymbolicDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L529-L532`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L529-L532) (4 LOC)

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
- Key calls: `sum`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1389 (ProbabilisticCircuit.probability_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:564 (test_probability_of_a_simple_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:590 (test_probability_of_a_mixed_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1043 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1041 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1410 (test_probability_of_an_event_of_a_sparse_symbolic_circuit_agrees_with_rustworkx)`

#### `SymbolicDistribution.representation`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L535-L536`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L535-L536) (2 LOC)

```python
@property
def representation(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`):** The symbol used to represent this distribution.

Read-only property returning `f'Nominal({self.variable.name})'`.

**Returns:** Returns `f'Nominal({self.variable.name})'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`

#### `SymbolicDistribution.fit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L538-L553`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L538-L553) (16 LOC)

```python
def fit(self, *, data: npt.NDArray) -> Self
```

**Explanation:** Like `DiscreteDistribution.fit`, but the data holds the domain elements
themselves.

**Parameters:**
- `data`: `npt.NDArray` — The data.

**Returns:** `Self` — The fitted distribution

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `zip`, `hash`, `len`, `MissingDict`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 11)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.fit`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/gaussian_mixture/step_mix_model.py:118 (StepMixModel.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:179 (test_integer_fit)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:202 (test_integer_fit_of_minus_one)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:203 (test_fit_without_an_improving_split_is_one_leaf)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:211 (test_fit_has_at_most_one_leaf_per_minimal_number_of_samples)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:290 (test_serialization_round_trip)` (+6 more)

#### `SymbolicDistribution.fit_from_indices`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L555-L569`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L555-L569) (15 LOC)

```python
def fit_from_indices(self, data: npt.NDArray) -> Self
```

**Explanation:** Fit the distribution to the data, where the data contains the indices of the
domain elements.

**Parameters:**
- `data`: `npt.NDArray` — The data.

**Returns:** `Self` — The fitted distribution

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `zip`, `hash`, `len`, `MissingDict`, `np.unique`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:265 (test_symbolic_fit)`

### Class `IntegerDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L573-L669`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L573-L669) | **Bases:** `ContinuousDistribution`, `DiscreteDistribution` | **Decorators:** `@dataclass` | **Class references:** 21 prod, 40 test

Abstract base class for integer distributions.

Integer distributions also implement the methods of continuous distributions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Integer` | `field(kw_only=True)` |  |

#### `IntegerDistribution.key_in_probabilities`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L582-L583`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L582-L583) (2 LOC)

```python
def key_in_probabilities(self, *, value: Any) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value of the variable.

**Returns:** `int` — The key of the value in `probabilities`.

**Implementation Details:**
- Key calls: `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.key_in_probabilities) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.key_in_probabilities`

#### `IntegerDistribution.log_truncated`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L585-L588`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L585-L588) (4 LOC)

```python
def log_truncated(self, event: Event, singleton_allowed: bool=False) -> LogTruncation[DiscreteDistribution]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`):** Calculate the truncated distribution P(*| event) and the probability of the
event.

Check the documentation of `truncated` for more information.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `Event` — The event to condition on.
- `singleton_allowed`: `bool` = `False` — If True, allow singletons in the event.

**Returns:** `LogTruncation[DiscreteDistribution]` — The truncated distribution and the log-probability of the event.

**Implementation Details:**
- Key calls: `DiscreteDistribution.log_truncated`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated, krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_truncated) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_truncated`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_truncated`, `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.log_truncated`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:329 (test_truncation_of_mixed_leaves_reports_the_probability_of_the_event)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:338 (test_truncation_of_mixed_leaves_places_all_mass_inside_the_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:550 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:581 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:640 (test_discrete_layer_agrees_with_the_scalar_truncation)` (+1 more)

#### `IntegerDistribution.univariate_log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L590-L596`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L590-L596) (7 LOC)

```python
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Implementation defined in source.

**Returns:** `UnivariateLogMode` — The most likely values of the variable and their log-likelihood.

**Implementation Details:**
- Key calls: `UnivariateLogMode`, `np.log`, `self.probabilities.items`, `singleton`, `Interval`, `max`, `self.probabilities.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:376 (test_dirac_delta_mode)`

#### `IntegerDistribution.probabilities_for_plotting`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L598-L599`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L598-L599) (2 LOC)

```python
def probabilities_for_plotting(self) -> dict[int | str, float]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[int | str, float]` — The probabilities as dict that can be plotted.

**Implementation Details:**
- Key calls: `self.probabilities.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.probabilities_for_plotting) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.probabilities_for_plotting`

#### `IntegerDistribution.log_conditional_from_simple_interval_if_not_singleton`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L601-L604`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L601-L604) (4 LOC)

```python
def log_conditional_from_simple_interval_if_not_singleton(self, interval: SimpleInterval) -> LogTruncation[ContinuousDistribution]
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`):** Calculate the truncated distribution given a simple interval that is not a
singleton.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval

**Returns:** `LogTruncation[ContinuousDistribution]` — The truncated distribution and the log-probability of the interval.

**Implementation Details:**
- Key calls: `UndefinedOperationError`
- Raises: `UndefinedOperationError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`

#### `IntegerDistribution.univariate_support`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L607-L612`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L607-L612) (6 LOC)

```python
@property
def univariate_support(self) -> Interval
```

**Explanation:** Read-only property returning `result`.

**Returns:** `Interval` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Key calls: `self.probabilities.items`, `singleton`, `Interval`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:207 (test_integer_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:216 (test_integer_support_without_probabilities_is_empty)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:258 (test_symbolic_support)`, `test/krrood_probabilistic_models_test/test_rx/test_distribution.py:52 (test_truncation_to_an_interval)`

#### `IntegerDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L614-L623`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L614-L623) (10 LOC)

```python
def cumulative_distribution_function(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`):** Calculate the cumulative distribution function at x.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — The cumulative distribution function at x

**Implementation Details:**
- Key calls: `self.probabilities.items`, `max`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:220 (test_integer_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:313 (test_dirac_delta_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:518 (test_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1623 (test_integer_layer_cumulative_distribution)`

#### `IntegerDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L625-L633`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L625-L633) (9 LOC)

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
- Key calls: `self.probabilities.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.probability_of_simple_event`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1389 (ProbabilisticCircuit.probability_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:564 (test_probability_of_a_simple_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:590 (test_probability_of_a_mixed_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1043 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1041 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1410 (test_probability_of_an_event_of_a_sparse_symbolic_circuit_agrees_with_rustworkx)` (+2 more)

#### `IntegerDistribution.representation`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L636-L637`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L636-L637) (2 LOC)

```python
@property
def representation(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`):** The symbol used to represent this distribution.

Read-only property returning `f'Ordinal({self.variable.name})'`.

**Returns:** Returns `f'Ordinal({self.variable.name})'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`

#### `IntegerDistribution.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L639-L645`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L639-L645) (7 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`):** Calculate the (centralized) moment of the distribution.

.. math::

    \int_{-\infty}^{\infty} (x - center)^{order} pdf(x) dx

> **Note:** You can read more about queries of this class in Definition 22 in :cite:p:`choi2020probabilistic`_.
    :cite:p:`youtube2020probabilistic`

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `order`: `OrderType` — The orders of the moment as a variable map for every continuous and integer variable.
- `center`: `CenterType` — The center of the moment as a variable map for every continuous and integer variable.

**Returns:** `MomentType` — The moments of the variables in `order`.

**Implementation Details:**
- Key calls: `VariableMap`, `sum`, `self.probabilities.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1858 (ProbabilisticCircuit.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:389 (test_dirac_delta_moments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:525 (test_moment)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:540 (test_moment_of_a_subset_of_the_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:553 (test_central_moment)`

#### `IntegerDistribution.plot`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L647-L651`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L647-L651) (5 LOC)

```python
def plot(self, **kwargs) -> list[go.Bar]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot`):** Generate traces that can be plotted with plotly.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `**kwargs`

**Returns:** `list[go.Bar]` — The traces.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().plot`, `super`, `self.univariate_expectation_trace`, `max`, `self.probabilities.values`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot`, `krrood.probabilistic_models.distributions.distributions.DiscreteDistribution.plot`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:496 (test_surface_plot_of_a_two_dimensional_circuit_has_traces)`

#### `IntegerDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L653-L660`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L653-L660) (8 LOC)

```python
def apply_translation(self, *, translation: dict[Variable, int]) -> None
```

**Explanation:** Moves every value that has a probability by the translation of the variable.

**Parameters:**
- `translation`: `dict[Variable, int]` — The variable value pairs to translate the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `self.probabilities.items`, `MissingDict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.apply_translation`, `krrood.probabilistic_models.distributions.binomial.TruncatedBinomialDistribution.apply_translation`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2214 (ProbabilisticCircuit.apply_translation)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:85 (test_translation_moves_the_probability_along)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1199 (test_transformation_matches_rustworkx)`

#### `IntegerDistribution.apply_scaling`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L662-L669`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L662-L669) (8 LOC)

```python
def apply_scaling(self, *, scaling: dict[Variable, int]) -> None
```

**Explanation:** Multiplies every value that has a probability by the scaling of the variable.

**Parameters:**
- `scaling`: `dict[Variable, int]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.probabilities`
- Key calls: `self.probabilities.items`, `MissingDict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Overridden by: `krrood.probabilistic_models.distributions.binomial.BinomialDistribution.apply_scaling`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2222 (ProbabilisticCircuit.apply_scaling)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1204 (test_transformation_matches_rustworkx)`

### Class `DiracDeltaDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L673-L809`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L673-L809) | **Bases:** `ContinuousDistribution` | **Decorators:** `@dataclass` | **Class references:** 20 prod, 34 test

Class for Dirac delta distributions.

The Dirac measure is used whenever evidence is given as a singleton instance.

https://en.wikipedia.org/wiki/Dirac_delta_function

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Continuous` | `field(kw_only=True)` |  |
| `location` | `float` | *(required)* | The location of the Dirac delta distribution. |
| `density_cap` | `float` | `field(default=np.inf)` | The density cap of the Dirac delta distribution.  This value will be used to replace infinity in likelihood. |
| `tolerance` | `float` | `field(default=1e-06, compare=False)` | The tolerance of deviations of the `location` of the Dirac delta distribution.  This is used during calculations to take precision problems into account. |

#### `DiracDeltaDistribution.log_likelihood`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L703-L709`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L703-L709) (7 LOC)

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
- Key calls: `np.log`, `np.abs`, `np.full`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 54)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.log_likelihood`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:189 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_copying.py:196 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:158 (test_gaussian_truncation_to_a_singleton)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:283 (test_fitted_distribution_supports_its_data)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:110 (TestBuildingAMultivariateLeaf.test_a_circuit_holding_it_can_be_copied)` (+49 more)

#### `DiracDeltaDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L711-L714`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L711-L714) (4 LOC)

```python
def cumulative_distribution_function(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`):** Calculate the cumulative distribution function at x.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `x`: `npt.NDArray` — The data

**Returns:** `npt.NDArray` — The cumulative distribution function at x

**Implementation Details:**
- Key calls: `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.cumulative_distribution_function`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.cumulative_distribution_function`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:220 (test_integer_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:313 (test_dirac_delta_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:96 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:166 (test_truncated_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:47 (test_cumulative_distribution_function)` (+1 more)

#### `DiracDeltaDistribution.abbreviated_symbol`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L717-L718`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L717-L718) (2 LOC)

```python
@property
def abbreviated_symbol(self) -> str
```

**Explanation:** Property overriding `UnivariateDistribution.abbreviated_symbol` to return the Greek delta symbol `'δ'` denoting a Dirac impulse distribution. Currently unreferenced in production code.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.abbreviated_symbol`

#### `DiracDeltaDistribution.univariate_support`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L721-L722`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L721-L722) (2 LOC)

```python
@property
def univariate_support(self) -> Interval
```

**Explanation:** Read-only property returning `singleton(self.location)`.

**Returns:** `Interval` — The univariate support of the distribution. This is not an Event.

**Implementation Details:**
- Key calls: `singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.univariate_support`, `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_support`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:745 (DiracDeltaDistribution.univariate_log_mode)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:207 (test_integer_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:258 (test_symbolic_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:352 (test_dirac_delta_truncation_to_its_own_support_keeps_the_distribution)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:354 (test_dirac_delta_truncation_to_its_own_support_keeps_the_distribution)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:113 (test_gaussian_support_is_the_reals)` (+2 more)

#### `DiracDeltaDistribution.log_conditional_from_simple_interval_if_not_singleton`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L724-L730`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L724-L730) (7 LOC)

```python
def log_conditional_from_simple_interval_if_not_singleton(self, interval: SimpleInterval) -> LogTruncation[Self]
```

**Explanation (Inherited from `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`):** Calculate the truncated distribution given a simple interval that is not a
singleton.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `interval`: `SimpleInterval` — The simple interval

**Returns:** `LogTruncation[Self]` — The truncated distribution and the log-probability of the interval.

**Implementation Details:**
- Key calls: `self._reaches`, `interval.as_composite_set`, `LogTruncation`, `LogTruncation.impossible`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.log_conditional_from_simple_interval_if_not_singleton`

#### `DiracDeltaDistribution.probability_of_simple_event`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L732-L733`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L732-L733) (2 LOC)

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
- Key calls: `self._reaches`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.probability_of_simple_event, krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `krrood.probabilistic_models.distributions.distributions.ContinuousDistribution.probability_of_simple_event`, `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.probability_of_simple_event`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:564 (test_probability_of_a_simple_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:590 (test_probability_of_a_mixed_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1043 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1041 (test_conditioning_on_an_integer_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1410 (test_probability_of_an_event_of_a_sparse_symbolic_circuit_agrees_with_rustworkx)`

#### `DiracDeltaDistribution._reaches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L735-L742`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L735-L742) (8 LOC)

```python
def _reaches(self, interval: Interval) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `interval`: `Interval` — An assignment of the variable of this distribution.

**Returns:** `bool` — Whether the assignment reaches this distribution's mass, up to `tolerance`.

**Implementation Details:**
- Key calls: `(window & interval).is_empty`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:727 (DiracDeltaDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:733 (DiracDeltaDistribution.probability_of_simple_event)`

#### `DiracDeltaDistribution.univariate_log_mode`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L744-L745`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L744-L745) (2 LOC)

```python
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Implementation defined in source.

**Returns:** `UnivariateLogMode` — The most likely values of the variable and their log-likelihood.

**Implementation Details:**
- Key calls: `UnivariateLogMode`, `np.log`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.distributions.distributions.UnivariateDistribution.univariate_log_mode`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:376 (test_dirac_delta_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:105 (test_mode_is_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:175 (test_truncated_mode_likelihood)`

#### `DiracDeltaDistribution.sample`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L747-L748`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L747-L748) (2 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`):** Sample from the model.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `amount`: `int` — The number of samples to draw.

**Returns:** `npt.NDArray` — The samples.

**Implementation Details:**
- Key calls: `np.full`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 16)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.sample`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:382 (test_dirac_delta_samples_are_its_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:69 (test_samples_lie_in_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:63 (test_samples_have_the_density)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:135 (TestReadingTheColumnsOfTheLeaf.test_samples_land_in_the_columns_of_their_own_variables)` (+11 more)

#### `DiracDeltaDistribution.moment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L750-L761`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L750-L761) (12 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`):** Calculate the (centralized) moment of the distribution.

.. math::

    \int_{-\infty}^{\infty} (x - center)^{order} pdf(x) dx

> **Note:** You can read more about queries of this class in Definition 22 in :cite:p:`choi2020probabilistic`_.
    :cite:p:`youtube2020probabilistic`

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `order`: `OrderType` — The orders of the moment as a variable map for every continuous and integer variable.
- `center`: `CenterType` — The center of the moment as a variable map for every continuous and integer variable.

**Returns:** `MomentType` — The moments of the variables in `order`.

**Implementation Details:**
- Key calls: `VariableMap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 19)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.moment`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:252 (TruncatedGaussianDistribution.moment)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:389 (test_dirac_delta_moments)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:124 (test_gaussian_expectation_is_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:131 (test_gaussian_moment_around_the_expectation)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:137 (test_gaussian_moment_around_another_center)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:182 (test_truncated_expectation)` (+14 more)

#### `DiracDeltaDistribution.representation`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L764-L765`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L764-L765) (2 LOC)

```python
@property
def representation(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`):** The symbol used to represent this distribution.

Read-only property returning `f'δ({self.location}, {self.density_cap})'`.

**Returns:** Returns `f'δ({self.location}, {self.density_cap})'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.representation`

#### `DiracDeltaDistribution.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L767-L768`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L767-L768) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns the concise representation `δ(<variable_name>)` identifying a `DiracDeltaDistribution` by its variable name.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DiracDeltaDistribution.plot`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L770-L797`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L770-L797) (28 LOC)

```python
def plot(self, **kwargs) -> list
```

**Explanation:** Builds four Plotly `go.Scatter` traces visualizing a `DiracDeltaDistribution` over `[location - 1, location + 1]`: a vertical spike of height `self.density_cap` for the PDF, a unit step function from `0` to `1` at `self.location` for the CDF, and vertical marker traces scaled by `SCALING_FACTOR_FOR_EXPECTATION_IN_PLOT` for both Expectation and Mode.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot`):** Generate traces that can be plotted with plotly.

**Parameters:**
- `**kwargs`

**Returns:** `list` — The traces.

**Implementation Details:**
- Key calls: `go.Scatter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.plot`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:87 (test_plot_builds_a_figure)`, `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:75 (test_plot_builds_a_figure)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:291 (test_plot_of_a_fitted_distribution_has_traces)`

#### `DiracDeltaDistribution.apply_translation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L799-L803`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L799-L803) (5 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_translation`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:129 (test_translation_shifts_the_interval)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:382 (TestMarginalAndTranslation.test_translating_the_circuit_moves_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:85 (test_translation_moves_the_probability_along)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1199 (test_transformation_matches_rustworkx)`

#### `DiracDeltaDistribution.apply_scaling`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:L805-L809`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py#L805-L809) (5 LOC)

```python
def apply_scaling(self, *, scaling: VariableMap[Variable, float]) -> None
```

**Explanation:** Multiplies the `location` by the scaling of the variable.

**Parameters:**
- `scaling`: `VariableMap[Variable, float]` — The variable value pairs to scale the model by.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.location`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_model.ProbabilisticModel.apply_scaling`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:398 (test_dirac_delta_scaling_multiplies_the_location)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1204 (test_transformation_matches_rustworkx)`
