[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.set`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py) (205 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 2 classes, 0 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Implements the discrete finite-set sigma-algebra over hashable Python values: `SetElement` (an atomic element paired with its universe tuple `all_elements` and `hash_map`) and `Set` (a composite union of `SetElement`s backed by `rl.Set`). Translates Python objects into C++ indices within `all_elements` and sets of element hashes so set operations (union, intersection, complement, difference) execute in C++ while preserving arbitrary Python enum or object identities on round-trip.

> **Module docstring:** Sets of symbolic values and the sigma algebra they form.

## Contents

- **Classes:** [`SetElement`](#class-setelement) (12 methods), [`Set`](#class-set) (5 methods)

## Classes

### Class `SetElement`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L22-L135`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L22-L135) | **Bases:** `AbstractSimpleSet` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 8 prod, 50 test

Represents a SetElement.

A SetElement consists of an element and all possible elements. It is necessary to know of all possible elements to determine the index
and complement of any element. All elements are a tuple to preserve ordering.

Beware that an empty set element is an invariant of this class and is represented by None.
All elements are not consistent with invariants of this class.

This class is a wrapper for the C++ class SetElement.
The elements in the C++ class are represented by their index in the all_elements tuple.
The C++ object gets as all elements the hash values of all elements.
A hash map is created to map the hash of each element to the element.

.. attention::
    Use `from_data` class method to create a set element from a dictionary, do not use the constructor directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.SetElement` | `field(default_factory=lambda: rl.SetElement(set()))` |  |
| `element` | `Hashable` | `field(init=False)` | The element. |
| `all_elements` | `AllElements` | `field(init=False)` | The set of all elements. |

#### `SetElement.from_data`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L54-L79`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L54-L79) (26 LOC)

```python
@classmethod
def from_data(cls, *, element: Hashable, all_elements: AllElements) -> Self
```

**Explanation:** Factory classmethod creating a `SetElement` paired with its finite universe `all_elements` without invoking dataclass `__init__`. Validates that a non-`None` `element` belongs to `all_elements` (raising `ValueError` otherwise), creates an empty `rl.SetElement(set())` when `element is None`, or coerces `all_elements` to a `tuple`, finds `element_index`, and builds `rl.SetElement(element_index, set(instance.hash_map.keys()))`.

**Contract (Docstring):** Create a set element from data.

**Parameters:**
- `element`: `Hashable` — The element to create the set element from. If None, create an empty set element.
- `all_elements`: `AllElements` — The set of all elements.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `rl.SetElement`, `set`, `isinstance`, `tuple`, `instance.all_elements.index`, `instance.hash_map.keys`, `ValueError`, `cls.__new__`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 1, tests: 183)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.from_data`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:669 (VariableConstraintWidget.get_constraint)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:90 (SetElement._from_cpp)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:91 (SetElement._from_cpp)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:125 (SetElement._from_json)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:133 (SetElement.__deepcopy__)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:189 (Set.from_iterable)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:260 (test_symbolic_support)`, `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:259 (test_symbolic_support)`, `test/krrood_test/test_random_events/test_bindings.py:22 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)`, `test/krrood_test/test_random_events/test_deep_copy.py:67 (test_a_deep_copy_of_a_set_element_is_an_equal_set_element)`, `test/krrood_test/test_random_events/test_interval.py:10 (SimpleIntervalTestCase.test_intersection)` (+178 more)

#### `SetElement.hash_map`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L82-L86`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L82-L86) (5 LOC)

```python
@cached_property
def hash_map(self) -> HashMap
```

**Explanation:** Cached property returning `{hash(elem): elem for elem in self.all_elements}`.

