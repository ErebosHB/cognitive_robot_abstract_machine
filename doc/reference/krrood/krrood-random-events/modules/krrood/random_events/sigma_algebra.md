[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.sigma_algebra`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py) (393 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 2 classes, 0 top-level functions, 45 total functions/methods (45 active, 0 test-only, 0 unreferenced)

## Overview

Defines the abstract C++-backed sigma-algebra hierarchy shared by intervals, discrete sets, and product events: `AbstractSimpleSet` and `AbstractCompositeSet`, both inheriting `CPPWrapper` and `SubclassJSONSerializer`. Standardizes Boolean set operators (`|`, `&`, `-`, `~`), incremental disjoint subtraction (`subtract_disjoint`), simplification (`make_disjoint`, `simplify`), lazy Python wrapper caching (`_simple_sets_cache`), additive measure computation (`size`), membership (`contains` / `in`), ordering, deep copying, and JSON serialization.

> **Module docstring:** The interface of the simple and composite sets of every sigma algebra.

## Contents

- **Classes:** [`AbstractSimpleSet`](#class-abstractsimpleset) (16 methods), [`AbstractCompositeSet`](#class-abstractcompositeset) (29 methods)

## Classes

### Class `AbstractSimpleSet`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L20-L142`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L20-L142) | **Bases:** `CPPWrapper`, `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(init=False, kw_only=True)` | **Class references:** 13 prod, 2 test

Abstract class for simple sets.

Simple sets are sets that can be represented as a single object.

This class is a wrapper for the C++ class AbstractSimpleSet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.AbstractSimpleSet` | *(required)* |  |

#### `AbstractSimpleSet.from_data`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L33-L37`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L33-L37) (5 LOC)

```python
@classmethod
@abstractmethod
def from_data(cls, *args, **kwargs) -> Self
```

**Explanation:** Create a simple set from data.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Self`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 119)
- Overridden by: `krrood.random_events.interval.SimpleInterval.from_data`, `krrood.random_events.product_algebra.SimpleEvent.from_data`, `krrood.random_events.set.SetElement.from_data`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:183 (SimpleEvent.__or__)`
- Test references: `test/krrood_test/test_random_events/test_bindings.py:22 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)`, `test/krrood_test/test_random_events/test_interval.py:10 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:11 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:12 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:17 (SimpleIntervalTestCase.test_intersection)` (+114 more)

#### `AbstractSimpleSet.intersection_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L39-L48`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L39-L48) (10 LOC)

```python
def intersection_with(self, *, other: Self) -> Self
```

**Explanation:** Computes the intersection of `self` with another simple set `other` of the same sigma-algebra by delegating to `self.cpp_object.intersection_with(other.cpp_object)` and wrapping the C++ return value through `self._from_cpp`.

**Contract (Docstring):** Form the intersection of this object with another object.

**Parameters:**
- `other`: `Self` — The other SimpleSet

