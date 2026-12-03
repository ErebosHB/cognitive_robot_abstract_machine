[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.variable`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py) (281 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 4 classes, 2 top-level functions, 24 total functions/methods (24 active, 0 test-only, 0 unreferenced)

## Overview

Defines the typed random variable hierarchy wrapping C++ `random_events_lib` variable handles: abstract `Variable`, `Continuous` (domain `reals()`), `Integer` (ordered discrete integers over `reals()`), and `Symbolic` (unordered finite `Set` domain). Provides `make_value` parsers that coerce native Python values/iterables into domain composite sets, `compatible_types` (`int`, `float`, `bool`, `enum.Enum`), `variable_from_name_and_type` for automatic schema mapping, and `most_appropriate_variable_type` for union-type cardinality resolution.

> **Module docstring:** Random variables and the sets of values they can take.

## Contents

- **Top-Level Functions:** [`variable_from_name_and_type`](#variable_from_name_and_type), [`most_appropriate_variable_type`](#most_appropriate_variable_type)
- **Classes:** [`Variable`](#class-variable) (9 methods), [`Continuous`](#class-continuous) (4 methods), [`Symbolic`](#class-symbolic) (5 methods), [`Integer`](#class-integer) (4 methods)

## Top-Level Functions

### `variable_from_name_and_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L236-L255`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L236-L255) (20 LOC)

```python
def variable_from_name_and_type(name: str, type_: type) -> Variable
```

**Explanation:** Create a variable from a name and type.

**Parameters:**
- `name`: `str` — The name of the variable
- `type_`: `type` — The type of the variable

**Returns:** `Variable` — The created variable

**Implementation Details:**
- Key calls: `issubclass`, `Symbolic`, `Set.from_iterable`, `Integer`, `Continuous`, `assert_never`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:518 (UnderspecifiedParameters._handle_cause_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:544 (UnderspecifiedParameters._handle_confounder_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:618 (UnderspecifiedParameters._handle_literal_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:621 (UnderspecifiedParameters._handle_literal_attribute_match)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:664 (UnderspecifiedParameters._handle_compatible_type_literal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:729 (UnderspecifiedParameters._extract_variables_from_non_primitive_literal)` (+3 more)

### `most_appropriate_variable_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L258-L281`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L258-L281) (24 LOC)

```python
def most_appropriate_variable_type(union: Iterable[type]) -> type[Union[*compatible_types,]] | None
```

**Explanation:** Get the most appropriate type for a random events variable from a union of types.
The most appropriate type is the one, where the mathematical interpretation as set
has the highest cardinality.

**Parameters:**
- `union`: `Iterable[type]` — The union of types.

**Returns:** `type[Union[*compatible_types,]] | None` — The most appropriate type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:1193 (UnderspecifiedParameters._process_attribute_match_type)`

## Classes

### Class `Variable`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L35-L107`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L35-L107) | **Bases:** `CPPWrapper` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 19 test

Parent class for all random variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the variable. |
| `domain` | `AbstractCompositeSet` | `field(kw_only=True, default=None)` | The domain of the variable.  The domain is a composite set that can be used to create values of the variable. |

#### `Variable.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L52-L53`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L52-L53) (2 LOC)

```python
def __lt__(self, other: Self) -> bool
```

**Explanation:** Implements canonical ordering between random variables by delegating to `self.cpp_object < other.cpp_object`, enabling `SortedDict` and `SortedSet` ordering in `VariableMap` and `Event`.

**Parameters:**
- `other`: `Self`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Variable.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L55-L56`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L55-L56) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Hashes a `Variable` solely by `self.name.__hash__()`, making variables usable as keys in sets and maps keyed by variable identity.

**Returns:** `int`

**Implementation Details:**
- Key calls: `self.name.__hash__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Variable.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L58-L65`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L58-L65) (8 LOC)

```python
def __deepcopy__(self, memo: dict[int, Any] | None=None) -> Self
```

**Explanation:** Variables are immutable, so a deep copy shares them.

**Parameters:**
- `memo`: `dict[int, Any] | None` = `None` — The objects already copied during this deep copy, by their id.

**Returns:** `Self` — This variable.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_probabilistic_models_test/test_causal/test_causal_circuit_types.py:261 (probabilities_of)`

#### `Variable.__eq__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L67-L68`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L67-L68) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `Variable` instances for equality by delegating to `self.cpp_object == other.cpp_object`.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/gaussian.py:280 (TruncatedGaussianDistribution.__eq__)`

