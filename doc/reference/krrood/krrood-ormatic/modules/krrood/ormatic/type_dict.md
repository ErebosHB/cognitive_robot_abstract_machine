[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.type_dict`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py) (85 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 0 top-level functions, 11 total functions/methods (9 active, 0 test-only, 2 unreferenced)

## Overview

Implements `TypeDict`, a mapping keyed by Python `type` objects that resolves lookups to the closest registered ancestor via `krrood.inheritance_path_length.inheritance_path_length` rather than exact key equality. Automatically unwraps parameterized generics via `get_origin`, allowing `ORMatic` to match concrete subclasses and generic aliases such as `NDArray` to registered column type mappings.

> **Module docstring:** A dictionary keyed by types that finds the entry of a type's closest ancestor.

## Contents

- **Classes:** [`TypeDict`](#class-typedict) (11 methods)

## Classes

### Class `TypeDict`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L16-L85`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L16-L85) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 7 test

A dictionary that gets the closest key, using the inheritance path length instead of
looking for direct matches.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_dict` | `dict[type, Any]` | `field(default_factory=dict)` | The pure data dict. |

#### `TypeDict._get_inheritance_path_length_of_keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L27-L46`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L27-L46) (20 LOC)

```python
def _get_inheritance_path_length_of_keys(self, *, clazz: type) -> dict[type, int]
```

**Explanation:** Get the inheritance path length of all keys in the dictionary relative to the
given class. A parametrized generic, such as `numpy.typing.NDArray`, is
measured from the class it parametrizes.

**Parameters:**
- `clazz`: `type` — The class to get distances from.

**Returns:** `dict[type, int]` — The class distances.

**Implementation Details:**
- Key calls: `self._dict.keys`, `inheritance_path_length`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:49 (TypeDict.__getitem__)`, `krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:76 (TypeDict.__contains__)`

#### `TypeDict.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L48-L55`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L48-L55) (8 LOC)

```python
def __getitem__(self, key: type) -> Any
```

**Explanation:** Resolves `key` to the value of its closest registered ancestor type by computing inheritance distances via `_get_inheritance_path_length_of_keys` and selecting the key minimizing distance. Raises `KeyError` if no registered key is an ancestor of `key`.

**Parameters:**
- `key`: `type`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `min`, `KeyError`, `self._get_inheritance_path_length_of_keys`
- Raises: `KeyError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.get`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L57-L61`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L57-L61) (5 LOC)

```python
def get(self, *, key: type, default: Any=None) -> Any
```

**Explanation:** Safe inheritance-aware lookup that returns `self[key]` when an ancestor type is registered and falls back to `default` (defaulting to `None`) if `KeyError` is raised.

**Parameters:**
- `key`: `type`
- `default`: `Any` = `None`

**Returns:** `Any`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L63-L64`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L63-L64) (2 LOC)

```python
def __setitem__(self, key: type, value: Any) -> None
```

**Explanation:** Stores an exact mapping `self._dict[key] = value` in the backing dictionary of `TypeDict`, making `key` available as an ancestor candidate for future inheritance-distance lookups.

**Parameters:**
- `key`: `type`
- `value`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._dict.__setitem__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.__delitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L66-L67`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L66-L67) (2 LOC)

```python
def __delitem__(self, key: type) -> None
```

**Explanation:** Removes the exact type entry `key` from `self._dict`, delegating directly to `self._dict.__delitem__`.

**Parameters:**
- `key`: `type`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._dict.__delitem__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:99 (Case.__delitem__)`

#### `TypeDict.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L69-L70`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L69-L70) (2 LOC)

```python
def __iter__(self) -> Iterator[type]
```

**Explanation:** Returns an iterator over all explicitly registered type keys in `self._dict`.

**Returns:** `Iterator[type]`

**Implementation Details:**
- Key calls: `self._dict.__iter__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L72-L73`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L72-L73) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of explicitly registered type entries in `self._dict`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `self._dict.__len__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L75-L76`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L75-L76) (2 LOC)

```python
def __contains__(self, key: type) -> bool
```

**Explanation:** Returns `True` if `key` matches any registered ancestor type in `TypeDict` (i.e., `_get_inheritance_path_length_of_keys(clazz=key)` is non-empty), rather than checking exact key membership alone.

**Parameters:**
- `key`: `type`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`, `self._get_inheritance_path_length_of_keys`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L78-L79`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L78-L79) (2 LOC)

```python
def keys(self) -> Iterator[type]
```

**Explanation:** Returns a view of the exact type keys stored in `self._dict`.

**Returns:** `Iterator[type]`

**Implementation Details:**
- Key calls: `self._dict.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:212 (ORMatic._fill_type_mappings)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:215 (ORMatic._fill_type_mappings)`

#### `TypeDict.values`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L81-L82`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L81-L82) (2 LOC)

```python
def values(self) -> Iterator[Any]
```

**Explanation:** Returns a view of all mapped values (e.g., SQLAlchemy column types) stored in `self._dict`.

**Returns:** `Iterator[Any]`

**Implementation Details:**
- Key calls: `self._dict.values`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TypeDict.items`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:L84-L85`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py#L84-L85) (2 LOC)

```python
def items(self) -> Iterator[tuple[type, Any]]
```

**Explanation:** Returns a view of `(type_key, mapped_value)` pairs stored in `self._dict`.

**Returns:** `Iterator[tuple[type, Any]]`

**Implementation Details:**
- Key calls: `self._dict.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:381 (ORMatic.create_type_annotations_map)`
- Test references: `test/krrood_test/test_ormatic/test_default_type_mappings.py:248 (test_default_type_mapping_is_used_when_none_is_given)`