**Returns:** `Self` — The intersection of this set with the other set

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.intersection_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 11, tests: 9)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/qualities/quality.py:47 (Quality._reject_value_outside_scale)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1720 (AxisAlignedBox.intersection_with)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:271 (TruncatedGaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:216 (TruncatedMultivariateGaussianDistribution.probability_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:300 (TruncatedMultivariateGaussianDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:184 (InductionStep.create_uniform_distribution_from_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/nyga_induction.py:537 (NygaInduction.fit)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:178 (test_overlapping_components_are_reported_with_their_overlap)`, `test/krrood_test/test_random_events/test_interval.py:16 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:22 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:141 (IntervalTestCase.test_intersection_with_self)`, `test/krrood_test/test_random_events/test_product_algebra.py:90 (EventTestCase.test_intersection_with)` (+4 more)

#### `AbstractSimpleSet.complement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L50-L57`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L50-L57) (8 LOC)

```python
def complement(self) -> SimpleSetContainer
```

**Explanation:** Implementation defined in source.

**Returns:** `SimpleSetContainer` — The complement of this set as disjoint set of simple sets.

**Implementation Details:**
- Key calls: `tuple`, `self._from_cpp`, `self.cpp_object.complement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:262 (WhereExpressionToRandomEventTranslator._translate_not_equal)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:258 (AbstractCompositeSet.complement)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:80 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/krrood_test/test_random_events/test_interval.py:35 (SimpleIntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_interval.py:46 (SimpleIntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_interval.py:152 (IntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_product_algebra.py:123 (EventTestCase.test_complement)` (+4 more)

#### `AbstractSimpleSet.is_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L59-L63`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L59-L63) (5 LOC)

```python
def is_empty(self) -> bool
```

**Explanation:** Queries the underlying C++ simple set (`self.cpp_object.is_empty()`) to determine whether it contains no elements (e.g., an inverted or open-equal interval, an empty `SetElement`, or a `SimpleEvent` with an empty assignment).

**Returns:** `bool` — Rather this set is empty or not.

**Implementation Details:**
- Key calls: `self.cpp_object.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 7, dynamic: 12, tests: 16)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1723 (AxisAlignedBox.intersection_with)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:272 (TruncatedGaussianDistribution.log_conditional_from_simple_interval_if_not_singleton)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/truncated_multivariate_gaussian.py:217 (TruncatedMultivariateGaussianDistribution.probability_of_simple_event)`, `krrood/krrood-random-events/src/krrood/random_events/interval.py:142 (SimpleInterval.size)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:158 (SimpleEvent.size)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:105 (SetElement.size)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:111 (AbstractSimpleSet.to_string)` (+1 more)
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:78 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:79 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:80 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/krrood_probabilistic_models_test/test_rx/test_helpers.py:50 (test_mode_of_a_truncated_fully_factorized_circuit_lies_in_the_event)`, `test/krrood_test/test_random_events/test_interval.py:29 (SimpleIntervalTestCase.test_is_empty)` (+11 more)

#### `AbstractSimpleSet.contains`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L66-L73`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L66-L73) (8 LOC)

```python
@abstractmethod
def contains(self, *, item) -> bool
```

**Explanation:** Check if this set contains an item.

**Parameters:**
- `item` — The item to check

**Returns:** `bool` — Rather if the item is in the set or not

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `krrood.random_events.interval.SimpleInterval.contains`, `krrood.random_events.product_algebra.SimpleEvent.contains`, `krrood.random_events.set.SetElement.contains`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:134 (SimpleEvent.contains)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:275 (AbstractCompositeSet.contains)`

#### `AbstractSimpleSet.size`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L77-L85`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L77-L85) (9 LOC)

```python
@property
@abstractmethod
def size(self) -> float
```

**Explanation:** The size the algebra this set belongs to assigns it: the length of an interval,
the number of elements of a set of elements, and the product of those over the
variables of a set of tuples.

**Returns:** `float` — The size of this set, which is infinite when it is unbounded.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Overridden by: `krrood.random_events.interval.SimpleInterval.size`, `krrood.random_events.product_algebra.SimpleEvent.size`, `krrood.random_events.set.SetElement.size`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/causal_circuit.py:414 (CausalCircuit._overlapping_pair_exists)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:160 (SimpleEvent.size)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:291 (AbstractCompositeSet.size)`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:443 (EventTestCase.test_size_counts_overlapping_simple_events_once)`, `test/krrood_test/test_random_events/test_product_algebra.py:449 (EventTestCase.test_size_survives_being_made_disjoint)`

#### `AbstractSimpleSet.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L87-L88`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L87-L88) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes the hash of a simple set by delegating to `hash(self.cpp_object)`, enabling simple sets to be stored in Python sets and dictionary keys based on C++ value semantics.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.random_events.set.SetElement.__hash__`

#### `AbstractSimpleSet.non_empty_to_string`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L90-L94`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L90-L94) (5 LOC)

```python
def non_empty_to_string(self) -> str
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `str` — A string representation of this set if it is not empty.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.random_events.interval.SimpleInterval.non_empty_to_string`, `krrood.random_events.product_algebra.SimpleEvent.non_empty_to_string`, `krrood.random_events.set.SetElement.non_empty_to_string`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:113 (AbstractSimpleSet.to_string)`

#### `AbstractSimpleSet.difference_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L96-L105`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L96-L105) (10 LOC)

```python
def difference_with(self, *, other: Self) -> SimpleSetContainer
```

**Explanation:** Form the difference of this object with another object.

**Parameters:**
- `other`: `Self` — The other SimpleSet

**Returns:** `SimpleSetContainer` — The difference as a disjoint set of simple sets.

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.difference_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:227 (AbstractCompositeSet.difference_with)`

#### `AbstractSimpleSet.to_string`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L107-L113`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L107-L113) (7 LOC)

```python
def to_string(self)
```

**Explanation:** Implementation defined in source.

**Returns:** A string representation of this set.

**Implementation Details:**
- Key calls: `self.non_empty_to_string`, `self.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:116 (AbstractSimpleSet.__str__)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:119 (AbstractSimpleSet.__repr__)`

#### `AbstractSimpleSet.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L115-L116`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L115-L116) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Delegates string conversion to `self.to_string()`, rendering `'∅'` when empty and `self.non_empty_to_string()` otherwise.

**Implementation Details:**
- Key calls: `self.to_string`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractSimpleSet.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L118-L119`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L118-L119) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Delegates `repr()` to `self.to_string()` so simple sets display consistently in REPLs, logs, and assertion failures.

**Implementation Details:**
- Key calls: `self.to_string`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.random_events.set.SetElement.__repr__`

#### `AbstractSimpleSet.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L121-L122`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L121-L122) (2 LOC)

```python
def __lt__(self, other: Self)
```

**Explanation:** Implements strict ordering between two simple sets by delegating directly to the C++ comparison operator `self.cpp_object < other.cpp_object`. Enables canonical sorting of simple sets (e.g., in `Interval.contained_integers`).

**Parameters:**
- `other`: `Self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractSimpleSet.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L124-L125`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L124-L125) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Tests value equality between simple sets by delegating to `self.cpp_object == other.cpp_object`.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractSimpleSet.as_composite_set`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L128-L134`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L128-L134) (7 LOC)

```python
@abstractmethod
def as_composite_set(self) -> AbstractCompositeSet
```

**Explanation:** Abstract interface method requiring every concrete `AbstractSimpleSet` (`SimpleInterval`, `SetElement`, `SimpleEvent`) to return its equivalent single-element `AbstractCompositeSet` (`Interval`, `Set`, `Event`).

**Contract (Docstring):** Convert this simple set to a composite set.

**Returns:** `AbstractCompositeSet` — The composite set

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 44)
- Overridden by: `krrood.random_events.interval.SimpleInterval.as_composite_set`, `krrood.random_events.product_algebra.SimpleEvent.as_composite_set`, `krrood.random_events.set.SetElement.as_composite_set`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:61 (UniformDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:62 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2551 (MultivariateLeaf.log_truncated_of_simple_event_in_place)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:135 (Continuous.make_value)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:986 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:605 (VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:239 (events_over)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:246 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:748 (TestCopying.test_a_deep_copy_of_a_truncated_distribution_keeps_its_box)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:792 (TestTruncation.test_truncating_answers_with_a_distribution_that_is_no_longer_gaussian)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:827 (TestTruncation.test_the_truncated_density_is_the_original_scaled_up_to_one)` (+39 more)

#### `AbstractSimpleSet.__deepcopy__`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L137-L142`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L137-L142) (6 LOC)

```python
@abstractmethod
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during this deep copy, by their id.

**Returns:** `Self` — An equal set that shares no mutable state with this one.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overridden by: `krrood.random_events.interval.SimpleInterval.__deepcopy__`, `krrood.random_events.product_algebra.SimpleEvent.__deepcopy__`, `krrood.random_events.set.SetElement.__deepcopy__`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:300 (EventTestCase.test_bounding_box)`, `test/krrood_test/test_random_events/test_product_algebra.py:361 (EventTestCase.test_complex_event_bounding_box_with_references)`

### Class `AbstractCompositeSet`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L146-L389`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L146-L389) | **Bases:** `CPPWrapper`, `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 39 prod, 4 test

Abstract class for composite sets.

AbstractCompositeSet is a set composed of a union of simple sets. If any operation
is called on this, the resulting union will also be disjoint and simplified. A
simplified composite set is a set with as few simple sets in it as possible to
represent the necessary information.

This class wraps the C++ class AbstractCompositeSet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.AbstractCompositeSet` | *(required)* |  |
| `simple_set_example` | `AbstractSimpleSet` | *(required)* | An example of a simple set that is used to create new simple sets.  Fields that are python only are read from this instance when reading from cpp. |
| `_simple_sets_cache` | `tuple \| None` | `field(default=None, init=False, repr=False, compare=False)` | Lazy cache for simple_sets.  Events are immutable after construction, so this is safe. Avoids O(N) Python wrapper creation on every repeated access. |

#### `AbstractCompositeSet.from_simple_sets`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L179-L185`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L179-L185) (7 LOC)

```python
@classmethod
@abstractmethod
def from_simple_sets(cls, *simple_sets: tuple[AbstractSimpleSet, ...]) -> Self
```

**Explanation:** Create a composite set from simple sets.

**Parameters:**
- `*simple_sets`: `tuple[AbstractSimpleSet, ...]` — The simple sets that make up the union.

**Returns:** `Self`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 48)
- Overridden by: `krrood.random_events.interval.Interval.from_simple_sets`, `krrood.random_events.product_algebra.Event.from_simple_sets`, `krrood.random_events.set.Set.from_simple_sets`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:375 (AbstractCompositeSet._from_json)`
- Test references: `test/krrood_test/test_random_events/test_bindings.py:29 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)`, `test/krrood_test/test_random_events/test_interval.py:125 (IntervalTestCase.test_simplify)`, `test/krrood_test/test_random_events/test_interval.py:127 (IntervalTestCase.test_simplify)`, `test/krrood_test/test_random_events/test_interval.py:138 (IntervalTestCase.test_intersection_with_self)`, `test/krrood_test/test_random_events/test_interval.py:139 (IntervalTestCase.test_intersection_with_self)` (+43 more)

#### `AbstractCompositeSet.simple_sets`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L188-L197`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L188-L197) (10 LOC)

