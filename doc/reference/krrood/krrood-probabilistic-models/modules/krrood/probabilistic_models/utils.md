[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.utils`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py) (162 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 7 top-level functions, 10 total functions/methods (6 active, 0 test-only, 4 unreferenced)

## Overview

Provides shared numerical, container, timing, and event-validation helpers used throughout `krrood.probabilistic_models`: fast NumPy `logsumexp` avoiding SciPy dispatch overhead in tight circuit loops, `MissingDict` (non-inserting `defaultdict` for discrete PMFs), interval-to-array converters (`simple_interval_as_array`, `interval_as_array`), `neighbouring_points`, `event_compatible_for_truncation_with_singletons`, and timing decorators (`timeit`, `timeit_print`).

> **Module docstring:** Numerical and interval helpers shared by the probabilistic models.

## Contents

- **Top-Level Functions:** [`logsumexp`](#logsumexp), [`simple_interval_as_array`](#simple_interval_as_array), [`interval_as_array`](#interval_as_array), [`timeit`](#timeit), [`timeit_print`](#timeit_print), [`neighbouring_points`](#neighbouring_points), [`event_compatible_for_truncation_with_singletons`](#event_compatible_for_truncation_with_singletons)
- **Classes:** [`MissingDict`](#class-missingdict) (1 methods)

## Top-Level Functions

### `logsumexp`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L23-L47`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L23-L47) (25 LOC)

```python
def logsumexp(values, axis=None)
```

**Explanation:** Lightweight, numerically stable NumPy implementation of `log(sum(exp(values)))` along `axis` (or all elements when `axis=None`) tailored to eliminate `scipy.special.logsumexp` per-call dispatch overhead inside tight probabilistic circuit sum-unit inference loops. Subtracts the finite maximum (substituting `0.0` when all entries are `-inf`/`+inf` to avoid `NaN`), suppresses divide-by-zero warnings, and squeezes or unboxes scalar outputs.

**Contract (Docstring):** Numerically stable logarithm of a sum of exponentials.

This is a lightweight drop-in for `scipy.special.logsumexp` covering the cases
used in the probabilistic circuit inference loops (a list or array reduced over
`axis`, or a one-dimensional array reduced over everything). scipy's
implementation carries large per-call dispatch overhead that dominates those loops,
where this function is called once per sum unit per query.

**Parameters:**
- `values` — The values to reduce. May be a list of scalars or arrays.
- `axis` = `None` — The axis to reduce over, or `None` to reduce over all entries.

**Returns:** `log(sum(exp(values)))` reduced over `axis`.

**Implementation Details:**
- Key calls: `np.squeeze`, `result.reshape`, `np.errstate`, `np.log`, `np.sum`, `np.exp`, `np.where`, `np.isfinite`, `np.amax`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/expectation_maximization.py:315 (ExpectationMaximization._maximization_step)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:604 (SumUnit.log_normalization_constant)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:674 (SumUnit.log_forward_conditioning)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:882 (SumUnit.normalize)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:901 (SumUnit.is_normalized)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1513 (ProbabilisticCircuit.log_truncated_in_place)` (+2 more)
- Test references: `test/krrood_probabilistic_models_test/test_utils.py:22 (test_full_reduction_matches_scipy)`, `test/krrood_probabilistic_models_test/test_utils.py:38 (test_reduction_over_an_axis_matches_scipy)`, `test/krrood_probabilistic_models_test/test_utils.py:47 (test_is_numerically_stable_for_large_values)`, `test/krrood_probabilistic_models_test/test_utils.py:51 (test_all_negative_infinity_reduces_to_negative_infinity)`

### `simple_interval_as_array`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L50-L57`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L50-L57) (8 LOC)

```python
def simple_interval_as_array(interval: SimpleInterval) -> np.ndarray
```

**Explanation:** Convert a simple interval to a numpy array.

**Parameters:**
- `interval`: `SimpleInterval` — The interval

**Returns:** `np.ndarray` — [lower, upper] as numpy array

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:137 (GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:72 (interval_as_array)`

### `interval_as_array`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L60-L75`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L60-L75) (16 LOC)

```python
def interval_as_array(interval: Interval) -> np.ndarray
```

**Explanation:** Convert an interval to a numpy array.

The resulting array has shape (n, 2) where n is the number of simple intervals in
the interval. The first column contains the lower bounds and the second column the
upper bounds of the simple intervals.

**Parameters:**
- `interval`: `Interval` — The interval

