[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.factory_method_registry`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py) (57 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Implements the `FactoryMethodRegistry` singleton storing a `WeakKeyDictionary[type, set[str]]` mapping declaring classes to explicitly marked `@factory_method` names, with MRO-aware `is_registered()` and `names_for()` lookups.

## Contents

- **Classes:** [`FactoryMethodRegistry`](#class-factorymethodregistry) (3 methods)

## Classes

### Class `FactoryMethodRegistry`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py:L15-L57`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py#L15-L57) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Process-wide index of methods explicitly marked as factories by `@factory_method`.

The registry is populated eagerly at class-definition time: the marker descriptor records its
owner class and attribute name from `__set_name__`. Classification then queries this index
instead of reading a marker attribute off the wrapped function, keeping the factory fact in a
single owned store rather than scattered across foreign function objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `names_by_owner` | `WeakKeyDictionary[type, set[str]]` | `field(default_factory=WeakKeyDictionary)` | Maps each declaring class to the factory-method names marked on its own body. |

#### `FactoryMethodRegistry.register`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py:L32-L39`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py#L32-L39) (8 LOC)

```python
def register(self, *, owner: type, name: str) -> None
```

**Explanation:** Record that `owner` declares `name` as a factory method.

**Parameters:**
- `owner`: `type` — The class on whose body the factory method is defined.
- `name`: `str` — The attribute name of the factory method.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.names_by_owner.setdefault(owner, set()).add`, `self.names_by_owner.setdefault`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:58 (FactoryMethodMarker.__set_name__)`

#### `FactoryMethodRegistry.is_registered`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py:L41-L47`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py#L41-L47) (7 LOC)

```python
def is_registered(self, *, cls: type, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The attribute name to check.

**Returns:** `bool` — Whether `name` was marked as a factory on `cls` or any of its bases.

**Implementation Details:**
- Key calls: `any`, `self.names_by_owner.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:115 (is_factory_method)`
- Test references: `test/krrood_test/test_class_diagram/test_factory_method_registry.py:57 (test_descriptor_registers_marked_factory_at_definition)`, `test/krrood_test/test_class_diagram/test_factory_method_registry.py:63 (test_registration_is_inherited_by_subclasses)`, `test/krrood_test/test_class_diagram/test_factory_method_registry.py:69 (test_unmarked_classmethod_is_not_registered)`

#### `FactoryMethodRegistry.names_for`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py:L49-L57`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py#L49-L57) (9 LOC)

```python
def names_for(self, *, cls: type) -> set[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `set[str]` — Every factory-method name marked on `cls` or any of its bases.

**Implementation Details:**
- Key calls: `self.names_by_owner.get`, `set`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