```python
@property
def simple_sets(self) -> SimpleSetContainer
```

**Explanation:** Lazy-cached property returning the tuple of Python `AbstractSimpleSet` wrappers constituting this composite set. On first access (when `_simple_sets_cache is None`), iterates over `self.cpp_object.simple_sets` and lifts each C++ handle via `self.simple_set_example._from_cpp(...)`, avoiding repeated O(N) Python wrapper allocations on subsequent reads. Widely accessed across `krrood-random-events`, `krrood-probabilistic`, and `experiments`.

**Returns:** `SimpleSetContainer` — The simple sets contained in the union described by this set.

**Implementation Details:**
- Mutates state: `self._simple_sets_cache`
- Key calls: `tuple`, `self.simple_set_example._from_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 52, dynamic: 71, tests: 136)
- Overridden by: `krrood.random_events.product_algebra.Event.simple_sets`
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:361 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:360 (GaussianMixtureBenchmark.measure_truncation)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:163 (ContinuousDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:161 (ContinuousDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:517 (SymbolicDistribution.probabilities_for_plotting)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:548 (SymbolicDistribution.fit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:566 (SymbolicDistribution.fit_from_indices)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:90 (ModelController.calculate_probability)` (+46 more)
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:36 (test_the_central_box_bounds_the_first_two_variables)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:44 (test_the_staircase_has_one_simple_set_per_box)`, `test/experiments_test/probabilistic_model_experiments_test/test_layered_circuit_speed.py:43 (test_the_staircase_has_one_simple_set_per_box)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:45 (test_conjunction_of_relations_needs_one_term)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:46 (test_conjunction_of_relations_needs_one_term)` (+131 more)

#### `AbstractCompositeSet.union_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L199-L204`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L199-L204) (6 LOC)

```python
def union_with(self, *, other: Self) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — The other set

