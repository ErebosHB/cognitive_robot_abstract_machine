[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.path_enumeration`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/path_enumeration.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/path_enumeration.py) (40 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Implements `PathEnumeration(Path, ReprEnum)`, an enumeration whose members are `pathlib.Path` instances that participate in `/` path joining, file I/O, and subprocess invocations while comparing and hashing identically to their underlying `Path` value. Overrides `with_segments()` to return plain `Path` objects so derived paths do not trigger enum value lookups.

## Contents

- **Classes:** [`PathEnumeration`](#class-pathenumeration) (3 methods)

## Classes

### Class `PathEnumeration`

**Source:** [`krrood/krrood-core/src/krrood/patterns/path_enumeration.py:L10-L40`](../../../../../../../krrood/krrood-core/src/krrood/patterns/path_enumeration.py#L10-L40) | **Bases:** `Path`, `ReprEnum` | **Class references:** 15 prod, 15 test

An enumeration whose members are paths.

A member is the path it names - joined onto another with `/`, opened, passed to a
subprocess, formatted as its text - and every path derived from one is a plain
`pathlib.Path`.

> **Warning:** `Path.name` shadows the enumeration's own `name`: `member.name` is
    the path's last component, and the member's name is `member._name_`.

#### `PathEnumeration.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/path_enumeration.py:L22-L26`](../../../../../../../krrood/krrood-core/src/krrood/patterns/path_enumeration.py#L22-L26) (5 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Hash as the path does, so a member and its path are one key.

**Returns:** `int` — Returns `hash(self.value)`.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PathEnumeration.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/patterns/path_enumeration.py:L28-L33`](../../../../../../../krrood/krrood-core/src/krrood/patterns/path_enumeration.py#L28-L33) (6 LOC)

```python
def __eq__(self, value: object, /) -> bool
```

**Explanation:** Checks value/structural equality against another object.

**Parameters:**
- `value`: `object` — The object to compare with.

**Returns:** `bool` — Whether *value* equals the path this member names.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PathEnumeration.with_segments`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/patterns/path_enumeration.py:L35-L40`](../../../../../../../krrood/krrood-core/src/krrood/patterns/path_enumeration.py#L35-L40) (6 LOC)

```python
def with_segments(self, *path_segments: str | os.PathLike[str]) -> Path
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*path_segments`: `str | os.PathLike[str]` — The segments of a path derived from this one.

**Returns:** `Path` — That path, as a plain path rather than a lookup of a member by value.

**Implementation Details:**
- Key calls: `Path`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