**Returns:** `HashMap` — A map that maps the hashes of each element in all_elements to the element.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1081 (UnderspecifiedParameters._value_to_model_sample)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1143 (UnderspecifiedParameters._values_by_sample_value)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:266 (ConditionalProbabilityTable.to_tabulate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:98 (MultinomialDistribution.log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/multinomial.py:194 (MultinomialDistribution.indices_from_simple_event)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:76 (SetElement.from_data)`

#### `SetElement._from_cpp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L88-L94`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L88-L94) (7 LOC)

```python
def _from_cpp(self, *, cpp_object)
```

**Explanation (Inherited from `krrood.random_events.utils.CPPWrapper._from_cpp`):** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`

**Implementation Details:**
- Key calls: `SetElement.from_data`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/set.py:179 (Set._from_cpp)`

#### `SetElement.contains`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L96-L97`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L96-L97) (2 LOC)

```python
def contains(self, *, item: Self) -> bool
```

**Explanation (Inherited from `krrood.random_events.sigma_algebra.AbstractSimpleSet.contains`):** Check if this set contains an item.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `item`: `Self` — The item to check

**Returns:** `bool` — Rather if the item is in the set or not

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.random_events.sigma_algebra.AbstractSimpleSet.contains) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.contains`
- Test references: `test/krrood_test/test_random_events/test_set.py:50 (SetElementTestCase.test_contains)`, `test/krrood_test/test_random_events/test_set.py:51 (SetElementTestCase.test_contains)`, `test/krrood_test/test_random_events/test_set.py:52 (SetElementTestCase.test_contains)`

#### `SetElement.size`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L100-L105`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L100-L105) (6 LOC)

```python
@property
def size(self) -> float
```

**Explanation (Inherited from `krrood.random_events.sigma_algebra.AbstractSimpleSet.size`):** The size the algebra this set belongs to assigns it: the length of an interval,
the number of elements of a set of elements, and the product of those over the
variables of a set of tuples.

Read-only property returning `0.0 if self.is_empty() else 1.0`.

**Returns:** `float` — The number of elements this set element holds, which is one unless it is the empty set element.

**Implementation Details:**
- Key calls: `self.is_empty`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.random_events.sigma_algebra.AbstractSimpleSet.size) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.size`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:443 (EventTestCase.test_size_counts_overlapping_simple_events_once)`, `test/krrood_test/test_random_events/test_product_algebra.py:449 (EventTestCase.test_size_survives_being_made_disjoint)`, `test/krrood_test/test_random_events/test_set.py:24 (SetElementTestCase.test_size_of_one_element)`, `test/krrood_test/test_random_events/test_set.py:27 (SetElementTestCase.test_size_of_one_element)`

#### `SetElement.non_empty_to_string`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L107-L108`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L107-L108) (2 LOC)

```python
def non_empty_to_string(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — A string representation of this set if it is not empty.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.non_empty_to_string`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/set.py:114 (SetElement.__repr__)`

#### `SetElement.__hash__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L110-L111`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L110-L111) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Overrides `AbstractSimpleSet.__hash__` to hash the wrapped Python `self.element` directly rather than `self.cpp_object`. Allows `SetElement` instances to be keyed in Python sets and dictionaries consistently with their underlying symbolic value.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.__hash__`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/variable.py:56 (Variable.__hash__)`

#### `SetElement.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L113-L114`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L113-L114) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `self.non_empty_to_string()` (i.e. `str(self.element)`) as the developer representation of a `SetElement`, overriding `AbstractSimpleSet.__repr__`.

**Implementation Details:**
- Key calls: `self.non_empty_to_string`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.__repr__`

#### `SetElement.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L116-L121`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L116-L121) (6 LOC)

```python
def to_json(self) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`, `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `SetElement._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L124-L127`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L124-L127) (4 LOC)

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
- Key calls: `cls.from_data`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `SetElement.as_composite_set`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L129-L130`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L129-L130) (2 LOC)

```python
def as_composite_set(self) -> AbstractCompositeSet
```

**Explanation:** Lifts this single `SetElement` into a singleton composite `Set` by calling `Set.from_simple_sets(self)`, satisfying the `AbstractSimpleSet.as_composite_set` contract.

**Inherited Contract (`krrood.random_events.sigma_algebra.AbstractSimpleSet.as_composite_set`):** Convert this simple set to a composite set.