**Returns:** `Self` — The union of this set with the other set

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.union_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 10, tests: 3)
- Overridden by: `krrood.random_events.product_algebra.Event.union_with`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:207 (AbstractCompositeSet.__or__)`
- Test references: `test/krrood_test/test_random_events/test_interval.py:198 (IntervalTestCase.test_union)`, `test/krrood_test/test_random_events/test_product_algebra.py:489 (OperationsWithEmptySetsTestCase.test_union_different_variables)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_qualities.py:125 (test_stages_cover_the_ripeness_scale_without_overlap)`

#### `AbstractCompositeSet.__or__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L206-L207`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L206-L207) (2 LOC)

```python
def __or__(self, other: Self) -> Self
```

**Explanation:** Operator hook for `self | other`, forwarding directly to `self.union_with(other=other)` to form the simplified composite union.

**Parameters:**
- `other`: `Self`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.union_with`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.intersection_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L209-L216`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L209-L216) (8 LOC)

```python
def intersection_with(self, *, other: Self) -> Self
```

**Explanation:** Computes the composite intersection of `self` and `other` in C++ via `self.cpp_object.intersection_with(other.cpp_object)` and wraps the resulting C++ composite set with `self._from_cpp`.

**Parameters:**
- `other`: `Self` — The other set

**Returns:** `Self` — The intersection of this set with the other set

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.intersection_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 11, tests: 8)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:49 (ProductAlgebraOperation)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/controller.py:89 (ModelController.calculate_probability)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:219 (AbstractCompositeSet.__and__)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_mixtures.py:178 (test_overlapping_components_are_reported_with_their_overlap)`, `test/krrood_test/test_random_events/test_interval.py:16 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:22 (SimpleIntervalTestCase.test_intersection)`, `test/krrood_test/test_random_events/test_interval.py:141 (IntervalTestCase.test_intersection_with_self)`, `test/krrood_test/test_random_events/test_set.py:139 (SetTypeTestCase.test_int)` (+3 more)