#### `Variable.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L70-L71`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L70-L71) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Formats a verbose string representation `'{ClassName}({name}, {domain})'` showing the variable's concrete type, name, and full domain.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Variable.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L73-L74`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L73-L74) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a concise developer representation `'{ClassName}({name})'` omitting the potentially large domain string.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Variable.is_numeric`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L78-L82`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L78-L82) (5 LOC)

```python
@property
@abstractmethod
def is_numeric(self)
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** Rather, this variable has a numeric domain or not.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Overridden by: `krrood.random_events.variable.Continuous.is_numeric`, `krrood.random_events.variable.Symbolic.is_numeric`, `krrood.random_events.variable.Integer.is_numeric`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/variable_constraint_widget.py:433 (VariableConstraintWidget.create_constraint_widget)`

#### `Variable._from_cpp`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L86-L95`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L86-L95) (10 LOC)

```python
@classmethod
@abstractmethod
def _from_cpp(cls, *, cpp_object)
```

**Explanation:** Create a variable from a C++ object.

**Parameters:**
- `cpp_object`

**Implementation Details:**
- Key calls: `type`, `Symbolic._from_cpp`, `Continuous._from_cpp`, `Integer._from_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.random_events.utils.CPPWrapper._from_cpp`
- Overridden by: `krrood.random_events.variable.Continuous._from_cpp`, `krrood.random_events.variable.Symbolic._from_cpp`, `krrood.random_events.variable.Integer._from_cpp`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:122 (SimpleEvent._from_cpp)`, `krrood/krrood-random-events/src/krrood/random_events/variable.py:166 (Symbolic._from_cpp)`

#### `Variable.make_value`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L98-L107`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L98-L107) (10 LOC)

```python
@abstractmethod
def make_value(self, *, value: Any) -> AbstractCompositeSet
```

**Explanation:** Create a value of the domain from an arbitrary value.

This method tries to parse the value and wrap it in a composite set.

**Parameters:**
- `value`: `Any` — The value.

**Returns:** `AbstractCompositeSet` — The value wrapped in a composite set.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 3)
- Overridden by: `krrood.random_events.variable.Continuous.make_value`, `krrood.random_events.variable.Symbolic.make_value`, `krrood.random_events.variable.Integer.make_value`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/relational/exchangeable_grounding.py:639 (RelationalGrounding._is_concrete_statistic)`, `krrood/krrood-random-events/src/krrood/random_events/product_algebra.py:112 (SimpleEvent._setitem_without_cpp)`
- Test references: `test/krrood_test/test_random_events/test_variable.py:65 (SymbolicTestCase.test_a_string_names_one_element_rather_than_the_characters_it_iterates_as)`, `test/krrood_test/test_random_events/test_variable.py:75 (SymbolicTestCase.test_a_member_of_a_string_valued_enum_names_one_element)`, `test/krrood_test/test_random_events/test_variable.py:87 (SymbolicTestCase.test_several_values_are_still_taken_as_several)`

### Class `Continuous`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L111-L141`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L111-L141) | **Bases:** `Variable` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Class for continuous random variables.

The domain of a continuous variable is the real line.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `domain` | `Interval` | `field(kw_only=True, default=reals())` |  |

#### `Continuous.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L120-L121`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L120-L121) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that instantiates and attaches the C++ handle `self.cpp_object = rl.Continuous(self.name)` for a real-valued continuous random variable.

**Implementation Details:**
- Mutates state: `self.cpp_object`
- Key calls: `rl.Continuous`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Continuous.is_numeric`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L124-L125`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L124-L125) (2 LOC)

```python
@property
def is_numeric(self)
```

**Explanation:** Read-only property returning `True`.