**Returns:** `AbstractCompositeSet` — The composite set

**Implementation Details:**
- Key calls: `Set.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 47)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.as_composite_set`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/uniform.py:61 (UniformDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:62 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2551 (MultivariateLeaf.log_truncated_of_simple_event_in_place)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:135 (Continuous.make_value)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:986 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:605 (VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:239 (events_over)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:246 (TestBuildingADistribution.test_the_support_is_every_value_the_variables_can_take)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:748 (TestCopying.test_a_deep_copy_of_a_truncated_distribution_keeps_its_box)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:792 (TestTruncation.test_truncating_answers_with_a_distribution_that_is_no_longer_gaussian)`, `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:827 (TestTruncation.test_the_truncated_density_is_the_original_scaled_up_to_one)` (+42 more)

#### `SetElement.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L132-L135`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L132-L135) (4 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Creates a deep copy of this object.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during this deep copy, by their id.

**Returns:** `Self` — An equal set that shares no mutable state with this one.

**Implementation Details:**
- Key calls: `SetElement.from_data`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.random_events.sigma_algebra.AbstractSimpleSet.__deepcopy__`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:300 (EventTestCase.test_bounding_box)`, `test/krrood_test/test_random_events/test_product_algebra.py:361 (EventTestCase.test_complex_event_bounding_box_with_references)`

### Class `Set`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L139-L205`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L139-L205) | **Bases:** `AbstractCompositeSet` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 38 prod, 50 test

Represents a set.

A set is a union of simple sets.

A set is simplified if no element is contained twice.

This class is a wrapper for the C++ class Set.

Beware that an empty set is an invariant of this class.
All elements are not consistent with invariants of this class.

.. attention::
    Use `from_simple_sets` class method to create a set from a list of simple sets, do not use the constructor directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cpp_object` | `rl.Set` | `field(default_factory=lambda: rl.Set(set(), set()))` |  |
| `simple_set_example` | `SetElement` | `field(init=False)` |  |
| `all_elements` | `tuple[Hashable]` | `field(init=False)` |  |

#### `Set.from_simple_sets`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L161-L174`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L161-L174) (14 LOC)

```python
@classmethod
def from_simple_sets(cls, *simple_sets: SetElement) -> Self
```

**Explanation (Inherited from `krrood.random_events.sigma_algebra.AbstractCompositeSet.from_simple_sets`):** Create a composite set from simple sets.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `*simple_sets`: `SetElement` — The simple sets that make up the union.

**Returns:** `Self` — Returns `instance`.

**Implementation Details:**
- Key calls: `len`, `rl.Set`, `set`, `tuple`, `cls.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 83)
- Overrides: `krrood.random_events.sigma_algebra.AbstractCompositeSet.from_simple_sets`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:667 (VariableConstraintWidget.get_constraint)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:130 (SetElement.as_composite_set)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:177 (Set._from_cpp)`, `krrood/krrood-random-events/src/krrood/random_events/set.py:187 (Set.from_iterable)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:193 (Symbolic.make_value)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_distributions.py:258 (test_symbolic_support)`, `test/krrood_test/test_random_events/test_bindings.py:29 (BindingsTestCase.test_intervals_with_bindings_but_in_old_class)`, `test/krrood_test/test_random_events/test_interval.py:125 (IntervalTestCase.test_simplify)`, `test/krrood_test/test_random_events/test_interval.py:127 (IntervalTestCase.test_simplify)`, `test/krrood_test/test_random_events/test_interval.py:138 (IntervalTestCase.test_intersection_with_self)` (+78 more)

#### `Set._from_cpp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L176-L182`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L176-L182) (7 LOC)

```python
def _from_cpp(self, *, cpp_object)
```

**Explanation (Inherited from `krrood.random_events.utils.CPPWrapper._from_cpp`):** Create a new instance of this class from a C++ object.

