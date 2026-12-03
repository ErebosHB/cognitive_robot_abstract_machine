[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.distributions.uniform`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py) (193 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 17 total functions/methods (8 active, 5 test-only, 4 unreferenced)

## Overview

Implements `UniformDistribution` over half-open continuous intervals `[lower, upper)` as a `ContinuousDistributionWithConstrainedSupport`. Provides closed-form constant log-density, clamped linear CDF, fast CDF-based interval intersection truncation, analytical polynomial moments, sampling, and Plotly trace rendering; forms the building block of Nyga histogram circuits.

> **Module docstring:** The uniform distribution over an interval.

## Contents

- **Classes:** [`UniformDistribution`](#class-uniformdistribution) (16 methods)

## Classes

### Class `UniformDistribution`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L22-L193`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L22-L193) | **Bases:** `ContinuousDistributionWithConstrainedSupport` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 17 prod, 50 test

Class for uniform distributions over the half-open interval [lower, upper).

#### `UniformDistribution.log_conditional_from_simple_interval_if_not_singleton`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L27-L49`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L27-L49) (23 LOC)

```python
def log_conditional_from_simple_interval_if_not_singleton(self, interval: SimpleInterval) -> LogTruncation[Self]
```

**Explanation:** Truncates a `UniformDistribution` to a non-singleton `SimpleInterval` by intersecting `self.interval` with `interval`. If the intersection is empty it returns `LogTruncation.impossible()`; otherwise it directly computes the interval mass `cdf(upper) - cdf(lower)` via `cumulative_distribution_function` (avoiding `SimpleEvent` allocation overhead) and returns a new `UniformDistribution` over `new_interval` with `np.log(probability)`.

**Parameters:**
- `interval`: `SimpleInterval`

**Returns:** `LogTruncation[Self]`

**Implementation Details:**
- Key calls: `LogTruncation`, `self.__class__`, `np.log`, `LogTruncation.impossible`, `self.cumulative_distribution_function`, `simple_interval_as_array(interval).reshape`, `simple_interval_as_array`, `new_interval.is_empty`, `self.interval.intersection_with`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UniformDistribution.log_likelihood_without_bounds_check`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L51-L52`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L51-L52) (2 LOC)

```python
def log_likelihood_without_bounds_check(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Evaluates the constant log probability density `-log(upper - lower)` for an array `x` already verified to lie inside `self.interval`, returning a 1D NumPy array of length `len(x)` filled via `np.full`.

**Parameters:**
- `x`: `npt.NDArray`

**Returns:** `npt.NDArray`

**Implementation Details:**
- Key calls: `np.full`, `len`, `self.log_probability_density_function_value`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:176 (test_truncated_mode_likelihood)`

#### `UniformDistribution.cumulative_distribution_function`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L54-L57`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L54-L57) (4 LOC)

```python
def cumulative_distribution_function(self, x: npt.NDArray) -> npt.NDArray
```

**Explanation:** Evaluates the piecewise-linear CDF of `UniformDistribution` at column vector `x` by computing `(x - self.lower) / (self.upper - self.lower)`, clamping values to `[0, 1]` with `np.minimum`/`np.maximum`, and returning the flattened first column `result[:, 0]`.

**Parameters:**
- `x`: `npt.NDArray`

**Returns:** `npt.NDArray`

**Implementation Details:**
- Key calls: `np.minimum`, `np.maximum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:39 (UniformDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:161 (UniformDistribution.cumulative_density_function_trace)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:47 (test_cumulative_distribution_function)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:518 (test_cumulative_distribution_function)`

#### `UniformDistribution.univariate_log_mode`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L59-L63`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L59-L63) (5 LOC)

```python
def univariate_log_mode(self) -> UnivariateLogMode
```

**Explanation:** Returns a `UnivariateLogMode` indicating that every point in `self.interval` achieves the uniform distribution's maximum log-density `self.log_probability_density_function_value()`.

**Returns:** `UnivariateLogMode`

**Implementation Details:**
- Key calls: `UnivariateLogMode`, `self.interval.as_composite_set`, `self.log_probability_density_function_value`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UniformDistribution.sample`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L65-L66`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L65-L66) (2 LOC)

```python
def sample(self, amount: int) -> npt.NDArray
```

**Explanation:** Draws `amount` independent samples uniformly from `[self.lower, self.upper)` using `np.random.uniform` and returns a 2D array of shape `(amount, 1)`.

**Parameters:**
- `amount`: `int`

**Returns:** `npt.NDArray`

