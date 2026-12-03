[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.collection_kind`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py) (122 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CollectionKind` (`ELEMENT_SEQUENCE` = `list`, `tuple`, `set`, `frozenset`, `SortedSet`; `MAPPING` = `dict`), `AnyCollection`, and `DeclaredValueKind` (`COLLECTION`, `SINGLE_VALUE`, `UNDECLARED`). Centralizes collection class recognition and element-type extraction (`declared_element_type`) across `krrood-core` and `krrood-serialization`.

> **Module docstring:** The kinds of collections krrood recognises, for values and for field annotations alike.

## Contents

- **Classes:** [`CollectionKind`](#class-collectionkind) (2 methods), [`DeclaredValueKind`](#class-declaredvaluekind) (1 methods)

## Classes

### Class `CollectionKind`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:L19-L74`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py#L19-L74) | **Bases:** `Enum` | **Class references:** 42 prod, 0 test

A kind of collection, each member holding the classes of that kind.

The classes serve both `isinstance` on values and the origin of a generic
annotation, since `get_origin(list[int])` is `list`.

#### `CollectionKind.declared_element_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:L39-L63`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py#L39-L63) (25 LOC)

```python
@staticmethod
def declared_element_type(*, annotation: Any) -> Any
```

**Explanation:** Extracts the element type declared by a parameterized `Iterable` annotation: returns the key type (`element_types[0]`) for `Mapping`s, deduplicates and filters `Ellipsis` for tuples/sequences returning the single type or their `common_base_class`, and passes non-parameterized or non-iterable annotations through unchanged.

**Parameters:**
- `annotation`: `Any` — The annotation of a value whose elements are read.

**Returns:** `Any` — The type of the elements of a parameterized collection: the key type of a mapping, the lowest common base class of a tuple's positions, else the parameter. Any other annotation is returned unchanged.

**Implementation Details:**
- Key calls: `common_base_class`, `len`, `dict.fromkeys`, `issubclass`, `isclass`, `get_args`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:321 (WrappedField._annotation_accepts_element_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:230 (ExpressionDomain.declared_element_type)`

#### `CollectionKind.all_classes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:L66-L74`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py#L66-L74) (9 LOC)

```python
@classmethod
def all_classes(cls) -> tuple[type, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[type, ...]` — The classes of every kind of collection.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:77 (<module>)`, `krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:118 (DeclaredValueKind.from_annotation)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:220 (WrappedField.holds_collection)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:316 (WrappedField._annotation_accepts_element_)`

### Class `DeclaredValueKind`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:L86-L122`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py#L86-L122) | **Bases:** `Enum` | **Class references:** 17 prod, 0 test

What an annotation declares a value to be, regardless of whether the value can be
iterated at runtime.

#### `DeclaredValueKind.from_annotation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py:L108-L122`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py#L108-L122) (15 LOC)

```python
@classmethod
def from_annotation(cls, *, annotation: Any) -> DeclaredValueKind
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — An annotation that is not a union.

**Returns:** `DeclaredValueKind` — The kind of value the annotation declares: a collection for the classes of a `CollectionKind` and for the abstract collections of `collections.abc`, one value for any other class.

**Implementation Details:**
- Key calls: `issubclass`, `CollectionKind.all_classes`, `isclass`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:233 (WrappedField.declared_value_kind)`
