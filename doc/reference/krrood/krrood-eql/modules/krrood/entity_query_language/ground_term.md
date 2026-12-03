[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.ground_term`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py) (487 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 11 classes, 0 top-level functions, 40 total functions/methods (40 active, 0 test-only, 0 unreferenced)

## Overview

Defines canonical ground terms (`GroundTerm`, `AttributeTerm`, `IndexTerm`, `CallTerm`, `BoundValueTerm`), identity wrappers (`ObjectIdentity`, `FunctionKey`, `TermValue`), `GroundTermExpression`, and the `TermReader` / `LiveTermReader` state-reading interface. Enables EQL queries to evaluate cleanly against either live Python objects or hypothetical/planning states (consumed heavily by `krrood-planning`).

> **Module docstring:** Ground terms - a function applied to concrete arguments - the expressions that read
them, and how an evaluation reads their values.

## Contents

- **Classes:** [`TermValue`](#class-termvalue) (0 methods), [`ObjectIdentity`](#class-objectidentity) (2 methods), [`FunctionKey`](#class-functionkey) (0 methods), [`GroundTerm`](#class-groundterm) (12 methods), [`AttributeTerm`](#class-attributeterm) (7 methods), [`IndexTerm`](#class-indexterm) (5 methods), [`CallTerm`](#class-callterm) (5 methods), [`BoundValueTerm`](#class-boundvalueterm) (1 methods), [`GroundTermExpression`](#class-groundtermexpression) (2 methods), [`TermReader`](#class-termreader) (3 methods), [`LiveTermReader`](#class-livetermreader) (3 methods)

## Classes

### Class `TermValue`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L44-L52`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L44-L52) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 13 prod, 3 test

The value a ground term has, where it has one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` | *(required)* | The value, which may itself be `None`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectIdentity`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L56-L72`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L56-L72) | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 3 prod, 8 test

The identity of an object, which no other object shares, however the two compare.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `identified_object` | `Any` | *(required)* | The object. |

#### `ObjectIdentity.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L66-L69`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L66-L69) (4 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Compares two `ObjectIdentity` wrappers strictly by Python object identity (`self.identified_object is other.identified_object`), returning `NotImplemented` for non-`ObjectIdentity` operands. Prevents overridden domain `__eq__` methods (or unhashable objects) from colliding inside `TermReader` lookup maps.

**Parameters:**
- `other`: `object`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ObjectIdentity.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L71-L72`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L71-L72) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Hashes an `ObjectIdentity` wrapper by `id(self.identified_object)` to stay consistent with identity-based `__eq__`. Allows arbitrary live domain instances—even mutable or unhashable ones—to act as stable keys inside `GroundTerm` keys.

**Returns:** `int`

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `FunctionKey`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L76-L90`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L76-L90) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 0 test

What identifies the function of a ground term, independently of its arguments.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `term_type` | `type[GroundTerm]` | *(required)* | The class of the ground term, which tells apart an attribute, an index and a call of the same function. |
| `function` | `Hashable` | *(required)* | What the ground term applies to its arguments. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GroundTerm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L94-L195`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L94-L195) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 27 prod, 3 test

A function applied to concrete arguments.

Two ground terms are equal when they apply the same function to the same arguments,
however the arguments were passed and including defaults that were left out. The
object a ground term belongs to - an attribute's instance, an index's container, a
method's receiver - is compared by identity. Every other argument is compared with
`==` where it is hashable, and by identity where it is not.

>>> def area(width: float, height: float = 1.0) -> float:
...     return width * height
>>> CallTerm(callee=area, arguments=CallArguments(positional=(2.0,))) == CallTerm(
...     callee=area, arguments=CallArguments(keyword={"width": 2.0, "height": 1.0})
... )
True
>>> CallTerm(callee=area, arguments=CallArguments(positional=(2.0,))).live_value()
2.0

#### `GroundTerm.function`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L116-L120`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L116-L120) (5 LOC)

```python
@property
@abstractmethod
def function(self) -> Hashable
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Hashable` — What this ground term applies to its arguments, the same for every argument it is applied to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.function`, `krrood.entity_query_language.ground_term.IndexTerm.function`, `krrood.entity_query_language.ground_term.CallTerm.function`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:136 (GroundTerm.function_key)`

#### `GroundTerm.normalized_arguments`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L124-L128`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L124-L128) (5 LOC)

