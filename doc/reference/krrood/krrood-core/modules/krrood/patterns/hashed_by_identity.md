[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.hashed_by_identity`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py) (26 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `HashedByIdentity(Mixin)` base class overriding `__hash__` to return `id(self)` so mutable objects remain hashable and stable inside sets and dictionary keys regardless of attribute changes. Intended to be combined with `@dataclass(eq=False)` so identity equality and identity hashing stay consistent.

> **Module docstring:** Objects hashed by their identity.

## Contents

- **Classes:** [`HashedByIdentity`](#class-hashedbyidentity) (1 methods)

## Classes

### Class `HashedByIdentity`

**Source:** [`krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py:L12-L26`](../../../../../../../krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py#L12-L26) | **Bases:** `Mixin` | **Class references:** 4 prod, 4 test

Mixin for objects that are equal only to themselves, so they stay distinct and
findable in sets and as keys whatever their fields are or become.

> **Note:**
    A dataclass inheriting it passes `eq=False`: with `eq=True` the decorator
    replaces the hash with `None` and compares the fields instead.

#### `HashedByIdentity.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py:L22-L26`](../../../../../../../krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py#L22-L26) (5 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** `int` — A hash of the object's identity.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
