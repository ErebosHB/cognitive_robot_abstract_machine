[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.fragments.source_reference`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py) (49 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `SourceReference` dataclass (`for_type`, `for_attribute`) linking verbalized class and attribute tokens back to their originating Python type and optional attribute name for AutoAPI hyperlinks and hover documentation tooltips.

## Contents

- **Classes:** [`SourceReference`](#class-sourcereference) (2 methods)

## Classes

### Class `SourceReference`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py:L8-L49`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py#L8-L49) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 14 prod, 29 test

A reference to the Python source entity — a class, or an attribute of a class — that
a fragment names.

Frozen so instances can be safely shared and hashed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner_type` | `type` | *(required)* | The Python class this fragment refers to (always set). |
| `attribute` | `str \| None` | `None` | Attribute name within *owner_type*; `None` means the fragment refers to the class itself (e.g. for type-name labels like *"Robot"*). |

#### `SourceReference.for_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py:L28-L33`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py#L28-L33) (6 LOC)

```python
@classmethod
def for_type(cls, *, type_: Any) -> SourceReference | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `Any` — Candidate type (any value accepted; non-types return `None`).

**Returns:** `SourceReference | None` — A source reference for the class when *t* is a real `type`, else `None`.

**Implementation Details:**
- Key calls: `isinstance`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:140 (RoleFragment.for_variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:231 (RoleFragment.for_type)`

#### `SourceReference.for_attribute`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py:L36-L49`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/source_reference.py#L36-L49) (14 LOC)

```python
@classmethod
def for_attribute(cls, *, owner: Any, attribute_name: str) -> SourceReference | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `owner`: `Any` — Candidate owner class (any value; non-types return `None`).
- `attribute_name`: `str` — Canonical attribute name on *owner*.

**Returns:** `SourceReference | None` — A source reference for the attribute when *owner* is a real `type`, else `None`.

**Implementation Details:**
- Key calls: `isinstance`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:181 (RoleFragment.for_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:167 (build_path_parts)`