```python
@property
@abstractmethod
def normalized_arguments(self) -> tuple[Hashable, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[Hashable, ...]` — The arguments of the application, the same for every way of writing it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.normalized_arguments`, `krrood.entity_query_language.ground_term.IndexTerm.normalized_arguments`, `krrood.entity_query_language.ground_term.CallTerm.normalized_arguments`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:144 (GroundTerm._key_)`

#### `GroundTerm.function_key`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L131-L136`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L131-L136) (6 LOC)

```python
@cached_property
def function_key(self) -> FunctionKey
```

**Explanation:** Cached property returning `FunctionKey(term_type=type(self), function=self.function)`.

**Returns:** `FunctionKey` — What identifies the function of this ground term, independently of its arguments.

**Implementation Details:**
- Key calls: `FunctionKey`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:144 (GroundTerm._key_)`, `krrood/krrood-planning/src/krrood/planning/state.py:265 (State.value_of_term)`

#### `GroundTerm._key_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L139-L144`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L139-L144) (6 LOC)

```python
@cached_property
def _key_(self) -> tuple[Hashable, ...]
```

**Explanation:** Cached property returning `(self.function_key, self.normalized_arguments)`.

**Returns:** `tuple[Hashable, ...]` — What identifies this ground term, independently of how its arguments were passed.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 12, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:147 (GroundTerm.__eq__)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:150 (GroundTerm.__hash__)`

#### `GroundTerm.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L146-L147`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L146-L147) (2 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Compares two `GroundTerm` objects by checking `isinstance(other, GroundTerm)` and structural equality of their canonical tuple keys (`self._key_ == other._key_`). Used by state/snapshot `TermReader` dictionaries to match ground attribute, index, call, and predicate terms.

**Parameters:**
- `other`: `object`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GroundTerm.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L149-L150`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L149-L150) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Hashes a `GroundTerm` using `hash(self._key_)` so ground terms representing identical `(object identity, attribute/key/call arguments)` queries map to the same slot in cached state tables.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GroundTerm.has_live_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L152-L156`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L152-L156) (5 LOC)

```python
def has_live_value(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this ground term currently has a value.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.has_live_value`, `krrood.entity_query_language.ground_term.IndexTerm.has_live_value`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:193 (GroundTerm.live_term_value)`, `krrood/krrood-planning/src/krrood/planning/fact.py:156 (Fact.check_term_can_change)`

#### `GroundTerm.setting_runs_code`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L158-L163`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L158-L163) (6 LOC)

```python
def setting_runs_code(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether setting this ground term on a live object runs code of the object's class, which may change more than this ground term.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.setting_runs_code`, `krrood.entity_query_language.ground_term.IndexTerm.setting_runs_code`
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/fact.py:158 (Fact.check_term_can_change)`

#### `GroundTerm.accepts_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L165-L171`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L165-L171) (7 LOC)

```python
def accepts_value(self, *, value: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value this ground term may be given.

**Returns:** `bool` — Whether *value* is of the type the class diagram declares for this ground term, `True` where it declares none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.accepts_value`
- Polymorphic/dynamic production references: `krrood/krrood-planning/src/krrood/planning/fact.py:143 (Fact.assignments)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:381 (test_field_accepts_values_of_its_declared_type)`

#### `GroundTerm.accepts_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L173-L180`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L173-L180) (8 LOC)

```python
def accepts_element(self, *, element: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `element`: `Any` — A value that may be inserted into the collection this ground term holds.

**Returns:** `bool` — Whether *element* is of the element type the class diagram declares for this ground term, `True` where it declares none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.accepts_element`
- Polymorphic/dynamic production references: `krrood/krrood-planning/src/krrood/planning/effect.py:199 (ElementInsertion.change_of_binding)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:403 (test_field_accepts_elements_of_the_collection_it_declares)`

#### `GroundTerm.live_value`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L183-L187`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L183-L187) (5 LOC)

```python
@abstractmethod
def live_value(self) -> Any
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Any` — The value this ground term currently has, where `has_live_value` holds.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.AttributeTerm.live_value`, `krrood.entity_query_language.ground_term.IndexTerm.live_value`, `krrood.entity_query_language.ground_term.CallTerm.live_value`, `krrood.entity_query_language.ground_term.BoundValueTerm.live_value`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:195 (GroundTerm.live_term_value)`

#### `GroundTerm.live_term_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L189-L195`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L189-L195) (7 LOC)

```python
def live_term_value(self) -> TermValue | None
```

**Explanation:** Implementation defined in source.

**Returns:** `TermValue | None` — The value this ground term currently has, or `None` when it has none.

**Implementation Details:**
- Key calls: `TermValue`, `self.live_value`, `self.has_live_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:481 (LiveTermReader.value_of_term)`, `krrood/krrood-planning/src/krrood/planning/state.py:266 (State.value_of_term)`, `krrood/krrood-planning/src/krrood/planning/state.py:270 (State.value_of_term)`

### Class `AttributeTerm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L199-L258`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L199-L258) | **Bases:** `GroundTerm` | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 4 prod, 12 test

One attribute of an instance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `Any` | *(required)* | The instance whose attribute this is. |
| `attribute_name` | `str` | *(required)* | The name of the attribute. |

#### `AttributeTerm.function`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L215-L216`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L215-L216) (2 LOC)

```python
@property
def function(self) -> str
```

**Explanation:** Read-only property returning `self.attribute_name`.

**Returns:** `str` — What this ground term applies to its arguments, the same for every argument it is applied to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.function`

#### `AttributeTerm.normalized_arguments`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L219-L220`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L219-L220) (2 LOC)

