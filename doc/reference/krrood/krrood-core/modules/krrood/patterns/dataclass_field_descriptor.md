[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.dataclass_field_descriptor`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py) (113 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements the standardized descriptor pattern for dataclass fields backed by external or computed storage: abstract `DataclassFieldDescriptor` (implementing `__get__`/`__set__` via abstract `read()` and `write()` methods) and `DataclassFieldDescriptorOwner(Mixin)`. `DataclassFieldDescriptorOwner.__init_subclass__` rewrites subclass re-declarations of inherited descriptor-managed fields into `default_factory`-backed `dataclasses.Field` objects so `@dataclass` never overwrites the inherited descriptor with a plain class attribute.

> **Module docstring:** Dataclass fields whose value is kept somewhere other than the instance's own attribute.

## Contents

- **Classes:** [`DataclassFieldDescriptor`](#class-dataclassfielddescriptor) (4 methods), [`DataclassFieldDescriptorOwner`](#class-dataclassfielddescriptorowner) (3 methods)

## Classes

### Class `DataclassFieldDescriptor`

**Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L20-L60`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L20-L60) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 14 prod, 4 test

A data descriptor that manages a field of a dataclass and keeps the field's value
where `read` and `write` say.

The field stays an ordinary dataclass field, declared with any default and
`dataclasses.field` arguments. Assign the descriptor to the field's name on
the class once the class is created, e.g. `Owner.value = KeptInStorage()`. The
class inherits `DataclassFieldDescriptorOwner`, so its subclasses keep the
descriptor.

#### `DataclassFieldDescriptor.read`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L33-L37`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L33-L37) (5 LOC)

```python
@abstractmethod
def read(self, *, instance: Any) -> Any
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `instance`: `Any` — The instance that owns the field.

**Returns:** `Any` — The value of the field.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.exceptions.CauseLink.read`, `krrood.exceptions.ContextLink.read`, `krrood.ontomatic.property_descriptor.property_descriptor.PropertyDescriptor.read`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:54 (DataclassFieldDescriptor.__get__)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:97 (CodeStyleRules)`

#### `DataclassFieldDescriptor.write`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L40-L46`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L40-L46) (7 LOC)

```python
@abstractmethod
def write(self, *, instance: Any, value: Any) -> None
```

**Explanation:** Keep the value of the field.

**Parameters:**
- `instance`: `Any` — The instance that owns the field.
- `value`: `Any` — The new value of the field.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.exceptions.CauseLink.write`, `krrood.exceptions.ContextLink.write`, `krrood.ontomatic.property_descriptor.property_descriptor.PropertyDescriptor.write`
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:60 (DataclassFieldDescriptor.__set__)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/shipped_rules/code_style.py:98 (CodeStyleRules)`

#### `DataclassFieldDescriptor.__get__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L48-L54`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L48-L54) (7 LOC)

```python
def __get__(self, instance: Any | None, owner: type | None=None) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `instance`: `Any | None`
- `owner`: `type | None` = `None`

**Returns:** `Any` — The value of the field, or the descriptor itself when read on the class.

**Implementation Details:**
- Key calls: `self.read`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:65 (FactoryMethodMarker.__get__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:375 (ExpressionMemberOrDomainField.__get__)`

#### `DataclassFieldDescriptor.__set__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L56-L60`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L56-L60) (5 LOC)

```python
def __set__(self, instance: Any, value: Any) -> None
```

**Explanation:** Write the value of the field.

**Parameters:**
- `instance`: `Any`
- `value`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.write`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1091 (Query._parent_)`

### Class `DataclassFieldDescriptorOwner`

**Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L66-L113`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L66-L113) | **Bases:** `Mixin` | **Class references:** 6 prod, 3 test

A dataclass whose fields `DataclassFieldDescriptor` instances may manage.

A subclass may declare such a field again, with a default of its own, without one,
or with a narrower type, and the field stays managed by the inherited descriptor.

#### `DataclassFieldDescriptorOwner.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L74-L85`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L74-L85) (12 LOC)

```python
def __init_subclass__(cls, **kwargs: Any) -> None
```

**Explanation:** Turn every field this subclass declares over an inherited descriptor into a
`dataclasses.Field` that leaves no class attribute in its place.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `vars(cls).get`, `vars`, `isinstance`, `cls._inherited_attribute`, `setattr`, `cls._field_without_class_attribute`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.parametrization.feature_extraction.aggregations.AggregationStatistic.__init_subclass__`
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/aggregations.py:163 (AggregationStatistic.__init_subclass__)`

#### `DataclassFieldDescriptorOwner._inherited_attribute`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L88-L97`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L88-L97) (10 LOC)

```python
@classmethod
def _inherited_attribute(cls, *, name: str) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The name of an attribute.

**Returns:** `Any` — The attribute the nearest base class defines under the name, or `None` if no base class does.

**Implementation Details:**
- Key calls: `next`, `vars`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:82 (DataclassFieldDescriptorOwner.__init_subclass__)`

#### `DataclassFieldDescriptorOwner._field_without_class_attribute`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:L100-L113`](../../../../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py#L100-L113) (14 LOC)

```python
@classmethod
def _field_without_class_attribute(cls, *, name: str) -> Field
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The name of a field this class declares.

**Returns:** `Field` — The field's declaration with its default given by a factory, which `dataclasses.dataclass` does not set as a class attribute.

**Implementation Details:**
- Key calls: `repeat`, `isinstance`, `field`, `vars(cls).get`, `vars`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py:85 (DataclassFieldDescriptorOwner.__init_subclass__)`