#### `AbstractCompositeSet.__and__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L218-L219`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L218-L219) (2 LOC)

```python
def __and__(self, other) -> Self
```

**Explanation:** Operator hook for `self & other`, delegating to `self.intersection_with(other=other)`.

**Parameters:**
- `other`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.intersection_with`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.difference_with`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L221-L228`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L221-L228) (8 LOC)

```python
def difference_with(self, *, other: Self) -> Self
```

**Explanation:** Computes the set difference `self \ other` by invoking `self.cpp_object.difference_with(other.cpp_object)` and lifting the result with `self._from_cpp`.

**Parameters:**
- `other`: `Self` — The other set

**Returns:** `Self` — The difference of this set with the other set

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.difference_with`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 2)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:50 (ProductAlgebraOperation)`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:252 (AbstractCompositeSet.__sub__)`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:509 (OperationsWithEmptySetsTestCase.test_difference_with_empty_set)`, `test/krrood_test/test_random_events/test_set.py:76 (SetTestCase.test_difference)`

#### `AbstractCompositeSet.subtract_disjoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L230-L249`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L230-L249) (20 LOC)

```python
def subtract_disjoint(self, *, other: Self) -> Self
```

**Explanation:** Performs incremental bounded subtraction `self \ other` via `self.cpp_object.subtract_disjoint(other.cpp_object)`, requiring `self` to already be a disjoint union and preserving disjointness throughout. Avoids computing the complement of `other` in unbounded ambient space and skips `make_disjoint()`, making it dramatically faster when carving many obstacles out of a bounded search box (e.g., free-space construction in `semantic_digital_twin`).

**Contract (Docstring):** Subtract other from this via incremental bounded subtraction.

Equivalent to `(self & ~other)` but avoids computing the complement
in unbounded ambient space and never calls make_disjoint(), so it is
dramatically faster when self is a small bounded set (e.g. a search box)
and other has many pieces.

> **Note:**

    Self must be a disjoint union (the invariant is maintained
    throughout the subtraction).

**Parameters:**
- `other`: `Self` — The set to subtract.

**Returns:** `Self` — The difference as a disjoint composite set.

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.subtract_disjoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:608 (VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:797 (PlanarGraphOfBoundingBoxes.free_space_from_bounding_boxes)`

