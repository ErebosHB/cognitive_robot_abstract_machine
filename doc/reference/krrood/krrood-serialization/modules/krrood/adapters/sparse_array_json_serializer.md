[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-serialization`)](../../../README.md)

# Module `krrood.adapters.sparse_array_json_serializer`

- **Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py) (122 lines)
- **Package / Subpackage:** `krrood/krrood-serialization`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Optional opt-in module registering `CoordinateSparseArrayJSONSerializer` (`scipy.sparse.coo_array`) and `CompressedSparseRowArrayJSONSerializer` (`scipy.sparse.csr_array`) as `ExternalClassJSONSerializer` subclasses upon import. Preserves explicitly stored zeros by serializing `data`, `rows`, `columns`, and `shape` through `to_json`/`from_json` so programs not using sparse matrices avoid importing `scipy`.

> **Module docstring:** JSON serializers for scipy sparse arrays.

Importing this module registers them, so a program that serializes sparse arrays imports
it and every other program does not need scipy.

## Contents

- **Classes:** [`CoordinateSparseArrayJSONKey`](#class-coordinatesparsearrayjsonkey) (0 methods), [`CoordinateSparseArrayJSONSerializer`](#class-coordinatesparsearrayjsonserializer) (2 methods), [`CompressedSparseRowArrayJSONSerializer`](#class-compressedsparserowarrayjsonserializer) (2 methods)

## Classes

### Class `CoordinateSparseArrayJSONKey`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L26-L49`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L26-L49) | **Bases:** `enum.StrEnum` | **Class references:** 8 prod, 0 test

The keys of the JSON a sparse array in coordinate format is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoordinateSparseArrayJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L52-L88`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L52-L88) | **Bases:** `ExternalClassJSONSerializer[coo_array]` | **Class references:** 2 prod, 2 test

External JSON serializer for scipy sparse arrays in coordinate format.

Every stored entry is kept, including an explicitly stored zero.

#### `CoordinateSparseArrayJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L60-L70`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L60-L70) (11 LOC)

```python
@classmethod
def to_json(cls, *, instance: coo_array, **kwargs) -> dict[str, Any]
```

**Explanation:** Write the stored entries; see `ExternalClassJSONSerializer.to_json`.

**Parameters:**
- `instance`: `coo_array` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_full_class_name`, `type`, `to_json`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:105 (CompressedSparseRowArrayJSONSerializer.to_json)`

#### `CoordinateSparseArrayJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L73-L88`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L73-L88) (16 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[coo_array], **kwargs) -> coo_array
```

**Explanation:** Read the stored entries; see `ExternalClassJSONSerializer.from_json`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[coo_array]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `coo_array` — The instantiated class object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `coo_array`, `from_json`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
- Intra-package callers: `krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:119 (CompressedSparseRowArrayJSONSerializer.from_json)`

### Class `CompressedSparseRowArrayJSONSerializer`

**Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L91-L122`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L91-L122) | **Bases:** `ExternalClassJSONSerializer[csr_array]` | **Class references:** 0 prod, 2 test

External JSON serializer for scipy sparse arrays in compressed sparse row format.

The array is written like a sparse array in coordinate format, through its stored
entries.

#### `CompressedSparseRowArrayJSONSerializer.to_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L100-L109`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L100-L109) (10 LOC)

```python
@classmethod
def to_json(cls, *, instance: csr_array, **kwargs) -> dict[str, Any]
```

**Explanation:** Write the stored entries; see `ExternalClassJSONSerializer.to_json`.

**Parameters:**
- `instance`: `csr_array` — The object to convert.
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values the object holds.

**Returns:** `dict[str, Any]` — The JSON serializable dictionary.

**Implementation Details:**
- Key calls: `CoordinateSparseArrayJSONSerializer.to_json`, `instance.tocoo`, `get_full_class_name`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.to_json`

#### `CompressedSparseRowArrayJSONSerializer.from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py:L112-L122`](../../../../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py#L112-L122) (11 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any], clazz: type[csr_array], **kwargs) -> csr_array
```

**Explanation:** Read the stored entries; see `ExternalClassJSONSerializer.from_json`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON serializable dictionary.
- `clazz`: `type[csr_array]` — The class type to instantiate.
- `**kwargs` — Additional keyword arguments for instantiation.

**Returns:** `csr_array` — The instantiated class object.

**Implementation Details:**
- Key calls: `csr_array`, `CoordinateSparseArrayJSONSerializer.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.ExternalClassJSONSerializer.from_json`