**Returns:** `np.ndarray` — as numpy array

**Implementation Details:**
- Key calls: `np.array`, `simple_interval_as_array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:148 (ContinuousDistribution.probability_of_simple_event)`

### `timeit`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L88-L103`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L88-L103) (16 LOC)

```python
def timeit(func)
```

**Explanation:** Decorator to measure the time a function takes to execute.

**Parameters:**
- `func`

**Returns:** Returns `timeit_wrapper`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `timeit.<locals>.timeit_wrapper`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L94-L101`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L94-L101) (8 LOC)

```python
@wraps(func)
def timeit_wrapper(*args, **kwargs)
```

**Explanation:** Inner wrapper produced by the `timeit` decorator that measures `func(*args, **kwargs)` using `time.perf_counter_ns()`, converts elapsed nanoseconds to a `datetime.timedelta`, and returns `(result, total_time)`. Currently unreferenced in production.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `datetime.timedelta`, `time.perf_counter_ns`, `func`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `timeit` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `timeit_print`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L106-L120`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L106-L120) (15 LOC)

```python
def timeit_print(func)
```

**Explanation:** Decorator factory that wraps a method so every invocation is timed via `time.perf_counter_ns()` and prints `'<qualname> took : <timedelta>'` to stdout before returning the original result. Currently unreferenced in production.

**Parameters:**
- `func`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `timeit_print.<locals>.timeit_print_wrapper`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L109-L118`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L109-L118) (10 LOC)

```python
@wraps(func)
def timeit_print_wrapper(*args, **kwargs)
```

**Explanation:** Inner wrapper created by `timeit_print` that extracts `self = args[0]`, benchmarks `func(*args, **kwargs)` in nanoseconds, prints the formatted `datetime.timedelta` duration alongside `func.__qualname__`, and returns `result`. Currently unreferenced in production.

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `print`, `datetime.timedelta`, `time.perf_counter_ns`, `func`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `timeit_print` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `neighbouring_points`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L123-L130`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L123-L130) (8 LOC)

```python
def neighbouring_points(point: float) -> np.array
```

**Explanation:** Embed the point in an array with the next left and next right point.

**Parameters:**
- `point`: `float` — The point.

**Returns:** `np.array` — The point and its two neighbours

**Implementation Details:**
- Key calls: `np.array`, `np.nextafter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:225 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:223 (ProbabilisticModelPlotWidget.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:495 (ProbabilisticModel.plot_1d_numeric)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:493 (ProbabilisticModel.plot_1d_numeric)`

### `event_compatible_for_truncation_with_singletons`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L133-L162`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L133-L162) (30 LOC)

```python
def event_compatible_for_truncation_with_singletons(event: Event)
```

**Explanation:** Validates whether a composite `Event` can be safely truncated with `singleton_allowed=True`. Collects all `SimpleInterval`s per `Continuous` variable across `event.simple_sets` and returns `True` iff every continuous dimension consists exclusively of singleton intervals or exclusively of non-singleton intervals (mixing point densities and interval masses on the same dimension is dimensionally incompatible and returns `False`).

**Contract (Docstring):** Check if the event is compatible for truncation with singletons.

It is compatible if for each variable, either all intervals are singletons or all
intervals are not singletons.

**Parameters:**
- `event`: `Event` — The event to check.

**Returns:** True if the event is compatible, False otherwise.

**Implementation Details:**
- Key calls: `intervals_per_dimensions.items`, `all`, `interval.is_singleton`, `isinstance`, `intervals_per_dimensions[variable].extend`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:61 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:81 (uniform_measure_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:409 (test_an_event_of_singletons_is_compatible_with_truncation)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:416 (test_an_event_mixing_singletons_and_intervals_is_incompatible_with_truncation)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:424 (test_symbolic_variables_do_not_affect_compatibility_with_truncation)`

## Classes

### Class `MissingDict`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L78-L85`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L78-L85) | **Bases:** `defaultdict` | **Class references:** 43 prod, 50 test

A defaultdict that returns the default value when the key is missing and does
**not** add the key to the dict.

#### `MissingDict.__missing__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:L84-L85`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py#L84-L85) (2 LOC)

```python
def __missing__(self, key)
```

**Explanation:** Overrides `defaultdict.__missing__` so querying an absent key returns `self.default_factory()` without inserting the key into the dictionary, preventing discrete distribution probability tables from growing with zero-mass keys during queries.

**Parameters:**
- `key`

**Implementation Details:**
- Key calls: `self.default_factory`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