```python
@property
def normalized_arguments(self) -> tuple[Hashable, ...]
```

**Explanation:** Read-only property returning `(ObjectIdentity(identified_object=self.instance),)`.

**Returns:** `tuple[Hashable, ...]` — The arguments of the application, the same for every way of writing it.

**Implementation Details:**
- Key calls: `ObjectIdentity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.normalized_arguments) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.normalized_arguments`

#### `AttributeTerm.has_live_value`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L222-L223`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L222-L223) (2 LOC)

```python
def has_live_value(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this ground term currently has a value.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.has_live_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.has_live_value`

#### `AttributeTerm.setting_runs_code`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L225-L239`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L225-L239) (15 LOC)

```python
def setting_runs_code(self) -> bool
```

**Explanation:** Setting runs code where the class overrides
`object.__setattr__`, other than to freeze a dataclass, or where
the attribute is a descriptor with a setter that is neither a slot nor
a read-only property.

**Returns:** `bool` — Whether setting this ground term on a live object runs code of the object's class, which may change more than this ground term.

**Implementation Details:**
- Key calls: `hasattr`, `type`, `isinstance`, `inspect.getattr_static`, `is_dataclass`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.setting_runs_code) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.setting_runs_code`

#### `AttributeTerm.accepts_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L241-L247`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L241-L247) (7 LOC)

```python
def accepts_value(self, *, value: Any) -> bool
```

**Explanation:** `GroundTerm.accepts_value`, with the type the class diagram declares for
the field of this attribute.

**Parameters:**
- `value`: `Any` — A value this ground term may be given.

**Returns:** `bool` — Whether *value* is of the type the class diagram declares for this ground term, `True` where it declares none.

**Implementation Details:**
- Key calls: `wrapped_field.accepts_value`, `get_wrapped_field`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.accepts_value`
- Polymorphic/dynamic production references: `krrood/krrood-planning/src/krrood/planning/fact.py:143 (Fact.assignments)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:381 (test_field_accepts_values_of_its_declared_type)`

#### `AttributeTerm.accepts_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L249-L255`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L249-L255) (7 LOC)

```python
def accepts_element(self, *, element: Any) -> bool
```

**Explanation:** `GroundTerm.accepts_element`, with the element type the class diagram
declares for the field of this attribute.

**Parameters:**
- `element`: `Any` — A value that may be inserted into the collection this ground term holds.

**Returns:** `bool` — Whether *element* is of the element type the class diagram declares for this ground term, `True` where it declares none.

**Implementation Details:**
- Key calls: `wrapped_field.accepts_element`, `get_wrapped_field`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.accepts_element`
- Polymorphic/dynamic production references: `krrood/krrood-planning/src/krrood/planning/effect.py:199 (ElementInsertion.change_of_binding)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:403 (test_field_accepts_elements_of_the_collection_it_declares)`

#### `AttributeTerm.live_value`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L257-L258`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L257-L258) (2 LOC)

```python
def live_value(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The value this ground term currently has, where `has_live_value` holds.

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.live_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.live_value`

### Class `IndexTerm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L262-L312`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L262-L312) | **Bases:** `GroundTerm` | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 7 prod, 0 test

