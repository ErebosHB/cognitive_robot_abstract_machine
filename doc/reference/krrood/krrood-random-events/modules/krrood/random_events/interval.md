[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.interval`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py) (329 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 3 classes, 6 top-level functions, 31 total functions/methods (28 active, 3 test-only, 0 unreferenced)

## Overview

Implements the real-line sigma-algebra backed by the C++ `random_events_lib` extension: `Bound` (`CLOSED=0`, `OPEN=1`), atomic `SimpleInterval` (convex hull `[lower, upper]` / `(lower, upper)`), composite `Interval` (disjoint union of `SimpleInterval` instances), and convenience factories `open`, `closed`, `open_closed`, `closed_open`, `singleton`, and `reals`. Supports exact interval arithmetic, membership checks, nearest-point clamping (`nearest_contained_value` using `math.nextafter` for open endpoints), integer enumeration (`contained_integers`), and `SubclassJSONSerializer` round-tripping. Heavily used cross-package in `semantic_digital_twin` (bounding boxes and handle geometries), `coraplex` (Montessori board geometry), `krrood-probabilistic`, and `experiments`.

> **Module docstring:** Intervals of real numbers and the sigma algebra they form.

## Contents

- **Top-Level Functions:** [`open`](#open), [`closed`](#closed), [`open_closed`](#open_closed), [`closed_open`](#closed_open), [`singleton`](#singleton), [`reals`](#reals)
- **Classes:** [`Bound`](#class-bound) (0 methods), [`SimpleInterval`](#class-simpleinterval) (21 methods), [`Interval`](#class-interval) (4 methods)

## Top-Level Functions

### `open`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L269-L277`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L269-L277) (9 LOC)

```python
def open(left: float, right: float) -> Interval
```

**Explanation:** Creates an open interval.

**Parameters:**
- `left`: `float` — The left bound of the interval.
- `right`: `float` — The right bound of the interval.

**Returns:** `Interval` — The open interval.

**Implementation Details:**
- Key calls: `Interval._from_cpp`, `rl.open`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:157 (test_integer_truncation_to_an_impossible_event)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:149 (test_truncation_to_an_event_outside_one_factor_is_impossible)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:201 (uniform_case)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:535 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:563 (test_dirac_delta_layer_agrees_with_the_scalar_truncation)` (+9 more)

### `closed`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L280-L288`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L280-L288) (9 LOC)

```python
def closed(left: float, right: float) -> Interval
```

**Explanation:** Module-level convenience constructor returning a closed composite `Interval` `[left, right]` by delegating to `rl.closed(left, right)` and wrapping the C++ handle with `Interval._from_cpp`. Widely used cross-package in `semantic_digital_twin` (`Handle._create_handle_geometry`), `experiments` (`GaussianMixtureBenchmark.window_of`, `RandomEventFactory`), and `Continuous.make_value`.

**Contract (Docstring):** Creates a closed interval.

**Parameters:**
- `left`: `float` — The left bound of the interval.
- `right`: `float` — The right bound of the interval.

**Returns:** `Interval` — The closed interval.

