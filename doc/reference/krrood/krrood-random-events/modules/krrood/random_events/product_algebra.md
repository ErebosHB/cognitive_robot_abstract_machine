[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.product_algebra`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py) (570 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 3 classes, 0 top-level functions, 45 total functions/methods (44 active, 0 test-only, 1 unreferenced)

## Overview

Implements the multivariate product sigma-algebra over typed `Variable` keys: `VariableMap` (a `SortedDict` allowing lookup by `Variable` or variable name), `SimpleEvent` (a conjunction mapping each variable to an `AbstractCompositeSet`), and `Event` (a disjoint union of `SimpleEvent` boxes synchronized over a common variable set). Wraps C++ `rl.SimpleEvent` and `rl.Event` while maintaining Python-side variable caches (`_variables`) and `simple_set_example` templates to avoid unnecessary C++ round-trips during unions, intersections, complements, marginalization, missing-variable padding, and JSON serialization. Serves as the primary cross-package event representation across `krrood-probabilistic`, `krrood-probabilistic-models`, `semantic_digital_twin`, and `experiments`.

> **Module docstring:** Events over several variables: a `SimpleEvent` maps each variable to a set of its
values, and an `Event` is a union of simple events.

## Contents

- **Classes:** [`VariableMap`](#class-variablemap) (6 methods), [`SimpleEvent`](#class-simpleevent) (22 methods), [`Event`](#class-event) (17 methods)

## Classes

### Class `VariableMap`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L40-L77`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L40-L77) | **Bases:** `VariableMapSuperClassType` | **Class references:** 50 prod, 50 test

A map from variables to values.

Accessing a variable by name is also supported.

#### `VariableMap.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L48-L49`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L48-L49) (2 LOC)

```python
@property
def variables(self) -> Iterable[Variable]
```

**Explanation:** Property returning the ordered `SortedKeysView` (`self.keys()`) of `Variable` objects stored in this `VariableMap`. Used cross-package in `krrood-probabilistic`, `experiments`, and `Event.from_simple_sets` to inspect or align the variable schema of simple events.

**Returns:** `Iterable[Variable]`

**Implementation Details:**
- Key calls: `self.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 138, tests: 61)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:350 (PlacementRegionFidelityMeasurer.measure)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:179 (TruncatedMultivariateGaussianDistribution.box_contains)`, `krrood/krrood-random-events/src/krrood/random_events/plotting.py:162 (SimpleEventPlotter.plotly_layout)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:65 (VariableMap.get_variable)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:118 (SimpleEvent._from_cpp)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:197 (TestBuildingADistribution.test_a_distribution_about_one_variable_needs_no_layout)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:232 (TestBuildingADistribution.test_the_variables_keep_the_layout_order)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:412 (TestConditioningOnAValue.test_conditioning_leaves_only_the_free_variables)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:534 (TestProductWithAGaussianLikelihood.test_a_density_over_fewer_variables_multiplies_only_those)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:603 (TestMarginal.test_a_marginal_keeps_the_mean_and_covariance_of_what_it_kept)` (+56 more)

#### `VariableMap.assignments`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L52-L53`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L52-L53) (2 LOC)

```python
@property
def assignments(self) -> SortedValuesView
```

**Explanation:** Property returning `self.values()` (a `SortedValuesView`) of composite sets assigned to each variable in sorted variable order. Used in `SimpleEvent.contains` and `SimpleEvent.size` to iterate over per-variable constraints aligned with variable ordering.

**Returns:** `SortedValuesView`

**Implementation Details:**
- Key calls: `self.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 15, tests: 4)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:133 (SimpleEvent.contains)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:160 (SimpleEvent.size)`
- Test references: `test/krrood_test/test_feature_extraction/test_relational_probabilistic_circuit.py:1403 (test_instance_mixture_gives_every_distinct_assignment_one_instance)`, `test/krrood_test/test_planning/test_effect.py:165 (test_insertion_is_recorded_as_the_inserted_elements)`, `test/krrood_test/test_planning/test_state.py:793 (test_add_facts_leaves_the_original_state_unchanged)`, `test/krrood_test/test_planning/test_state.py:816 (test_later_fact_replaces_one_written_another_way)`

#### `VariableMap.get_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L55-L68`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L55-L68) (14 LOC)

```python
def get_variable(self, *, key: VariableMapKey) -> Variable
```

**Explanation:** Get the variable matching the key.

**Parameters:**
- `key`: `VariableMapKey` — The variable or its name.

**Returns:** `Variable` — The matching variable.

**Implementation Details:**
- Key calls: `len`, `KeyError`, `isinstance`
- Raises: `KeyError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:71 (VariableMap.__getitem__)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:74 (VariableMap.__setitem__)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:111 (SimpleEvent._setitem_without_cpp)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:175 (SimpleEvent.__setitem__)`

#### `VariableMap.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L70-L71`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L70-L71) (2 LOC)

```python
def __getitem__(self, key: str | Variable)
```

**Explanation:** Overrides `SortedDict.__getitem__` so callers can index a `VariableMap` or `SimpleEvent` by either a `Variable` object or its `str` name. Resolves string keys via `self.get_variable(key=key)` (raising `KeyError` if absent) before delegating to `super().__getitem__`.

**Parameters:**
- `key`: `str | Variable`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__getitem__`, `super`, `self.get_variable`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VariableMap.__setitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L73-L74`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L73-L74) (2 LOC)

```python
def __setitem__(self, key: str | Variable, value: Any)
```

