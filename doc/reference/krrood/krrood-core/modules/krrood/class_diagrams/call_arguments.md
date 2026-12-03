[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.call_arguments`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py) (104 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements the frozen `CallArguments` dataclass bundling positional and keyword arguments of a call with structural equality and hashing (`hashable_key`, `hashable_form`, `key_by`, `apply_to_each_argument`). Converts unhashable `tuple`, `list`, `set`, and `dict` arguments recursively into typed hashable keys while falling back to object identity for other unhashable values.

> **Module docstring:** The arguments of one call, compared as a call compares them.

## Contents

- **Classes:** [`CallArguments`](#class-callarguments) (6 methods)

## Classes

### Class `CallArguments`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L18-L104`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L18-L104) | **Decorators:** `@dataclass(kw_only=True, frozen=True, eq=False)` | **Class references:** 21 prod, 22 test

The positional and keyword arguments of one call.

Two call arguments are equal when they hold equal values in the same places. A
hashable value is compared by value, a tuple, list, set or dictionary by its type
and contents, and any other value by identity, so two objects that compare equal
but cannot be hashed are different arguments.

>>> CallArguments(positional=(1, [2, 3]), keyword={"scale": 2.0}) == CallArguments(positional=(1, [2, 3]), keyword={"scale": 2.0})
True

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `positional` | `tuple[Any, ...]` | `()` | The arguments passed by position. |
| `keyword` | `Mapping[str, Any]` | `field(default_factory=dict)` | The arguments passed by name. |

#### `CallArguments.hashable_key`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L42-L47`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L42-L47) (6 LOC)

```python
@cached_property
def hashable_key(self) -> tuple[Hashable, ...]
```

**Explanation:** Cached property returning `self.key_by(value_form=lambda value: self.hashable_form(value=value))`.

**Returns:** `tuple[Hashable, ...]` — What identifies these arguments, each compared by `hashable_form`.

**Implementation Details:**
- Key calls: `self.key_by`, `self.hashable_form`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:100 (CallArguments.__eq__)`, `krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:104 (CallArguments.__hash__)`

#### `CallArguments.key_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L49-L60`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L49-L60) (12 LOC)

```python
def key_by(self, *, value_form: Callable[[Any], Hashable]) -> tuple[Hashable, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value_form`: `Callable[[Any], Hashable]` — What one argument is compared by.

**Returns:** `tuple[Hashable, ...]` — The positional arguments in order, followed by the keyword arguments sorted by name, each compared by *value_form*.

**Implementation Details:**
- Key calls: `tuple`, `value_form`, `sorted`, `self.keyword.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:47 (CallArguments.hashable_key)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:368 (CallTerm.normalized_arguments)`

#### `CallArguments.hashable_form`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L63-L83`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L63-L83) (21 LOC)

```python
@classmethod
def hashable_form(cls, *, value: Any) -> Hashable
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — One argument.

**Returns:** `Hashable` — What the argument is compared by: the value itself where it can be hashed, the type and contents of a tuple, list, set or dictionary, and the identity of any other value.

**Implementation Details:**
- Recursive implementation.
- Key calls: `ensure_hashable`, `type`, `frozenset`, `cls.hashable_form`, `value.items`, `tuple`, `is_hashable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:47 (CallArguments.hashable_key)`

#### `CallArguments.apply_to_each_argument`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L85-L96`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L85-L96) (12 LOC)

```python
def apply_to_each_argument(self, *, function: Callable[[Any], Any]) -> CallArguments
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `function`: `Callable[[Any], Any]` — What each argument is turned into.

**Returns:** `CallArguments` — Arguments in the same places, each the result of *function* on the argument there.

**Implementation Details:**
- Key calls: `CallArguments`, `tuple`, `function`, `self.keyword.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1031 (CallWithExpressionArguments.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1069 (CallWithExpressionArguments._call_term_)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:1145 (CallWithExpressionArguments._replace_child_field_)`

#### `CallArguments.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L98-L101`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L98-L101) (4 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Compares two `CallArguments` instances by verifying `isinstance(other, CallArguments)` and comparing their canonical `hashable_key` tuples, ensuring structurally equal mutable collections compare equal.

**Parameters:**
- `other`: `object`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CallArguments.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py:L103-L104`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py#L103-L104) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Returns `hash(self.hashable_key)` so `CallArguments` instances can serve directly as cache keys for memoization and query evaluation.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