The element a container stores under a key.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container` | `Any` | *(required)* | The object that stores the element, such as a sequence or a mapping: anything that supports reading an element by key, whether or not it supports assigning one. |
| `key` | `Any` | *(required)* | The key the element is stored under. |

#### `IndexTerm.function`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L279-L280`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L279-L280) (2 LOC)

```python
@property
def function(self) -> Callable[[Any, Any], Any]
```

**Explanation:** Read-only property returning `operator.getitem`.

**Returns:** `Callable[[Any, Any], Any]` — What this ground term applies to its arguments, the same for every argument it is applied to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.function`

#### `IndexTerm.normalized_arguments`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L283-L286`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L283-L286) (4 LOC)

```python
@property
def normalized_arguments(self) -> tuple[Hashable, ...]
```

**Explanation:** Read-only property returning `(ObjectIdentity(identified_object=self.container), ensure_hashable(self.key))`.

**Returns:** `tuple[Hashable, ...]` — The arguments of the application, the same for every way of writing it.

**Implementation Details:**
- Key calls: `ObjectIdentity`, `ensure_hashable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.normalized_arguments) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.normalized_arguments`

#### `IndexTerm.setting_runs_code`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L288-L298`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L288-L298) (11 LOC)

```python
def setting_runs_code(self) -> bool
```

**Explanation:** Setting runs code where the container's class defines its own item assignment
instead of inheriting a builtin one, and never where it has no item assignment.

**Returns:** `bool` — Whether setting this ground term on a live object runs code of the object's class, which may change more than this ground term.

**Implementation Details:**
- Key calls: `isinstance`, `inspect.getattr_static`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.setting_runs_code) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.setting_runs_code`

#### `IndexTerm.has_live_value`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L300-L309`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L300-L309) (10 LOC)

```python
def has_live_value(self) -> bool
```

**Explanation:** A container that is neither a mapping nor a sequence is assumed to store every
key.

**Returns:** `bool` — Whether this ground term currently has a value.

**Implementation Details:**
- Key calls: `isinstance`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.has_live_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.has_live_value`

#### `IndexTerm.live_value`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L311-L312`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L311-L312) (2 LOC)

```python
def live_value(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The value this ground term currently has, where `has_live_value` holds.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.live_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.live_value`

### Class `CallTerm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L316-L392`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L316-L392) | **Bases:** `GroundTerm` | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 14 prod, 7 test

The result of calling a function, method or class.

A bound method is its function called with the receiver first, and a function
decorated with `krrood.entity_query_language.predicate.symbolic_function` is
the function it wraps.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `callee` | `Callable[..., Any]` | *(required)* | What is called. |
| `arguments` | `CallArguments` | `field(default_factory=CallArguments)` | The arguments of the call, as they were passed. |

#### `CallTerm.from_call`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L336-L353`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L336-L353) (18 LOC)

```python
@classmethod
def from_call(cls, *, callee: Callable[..., Any], arguments: CallArguments) -> CallTerm
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `callee`: `Callable[..., Any]` — A function, a bound method, a class, or a function decorated with `krrood.entity_query_language.predicate.symbolic_function`.
- `arguments`: `CallArguments` — The arguments of the call.

**Returns:** `CallTerm` — The result of calling *callee* with *arguments*, as queries reach it.

**Implementation Details:**
- Key calls: `CallTerm`, `inspect.unwrap`, `inspect.isclass`, `issubclass`, `BoundValueTerm`, `inspect.ismethod`, `CallArguments`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1005 (CallWithValueArguments._ground_term_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1067 (CallWithExpressionArguments._call_term_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:495 (InstantiatedVariable._ground_term_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:526 (InstantiatedVariable._instantiate_using_child_variables_and_yield_results_)`
- Test references: `test/krrood_test/test_eql/test_ground_term.py:57 (test_method_call_is_one_ground_term_whether_its_receiver_is_bound_or_passed)`, `test/krrood_test/test_eql/test_ground_term.py:54 (test_method_call_is_one_ground_term_whether_its_receiver_is_bound_or_passed)`, `test/krrood_test/test_eql/test_ground_term.py:71 (test_method_calls_on_equal_receivers_are_different_ground_terms)`, `test/krrood_test/test_eql/test_ground_term.py:68 (test_method_calls_on_equal_receivers_are_different_ground_terms)`, `test/krrood_test/test_eql/test_ground_term.py:88 (test_function_compares_its_arguments_by_value)` (+1 more)