**Explanation:** Overrides `SortedDict.__setitem__` to accept either a `Variable` instance or an existing variable's string name as `key`. Normalizes `key` through `self.get_variable(key=key)` before storing `value` in the underlying `SortedDict`.

**Parameters:**
- `key`: `str | Variable`
- `value`: `Any`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__setitem__`, `super`, `self.get_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.random_events.product_algebra.SimpleEvent.__setitem__`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:113 (SimpleEvent._setitem_without_cpp)`

#### `VariableMap.__copy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L76-L77`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L76-L77) (2 LOC)

```python
def __copy__(self)
```

**Explanation:** Creates a shallow copy of the `VariableMap` by instantiating `self.__class__` with a dict comprehension of all current `(variable, value)` pairs.

**Implementation Details:**
- Key calls: `self.__class__`, `self.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:154 (Polytope.copy)`

### Class `SimpleEvent`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L81-L302`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L81-L302) | **Bases:** `AbstractSimpleSet`, `VariableMap` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 50 prod, 50 test

A simple event is a set of assignments of variables to values.

A simple event is logically equivalent to a conjunction of assignments.

.. attention::
    Use `from_data` class method to create a simple event from a dictionary, do not use the constructor directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.SimpleEvent` | `field(default_factory=rl.SimpleEvent)` |  |

#### `SimpleEvent.from_data`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L94-L100`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L94-L100) (7 LOC)

```python
@classmethod
def from_data(cls, *args, **kwargs) -> Self
```

**Explanation:** Primary factory classmethod for building a `SimpleEvent` from a variable-to-value mapping without invoking dataclass `__init__`. Allocates via `cls.__new__(cls)`, initializes the `VariableMap` `SortedDict`, normalizes every raw value into its variable's composite set (`Interval` or `Set`) via `_setitem_without_cpp`, and builds the synchronized C++ `rl.SimpleEvent` once via `_update_cpp_object()`. Extensively used cross-package in `experiments` (causal queries, circuit measurements, benchmarks), `krrood-probabilistic`, and `semantic_digital_twin`.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.from_data`):** Create a simple set from data.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `instance._update_cpp_object`, `instance.items`, `instance._setitem_without_cpp`, `VariableMap.__init__`, `cls.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (19 sites) (cross-pkg: 19, intra-pkg: 41, dynamic: 1, tests: 432)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.from_data`
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:381 (BranchingAtomCountCausalQuery._probability_mutagenic_at)`, `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:391 (BranchingAtomCountCausalQuery._probability_mutagenic_at)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:584 (MutagenesisDoQuery._effect_probability)`, `experiments/src/experiments/circuit_learning/measurements.py:466 (QueryMeasurement.distinct_cells)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:241 (GaussianMixtureBenchmark.central_box)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:159 (staircase_of_boxes)` (+13 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:801 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:795 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:853 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:221 (WhereExpressionToRandomEventTranslator.unconstrained_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:74 (UnivariateDistribution.support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:89 (UnivariateDistribution.log_mode)` (+35 more)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:145 (_predict_mutagenic)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:121 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:184 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:68 (interval_probability)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:92 (value_event)` (+427 more)

#### `SimpleEvent._update_cpp_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L102-L105`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L102-L105) (4 LOC)

```python
def _update_cpp_object(self)
```

**Explanation:** Rebuilds `self.cpp_object` as a fresh `rl.SimpleEvent` mapping each Python variable's `cpp_object` to its assigned composite set's `cpp_object`. Invoked once at the end of `from_data`, `__setitem__`, and `fill_missing_variables` to keep the C++ representation synchronized with Python dictionary mutations.

**Implementation Details:**
- Mutates state: `self.cpp_object`
- Key calls: `rl.SimpleEvent`, `self.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:177 (SimpleEvent.__setitem__)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:284 (SimpleEvent.fill_missing_variables)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:209 (test_probability)`

#### `SimpleEvent._setitem_without_cpp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L107-L113`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L107-L113) (7 LOC)

```python
def _setitem_without_cpp(self, *, key: VariableMapKey, value: Any)
```

**Explanation:** See __setitem__ for more information.

**Parameters:**
- `key`: `VariableMapKey`
- `value`: `Any`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__setitem__`, `super`, `key.make_value`, `self.get_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:176 (SimpleEvent.__setitem__)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:283 (SimpleEvent.fill_missing_variables)`

#### `SimpleEvent._from_cpp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L115-L127`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L115-L127) (13 LOC)

```python
def _from_cpp(self, *, cpp_object: rl.SimpleEvent)
```

**Explanation (Inherited from `krrood.random_events.utils.CPPWrapper._from_cpp`):** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`: `rl.SimpleEvent`

**Returns:** Returns `SimpleEvent.from_data(result)`.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `self[variable]._from_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:192 (SimpleEvent.marginal)`

#### `SimpleEvent.as_composite_set`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L129-L130`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L129-L130) (2 LOC)

```python
def as_composite_set(self) -> Event
```