**Returns:** Rather, this variable has a numeric domain or not.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 4)
- Overrides: `krrood.random_events.variable.Variable.is_numeric`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:142 (ProbabilisticModelPlotWidget.set_model)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2213 (ProbabilisticCircuit.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2221 (ProbabilisticCircuit.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:430 (ProbabilisticModel.plot)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:192 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_test/test_eql/test_backends.py:191 (test_underspecified_parameters_with_partly_symbolic_expression)`, `test/krrood_test/test_eql/test_backends.py:193 (test_underspecified_parameters_with_partly_symbolic_expression)`, `test/krrood_test/test_eql/test_backends.py:195 (test_underspecified_parameters_with_partly_symbolic_expression)`

#### `Continuous._from_cpp`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L128-L129`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L128-L129) (2 LOC)

```python
@classmethod
def _from_cpp(cls, *, cpp_object)
```

**Explanation (Inherited from `krrood.random_events.variable.Variable._from_cpp`):** Create a variable from a C++ object.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`

**Returns:** Returns `cls(name=cpp_object.name)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overrides: `krrood.random_events.variable.Variable._from_cpp`, `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/variable.py:93 (Variable._from_cpp)`

#### `Continuous.make_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L131-L141`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L131-L141) (11 LOC)

```python
def make_value(self, *, value: Any) -> Interval
```

**Explanation (Inherited from `krrood.random_events.variable.Variable.make_value`):** Create a value of the domain from an arbitrary value.

This method tries to parse the value and wrap it in a composite set.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `value`: `Any` — The value.

**Returns:** `Interval` — The value wrapped in a composite set.

**Implementation Details:**
- Key calls: `isinstance`, `singleton`, `value.as_composite_set`, `closed`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 3)
- Overrides: `krrood.random_events.variable.Variable.make_value`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/variable.py:233 (Integer.make_value)`
- Test references: `test/krrood_test/test_random_events/test_variable.py:65 (SymbolicTestCase.test_a_string_names_one_element_rather_than_the_characters_it_iterates_as)`, `test/krrood_test/test_random_events/test_variable.py:75 (SymbolicTestCase.test_a_member_of_a_string_valued_enum_names_one_element)`, `test/krrood_test/test_random_events/test_variable.py:87 (SymbolicTestCase.test_several_values_are_still_taken_as_several)`

### Class `Symbolic`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L145-L208`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L145-L208) | **Bases:** `Variable` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Class for unordered, finite, discrete random variables.

The domain of a symbolic variable is a set.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `domain` | `Set` | `field(kw_only=True)` |  |

#### `Symbolic.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L154-L156`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L154-L156) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook for finite discrete `Symbolic` variables. Deep-copies `self.domain` to prevent aliasing mutations across variables sharing a domain template, then constructs `self.cpp_object = rl.Symbolic(self.name, self.domain.cpp_object)`.

**Implementation Details:**
- Mutates state: `self.cpp_object`, `self.domain`
- Key calls: `rl.Symbolic`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Symbolic.is_numeric`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L159-L160`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L159-L160) (2 LOC)

```python
@property
def is_numeric(self)
```

**Explanation:** Read-only property returning `False`.

**Returns:** Rather, this variable has a numeric domain or not.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 4)
- Overrides: `krrood.random_events.variable.Variable.is_numeric`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:142 (ProbabilisticModelPlotWidget.set_model)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2213 (ProbabilisticCircuit.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2221 (ProbabilisticCircuit.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:430 (ProbabilisticModel.plot)`
- Test references: `test/krrood_probabilistic_models_test/test_copying.py:192 (test_a_deep_copy_of_a_model_does_not_move_with_the_original)`, `test/krrood_test/test_eql/test_backends.py:191 (test_underspecified_parameters_with_partly_symbolic_expression)`, `test/krrood_test/test_eql/test_backends.py:193 (test_underspecified_parameters_with_partly_symbolic_expression)`, `test/krrood_test/test_eql/test_backends.py:195 (test_underspecified_parameters_with_partly_symbolic_expression)`

#### `Symbolic._from_cpp`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L163-L167`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L163-L167) (5 LOC)

```python
@classmethod
def _from_cpp(cls, *, cpp_object)
```

**Explanation (Inherited from `krrood.random_events.variable.Variable._from_cpp`):** Create a variable from a C++ object.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`

**Returns:** Returns `cls(name=cpp_object.name, domain=cpp_object.domain._from_cpp(cpp_object=cpp_object.domain))`.

**Implementation Details:**
- Key calls: `cls`, `cpp_object.domain._from_cpp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.random_events.variable.Variable._from_cpp`, `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/variable.py:91 (Variable._from_cpp)`

#### `Symbolic.make_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L169-L193`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L169-L193) (25 LOC)

```python
def make_value(self, *, value) -> Set
```

**Explanation:** Coerces a single symbolic value, `SetElement`, or iterable of values into a composite `Set` over `self.domain`. Treats strings, `SetElement`s, and non-iterables as single values via `names_one_element`, preserves existing `SetElement` items directly, matches raw Python values against `self.domain.simple_sets` (raising `ValueError` if any value is outside the domain), and returns `Set.from_simple_sets(*parsed_value)`.

**Inherited Contract (`krrood.random_events.variable.Variable.make_value`):** Create a value of the domain from an arbitrary value.

This method tries to parse the value and wrap it in a composite set.

**Parameters:**
- `value` — The value.

**Returns:** `Set` — The value wrapped in a composite set.

**Implementation Details:**
- Key calls: `Set.from_simple_sets`, `isinstance`, `parsed_value.append`, `len`, `ValueError`, `self.names_one_element`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 3)
- Overrides: `krrood.random_events.variable.Variable.make_value`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:489 (SymbolicDistribution.univariate_log_mode)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/distributions/distributions.py:523 (SymbolicDistribution.univariate_support)`
- Test references: `test/krrood_test/test_random_events/test_variable.py:65 (SymbolicTestCase.test_a_string_names_one_element_rather_than_the_characters_it_iterates_as)`, `test/krrood_test/test_random_events/test_variable.py:75 (SymbolicTestCase.test_a_member_of_a_string_valued_enum_names_one_element)`, `test/krrood_test/test_random_events/test_variable.py:87 (SymbolicTestCase.test_several_values_are_still_taken_as_several)`

#### `Symbolic.names_one_element`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L196-L208`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L196-L208) (13 LOC)

```python
@staticmethod
def names_one_element(*, value: Any) -> bool
```

**Explanation:** Whether a value stands for one element of this variable's domain rather than for
a collection of them.

A string is one value rather than the characters it iterates as, which is what a
member of a string-valued enum is; so is anything that is not iterable at all,
and an element itself.

**Parameters:**
- `value`: `Any` — The value given where this variable's value is expected.

**Returns:** `bool` — Whether it names one element.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/variable.py:170 (Symbolic.make_value)`

### Class `Integer`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L212-L233`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L212-L233) | **Bases:** `Variable` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 44 prod, 50 test

