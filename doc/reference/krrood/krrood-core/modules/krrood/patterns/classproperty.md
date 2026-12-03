[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.classproperty`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/classproperty.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/classproperty.py) (42 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Implements the generic `classproperty[T]` descriptor allowing class-level read-only constants and computed attributes to be accessed directly on classes (`MyClass.attr`) instead of module globals or `ClassVar` literals. Propagates `__isabstractmethod__` from the wrapped getter so `abc.ABCMeta` enforces abstract `@classproperty` declarations on subclasses just like standard `@property`.

> **Module docstring:** A property read on the class rather than on an instance.

## Contents

- **Classes:** [`classproperty`](#class-classproperty) (3 methods)

## Classes

### Class `classproperty`

**Source:** [`krrood/krrood-core/src/krrood/patterns/classproperty.py:L14-L42`](../../../../../../../krrood/krrood-core/src/krrood/patterns/classproperty.py#L14-L42) | **Bases:** `Generic[T]` | **Class references:** 50 prod, 50 test

A decorator that allows a class method to be accessed as a property.

#### `classproperty.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/classproperty.py:L19-L28`](../../../../../../../krrood/krrood-core/src/krrood/patterns/classproperty.py#L19-L28) (10 LOC)

```python
def __init__(self, fget: Callable[[type[Any]], T]) -> None
```

**Explanation:** Stores the accessor function invoked when the property is read on the owning
class.

**Parameters:**
- `fget`: `Callable[[type[Any]], T]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.fget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:65 (TypeResolutionError.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:279 (SymbolicCallable._construct_normally_)`

#### `classproperty.__isabstractmethod__`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/patterns/classproperty.py:L31-L36`](../../../../../../../krrood/krrood-core/src/krrood/patterns/classproperty.py#L31-L36) (6 LOC)

```python
@property
def __isabstractmethod__(self) -> bool
```

**Explanation:** Whether the accessor is abstract, so that an abstract base class records the
classproperty among its abstract methods, as it does a `property`.

**Returns:** `bool` — Returns `vars(self.fget).get('__isabstractmethod__', False)`.

**Implementation Details:**
- Key calls: `vars(self.fget).get`, `vars`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `classproperty.__get__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/classproperty.py:L38-L42`](../../../../../../../krrood/krrood-core/src/krrood/patterns/classproperty.py#L38-L42) (5 LOC)

```python
def __get__(self, instance: Any, owner: type[Any] | None=None) -> T
```

**Explanation:** Returns the property value by invoking the accessor with the owning class.

**Parameters:**
- `instance`: `Any`
- `owner`: `type[Any] | None` = `None`

**Returns:** `T` — Returns `self.fget(owner)`.

**Implementation Details:**
- Key calls: `self.fget`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:65 (FactoryMethodMarker.__get__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:375 (ExpressionMemberOrDomainField.__get__)`