#### `CallTerm.function`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L356-L357`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L356-L357) (2 LOC)

```python
@property
def function(self) -> Hashable
```

**Explanation:** Read-only property returning `ensure_hashable(self.callee)`.

**Returns:** `Hashable` — What this ground term applies to its arguments, the same for every argument it is applied to.

**Implementation Details:**
- Key calls: `ensure_hashable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.function`

#### `CallTerm.normalized_arguments`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L360-L373`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L360-L373) (14 LOC)

```python
@property
def normalized_arguments(self) -> tuple[Hashable, ...]
```

**Explanation:** Passing an argument by position or by name, or leaving out one that has a
default, gives the same arguments.

**Returns:** `tuple[Hashable, ...]` — The arguments of the application, the same for every way of writing it.

**Implementation Details:**
- Key calls: `ObjectIdentity`, `self._first_argument_is_receiver`, `arguments.key_by`, `CallSignature.from_callable(callee=self.callee).bind`, `CallSignature.from_callable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.normalized_arguments) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.normalized_arguments`

#### `CallTerm._first_argument_is_receiver`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L375-L389`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L375-L389) (15 LOC)

```python
def _first_argument_is_receiver(self, *, arguments: CallArguments) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `CallArguments` — The arguments of the call, bound to the signature.

**Returns:** `bool` — Whether `callee` is a method the class of the first argument defines, so the first argument is its receiver.

**Implementation Details:**
- Key calls: `isinstance`, `inspect.unwrap`, `inspect.getattr_static`, `type`, `inspect.isfunction`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:369 (CallTerm.normalized_arguments)`

#### `CallTerm.live_value`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L391-L392`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L391-L392) (2 LOC)

```python
def live_value(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The value this ground term currently has, where `has_live_value` holds.

**Implementation Details:**
- Key calls: `self.callee`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.live_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.GroundTerm.live_value`
- Overridden by: `krrood.entity_query_language.ground_term.BoundValueTerm.live_value`

### Class `BoundValueTerm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L396-L413`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L396-L413) | **Bases:** `CallTerm` | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 1 prod, 0 test

The bound value of applying a
`krrood.entity_query_language.core.bound_value.HasBoundValue` class, such as a
predicate or a symbolic function class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `callee` | `type[HasBoundValue]` | *(required)* | The class that is applied. |

#### `BoundValueTerm.live_value`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L408-L413`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L408-L413) (6 LOC)

```python
def live_value(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The value this ground term currently has, where `has_live_value` holds.

**Implementation Details:**
- Key calls: `self.callee._bound_value_`, `CallSignature.from_callable(callee=self.callee).bind_by_name`, `CallSignature.from_callable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.GroundTerm.live_value) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.CallTerm.live_value`, `krrood.entity_query_language.ground_term.GroundTerm.live_value`

### Class `GroundTermExpression`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L421-L440`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L421-L440) | **Bases:** `Generic[GroundTermType, T]`, `SubClassSafeGeneric` | **Class references:** 11 prod, 2 test

An expression whose value, for each binding of its operands, is the value of one
ground term of the bound ground term type, a value of the bound value type.

#### `GroundTermExpression._ground_term_operands_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L429-L432`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L429-L432) (4 LOC)

```python
@property
@abstractmethod
def _ground_term_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[SymbolicExpression, ...]` — The expressions whose values are the arguments of the ground term.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.SingleValueMapping._ground_term_operands_`, `krrood.entity_query_language.core.mapped_variable.IndexByExpression._ground_term_operands_`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._ground_term_operands_`, `krrood.entity_query_language.core.variable.InstantiatedVariable._ground_term_operands_`
- Intra-package callers: `krrood/krrood-planning/src/krrood/planning/effect.py:184 (ElementInsertion.selected_expressions)`, `krrood/krrood-planning/src/krrood/planning/effect.py:194 (ElementInsertion.change_of_binding)`, `krrood/krrood-planning/src/krrood/planning/fact.py:99 (Fact.selected_expressions)`, `krrood/krrood-planning/src/krrood/planning/fact.py:111 (Fact.ground_term)`, `krrood/krrood-planning/src/krrood/planning/fact.py:131 (Fact.assignments)`

#### `GroundTermExpression._ground_term_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L435-L440`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L435-L440) (6 LOC)