**Implementation Details:**
- Key calls: `Interval._from_cpp`, `rl.closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (21 sites) (cross-pkg: 21, intra-pkg: 8, dynamic: 0, tests: 253)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:264 (GaussianMixtureBenchmark.window_of)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:180 (RandomEventFactory._make_continuous_value)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:166 (Handle._create_handle_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:167 (Handle._create_handle_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:168 (Handle._create_handle_geometry)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:941 (Wall._create_wall_event)` (+15 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:308 (WhereExpressionToRandomEventTranslator._translate_less_than_or_equal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:324 (WhereExpressionToRandomEventTranslator._translate_greater_than_or_equal)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:120 (BinomialDistribution.allowed_values)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:741 (DiracDeltaDistribution._reaches)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:600 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:913 (CausalCircuit._query_probability_at_value)` (+2 more)
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:44 (test_the_staircase_has_one_simple_set_per_box)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:43 (test_the_staircase_has_one_simple_set_per_box)`, `test/krrood_probabilistic_models_test/circuit_building.py:45 (uniform_leaf)`, `test/krrood_probabilistic_models_test/circuit_building.py:64 (uniform_layer_of)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:185 (test_circuit_of_a_network_with_a_conditional_circuit)` (+248 more)

### `open_closed`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L291-L299`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L291-L299) (9 LOC)

```python
def open_closed(left: float, right: float) -> Interval
```

**Explanation:** Creates an open-closed interval.

**Parameters:**
- `left`: `float` — The left bound of the interval.
- `right`: `float` — The right bound of the interval.

**Returns:** `Interval` — The open-closed interval.

**Implementation Details:**
- Key calls: `Interval._from_cpp`, `rl.open_closed`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:324 (test_dirac_delta_probability_of_an_event_beside_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:313 (TestProbabilityOfABox.test_a_quadrant_of_correlated_variables_follows_the_orthant_formula)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:312 (TestProbabilityOfABox.test_a_quadrant_of_correlated_variables_follows_the_orthant_formula)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:331 (TestProbabilityOfABox.test_correlation_changes_the_probability_of_a_quadrant)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:330 (TestProbabilityOfABox.test_correlation_changes_the_probability_of_a_quadrant)` (+4 more)

### `closed_open`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L302-L310`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L302-L310) (9 LOC)

```python
def closed_open(left: float, right: float) -> Interval
```

**Explanation:** Module-level convenience constructor returning a half-open composite `Interval` `[left, right)` by wrapping `rl.closed_open(left, right)` via `Interval._from_cpp`. Used internally by `Polytope.to_simple_event` to partition spatial boxes cleanly and across `krrood-probabilistic` / `experiments`.

**Contract (Docstring):** Creates a closed-open interval.

**Parameters:**
- `left`: `float` — The left bound of the interval.
- `right`: `float` — The right bound of the interval.

**Returns:** `Interval` — The closed-open interval.

**Implementation Details:**
- Key calls: `Interval._from_cpp`, `rl.closed_open`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 3, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:458 (QueryMeasurement.distinct_cells)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:292 (WhereExpressionToRandomEventTranslator._translate_less_than)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:602 (NygaInduction.from_uniform_mixture)`, `krrood/krrood-random-events/src/krrood/random_events/polytope.py:328 (Polytope.to_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:107 (test_an_internal_piece_spans_its_connecting_points)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:246 (test_from_mixture_of_overlapping_uniform_distributions)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:245 (test_from_mixture_of_overlapping_uniform_distributions)`, `test/krrood_probabilistic_models_test/test_rx/test_uniform_measure.py:57 (test_the_uniform_measure_of_pieces_sharing_a_point_samples_inside_them)`, `test/krrood_probabilistic_models_test/test_tensorized/test_uniform_measure.py:100 (test_the_uniform_measure_of_pieces_sharing_a_point_samples_inside_them)` (+2 more)

### `singleton`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L313-L320`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L313-L320) (8 LOC)

```python
def singleton(value: float) -> Interval
```

**Explanation:** Creates a singleton interval.

**Parameters:**
- `value`: `float` — The value of the interval.

**Returns:** `Interval` — The singleton interval.

**Implementation Details:**
- Key calls: `Interval._from_cpp`, `rl.singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 46)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:801 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/binomial.py:206 (TruncatedBinomialDistribution.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:595 (IntegerDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:611 (IntegerDistribution.univariate_support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:722 (DiracDeltaDistribution.univariate_support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:70 (GaussianDistribution.univariate_log_mode)` (+7 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:140 (test_integer_mode)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:167 (test_integer_truncation_to_a_singleton)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:208 (test_integer_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:364 (test_dirac_delta_truncation_to_a_singleton)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:369 (test_dirac_delta_truncation_to_a_singleton)` (+41 more)

### `reals`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L323-L329`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L323-L329) (7 LOC)

```python
def reals() -> Interval
```

**Explanation:** Creates the set of real numbers.

**Returns:** `Interval` — The set of real numbers.

**Implementation Details:**
- Key calls: `Interval._from_cpp`, `rl.reals`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 19)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:60 (GaussianDistribution.univariate_support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:143 (GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:429 (NygaInduction)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:289 (GaussianLayer.type_of_layer_truncated_to_interval)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:118 (Continuous)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:219 (Integer)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:113 (test_gaussian_support_is_the_reals)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:35 (induction_step_over)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:87 (test_a_single_piece_spans_the_unconstrained_support)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:99 (test_an_internal_piece_spans_its_connecting_points)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:41 (second)` (+14 more)

## Classes

### Class `Bound`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L17-L30`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L17-L30) | **Bases:** `enum.IntEnum` | **Class references:** 50 prod, 50 test

Enumerates the possible bounds for an interval.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimpleInterval`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L34-L209`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L34-L209) | **Bases:** `sigma_algebra.AbstractSimpleSet` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 50 prod, 50 test

A simple interval.
A simple interval is the convex hull of two points.

.. attention::
    Use `from_data` class method to create a simple interval from a dictionary, do not use the constructor directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.SimpleInterval` | `field(default_factory=lambda: rl.SimpleInterval(0.0, 0.0, Bound.OPEN.value, Bound.OPEN.value))` |  |

#### `SimpleInterval.from_data`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L50-L60`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L50-L60) (11 LOC)

```python
@classmethod
def from_data(cls, *, lower: float=0, upper: float=0, left: Bound=Bound.OPEN, right: Bound=Bound.OPEN) -> Self
```

**Explanation:** Primary factory classmethod for creating a `SimpleInterval` without invoking the dataclass `__init__`. Allocates an instance via `cls.__new__(cls)` and binds `instance.cpp_object` to `rl.SimpleInterval(lower, upper, left.value, right.value)` using the numeric `Bound` enum values (defaulting to the empty open interval `(0, 0)`). This is the most widely called cross-package entry point in `krrood-random-events`, used across `coraplex` (`BoardGeometry.compartments`), `experiments` (`staircase_of_boxes`, `PlacementRegionFidelityMeasurer.measure`), and internal set operations.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.from_data`):** Create a simple set from data.

**Parameters:**
- `lower`: `float` = `0`
- `upper`: `float` = `0`
- `left`: `Bound` = `Bound.OPEN`
- `right`: `Bound` = `Bound.OPEN`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `rl.SimpleInterval`, `cls.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (27 sites) (cross-pkg: 27, intra-pkg: 17, dynamic: 1, tests: 172)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.from_data`
- Cross-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:341 (BoardGeometry.compartments)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:164 (staircase_of_boxes)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:161 (staircase_of_boxes)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:329 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:323 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:317 (PlacementRegionFidelityMeasurer.measure)` (+21 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:252 (CountRange._apply_aggregation_function_and_get_bindings_)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:308 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:320 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:644 (VariableConstraintWidget.get_constraint)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/jpt.py:417 (JointProbabilityTree.leaf_support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:178 (InductionStep.create_uniform_distribution_from_indices)` (+11 more)
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:73 (circuit)`, `test/krrood_probabilistic_models_test/test_copying.py:116 (model)`, `test/krrood_probabilistic_models_test/test_copying.py:122 (model)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:47 (truncated_gaussian)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:278 (test_truncated_variance_is_precise_far_in_the_tail)` (+167 more)

#### `SimpleInterval.lower`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L63-L67`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L63-L67) (5 LOC)

```python
@property
def lower(self) -> float
```

**Explanation:** Property getter returning the floating-point lower endpoint of the interval directly from `self.cpp_object.lower`. Used across `experiments` (`staircase_of_boxes`, `RandomEventFactory`, `ScalabilitySummaryPlot`), `plotting.py`, and internal interval algebra methods.

**Returns:** `float` — The lower bound of the interval.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 35, dynamic: 36, tests: 23)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:151 (staircase_of_boxes)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:154 (staircase_of_boxes)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:177 (RandomEventFactory._make_continuous_value)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:640 (ScalabilitySummaryPlot.render)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:639 (ScalabilitySummaryPlot.render)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:112 (SemanticPositionDescription._zoom_interval)` (+2 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:205 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:198 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:239 (ContinuousDistributionWithConstrainedSupport.lower)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:259 (ContinuousDistributionWithConstrainedSupport.left_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:257 (ContinuousDistributionWithConstrainedSupport.left_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:309 (ContinuousDistributionWithConstrainedSupport.apply_translation)` (+29 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:98 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:196 (test_truncated_first_moment_around_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:248 (test_truncated_conditioning_on_the_mode)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:219 (test_fit_support_spans_the_data)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:302 (test_fit_narrows_the_default_support_to_data_range_widened_by_tolerance)` (+18 more)

#### `SimpleInterval.lower[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L70-L71`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L70-L71) (2 LOC)

```python
@lower.setter
def lower(self, value: float)
```

**Explanation:** Property setter mutating the interval's lower endpoint in place by writing `value` directly to `self.cpp_object.lower`. Mirrors the `lower` getter to allow in-place adjustment of C++-backed interval bounds.

**Parameters:**
- `value`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 35, dynamic: 36, tests: 23)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:151 (staircase_of_boxes)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:154 (staircase_of_boxes)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:177 (RandomEventFactory._make_continuous_value)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:640 (ScalabilitySummaryPlot.render)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:639 (ScalabilitySummaryPlot.render)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:112 (SemanticPositionDescription._zoom_interval)` (+2 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:205 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:198 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:239 (ContinuousDistributionWithConstrainedSupport.lower)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:259 (ContinuousDistributionWithConstrainedSupport.left_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:257 (ContinuousDistributionWithConstrainedSupport.left_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:309 (ContinuousDistributionWithConstrainedSupport.apply_translation)` (+29 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:98 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:196 (test_truncated_first_moment_around_the_location)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:248 (test_truncated_conditioning_on_the_mode)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:219 (test_fit_support_spans_the_data)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:302 (test_fit_narrows_the_default_support_to_data_range_widened_by_tolerance)` (+18 more)

#### `SimpleInterval.upper`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L74-L78`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L74-L78) (5 LOC)

```python
@property
def upper(self) -> float
```

**Explanation:** Property getter returning the floating-point upper endpoint of the interval directly from `self.cpp_object.upper`. Accessed alongside `lower` in `experiments` benchmarks, bounding-box calculations, and 2D/3D Plotly box rendering.

**Returns:** `float` — The upper bound of the interval.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 31, dynamic: 34, tests: 22)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:151 (staircase_of_boxes)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:154 (staircase_of_boxes)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:177 (RandomEventFactory._make_continuous_value)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:179 (RandomEventFactory._make_continuous_value)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:640 (ScalabilitySummaryPlot.render)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:112 (SemanticPositionDescription._zoom_interval)` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:243 (ContinuousDistributionWithConstrainedSupport.upper)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:272 (ContinuousDistributionWithConstrainedSupport.right_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:270 (ContinuousDistributionWithConstrainedSupport.right_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:310 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:322 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:417 (TruncatedMultivariateGaussianDistribution.moments_about_zero_of)` (+25 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:99 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:199 (test_truncated_first_moment_around_the_location)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:220 (test_fit_support_spans_the_data)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:305 (test_fit_narrows_the_default_support_to_data_range_widened_by_tolerance)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:322 (test_fit_narrows_a_given_support_no_further_than_the_tolerance_window)` (+17 more)

#### `SimpleInterval.upper[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L81-L82`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L81-L82) (2 LOC)

```python
@upper.setter
def upper(self, value: float)
```

**Explanation:** Property setter mutating the interval's upper endpoint in place by assigning `value` to `self.cpp_object.upper`. Keeps the C++ `rl.SimpleInterval` synchronized without re-instantiating the Python wrapper.

**Parameters:**
- `value`: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 31, dynamic: 34, tests: 22)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:151 (staircase_of_boxes)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:154 (staircase_of_boxes)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:177 (RandomEventFactory._make_continuous_value)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:179 (RandomEventFactory._make_continuous_value)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:640 (ScalabilitySummaryPlot.render)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:112 (SemanticPositionDescription._zoom_interval)` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:243 (ContinuousDistributionWithConstrainedSupport.upper)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:272 (ContinuousDistributionWithConstrainedSupport.right_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:270 (ContinuousDistributionWithConstrainedSupport.right_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:310 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:322 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:417 (TruncatedMultivariateGaussianDistribution.moments_about_zero_of)` (+25 more)
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:99 (test_truncation_to_an_interval_inside_the_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_gaussian.py:199 (test_truncated_first_moment_around_the_location)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:220 (test_fit_support_spans_the_data)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:305 (test_fit_narrows_the_default_support_to_data_range_widened_by_tolerance)`, `test/krrood_probabilistic_models_test/test_jpts/test_nyga_distribution.py:322 (test_fit_narrows_a_given_support_no_further_than_the_tolerance_window)` (+17 more)

#### `SimpleInterval.left`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L85-L89`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L85-L89) (5 LOC)

```python
@property
def left(self) -> Bound
```

**Explanation:** Property getter returning whether the lower endpoint is inclusive (`Bound.CLOSED`) or exclusive (`Bound.OPEN`). Wraps the C++ enum value `self.cpp_object.left.value` into the Python `Bound` `IntEnum`.

**Returns:** `Bound` — The bound type of the lower bound.

**Implementation Details:**
- Key calls: `Bound`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 13, dynamic: 134, tests: 26)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:116 (SemanticPositionDescription._zoom_interval)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:258 (ContinuousDistributionWithConstrainedSupport.left_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:311 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:323 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:227 (TruncatedGaussianDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:280 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:321 (GaussianLayer.log_truncated_of_non_singleton_interval)` (+7 more)
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:136 (test_condition_stated_of_a_quantified_object_is_stated_of_the_bound_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:232 (test_check_compared_against_false_states_its_negation)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:117 (test_comparison_takes_its_kind_from_the_value_it_compares)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:355 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1387 (test_truncation_of_a_learned_circuit)` (+21 more)

#### `SimpleInterval.left[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L92-L93`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L92-L93) (2 LOC)

```python
@left.setter
def left(self, value: Bound)
```

**Explanation:** Property setter updating the lower endpoint's openness/closedness on the underlying C++ object by converting `value: Bound` into `rl.BorderType(value.value)` and assigning `self.cpp_object.left`.

**Parameters:**
- `value`: `Bound`

**Implementation Details:**
- Key calls: `rl.BorderType`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 13, dynamic: 134, tests: 26)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:116 (SemanticPositionDescription._zoom_interval)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:258 (ContinuousDistributionWithConstrainedSupport.left_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:311 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:323 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:227 (TruncatedGaussianDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:280 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:321 (GaussianLayer.log_truncated_of_non_singleton_interval)` (+7 more)
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:136 (test_condition_stated_of_a_quantified_object_is_stated_of_the_bound_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:232 (test_check_compared_against_false_states_its_negation)`, `test/experiments_test/test_task_condition_survey/test_task_conditions.py:117 (test_comparison_takes_its_kind_from_the_value_it_compares)`, `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:355 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1387 (test_truncation_of_a_learned_circuit)` (+21 more)

#### `SimpleInterval.right`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L96-L100`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L96-L100) (5 LOC)

```python
@property
def right(self) -> Bound
```

**Explanation:** Property getter returning whether the upper endpoint is inclusive (`Bound.CLOSED`) or exclusive (`Bound.OPEN`). Converts `self.cpp_object.right.value` from the C++ `BorderType` back into a Python `Bound` enum member.

**Returns:** `Bound` — The bound type of the upper bound.

**Implementation Details:**
- Key calls: `Bound`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 13, dynamic: 124, tests: 22)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:116 (SemanticPositionDescription._zoom_interval)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:271 (ContinuousDistributionWithConstrainedSupport.right_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:312 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:324 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:231 (TruncatedGaussianDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:280 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:321 (GaussianLayer.log_truncated_of_non_singleton_interval)` (+7 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:358 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1388 (test_truncation_of_a_learned_circuit)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:771 (test_count_range)`, `test/krrood_test/test_eql/test_core/test_queries.py:1483 (test_embedded_subquery_captures_the_current_product_and_shares_variable_leaves)`, `test/krrood_test/test_eql/test_core/test_queries.py:1490 (test_embedded_subquery_captures_the_current_product_and_shares_variable_leaves)` (+17 more)

#### `SimpleInterval.right[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L103-L104`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L103-L104) (2 LOC)

```python
@right.setter
def right(self, value: Bound)
```

**Explanation:** Property setter updating the upper endpoint's boundary type on `self.cpp_object.right` by constructing `rl.BorderType(value.value)` from the supplied `Bound` member.

**Parameters:**
- `value`: `Bound`

**Implementation Details:**
- Key calls: `rl.BorderType`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 13, dynamic: 124, tests: 22)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:116 (SemanticPositionDescription._zoom_interval)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:271 (ContinuousDistributionWithConstrainedSupport.right_included_condition)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:312 (ContinuousDistributionWithConstrainedSupport.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:324 (ContinuousDistributionWithConstrainedSupport.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:231 (TruncatedGaussianDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:280 (ContinuousLayerWithConstrainedSupport.log_truncated_of_non_singleton_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:321 (GaussianLayer.log_truncated_of_non_singleton_interval)` (+7 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_progressive/test_progressive_circuit.py:358 (test_aligned_units_pair_every_unit_of_both_columns)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1388 (test_truncation_of_a_learned_circuit)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:771 (test_count_range)`, `test/krrood_test/test_eql/test_core/test_queries.py:1483 (test_embedded_subquery_captures_the_current_product_and_shares_variable_leaves)`, `test/krrood_test/test_eql/test_core/test_queries.py:1490 (test_embedded_subquery_captures_the_current_product_and_shares_variable_leaves)` (+17 more)

#### `SimpleInterval._from_cpp`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L107-L113`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L107-L113) (7 LOC)

```python
@classmethod
def _from_cpp(cls, *, cpp_object: rl.SimpleInterval) -> Self
```

**Explanation (Inherited from `krrood.random_events.utils.CPPWrapper._from_cpp`):** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`: `rl.SimpleInterval`

**Returns:** `Self` — Returns `cls.from_data(lower=cpp_object.lower, upper=cpp_object.upper, left=cpp_object.left, right=cpp_object.right)`.

**Implementation Details:**
- Key calls: `cls.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/interval.py:250 (Interval._from_cpp)`

#### `SimpleInterval.as_composite_set`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L115-L116`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L115-L116) (2 LOC)

```python
def as_composite_set(self) -> Interval
```

**Explanation:** Lifts this single `SimpleInterval` into a composite `Interval` by delegating to `Interval.from_simple_sets(self)`. Implements `AbstractSimpleSet.as_composite_set` so callers such as `Continuous.make_value` and cross-package geometry code can uniformly apply composite set algebra.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.as_composite_set`):** Convert this simple set to a composite set.

**Returns:** `Interval` — The composite set

**Implementation Details:**
- Key calls: `Interval.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 7, tests: 48)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.as_composite_set`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:164 (staircase_of_boxes)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:161 (staircase_of_boxes)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:247 (ContinuousDistributionWithConstrainedSupport.univariate_support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:727 (DiracDeltaDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:143 (GaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/gaussian_layer.py:289 (GaussianLayer.type_of_layer_truncated_to_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/hyperrectangle_array.py:170 (HyperrectangleArray.simple_event_of)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:239 (events_over)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:246 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:748 (TestCopying.test_a_deep_copy_of_a_truncated_distribution_keeps_its_box)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:792 (TestTruncation.test_truncating_answers_with_a_distribution_that_is_no_longer_gaussian)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:827 (TestTruncation.test_the_truncated_density_is_the_original_scaled_up_to_one)` (+43 more)

#### `SimpleInterval.is_singleton`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L118-L127`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L118-L127) (10 LOC)

```python
def is_singleton(self) -> bool
```

**Explanation:** # TODO: fix this when random_events_lib is fixed

**Returns:** `bool` — True if the interval is a singleton (contains only one value), False otherwise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 10, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:197 (ContinuousDistribution.log_conditional_from_simple_interval)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:117 (ContinuousLayerWithDensity.log_truncated_of_simple_interval)`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:351 (EventTestCase.test_several_points_are_not_a_singleton)`

#### `SimpleInterval.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L129-L134`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L129-L134) (6 LOC)

```python
def contains(self, *, item: float) -> bool
```

**Explanation (Inherited from `krrood.random_events.sigma_algebra.AbstractSimpleSet.contains`):** Check if this set contains an item.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `item`: `float` — The item to check

**Returns:** `bool` — Rather if the item is in the set or not

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 2)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.contains`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:223 (TruncatedGaussianDistribution.univariate_log_mode)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:919 (test_node_of_point_answers_with_the_free_box_a_point_falls_into)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1118 (test_free_space_from_world_keeps_the_given_height_clearance_off_obstacles)`

#### `SimpleInterval.size`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L137-L144`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L137-L144) (8 LOC)

```python
@property
def size(self) -> float
```

**Explanation:** Computes the Lebesgue length of the simple interval: returns `0.0` if `self.is_empty()` holds (avoiding negative lengths for inverted bounds) and `self.upper - self.lower` otherwise, yielding `0.0` for singletons and `inf` for unbounded intervals. Overrides `AbstractSimpleSet.size` and feeds into `AbstractCompositeSet.size` and `SimpleEvent.size`.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.size`):** The size the algebra this set belongs to assigns it: the length of an interval,
the number of elements of a set of elements, and the product of those over the
variables of a set of tuples.

**Returns:** `float` — The length this interval spans, which is zero for a singleton and infinite when the interval is unbounded.

**Implementation Details:**
- Key calls: `self.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.size`
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:497 (ShapeSortingBoard.drawer_fronts)`

#### `SimpleInterval.non_empty_to_string`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L146-L149`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L146-L149) (4 LOC)

```python
def non_empty_to_string(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — A string representation of this set if it is not empty.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.random_events.sigma_algebra.AbstractSimpleSet.non_empty_to_string) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.non_empty_to_string`

#### `SimpleInterval.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L151-L158`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L151-L158) (8 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/krrood_test/dataset/example_classes.py:652 (JSONSerializableClass.to_json)`, `test/krrood_test/dataset/example_classes.py:686 (GenericJSONSerializableClass.to_json)`

#### `SimpleInterval._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L161-L167`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L161-L167) (7 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls.from_data`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `SimpleInterval.center`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L169-L173`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L169-L173) (5 LOC)

```python
def center(self) -> float
```

**Explanation:** Returns the arithmetic midpoint `(self.lower + self.upper) / 2` of the simple interval. Actively used cross-package in `semantic_digital_twin` (`VolumetricBoundingBox.center` and `PlanarBoundingBox.center`) to compute geometric bounding-box centroids along each coordinate axis.

**Returns:** `float` — The center point of the interval

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 4, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1845 (VolumetricBoundingBox.center)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1844 (VolumetricBoundingBox.center)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1843 (VolumetricBoundingBox.center)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2107 (PlanarBoundingBox.center)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2106 (PlanarBoundingBox.center)`

#### `SimpleInterval.nearest_contained_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L175-L190`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L175-L190) (16 LOC)

```python
def nearest_contained_value(self, *, value: float) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `float` — Any value.

**Returns:** `float` — The value of this interval nearest to the given one. An excluded end has no nearest value inside, so the next representable value past it stands in for it.

**Implementation Details:**
- Key calls: `math.nextafter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:275 (TruncatedMultivariateGaussianDistribution._most_likely_point)`
- Test references: `test/krrood_test/test_random_events/test_interval.py:108 (NearestContainedValueTestCase.test_a_contained_value_is_its_own_nearest)`, `test/krrood_test/test_random_events/test_interval.py:111 (NearestContainedValueTestCase.test_a_value_beyond_an_included_end_is_moved_onto_it)`, `test/krrood_test/test_random_events/test_interval.py:114 (NearestContainedValueTestCase.test_a_value_beyond_an_excluded_end_is_moved_just_inside_it)`

#### `SimpleInterval.contained_integers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L192-L204`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L192-L204) (13 LOC)

```python
def contained_integers(self) -> Iterable[int]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterable[int]` — Yield integers contained in the interval

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `range`, `math.floor`, `math.ceil`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/interval.py:266 (Interval.contained_integers)`
- Test references: `test/krrood_test/test_random_events/test_interval.py:215 (IntervalTestCase.test_contained_integers)`

#### `SimpleInterval.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L206-L209`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L206-L209) (4 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Creates an independent deep copy of the simple interval by calling `SimpleInterval.from_data` with the current `lower`, `upper`, `left`, and `right` values so the new instance owns a fresh `rl.SimpleInterval` C++ handle. Called recursively by `AbstractCompositeSet.__deepcopy__`.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during this deep copy, by their id.

**Returns:** `Self` — An equal set that shares no mutable state with this one.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 3)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.__deepcopy__`
- Polymorphic/dynamic production references: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:494 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:492 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:579 (measure_conditioning)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:397 (test_a_structural_pass_does_not_write_into_the_circuit_it_reads)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:971 (test_uniform_measure_of_a_composite_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:973 (test_uniform_measure_of_a_composite_event)`

### Class `Interval`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L213-L266`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L213-L266) | **Bases:** `sigma_algebra.AbstractCompositeSet` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 50 prod, 3 test

Represents an interval.

An interval is a union of simple intervals.

A simplified interval is an interval where adjacent simple intervals are merged.

.. attention::
    Use `from_simple_sets` class method to create an interval from a list of simple intervals, do not use the constructor directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.Interval` | `field(default_factory=lambda: rl.Interval())` |  |
| `simple_set_example` | `SimpleInterval` | `field(init=False)` |  |

#### `Interval.from_simple_sets`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L229-L244`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L229-L244) (16 LOC)

```python
@classmethod
def from_simple_sets(cls, *simple_sets: tuple[SimpleInterval, ...] | SimpleInterval) -> Self
```

**Explanation:** Factory classmethod constructing a composite `Interval` from zero or more `SimpleInterval` arguments without calling dataclass `__init__`. Allocates via `cls.__new__(cls)`, stores a default `SimpleInterval.from_data()` in `instance.simple_set_example` for later C++-to-Python wrapping, normalizes non-tuple input, and builds `rl.Interval({simple_set.cpp_object for simple_set in simple_sets})`.

**Contract (Docstring):** Create an interval from a list of simple intervals.

**Parameters:**
- `*simple_sets`: `tuple[SimpleInterval, ...] | SimpleInterval` — The simple intervals that make up the interval.

**Returns:** `Self` — The interval.

**Implementation Details:**
- Key calls: `rl.Interval`, `isinstance`, `SimpleInterval.from_data`, `cls.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 3, dynamic: 1, tests: 48)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.from_simple_sets`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:128 (translate_event_to)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:428 (GraphOfBoundingBoxes._segment_is_collision_free)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:652 (VariableConstraintWidget.get_constraint)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:116 (SimpleInterval.as_composite_set)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:248 (Interval._from_cpp)`
- Test references: `test/krrood_test/test_random_events/test_bindings.py:29 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)`, `test/krrood_test/test_random_events/test_interval.py:125 (IntervalTestCase.test_simplify)`, `test/krrood_test/test_random_events/test_interval.py:127 (IntervalTestCase.test_simplify)`, `test/krrood_test/test_random_events/test_interval.py:138 (IntervalTestCase.test_intersection_with_self)`, `test/krrood_test/test_random_events/test_interval.py:139 (IntervalTestCase.test_intersection_with_self)` (+43 more)

#### `Interval._from_cpp`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L247-L253`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L247-L253) (7 LOC)

```python
@classmethod
def _from_cpp(cls, *, cpp_object: rl.Interval) -> Self
```

**Explanation (Inherited from `krrood.random_events.utils.CPPWrapper._from_cpp`):** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`: `rl.Interval`

**Returns:** `Self` — Returns `cls.from_simple_sets(*[SimpleInterval._from_cpp(cpp_object=cpp_simple_interval) for cpp_simple_interval in cpp_object.simple_sets])`.

**Implementation Details:**
- Key calls: `cls.from_simple_sets`, `SimpleInterval._from_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/interval.py:277 (open)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:288 (closed)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:299 (open_closed)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:310 (closed_open)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:320 (singleton)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:329 (reals)`

#### `Interval.is_singleton`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L255-L259`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L255-L259) (5 LOC)

```python
def is_singleton(self)
```

**Explanation:** Implementation defined in source.

**Returns:** True if the interval is a singleton (contains only one value), False otherwise.

**Implementation Details:**
- Key calls: `len`, `self.simple_sets[0].is_singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:513 (ExchangeablePartGrounder._undetermined_latents_partition_disjointly)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:639 (RelationalGrounding._is_concrete_statistic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:79 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:148 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:87 (ContinuousLayerWithDensity.type_of_truncated_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:158 (event_compatible_for_truncation_with_singletons)` (+3 more)
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:351 (EventTestCase.test_several_points_are_not_a_singleton)`

#### `Interval.contained_integers`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/interval.py:L261-L266`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py#L261-L266) (6 LOC)

```python
def contained_integers(self) -> Iterable[int]
```

**Explanation:** Implementation defined in source.

**Returns:** `Iterable[int]` — Yield integers contained in the interval

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `sorted`, `simple_set.contained_integers`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_random_events/test_interval.py:215 (IntervalTestCase.test_contained_integers)`