#### `AbstractCompositeSet.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L251-L252`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L251-L252) (2 LOC)

```python
def __sub__(self, other) -> Self
```

**Explanation:** Operator hook for `self - other`, delegating to `self.difference_with(other=other)`.

**Parameters:**
- `other`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.difference_with`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.complement`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L254-L258`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L254-L258) (5 LOC)

```python
def complement(self) -> Self
```

**Explanation:** Computes the set complement within the algebra's ambient domain via `self.cpp_object.complement()` and wraps it using `self._from_cpp`. Actively used cross-package in `experiments` (`complement_worst_case_experiment`, `scalability_experiment`, `ConditionEventTranslator`) and `WhereExpressionToRandomEventTranslator`.

**Returns:** `Self` — The complement of this set

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.complement`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 4, dynamic: 2, tests: 10)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:175 (measure_complement)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:51 (ProductAlgebraOperation)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:153 (ConditionEventTranslator.event_of)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:205 (ConditionEventTranslator.nothing)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:132 (WhereExpressionToRandomEventTranslator._translate_expression)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:235 (WhereExpressionToRandomEventTranslator.impossible_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:612 (ProbabilisticModel.univariate_complement_of_support_trace)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:261 (AbstractCompositeSet.__invert__)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:80 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/krrood_probabilistic_models_test/test_rx/test_helpers.py:44 (test_mode_of_a_truncated_fully_factorized_circuit_lies_in_the_event)`, `test/krrood_test/test_random_events/test_interval.py:35 (SimpleIntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_interval.py:46 (SimpleIntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_interval.py:152 (IntervalTestCase.test_complement)` (+5 more)

#### `AbstractCompositeSet.__invert__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L260-L261`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L260-L261) (2 LOC)

```python
def __invert__(self) -> Self
```

**Explanation:** Unary operator hook for `~self`, delegating to `self.complement()`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.complement`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.is_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L263-L267`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L263-L267) (5 LOC)

```python
def is_empty(self) -> bool
```

**Explanation:** Returns whether the composite set contains no elements by querying `self.cpp_object.is_empty()`.

**Returns:** `bool` — If this set is empty or not.

**Implementation Details:**
- Key calls: `self.cpp_object.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 4, dynamic: 12, tests: 13)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:609 (VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:798 (PlanarGraphOfBoundingBoxes.free_space_from_bounding_boxes)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:156 (ContinuousDistribution.log_truncated)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:1468 (ProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:500 (LayeredProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:300 (AbstractCompositeSet.to_string)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:78 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:79 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:80 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:216 (test_integer_support_without_probabilities_is_empty)`, `test/krrood_probabilistic_models_test/test_rx/test_helpers.py:50 (test_mode_of_a_truncated_fully_factorized_circuit_lies_in_the_event)` (+8 more)

#### `AbstractCompositeSet.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L269-L277`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L269-L277) (9 LOC)

```python
def contains(self, *, item) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `item` — The item to check

**Returns:** `bool` — If the item is in the set or not

**Implementation Details:**
- Key calls: `simple_set.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:294 (AbstractCompositeSet.__contains__)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:806 (TestFactories.test_remove_objects_from_sampling_event)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:807 (TestFactories.test_remove_objects_from_sampling_event)`

#### `AbstractCompositeSet.size`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L280-L291`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L280-L291) (12 LOC)

```python
@property
def size(self) -> float
```

**Explanation:** Computes the additive measure of the composite set across its disjoint constituent simple sets. Ensures disjointness first (`self if self.is_disjoint() else self.make_disjoint()`) so overlapping regions are never double-counted, then sums `simple_set.size` with high-precision `math.fsum`. Used cross-package in `experiments` (`CoveringApproximation.volume`, `polytope_approximation_benchmark`).

**Contract (Docstring):** The size of the union this set describes, which is additive over disjoint simple
sets.

The union is made disjoint first, so a part covered by several simple sets is
counted once.

**Returns:** `float` — The size of this set, which is infinite when it is unbounded.

**Implementation Details:**
- Key calls: `math.fsum`, `self.is_disjoint`, `self.make_disjoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 2, tests: 3)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:191 (CoveringApproximation.volume)`, `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:160 (run_benchmark)`, `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:157 (run_benchmark)`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:455 (EventTestCase.test_size_of_a_complement_is_unbounded)`, `test/krrood_test/test_random_events/test_set.py:88 (SetTestCase.test_size_counts_the_elements)`, `test/krrood_test/test_random_events/test_set.py:89 (SetTestCase.test_size_counts_the_elements)`

#### `AbstractCompositeSet.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L293-L294`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L293-L294) (2 LOC)

```python
def __contains__(self, item) -> bool
```

**Explanation:** Python membership hook for `item in self`, delegating to `self.contains(item=item)` which tests each simple set in `self.simple_sets`.

**Parameters:**
- `item`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.contains`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.to_string`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L296-L302`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L296-L302) (7 LOC)

```python
def to_string(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — A string representation of this set.

**Implementation Details:**
- Key calls: `' u '.join`, `simple_set.to_string`, `self.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:305 (AbstractCompositeSet.__str__)`, `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:308 (AbstractCompositeSet.__repr__)`

#### `AbstractCompositeSet.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L304-L305`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L304-L305) (2 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Delegates `str(self)` to `self.to_string()`, returning `'∅'` when empty or joining constituent simple set strings with `' u '`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `self.to_string`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_random_events/test_set.py:115 (SetTestCase.test_from_enum)`

#### `AbstractCompositeSet.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L307-L308`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L307-L308) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Delegates `repr(self)` to `self.to_string()` for concise human-readable set notation.

**Returns:** `str`

**Implementation Details:**
- Key calls: `self.to_string`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.is_disjoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L310-L314`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L310-L314) (5 LOC)

```python
def is_disjoint(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — If the union described by this is disjoint or not.

**Implementation Details:**
- Key calls: `self.cpp_object.is_disjoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:290 (AbstractCompositeSet.size)`
- Test references: `test/krrood_test/test_random_events/test_interval.py:204 (IntervalTestCase.test_union)`, `test/krrood_test/test_random_events/test_polytope.py:40 (PolytopeTestCase.test_inner_box_approximation)`, `test/krrood_test/test_random_events/test_polytope.py:50 (PolytopeTestCase.test_outer_box_approximation)`

#### `AbstractCompositeSet.make_disjoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L316-L322`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L316-L322) (7 LOC)

```python
def make_disjoint(self) -> Self
```

**Explanation:** Returns an equivalent composite set whose constituent simple sets are pairwise disjoint by delegating to `self.cpp_object.make_disjoint()` and wrapping with `self._from_cpp`. Used before additive size calculations, box approximations (`Polytope`), and probabilistic truncation.

**Contract (Docstring):** Create an equal composite set that contains a disjoint union of simple sets.

**Returns:** `Self` — The disjoint set.

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.make_disjoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 3, tests: 6)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:53 (ProductAlgebraOperation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:428 (GraphOfBoundingBoxes._segment_is_collision_free)`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:290 (AbstractCompositeSet.size)`
- Test references: `test/krrood_test/test_random_events/test_bindings.py:30 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)`, `test/krrood_test/test_random_events/test_bindings.py:52 (BindingsTestCase.test_with_bindings_but_call_bindings_directly)`, `test/krrood_test/test_random_events/test_bindings.py:78 (BindingsTestCase.test_intervals_old)`, `test/krrood_test/test_random_events/test_interval.py:181 (IntervalTestCase.test_make_disjoint)`, `test/krrood_test/test_random_events/test_product_algebra.py:449 (EventTestCase.test_size_survives_being_made_disjoint)` (+1 more)

#### `AbstractCompositeSet.add_simple_set`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L324-L332`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L324-L332) (9 LOC)

```python
def add_simple_set(self, *, simple_set: AbstractSimpleSet)
```

**Explanation:** Add a simple set to this composite set if it is not empty.

**Parameters:**
- `simple_set`: `AbstractSimpleSet` — The simple set to add

**Implementation Details:**
- Key calls: `self.cpp_object.add_new_simple_set`, `simple_set.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.random_events.product_algebra.Event.add_simple_set`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:548 (Event.add_simple_set)`

#### `AbstractCompositeSet.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L334-L340`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L334-L340) (7 LOC)

```python
def simplify(self) -> Self
```

**Explanation:** Returns an equivalent, more compact composite set (merging adjacent intervals or collapsing redundant boxes) by invoking `self.cpp_object.simplify()` and wrapping via `self._from_cpp`.

**Contract (Docstring):** Simplify this set into an equivalent, more compact version.

**Returns:** `Self` — The simplified set

**Implementation Details:**
- Key calls: `self._from_cpp`, `self.cpp_object.simplify`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/scalability_experiment.py:52 (ProductAlgebraOperation)`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:105 (WhereExpressionToRandomEventTranslator.translate)`
- Test references: `test/krrood_test/test_random_events/test_set.py:69 (SetTestCase.test_simplify)`

#### `AbstractCompositeSet.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L342-L343`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L342-L343) (2 LOC)

```python
def __eq__(self, other: Self) -> bool
```

**Explanation:** Tests mathematical set equality between two composite sets by delegating to `self.cpp_object == other.cpp_object`.

**Parameters:**
- `other`: `Self`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.__hash__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L345-L346`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L345-L346) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes the hash of a composite set via `hash(self.cpp_object)`, allowing composite sets to be used as dict keys and set members.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/variable.py:56 (Variable.__hash__)`

#### `AbstractCompositeSet.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L348-L349`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L348-L349) (2 LOC)

```python
def __iter__(self) -> Iterable[AbstractSimpleSet]
```

**Explanation:** Allows iterating directly over the Python `AbstractSimpleSet` constituents of a composite set by returning `iter(self.simple_sets)`.

**Returns:** `Iterable[AbstractSimpleSet]`

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L351-L365`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L351-L365) (15 LOC)

```python
def __lt__(self, other: Self)
```

**Explanation:** Compare this set with another set.

The sets are compared by comparing the simple sets in order. If the pair of simple sets are equal, the next pair is compared.
If all pairs are equal, the set with the least amount of simple sets is
considered smaller.

> **Note:** This does not define a total order in the mathematical sense. In the mathematical sense, this defines
    a partial order.

**Parameters:**
- `other`: `Self` — The other set

**Returns:** Rather this set is smaller than the other set

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AbstractCompositeSet.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L367-L371`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L367-L371) (5 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `simple_set.to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Overridden by: `krrood.random_events.product_algebra.Event.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:215 (SimpleEvent.assignments_to_json)`

#### `AbstractCompositeSet._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L374-L380`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L374-L380) (7 LOC)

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
- Key calls: `cls.from_simple_sets`, `AbstractSimpleSet.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `krrood.random_events.product_algebra.Event._from_json`

#### `AbstractCompositeSet.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py:L382-L389`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py#L382-L389) (8 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Creates a fully independent deep copy of the composite set by deep-copying every element of `self.simple_sets` and rebuilding via `self.__class__.from_simple_sets(...)`. Actively called cross-package in `experiments` (`GaussianMixtureBenchmark.measure_truncation`) and `ProbabilisticBackend._score_intervention` to protect events from in-place truncation mutation.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during this deep copy, by their id.

**Returns:** `Self` — An equal set that shares no mutable state with this one.

**Implementation Details:**
- Key calls: `self.__class__.from_simple_sets`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 16)
- Cross-package callers: `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:339 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:341 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:365 (GaussianMixtureBenchmark.measure_truncation)`, `experiments/src/experiments/probabilistic_model_experiments/gaussian_mixture_speed.py:368 (GaussianMixtureBenchmark.measure_truncation)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:575 (test_probability_of_a_composite_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:574 (test_probability_of_a_composite_event)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:701 (assert_same_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:702 (assert_same_truncation)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:801 (test_truncation_of_a_mixed_circuit)` (+11 more)
