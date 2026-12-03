[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.prefixed_name`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py) (45 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines the hashable, totally ordered `PrefixedName` dataclass pairing an optional namespace `prefix` with a `name`, formatted as `"<prefix>/<name>"` or `"<name>"` and used across `World` entities, joints, and semantic annotations.

## Contents

- **Classes:** [`PrefixedName`](#class-prefixedname) (8 methods)

## Classes

### Class `PrefixedName`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L8-L45`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L8-L45) | **Bases:** `Symbol` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 50 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The local name identifying the entity. |
| `prefix` | `str \| None` | `None` | Optional namespace that disambiguates the name from equally named entities in other scopes. |

#### `PrefixedName.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L19-L20`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L19-L20) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes `PrefixedName` by `(self.prefix, self.name)`, enabling names to serve as dictionary keys and set elements across world registries.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L22-L25`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L22-L25) (4 LOC)

```python
def __str__(self)
```

**Explanation:** Formats the name as `"<prefix>/<name>"` when `prefix` is non-empty, or plain `self.name` when `prefix` is `None` or `""`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L27-L28`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L27-L28) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `"PrefixedName('<prefix>/<name>')"` (using the runtime class name) for unambiguous debug output.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L30-L33`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L30-L33) (4 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Returns `True` only when `other` is an instance of `type(self)` with matching `prefix` and `name`, and `False` otherwise.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L35-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L35-L36) (2 LOC)

```python
def __lt__(self, other)
```

**Explanation:** Implements strict lexicographical `<` comparison by comparing `str(self) < str(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__le__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L38-L39`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L38-L39) (2 LOC)

```python
def __le__(self, other)
```

**Explanation:** Implements lexicographical `<=` comparison via `str(self) <= str(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__gt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L41-L42`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L41-L42) (2 LOC)

```python
def __gt__(self, other)
```

**Explanation:** Implements strict lexicographical `>` comparison via `str(self) > str(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PrefixedName.__ge__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py:L44-L45`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/prefixed_name.py#L44-L45) (2 LOC)

```python
def __ge__(self, other)
```

**Explanation:** Implements lexicographical `>=` comparison via `str(self) >= str(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