```python
@abstractmethod
def _ground_term_(self, *, operand_values: tuple[Any, ...]) -> GroundTermType
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `operand_values`: `tuple[Any, ...]` — One value of each of `_ground_term_operands_`, in the same order.

**Returns:** `GroundTermType` — The ground term this expression reads for *operand_values*.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.core.mapped_variable.Attribute._ground_term_`, `krrood.entity_query_language.core.mapped_variable.IndexByValue._ground_term_`, `krrood.entity_query_language.core.mapped_variable.IndexByExpression._ground_term_`, `krrood.entity_query_language.core.mapped_variable.CallWithValueArguments._ground_term_`, `krrood.entity_query_language.core.mapped_variable.CallWithExpressionArguments._ground_term_`, `krrood.entity_query_language.core.variable.InstantiatedVariable._ground_term_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:761 (SingleValueMapping._apply_mapping_)`, `krrood/krrood-planning/src/krrood/planning/effect.py:192 (ElementInsertion.change_of_binding)`, `krrood/krrood-planning/src/krrood/planning/fact.py:114 (Fact.ground_term)`, `krrood/krrood-planning/src/krrood/planning/fact.py:134 (Fact.assignments)`

### Class `TermReader`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L446-L471`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L446-L471) | **Bases:** `Interface` | **Class references:** 25 prod, 2 test

Reads the value of a ground term, and the instances of a type, during an evaluation.

#### `TermReader.value_of_term`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L452-L456`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L452-L456) (5 LOC)

```python
@abstractmethod
def value_of_term(self, *, term: GroundTerm) -> TermValue | None
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `term`: `GroundTerm` — The ground term to read.

**Returns:** `TermValue | None` — The value of *term*, or `None` when it has none.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.LiveTermReader.value_of_term`, `krrood.planning.state.State.value_of_term`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/evaluation_context.py:418 (EvaluationContext.current_value_of_term)`

#### `TermReader.existing_values`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L459-L463`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L459-L463) (5 LOC)

```python
@abstractmethod
def existing_values(self, *, values: Iterable[T]) -> Iterator[T]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `values`: `Iterable[T]` — Values of a domain, as the live objects hold them.

**Returns:** `Iterator[T]` — The values of *values* that exist in the evaluation, in their order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.LiveTermReader.existing_values`, `krrood.planning.state.State.existing_values`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:139 (ExistingValues.__iter__)`

#### `TermReader.added_instances_of`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L466-L471`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L466-L471) (6 LOC)

```python
@abstractmethod
def added_instances_of(self, *, type_: type[T]) -> Iterator[T]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `type_`: `type[T]` — The type whose instances to read.

**Returns:** `Iterator[T]` — The instances of *type_* that exist in the evaluation in addition to the live ones.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.ground_term.LiveTermReader.added_instances_of`, `krrood.planning.state.State.added_instances_of`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:169 (InstancesOfType.__iter__)`

### Class `LiveTermReader`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L475-L487`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L475-L487) | **Bases:** `TermReader` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Reads the value a ground term currently has on the live objects.

#### `LiveTermReader.value_of_term`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L480-L481`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L480-L481) (2 LOC)

```python
def value_of_term(self, *, term: GroundTerm) -> TermValue | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `term`: `GroundTerm` — The ground term to read.

**Returns:** `TermValue | None` — The value of *term*, or `None` when it has none.

**Implementation Details:**
- Key calls: `term.live_term_value`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.TermReader.value_of_term) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.ground_term.TermReader.value_of_term`
- Test references: `test/krrood_test/dataset/term_readers.py:36 (AssignedValueReader.value_of_term)`

#### `LiveTermReader.existing_values`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L483-L484`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L483-L484) (2 LOC)

```python
def existing_values(self, *, values: Iterable[T]) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `values`: `Iterable[T]` — Values of a domain, as the live objects hold them.

**Returns:** `Iterator[T]` — The values of *values* that exist in the evaluation, in their order.

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.TermReader.existing_values) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.TermReader.existing_values`

#### `LiveTermReader.added_instances_of`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:L486-L487`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py#L486-L487) (2 LOC)

```python
def added_instances_of(self, *, type_: type[T]) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type[T]` — The type whose instances to read.

**Returns:** `Iterator[T]` — The instances of *type_* that exist in the evaluation in addition to the live ones.

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.ground_term.TermReader.added_instances_of) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.ground_term.TermReader.added_instances_of`