Class for ordered, discrete random variables.

The domain of an integer variable is the number line.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `domain` | `Interval` | `field(kw_only=True, default=reals())` |  |

#### `Integer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L221-L222`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L221-L222) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that instantiates and binds the C++ handle `self.cpp_object = rl.Integer(self.name)` for an ordered discrete integer variable.

**Implementation Details:**
- Mutates state: `self.cpp_object`
- Key calls: `rl.Integer`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Integer.is_numeric`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L225-L226`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L225-L226) (2 LOC)

```python
@property
def is_numeric(self)
```

**Explanation:** Read-only property returning `True`.

**Returns:** Rather, this variable has a numeric domain or not.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `krrood.random_events.variable.Variable.is_numeric`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/gui/plotting.py:142 (ProbabilisticModelPlotWidget.set_model)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2213 (ProbabilisticCircuit.apply_translation)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/rx/probabilistic_circuit.py:2221 (ProbabilisticCircuit.apply_scaling)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:430 (ProbabilisticModel.plot)`

#### `Integer._from_cpp`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L229-L230`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L229-L230) (2 LOC)

```python
@classmethod
def _from_cpp(cls, *, cpp_object)
```

**Explanation (Inherited from `krrood.random_events.variable.Variable._from_cpp`):** Create a variable from a C++ object.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cpp_object`

**Returns:** Returns `cls(name=cpp_object.name)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.random_events.variable.Variable._from_cpp`, `krrood.random_events.utils.CPPWrapper._from_cpp`
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/variable.py:95 (Variable._from_cpp)`

#### `Integer.make_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/variable.py:L232-L233`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py#L232-L233) (2 LOC)

```python
def make_value(self, *, value: Any) -> Interval
```

**Explanation:** Parses a raw integer, `SimpleInterval`, `Interval`, or 2-element bound iterable into a composite `Interval` by delegating directly to `Continuous.make_value(self, value=value)`.

**Inherited Contract (`krrood.random_events.variable.Variable.make_value`):** Create a value of the domain from an arbitrary value.

This method tries to parse the value and wrap it in a composite set.

**Parameters:**
- `value`: `Any` — The value.

**Returns:** `Interval` — The value wrapped in a composite set.

**Implementation Details:**
- Key calls: `Continuous.make_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 3)
- Overrides: `krrood.random_events.variable.Variable.make_value`
- Polymorphic/dynamic production references: `experiments/src/experiments/random_events_experiments/task_condition_survey/condition_event_translation.py:181 (ConditionEventTranslator.proposition_holds)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:295 (compute_aggregation_statistics)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:247 (WhereExpressionToRandomEventTranslator._translate_equal)`, `krrood/krrood-probabilistic/src/krrood/parametrization/random_events_translator.py:262 (WhereExpressionToRandomEventTranslator._translate_not_equal)`
- Test references: `test/krrood_test/test_random_events/test_variable.py:65 (SymbolicTestCase.test_a_string_names_one_element_rather_than_the_characters_it_iterates_as)`, `test/krrood_test/test_random_events/test_variable.py:75 (SymbolicTestCase.test_a_member_of_a_string_valued_enum_names_one_element)`, `test/krrood_test/test_random_events/test_variable.py:87 (SymbolicTestCase.test_several_values_are_still_taken_as_several)`
