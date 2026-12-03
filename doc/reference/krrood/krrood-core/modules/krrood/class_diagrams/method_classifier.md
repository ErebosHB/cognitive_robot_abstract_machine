[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.method_classifier`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py) (139 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 5 top-level functions, 7 total functions/methods (6 active, 1 test-only, 0 unreferenced)

## Overview

Classifies factory classmethods via `FactoryMethodMarker` (a descriptor enforcing placement above `@classmethod` and registering via `__set_name__`), the `@factory_method` decorator, memoized `is_factory_method()`, and MRO-scanning `factory_method_names()`. Prevents `Role` delegation from silently unwrapping factory constructors.

> **Module docstring:** Classification of class methods for the class diagram.

This module identifies *factory methods*: classmethods that construct and return an instance
of their owning class. The classification is reused by the class diagram (so consumers can ask
"which methods of this class are factories?") and by the role pattern (so a factory method is
not silently delegated through a role, which would return a bare role taker and drop the role).

A method is a factory method when it is a `@classmethod` and either:

* its return annotation resolves to `Self` (or the owning class), or
* it is explicitly marked with the `factory_method` decorator.

Only classmethods are considered; instance and static methods are ignored.

## Contents

- **Top-Level Functions:** [`factory_method`](#factory_method), [`_decorated_name`](#_decorated_name), [`_return_annotation_is_self_or_owner`](#_return_annotation_is_self_or_owner), [`is_factory_method`](#is_factory_method), [`factory_method_names`](#factory_method_names)
- **Classes:** [`FactoryMethodMarker`](#class-factorymethodmarker) (2 methods)

## Top-Level Functions

### `factory_method`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L68-L80`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L68-L80) (13 LOC)

```python
def factory_method(method: classmethod) -> FactoryMethodMarker
```

**Explanation:** Mark a classmethod as a factory method explicitly, regardless of its return
annotation.

**Parameters:**
- `method`: `classmethod` — The `classmethod` to mark.

**Returns:** `FactoryMethodMarker` — A descriptor that registers the factory at class-definition time.

**Implementation Details:**
- Key calls: `FactoryMethodMarker`, `isinstance`, `FactoryMethodDecoratorError`, `_decorated_name`
- Raises: `FactoryMethodDecoratorError` (If `method` is not a `classmethod` (for example when the marker is applied below `@classmethod` instead of above it).)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_class_diagram/test_factory_method_registry.py:26 (ClassWithMarkedFactory.make)`, `test/krrood_test/test_class_diagram/test_factory_method_registry.py:101 (test_marker_applied_inside_classmethod_is_rejected.WrongOrder.make)`

### `_decorated_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L83-L90`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L83-L90) (8 LOC)

```python
def _decorated_name(method: Any) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `method`: `Any` — The object `@factory_method` was applied to.

**Returns:** `str` — A readable name for the object, used only in the rejection error message.

**Implementation Details:**
- Key calls: `repr`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:79 (factory_method)`

### `_return_annotation_is_self_or_owner`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L93-L105`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L93-L105) (13 LOC)

```python
def _return_annotation_is_self_or_owner(func: Callable, cls: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `func`: `Callable` — The underlying function of a classmethod.

**Returns:** `bool` — Whether the function's return annotation resolves to `Self` or to `cls` itself.

**Implementation Details:**
- Key calls: `isinstance`, `annotation.strip().strip`, `annotation.strip`, `name.endswith`, `getattr(func, '__annotations__', {}).get`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:120 (is_factory_method)`

### `is_factory_method`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L109-L120`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L109-L120) (12 LOC)

```python
@lru_cache(maxsize=None)
def is_factory_method(cls: type, name: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The attribute name to classify.

**Returns:** `bool` — Whether `cls.<name>` is a factory classmethod.

**Implementation Details:**
- Key calls: `_return_annotation_is_self_or_owner`, `isinstance`, `inspect.getattr_static`, `FactoryMethodRegistry().is_registered`, `FactoryMethodRegistry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:137 (factory_method_names)`, `krrood/krrood-core/src/krrood/patterns/role.py:171 (Role.__getattr__)`
- Test references: `test/krrood_test/test_class_diagram/test_factory_method_registry.py:79 (test_is_factory_method_detects_marker_and_return_annotation)`, `test/krrood_test/test_class_diagram/test_factory_method_registry.py:80 (test_is_factory_method_detects_marker_and_return_annotation)`, `test/krrood_test/test_class_diagram/test_factory_method_registry.py:81 (test_is_factory_method_detects_marker_and_return_annotation)`, `test/krrood_test/test_patterns/test_role.py:378 (test_is_factory_method_classification)`, `test/krrood_test/test_patterns/test_role.py:379 (test_is_factory_method_classification)` (+3 more)

### `factory_method_names`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L123-L139`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L123-L139) (17 LOC)

```python
def factory_method_names(cls: type) -> tuple[str, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[str, ...]` — The names of all factory classmethods reachable on `cls` (including inherited ones).

**Implementation Details:**
- Key calls: `tuple`, `vars(klass).items`, `vars`, `seen.add`, `isinstance`, `is_factory_method`, `names.append`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:416 (WrappedClass.factory_methods)`
- Test references: `test/krrood_test/test_class_diagram/test_factory_method_registry.py:85 (test_factory_method_names_includes_marked_and_annotated)`, `test/krrood_test/test_patterns/test_role.py:386 (test_is_factory_method_classification)`

## Classes

### Class `FactoryMethodMarker`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L30-L65`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L30-L65) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Descriptor that marks the classmethod it wraps as a factory and registers it
eagerly.

Python calls `__set_name__` once, when the owning class body finishes executing, and
hands over both the owner class and the attribute name. The descriptor uses that single event
to record itself in `FactoryMethodRegistry`, so no marker attribute is written onto the
wrapped function. Attribute access is forwarded transparently to the wrapped `classmethod`,
preserving its original call semantics.

> **Note:**
    The descriptor must be the **outermost** decorator (applied above `@classmethod`):
    `classmethod` does not forward `__set_name__` to the object it wraps, so wrapping the
    descriptor inside `classmethod` would skip registration silently. `factory_method`
    enforces this by rejecting anything that is not a `classmethod`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrapped` | `classmethod` | *(required)* | The `classmethod` being marked as a factory. |

#### `FactoryMethodMarker.__set_name__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L53-L58`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L53-L58) (6 LOC)

```python
def __set_name__(self, owner: type, name: str) -> None
```

**Explanation:** Register the factory with `FactoryMethodRegistry` once the owner is
known.

**Parameters:**
- `owner`: `type`
- `name`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `FactoryMethodRegistry().register`, `FactoryMethodRegistry`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FactoryMethodMarker.__get__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py:L60-L65`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py#L60-L65) (6 LOC)

```python
def __get__(self, instance: Any, owner: type=None) -> Any
```

**Explanation:** Bind the wrapped classmethod so the factory stays callable on the class and
instances.

**Parameters:**
- `instance`: `Any`
- `owner`: `type` = `None`

**Returns:** `Any` — Returns `self.wrapped.__get__(instance, owner)`.

**Implementation Details:**
- Key calls: `self.wrapped.__get__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:375 (ExpressionMemberOrDomainField.__get__)`