This method should also add fields that are python only to the instance that is
created. This cannot be a class method since the values of the python-only
fields are instance-specific.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`

**Returns:** Returns `Set.from_simple_sets(*[self.simple_set_example._from_cpp(cpp_object=cpp_simple_set) for cpp_simple_set in cpp_object.simple_sets])`.

**Implementation Details:**
- Key calls: `Set.from_simple_sets`, `self.simple_set_example._from_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/variable.py:166 (Symbolic._from_cpp)`

#### `Set.from_iterable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L185-L192`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L185-L192) (8 LOC)

```python
@classmethod
def from_iterable(cls, *, iterable: Iterable) -> Self
```

**Explanation:** Convenience factory classmethod constructing a composite `Set` containing all elements of `iterable`. Materializes `all_elements = tuple(iterable)` once so every generated `SetElement` shares the identical ordered universe tuple, then calls `cls.from_simple_sets(...)`. Heavily used cross-package in `experiments` (`BenchmarkDataset`, `complement_worst_case_experiment`, `RandomEventFactory.make_variables`) and `variable_from_name_and_type`.

**Parameters:**
- `iterable`: `Iterable`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_simple_sets`, `SetElement.from_data`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 7, dynamic: 6, tests: 79)
- Cross-package callers: `experiments/src/experiments/circuit_learning/datasets.py:104 (BenchmarkDataset.__post_init__)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:97 (disjoint_clause_event)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:122 (shared_dimension_event)`, `experiments/src/experiments/random_events_experiments/complement_worst_case_experiment.py:123 (shared_dimension_event)`, `experiments/src/experiments/random_events_experiments/scalability_experiment.py:124 (RandomEventFactory.make_variables)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:132 (ConditionEventTranslator.variables_of)` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:796 (UnderspecifiedParameters._extract_variables_from_primitive_krrood_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:836 (UnderspecifiedParameters._extract_variables_from_non_primitive_krrood_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:121 (infer_variables_from_dataframe)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/jpt/variables.py:117 (infer_variables_from_dataframe)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:644 (SumUnit.latent_variable)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:247 (variable_from_name_and_type)` (+1 more)
- Test references: `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:79 (three_state_variable)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:87 (two_state_variable)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:133 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:134 (test_circuit_of_a_tree_shaped_network_is_smaller_than_the_joint_table)`, `test/krrood_probabilistic_models_test/test_bayesian_networks/test_bayesian_network.py:165 (test_circuit_of_a_network_with_a_conditional_circuit)` (+74 more)

#### `Set.hash_map`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L195-L199`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L195-L199) (5 LOC)

```python
@cached_property
def hash_map(self) -> HashMap
```

**Explanation:** Cached property returning `{hash(elem): elem for elem in self.all_elements}`.

**Returns:** `HashMap` — A map that maps the hashes of each element in all_elements to the element.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 6, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/bayesian_network/bayesian_network.py:267 (ConditionalProbabilityTable.to_tabulate)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:486 (SymbolicDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:522 (SymbolicDistribution.univariate_support)`
- Test references: `test/krrood_test/test_random_events/test_set.py:121 (SetTestCase.test_hashmap)`

#### `Set.is_singleton`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/set.py:L201-L205`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/set.py#L201-L205) (5 LOC)

```python
def is_singleton(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the set contains exactly one element.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 10, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:513 (ExchangeablePartGrounder._undetermined_latents_partition_disjointly)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:639 (RelationalGrounding._is_concrete_statistic)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/helper.py:79 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:148 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:87 (ContinuousLayerWithDensity.type_of_truncated_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/utils.py:158 (event_compatible_for_truncation_with_singletons)` (+4 more)
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:351 (EventTestCase.test_several_points_are_not_a_singleton)`, `test/krrood_test/test_random_events/test_set.py:126 (SetTestCase.test_one_element_is_a_singleton)`, `test/krrood_test/test_random_events/test_set.py:127 (SetTestCase.test_one_element_is_a_singleton)`, `test/krrood_test/test_random_events/test_set.py:128 (SetTestCase.test_one_element_is_a_singleton)`