**Explanation:** Wraps this `SimpleEvent` into a single-element composite `Event` by returning `Event.from_simple_sets(self)`. Heavily called cross-package in `experiments` (causal queries, Gaussian mixture and layered circuit benchmarks), `krrood-probabilistic` (`WhereExpressionToRandomEventTranslator`), and `semantic_digital_twin` whenever a box constraint needs composite set operations.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.as_composite_set`):** Convert this simple set to a composite set.

**Returns:** `Event` — The composite set

**Implementation Details:**
- Key calls: `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (15 sites) (cross-pkg: 15, intra-pkg: 23, dynamic: 7, tests: 284)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.as_composite_set`
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:381 (BranchingAtomCountCausalQuery._probability_mutagenic_at)`, `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:391 (BranchingAtomCountCausalQuery._probability_mutagenic_at)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:584 (MutagenesisDoQuery._effect_probability)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:241 (GaussianMixtureBenchmark.central_box)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:159 (staircase_of_boxes)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:178 (ConditionEventTranslator.proposition_holds)` (+9 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:172 (WhereExpressionToRandomEventTranslator._translate_comparator)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:214 (WhereExpressionToRandomEventTranslator._translate_comparator)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:229 (WhereExpressionToRandomEventTranslator.unconstrained_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:74 (UnivariateDistribution.support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:89 (UnivariateDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:426 (DiscreteDistribution.log_conditional)` (+17 more)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:145 (_predict_mutagenic)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:121 (test_circuit_of_a_network_multiplies_along_the_edges)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:182 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:187 (test_circuit_of_a_network_with_a_conditional_circuit)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:68 (interval_probability)` (+279 more)

#### `SimpleEvent.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L132-L136`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L132-L136) (5 LOC)

```python
def contains(self, *, item: tuple) -> bool
```

**Explanation:** Checks whether a tuple `item` (ordered to match `self.variables`) lies inside the `SimpleEvent` by zipping `self.assignments` with `item` and verifying `assignment.contains(item=value)` for every coordinate. Returns `False` on the first failing variable and `True` if all variable constraints are satisfied.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.contains`):** Check if this set contains an item.

**Parameters:**
- `item`: `tuple` — The item to check

**Returns:** `bool` — Rather if the item is in the set or not

**Implementation Details:**
- Key calls: `zip`, `assignment.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 5, tests: 11)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.contains`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1878 (VolumetricBoundingBox.contains)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:2135 (PlanarBoundingBox.contains)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:176 (TruncatedMultivariateGaussianDistribution.box_contains)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:752 (ProbabilisticModel.plot_2d_surface_of_simple_event)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:380 (TestMode.test_the_mode_is_the_mean)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:916 (TestTruncation.test_the_mode_is_the_mean_when_the_mean_survived_the_truncation)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1029 (TestTruncation.test_every_sample_falls_inside_the_event)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1068 (TestTruncation.test_a_box_the_distribution_almost_never_lands_in_is_still_sampled)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:1080 (TestTruncation.test_variables_that_do_not_co_vary_are_sampled_in_a_distant_box)` (+6 more)

#### `SimpleEvent.is_singleton`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L138-L142`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L138-L142) (5 LOC)

```python
def is_singleton(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the event assigns exactly one value to each of its variables.

**Implementation Details:**
- Key calls: `all`, `assignment.is_singleton`, `self.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:513 (ExchangeablePartGrounder._undetermined_latents_partition_disjointly)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:639 (RelationalGrounding._is_concrete_statistic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:79 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:148 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:87 (ContinuousLayerWithDensity.type_of_truncated_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:158 (event_compatible_for_truncation_with_singletons)` (+3 more)
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:351 (EventTestCase.test_several_points_are_not_a_singleton)`

#### `SimpleEvent.size`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L145-L163`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L145-L163) (19 LOC)

```python
@property
def size(self) -> float
```

**Explanation:** The size of the box this event describes, as the product over its variables of
the size of the values it assigns them.

A variable left out of the event is left out of the product, so the size is the
one taken over the variables the event constrains. An event that constrains no
variable at all is the empty event rather than an empty product, so it has no
size.

**Returns:** `float` — The size of this event, which is zero as soon as one variable is assigned nothing of size and infinite when one is unbounded.

**Implementation Details:**
- Key calls: `math.prod`, `any`, `self.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 10)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.size`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:414 (CausalCircuit._overlapping_pair_exists)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:178 (test_overlapping_components_are_reported_with_their_overlap)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:121 (test_table_has_a_header_and_a_row_per_assignment)`, `test/krrood_test/test_random_events/test_product_algebra.py:414 (EventTestCase.test_size_multiplies_the_assignments)`, `test/krrood_test/test_random_events/test_product_algebra.py:418 (EventTestCase.test_size_counts_the_states_of_a_symbolic_variable)`, `test/krrood_test/test_random_events/test_product_algebra.py:424 (EventTestCase.test_size_of_an_event_without_extent)` (+5 more)

#### `SimpleEvent.__setitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L165-L177`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L165-L177) (13 LOC)

```python
def __setitem__(self, key: VariableMapKey, value: Any)
```

**Explanation:** Set the value of a variable in the event.

Also allows for assigning variables to values outside the classes of this
package. If this is the case, this tries to convert the value to a CompositeSet.

**Parameters:**
- `key`: `VariableMapKey` — The variable (or its name) to set the value for
- `value`: `Any` — The value to set

**Implementation Details:**
- Key calls: `self._update_cpp_object`, `self._setitem_without_cpp`, `self.get_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.product_algebra.VariableMap.__setitem__`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:74 (VariableMap.__setitem__)`

#### `SimpleEvent.__or__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L179-L183`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L179-L183) (5 LOC)

```python
def __or__(self, other)
```

**Explanation:** Implements dictionary-style union (`a | b`) for merging two `SimpleEvent`s (or any `Mapping`) into a new `SimpleEvent` whose entries combine `self.items()` followed by `other.items()` (with `other` overriding overlapping keys). Returns `NotImplemented` if `other` is not a `Mapping`, and constructs the result cleanly via `self.__class__.from_data`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `self.__class__.from_data`, `itertools.chain`, `self.items`, `other.items`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SimpleEvent.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L185-L196`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L185-L196) (12 LOC)

```python
def marginal(self, *, variables: VariableSet) -> SimpleEvent
```

**Explanation:** Projects the `SimpleEvent` onto the subset of `variables` by calling `self.cpp_object.marginal({v.cpp_object for v in variables})` and lifting the resulting C++ handle back into a Python `SimpleEvent` via `self._from_cpp`. Drops constraints on all variables outside `variables`.

**Contract (Docstring):** Create the marginal event, that only contains the variables given.

**Parameters:**
- `variables`: `VariableSet` — The variables to contain in the marginal event

**Returns:** `SimpleEvent` — The marginal event

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 40)
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/measurements.py:506 (QueryMeasurement.is_support_deterministic_over_first_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:612 (CausalCircuit._interventional_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:680 (CausalCircuit._effect_branch_for_cause_region)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:719 (CausalCircuit._effect_branch_adjusted_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:742 (CausalCircuit._extract_leaf_regions_for_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:873 (CausalCircuit._extract_leaf_regions_for_variables)` (+7 more)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:193 (test_mutagenesis_chlorine_count_is_partitioned)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:137 (test_marginal_is_normalized)`, `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:143 (test_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:403 (TestConditioningOnAValue.test_the_conditional_density_is_the_joint_divided_by_the_marginal)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:420 (TestConditioningOnAValue.test_the_probability_returned_is_the_marginal_density_of_the_value)` (+35 more)

#### `SimpleEvent.non_empty_to_string`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L198-L209`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L198-L209) (12 LOC)

```python
def non_empty_to_string(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — A string representation of this set if it is not empty.

**Implementation Details:**
- Key calls: `textwrap.indent`, `',\n'.join`, `self.items`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.random_events.sigma_algebra.AbstractSimpleSet.non_empty_to_string) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.non_empty_to_string`

#### `SimpleEvent.variables_to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L211-L212`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L211-L212) (2 LOC)

```python
def variables_to_json(self) -> list
```

**Explanation:** Serializes the ordered `Variable` keys of the `SimpleEvent` into a JSON-compatible list by applying `krrood.adapters.json_serializer.to_json` to each variable in `self.keys()`. Used by `SimpleEvent.to_json`.

**Returns:** `list`

**Implementation Details:**
- Key calls: `to_json`, `self.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:220 (SimpleEvent.to_json)`

#### `SimpleEvent.assignments_to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L214-L215`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L214-L215) (2 LOC)

```python
def assignments_to_json(self) -> list
```

**Explanation:** Serializes the ordered composite-set values of the `SimpleEvent` into a JSON list by calling `assignment.to_json()` on each entry in `self.values()`. Shared by `to_json` and `to_json_assignments_only`.

**Returns:** `list`

**Implementation Details:**
- Key calls: `assignment.to_json`, `self.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:221 (SimpleEvent.to_json)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:225 (SimpleEvent.to_json_assignments_only)`

#### `SimpleEvent.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L217-L222`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L217-L222) (6 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `self.variables_to_json`, `self.assignments_to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:215 (SimpleEvent.assignments_to_json)`

#### `SimpleEvent.to_json_assignments_only`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L224-L225`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L224-L225) (2 LOC)

```python
def to_json_assignments_only(self) -> dict[str, Any]
```

**Explanation:** Produces a compact JSON payload containing only the class metadata from `super().to_json()` and `'assignments': self.assignments_to_json()`, omitting variable definitions. Used by `Event.to_json` so shared variables are serialized once at the `Event` level rather than duplicated in every constituent `SimpleEvent`.

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `self.assignments_to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:555 (Event.to_json)`

#### `SimpleEvent._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L228-L239`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L228-L239) (12 LOC)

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
- Key calls: `cls.from_data`, `zip`, `AbstractCompositeSet.from_json`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `SimpleEvent.from_json_given_variables`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L242-L254`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L242-L254) (13 LOC)

```python
@classmethod
def from_json_given_variables(cls, *, data: dict[str, Any], variables: list[Variable]) -> Self
```

**Explanation:** Reconstructs a `SimpleEvent` from an assignments-only JSON dictionary paired with an externally supplied `variables` list. Deserializes each assignment via `AbstractCompositeSet.from_json` and zips them with `variables` into `cls.from_data`, serving as the inverse of `to_json_assignments_only` inside `Event._from_json`.

**Parameters:**
- `data`: `dict[str, Any]`
- `variables`: `list[Variable]`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_data`, `zip`, `AbstractCompositeSet.from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:567 (Event._from_json)`

#### `SimpleEvent.update_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L256-L270`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L256-L270) (15 LOC)

```python
def update_variables(self, *, new_variables: dict[Variable, Variable]) -> Self
```

**Explanation:** Construct a new simple event where the own variables are replaced with the new
variables. If the new variables are missing mappings, the old variables are kept
for the missing updates.

**Parameters:**
- `new_variables`: `dict[Variable, Variable]` — A dictionary mapping current variables to new variables

**Returns:** `Self` — A new SimpleEvent with the updated variables

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `new_variables.get`, `self.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1729 (ProbabilisticCircuit._mounted_product)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:537 (Event.update_variables)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:365 (test_update_variables_renames_a_leaf_root)`, `test/krrood_test/test_random_events/test_product_algebra.py:407 (EventTestCase.test_update_variables)`

#### `SimpleEvent.fill_missing_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L272-L284`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L272-L284) (13 LOC)

```python
def fill_missing_variables(self, *, variables: Iterable[Variable])
```

**Explanation:** Fill this with the variables that are not in self but in `variables` in-place.
The variables are mapped to their domain.

**Parameters:**
- `variables`: `Iterable[Variable]` — The variables to fill the event with

**Implementation Details:**
- Key calls: `self._update_cpp_object`, `self._setitem_without_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 6, tests: 14)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:119 (MultinomialDistribution.log_conditional)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:425 (Event.fill_missing_variables)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multinomial.py:226 (test_truncation)`, `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:46 (test_posterior_holds_all_mass_inside_the_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:110 (test_probability_of_a_query_given_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:111 (test_probability_of_a_query_given_evidence)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:889 (test_a_batch_whose_simple_sets_disagree_on_the_layer_type_reports_it)` (+9 more)

#### `SimpleEvent.fill_missing_variables_pure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L286-L294`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L286-L294) (9 LOC)

```python
def fill_missing_variables_pure(self, *, variables: Iterable[Variable])
```

**Explanation:** Fill this with the variables that are not in self but in `variables`.

The variables are mapped to their domain.

**Parameters:**
- `variables`: `Iterable[Variable]`

**Returns:** Returns `SimpleEvent.from_data({variable: self.get(variable, variable.domain) for variable in variables})`.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `self.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 10)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:709 (CausalCircuit._effect_branch_adjusted_over)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:748 (CausalCircuit._extract_leaf_regions_for_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:791 (CausalCircuit._extract_disjoint_regions_for_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:843 (CausalCircuit._best_disjoint_region)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:886 (CausalCircuit._extract_leaf_regions_for_variables)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:944 (CausalCircuit._best_region)` (+3 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:578 (test_the_best_region_is_near_certain_once_truncated_to_one_branch)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:261 (probabilities_of)`, `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:219 (test_restriction_keeps_the_distribution_of_the_variables_it_keeps)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:142 (event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:176 (event)` (+5 more)

#### `SimpleEvent.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L296-L302`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L296-L302) (7 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Creates an independent deep copy of the `SimpleEvent` by passing `{variable: copy.deepcopy(assignment, memo) for variable, assignment in self.items()}` to `SimpleEvent.from_data`, preserving shared immutable `Variable` references while deep-copying all composite-set assignments and allocating a new C++ `rl.SimpleEvent`.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during this deep copy, by their id.

**Returns:** `Self` — An equal set that shares no mutable state with this one.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `copy.deepcopy`, `self.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 29)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.__deepcopy__`
- Polymorphic/dynamic production references: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:310 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:494 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:492 (measure_truncation_scaling)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:579 (measure_conditioning)`
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:261 (probabilities_of)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:824 (test_the_batched_pass_agrees_with_truncating_once_per_simple_set)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:826 (test_the_batched_pass_agrees_with_truncating_once_per_simple_set)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:849 (test_the_batched_pass_keeps_the_number_of_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:851 (test_the_batched_pass_keeps_the_number_of_layers)` (+24 more)

### Class `Event`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L306-L570`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L306-L570) | **Bases:** `AbstractCompositeSet` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 50 prod, 50 test

An event is a disjoint set of simple events.

Every simple event added to this event that is missing variables that any other event in this event has, will be
extended with the missing variable. The missing variables are mapped to their domain.

.. attention:
    Use `from_simple_sets` class method to create an event from a list of simple events, do not use the constructor directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.Event` | `field(default_factory=lambda: rl.Event(set()))` |  |
| `simple_set_example` | `SimpleEvent` | `field(init=False)` |  |
| `_variables` | `SortedSet \| None` | `field(init=False, default=None)` | Cache for the variables of the event. |

#### `Event.from_simple_sets`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L326-L353`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L326-L353) (28 LOC)

```python
@classmethod
def from_simple_sets(cls, *simple_sets: SimpleEvent)
```

**Explanation:** Primary factory classmethod creating a composite `Event` from zero or more `SimpleEvent` instances. For empty inputs returns an empty `rl.Event(set())` with an empty `SortedSet` variable cache; otherwise computes `all_variables` in Python, pads every input `SimpleEvent` in place with `fill_missing_variables(variables=all_variables)` so all C++ simple events share the same variable schema, constructs `rl.Event`, and caches `instance._variables` and `instance.simple_set_example`. Widely used cross-package in `experiments` and `krrood-probabilistic`.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractCompositeSet.from_simple_sets`):** Create a composite set from simple sets.

**Parameters:**
- `*simple_sets`: `SimpleEvent` — The simple sets that make up the union.

**Implementation Details:**
- Key calls: `rl.Event`, `simple_set.fill_missing_variables`, `SortedSet`, `SimpleEvent.from_data`, `set`, `cls.__new__`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 12, dynamic: 1, tests: 73)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.from_simple_sets`
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:431 (QueryMeasurement.cells_of_test_rows)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:104 (disjoint_clause_event)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:128 (shared_dimension_event)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:175 (CoveringApproximation.event)`, `experiments/src/experiments/random_events_experiments/robocasa_set_export.py:337 (PlacementRegionFidelityMeasurer.measure)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:139 (RandomEventFactory.make_event)` (+7 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:805 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:855 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/mode_widget.py:252 (ModeWidget.build_evidence_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/posterior_widget.py:305 (PosteriorWidget.build_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/query_widget.py:220 (QueryWidget.build_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2324 (ShallowProbabilisticCircuit.event_of_higher_density)` (+6 more)
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_modepage.py:33 (test_mode_widget_reports_impossible_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:43 (test_posterior_holds_all_mass_inside_the_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:104 (test_probability_of_a_query_given_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:107 (test_probability_of_a_query_given_evidence)`, `test/krrood_test/test_random_events/test_bindings.py:29 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)` (+68 more)

#### `Event._from_cpp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L355-L363`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L355-L363) (9 LOC)

```python
def _from_cpp(self, *, cpp_object: rl.Event) -> Event
```

**Explanation (Inherited from `krrood.random_events.utils.CPPWrapper._from_cpp`):** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`: `rl.Event`

**Returns:** `Event` — Returns `instance`.

**Implementation Details:**
- Key calls: `Event.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:460 (Event.union_with)`

#### `Event.simple_sets`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L366-L367`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L366-L367) (2 LOC)

```python
@property
def simple_sets(self) -> tuple[SimpleEvent, ...]
```

**Explanation:** Typed property override of `AbstractCompositeSet.simple_sets` returning the cached `tuple[SimpleEvent, ...]` of simple events composing this `Event`. Frequently accessed cross-package in `experiments` benchmarks (`GaussianMixtureBenchmark`, `CoveringApproximation`, `polytope_approximation_benchmark`) and `plotting.py`.

**Returns:** `tuple[SimpleEvent, ...]` — The simple sets contained in the union described by this set.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 38, dynamic: 72, tests: 91)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.simple_sets`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:309 (GaussianMixtureBenchmark.measure_queries_without_truncation)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:178 (measure_complement)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:184 (CoveringApproximation.simple_set_count)`, `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:159 (run_benchmark)`, `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:156 (run_benchmark)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:114 (ConditionEventTranslator.simple_set_count)` (+3 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:115 (UnivariateDistribution.composite_set_from_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:174 (MultinomialDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:444 (MultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:299 (TruncatedMultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:80 (ModelController.calculate_probability)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:103 (ModelController.calculate_posterior)` (+32 more)
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:36 (test_the_central_box_bounds_the_first_two_variables)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:47 (test_the_staircase_has_one_simple_set_per_box)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:45 (test_conjunction_of_relations_needs_one_term)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:46 (test_conjunction_of_relations_needs_one_term)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:56 (test_disjunction_of_relations_needs_one_term_per_alternative)` (+86 more)

#### `Event.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L370-L380`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L370-L380) (11 LOC)

```python
@property
def variables(self) -> SortedSet
```

**Explanation:** Property returning the `SortedSet` of `Variable`s constrained by this `Event`. Returns the cached `self._variables` in O(1) when populated by `from_simple_sets`, `_from_cpp`, `fill_missing_variables`, `union_with`, or `marginal`, and lazily materializes and caches the union from `self.simple_sets` only as a fallback.

**Returns:** `SortedSet`

**Implementation Details:**
- Mutates state: `self._variables`
- Key calls: `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 190, tests: 90)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:179 (measure_complement)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:476 (GraphOfBoundingBoxes.constrain_to_free_space)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:144 (event_compatible_for_truncation_with_singletons)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:392 (Event.get_variable)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:423 (Event.fill_missing_variables)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:446 (Event.fill_missing_variables_pure)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:553 (Event.to_json)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:46 (test_conjunction_of_relations_needs_one_term)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:67 (test_every_term_spans_every_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:90 (test_repeated_relation_is_one_variable)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:106 (test_one_relation_of_two_objects_is_two_variables)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:578 (test_the_best_region_is_near_certain_once_truncated_to_one_branch)` (+85 more)

#### `Event.get_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L382-L395`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L382-L395) (14 LOC)

```python
def get_variable(self, *, key: VariableMapKey) -> Variable
```

**Explanation:** Get the variable matching the key.

**Parameters:**
- `key`: `VariableMapKey` — The variable or its name.

**Returns:** `Variable` — The matching variable.

**Implementation Details:**
- Key calls: `len`, `KeyError`, `isinstance`
- Raises: `KeyError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:478 (Event.marginal)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:485 (Event.marginal)`

#### `Event.update_simple_set_example`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L397-L406`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L397-L406) (10 LOC)

```python
def update_simple_set_example(self)
```

**Explanation:** Update the simple set example to the first simple set in the event.

Use this whenever the simple sets change in-place

**Implementation Details:**
- Mutates state: `self.simple_set_example`
- Key calls: `SimpleEvent.from_data`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Event.fill_missing_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L408-L433`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L408-L433) (26 LOC)

```python
def fill_missing_variables(self, *, variables: Iterable[Variable] | None=None)
```

**Explanation:** Mutates the `Event` in place to extend its variable schema with any `variables` not already present, mapping newly added variables to their full domains. Updates `self.simple_set_example` (both Python and C++), delegates to `self.cpp_object.fill_missing_variables`, updates the cached `self._variables`, and invalidates `self._simple_sets_cache = None` without forcing premature C++-to-Python deserialization.

**Contract (Docstring):** Fill all simple sets with the missing variables in-place.

**Parameters:**
- `variables`: `Iterable[Variable] | None` = `None` — The variables to fill the event with. If None, all variables are used.

**Implementation Details:**
- Mutates state: `self._simple_sets_cache`, `self._variables`
- Key calls: `SortedSet`, `self.cpp_object.fill_missing_variables`, `self.simple_set_example.cpp_object.fill_missing_variables`, `self.simple_set_example.fill_missing_variables`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 7, dynamic: 4, tests: 9)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1012 (HasSupportingSurface._2d_gaussian_sampler_from_2d_sample_space)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:441 (MultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:296 (TruncatedMultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:982 (ProductUnit.support)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:503 (LayeredProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:162 (ProbabilisticModel.probability)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:238 (ProbabilisticModel.truncated)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_gui/test_posteriorpage.py:46 (test_posterior_holds_all_mass_inside_the_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:110 (test_probability_of_a_query_given_evidence)`, `test/krrood_probabilistic_models_test/test_gui/test_querypage.py:111 (test_probability_of_a_query_given_evidence)`, `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:431 (test_truncation_to_an_interval_holds_all_mass_inside_it)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:889 (test_a_batch_whose_simple_sets_disagree_on_the_layer_type_reports_it)` (+4 more)

#### `Event.fill_missing_variables_pure`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L435-L453`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L435-L453) (19 LOC)

```python
def fill_missing_variables_pure(self, *, variables: Iterable[Variable] | None=None)
```

**Explanation:** Functional, non-mutating counterpart to `fill_missing_variables`: computes `all_variables = self.variables | SortedSet(variables)` and constructs a brand-new `Event` via `Event.from_simple_sets` over `simple_set.fill_missing_variables_pure(variables=all_variables)`. Actively used cross-package in `experiments/causal_reasoning/mutagenesis` (`BranchingAtomCountCausalQuery` and `MutagenesisDoQuery`) to align query events before probabilistic inference.

**Contract (Docstring):** Fill all simple sets with the missing variables.

**Parameters:**
- `variables`: `Iterable[Variable] | None` = `None` — The variables to fill the event with.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `simple_set.fill_missing_variables_pure`, `SortedSet`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 7, dynamic: 8, tests: 17)
- Cross-package callers: `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:385 (BranchingAtomCountCausalQuery._probability_mutagenic_at)`, `experiments/src/experiments/causal_reasoning/mutagenesis/causal_query.py:391 (BranchingAtomCountCausalQuery._probability_mutagenic_at)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:578 (MutagenesisDoQuery._effect_probability)`, `experiments/src/experiments/causal_reasoning/mutagenesis/do_query.py:584 (MutagenesisDoQuery._effect_probability)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:642 (ProbabilisticBackend._probability_within)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:648 (ProbabilisticBackend._probability_within)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:878 (ProbabilisticBackend._score_intervention)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:556 (CausalCircuit._circuit_truncated_to)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:581 (CausalCircuit._product_for_cause_region)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:712 (CausalCircuit._effect_branch_adjusted_over)` (+1 more)
- Test references: `test/experiments_test/causal_reasoning_test/test_mutagenesis_pipeline.py:145 (_predict_mutagenic)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:68 (interval_probability)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:92 (value_event)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:566 (truncated_to)`, `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit.py:578 (test_the_best_region_is_near_certain_once_truncated_to_one_branch)` (+12 more)

#### `Event.union_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L455-L468`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L455-L468) (14 LOC)

```python
def union_with(self, *, other: Self) -> Self
```

**Explanation:** Computes the composite union of `self` and `other` in C++ via `self.cpp_object.union_with(other.cpp_object)` and wraps the result with `self._from_cpp`. Because `_from_cpp` assumes an unchanged variable set, explicitly updates `result._variables = self._variables | other._variables` whenever the two events have differing non-`None` variable caches.

**Parameters:**
- `other`: `Self` — The other event

**Returns:** `Self` — The union of this event with the other event

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.union_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 10, tests: 5)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.union_with`
- Cross-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:48 (ProductAlgebraOperation)`
- Test references: `test/krrood_test/test_random_events/test_interval.py:198 (IntervalTestCase.test_union)`, `test/krrood_test/test_random_events/test_product_algebra.py:475 (OperationsWithEmptySetsTestCase.test_empty_union)`, `test/krrood_test/test_random_events/test_product_algebra.py:476 (OperationsWithEmptySetsTestCase.test_empty_union)`, `test/krrood_test/test_random_events/test_product_algebra.py:489 (OperationsWithEmptySetsTestCase.test_union_different_variables)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:125 (test_stages_cover_the_ripeness_scale_without_overlap)`

#### `Event.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L470-L487`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L470-L487) (18 LOC)

```python
def marginal(self, *, variables: VariableSet) -> Event
```

**Explanation:** Projects the `Event` onto the target `variables` subset by resolving each variable by name via `self.get_variable(key=v.name)` and invoking `self.cpp_object.marginal(...)`. Allocates the resulting `Event` directly via `Event.__new__(Event)`, reusing `self.simple_set_example` and caching the projected `SortedSet` in `instance._variables`. Actively used cross-package in `semantic_digital_twin` (`ProcthorDoor`, `HasSupportingSurface._2d_surface_sample_space_excluding_objects`, and `PlanarGraphOfBoundingBoxes`).

**Contract (Docstring):** Create the marginal event, that only contains the variables given.

**Parameters:**
- `variables`: `VariableSet` — The variables to contain in the marginal event

**Returns:** `Event` — The marginal event

**Implementation Details:**
- Key calls: `SortedSet`, `self.get_variable`, `Event.__new__`, `self.cpp_object.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 16, tests: 20)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:231 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:980 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:786 (PlanarGraphOfBoundingBoxes.free_space_from_bounding_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:845 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:115 (UnivariateDistribution.composite_set_from_event)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:447 (test_univariate_marginal)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:331 (TestTruncatingTheLeaf.test_an_event_of_several_boxes_is_the_mixture_of_the_boxes)`, `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:358 (TestTruncatingTheLeaf.test_an_event_of_one_box_confines_the_leaf)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:228 (test_conditioning_on_a_point_moves_mass_towards_the_smaller_square)`, `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:230 (test_conditioning_on_a_point_moves_mass_towards_the_smaller_square)` (+15 more)

#### `Event.is_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L489-L499`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L489-L499) (11 LOC)

```python
def is_box(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this event is a single simple event that assigns exactly one simple set to each of its variables.

**Implementation Details:**
- Key calls: `all`, `len`, `simple_event.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multivariate_gaussian.py:442 (MultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:297 (TruncatedMultivariateGaussianDistribution.log_truncated)`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:316 (EventTestCase.test_one_simple_interval_per_variable_is_a_box)`, `test/krrood_test/test_random_events/test_product_algebra.py:322 (EventTestCase.test_a_variable_on_several_simple_intervals_is_not_a_box)`, `test/krrood_test/test_random_events/test_product_algebra.py:329 (EventTestCase.test_several_simple_events_are_not_a_box)`

#### `Event.is_singleton`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L501-L505`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L501-L505) (5 LOC)

```python
def is_singleton(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the event contains exactly one point.

**Implementation Details:**
- Key calls: `len`, `self.simple_sets[0].is_singleton`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:513 (ExchangeablePartGrounder._undetermined_latents_partition_disjointly)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:639 (RelationalGrounding._is_concrete_statistic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:79 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:148 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:87 (ContinuousLayerWithDensity.type_of_truncated_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:158 (event_compatible_for_truncation_with_singletons)` (+3 more)
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:338 (EventTestCase.test_one_value_per_variable_is_a_singleton)`, `test/krrood_test/test_random_events/test_product_algebra.py:344 (EventTestCase.test_a_variable_with_several_values_is_not_a_singleton)`, `test/krrood_test/test_random_events/test_product_algebra.py:351 (EventTestCase.test_several_points_are_not_a_singleton)`

#### `Event.bounding_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L507-L529`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L507-L529) (23 LOC)

```python
def bounding_box(self) -> SimpleEvent
```

**Explanation:** Computes the smallest axis-aligned `SimpleEvent` enclosing every simple event in `self` (returning an empty `SimpleEvent.from_data()` if `self.simple_sets` is empty). Iterates over all variables across `self.simple_sets` and folds per-variable assignments with `union_with`, returning `SimpleEvent.from_data(result)`. Used cross-package in `semantic_digital_twin` (`SemanticPositionDescription.sample_point_from_event`) and `experiments` (`layered_circuit_speed`).

**Contract (Docstring):** Compute the bounding box of the event.

The bounding box is the smallest simple event that contains this event. It is
computed by taking the union of all simple events variable wise.

**Returns:** `SimpleEvent` — The bounding box as a simple event

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `result[variable].union_with`, `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 2, dynamic: 6, tests: 12)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:375 (measure_query_durations)`, `experiments/src/experiments/probabilistic_model_experiments/layered_circuit_speed.py:473 (measure_truncation_scaling)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:172 (SemanticPositionDescription.sample_point_from_event)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:65 (uniform_measure_of_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:673 (ProbabilisticModel.plot_2d_surface)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1346 (test_probability_of_a_simple_event_of_a_learned_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1381 (test_truncation_of_a_learned_circuit)`, `test/krrood_test/test_random_events/test_product_algebra.py:301 (EventTestCase.test_bounding_box)`, `test/krrood_test/test_random_events/test_product_algebra.py:362 (EventTestCase.test_complex_event_bounding_box_with_references)`, `test/semantic_digital_twin_test/test_semantic_annotations/_statements.py:16 (allowed_intervals)` (+7 more)

#### `Event.update_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L531-L540`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L531-L540) (10 LOC)

```python
def update_variables(self, *, new_variables: dict[Variable, Variable]) -> Event
```

**Explanation:** See `krrood.random_events.product_algebra.SimpleEvent.update_variables`

**Parameters:**
- `new_variables`: `dict[Variable, Variable]`

**Returns:** `Event` — Returns `Event.from_simple_sets(*[simple_event.update_variables(new_variables=new_variables) for simple_event in self.simple_sets])`.

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `simple_event.update_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1729 (ProbabilisticCircuit._mounted_product)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_probabilistic_circuit.py:365 (test_update_variables_renames_a_leaf_root)`, `test/krrood_test/test_random_events/test_product_algebra.py:407 (EventTestCase.test_update_variables)`

#### `Event.add_simple_set`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L542-L550`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L542-L550) (9 LOC)

```python
def add_simple_set(self, *, simple_set: AbstractSimpleSet)
```

**Explanation:** Add a simple set to this event.

**Parameters:**
- `simple_set`: `AbstractSimpleSet` — The simple set to add

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._variables`
- Key calls: `self.fill_missing_variables`, `super().add_simple_set`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.random_events.sigma_algebra.AbstractCompositeSet.add_simple_set) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.add_simple_set`

#### `Event.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L552-L561`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L552-L561) (10 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Key calls: `SubclassJSONSerializer.to_json`, `simple_set.to_json_assignments_only`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:215 (SimpleEvent.assignments_to_json)`

#### `Event._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:L564-L570`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py#L564-L570) (7 LOC)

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
- Key calls: `cls.from_simple_sets`, `SimpleEvent.from_json_given_variables`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