**Implementation Details:**
- Key calls: `np.random.uniform`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (20 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 20)
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:188 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:63 (test_samples_have_the_density)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:69 (test_samples_are_distinct)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:473 (test_round_trip_through_rustworkx_keeps_the_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:489 (test_log_likelihood)` (+15 more)

#### `UniformDistribution.probability_density_function_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L68-L72`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L68-L72) (5 LOC)

```python
def probability_density_function_value(self) -> float
```

**Explanation:** Calculate the density of the uniform distribution.

**Returns:** `float` — Returns `np.exp(self.log_probability_density_function_value())`.

**Implementation Details:**
- Key calls: `np.exp`, `self.log_probability_density_function_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:95 (UniformDistribution.moment.evaluate_integral_at)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:137 (UniformDistribution.probability_density_function_trace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:136 (UniformDistribution.probability_density_function_trace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:179 (UniformDistribution.plot)`

#### `UniformDistribution.log_probability_density_function_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L74-L78`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L74-L78) (5 LOC)

```python
def log_probability_density_function_value(self) -> float
```

**Explanation:** Calculate the log-density of the uniform distribution.

**Returns:** `float` — Returns `-np.log(self.upper - self.lower)`.

**Implementation Details:**
- Key calls: `np.log`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:52 (UniformDistribution.log_likelihood_without_bounds_check)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:62 (UniformDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:72 (UniformDistribution.probability_density_function_value)`

#### `UniformDistribution.moment`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L80-L100`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L80-L100) (21 LOC)

```python
def moment(self, order: OrderType, center: CenterType) -> MomentType
```

**Explanation:** Analytically computes the centered moment $E[(X - c)^n]$ of a `UniformDistribution` for `order[self.variable]` and `center[self.variable]`. It evaluates the closed-form antiderivative $p \cdot (x - c)^{n+1} / (n + 1)$ (where $p$ is the constant PDF) at `self.upper` minus `self.lower` and wraps the result in a `VariableMap`.

**Parameters:**
- `order`: `OrderType`
- `center`: `CenterType`

**Returns:** `MomentType`

**Implementation Details:**
- Key calls: `VariableMap`, `evaluate_integral_at`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:69 (test_moments)`, `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:71 (test_moments)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:525 (test_moment)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:540 (test_moment_of_a_subset_of_the_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:553 (test_central_moment)`

##### `UniformDistribution.moment.<locals>.evaluate_integral_at`

- **Kind:** `nested_function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L85-L96`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L85-L96) (12 LOC)

```python
def evaluate_integral_at(x) -> float
```

**Explanation:** Helper method to calculate

.. math::

   \int_{-\infty}^{\infty} (x - center)^{order} pdf(x) dx = \frac{p(x-center)^(1+order)}{1+order}

**Parameters:**
- `x`

**Returns:** `float` — Returns `self.probability_density_function_value() * (x - center) ** (order + 1) / (order + 1)`.

**Implementation Details:**
- Key calls: `self.probability_density_function_value`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Local helper inside test-only function `moment` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UniformDistribution.representation`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L103-L104`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L103-L104) (2 LOC)

```python
@property
def representation(self)
```

**Explanation:** Property returning a detailed mathematical string `U(<variable_name> | <interval>)` displaying both the variable name and support interval of a `UniformDistribution`. Currently unreferenced in production code.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UniformDistribution.abbreviated_symbol`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L107-L108`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L107-L108) (2 LOC)

```python
@property
def abbreviated_symbol(self) -> str
```

**Explanation:** Property overriding `UnivariateDistribution.abbreviated_symbol` to return `'U'` for uniform distributions. Currently unreferenced in production code.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UniformDistribution.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L110-L111`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L110-L111) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns the concise string representation `U(<variable_name>)` for a `UniformDistribution`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UniformDistribution.x_axis_points_for_plotly`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L113-L125`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L113-L125) (13 LOC)

```python
def x_axis_points_for_plotly(self) -> List[Union[None, float]]
```

**Explanation:** Builds the discontinuous x-coordinate sequence for plotting a `UniformDistribution` step PDF in Plotly, spanning `[lower - pad, lower]`, `[lower, upper]`, and `[upper, upper + pad]` separated by `None` sentinels so Plotly breaks the line vertically at the interval boundaries.

**Returns:** `List[Union[None, float]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:143 (UniformDistribution.probability_density_function_trace)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:156 (UniformDistribution.cumulative_density_function_trace)`

#### `UniformDistribution.probability_density_function_trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L127-L149`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L127-L149) (23 LOC)

```python
def probability_density_function_trace(self) -> go.Scatter
```

**Explanation:** Create a Plotly trace for the probability density function (PDF) of the uniform
distribution.

**Returns:** `go.Scatter` — Returns `probability_density_trace`.

**Implementation Details:**
- Key calls: `go.Scatter`, `self.x_axis_points_for_plotly`, `dict`, `self.probability_density_function_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:175 (UniformDistribution.plot)`

#### `UniformDistribution.cumulative_density_function_trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L151-L172`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L151-L172) (22 LOC)

```python
def cumulative_density_function_trace(self) -> go.Scatter
```

**Explanation:** Create a Plotly trace for the cumulative distribution function (CDF) of the
uniform distribution.

**Returns:** `go.Scatter` — Returns `cumulative_density_trace`.

**Implementation Details:**
- Key calls: `go.Scatter`, `dict`, `self.cumulative_distribution_function`, `np.array`, `self.x_axis_points_for_plotly`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:176 (UniformDistribution.plot)`

#### `UniformDistribution.plot`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L174-L190`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L174-L190) (17 LOC)

```python
def plot(self, **kwargs) -> List
```

**Explanation:** Assembles the list of Plotly traces for a `UniformDistribution`: PDF trace, CDF trace, expectation marker scaled by `SCALING_FACTOR_FOR_EXPECTATION_IN_PLOT`, and mode interval traces generated by `univariate_mode_traces(self.mode().event, height)`.

**Parameters:**
- `**kwargs`

**Returns:** `List`

**Implementation Details:**
- Key calls: `self.univariate_expectation_trace`, `self.univariate_mode_traces`, `self.mode`, `self.probability_density_function_value`, `self.cumulative_density_function_trace`, `self.probability_density_function_trace`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_uniform.py:75 (test_plot_builds_a_figure)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:291 (test_plot_of_a_fitted_distribution_has_traces)`

#### `UniformDistribution.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:L192-L193`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py#L192-L193) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash for `UniformDistribution` from `(self.variable.name, hash(self.interval))`, enabling uniform leaves to be stored in sets and used as dictionary keys.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
