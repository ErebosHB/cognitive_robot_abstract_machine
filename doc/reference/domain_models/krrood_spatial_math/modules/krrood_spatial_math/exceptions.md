[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_spatial_math`)](../../README.md)

# Module `krrood_spatial_math.exceptions`

- **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py) (134 lines)
- **Package / Subpackage:** `domain_models/krrood_spatial_math`
- **Definitions:** 5 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `SpatialTypesError` (`DataclassException`) hierarchy for `krrood_spatial_math`: `InsufficientVectorsError` (constructing a `RotationMatrix` from fewer than two basis vectors), `ReferenceFrameMismatchError` (frame mismatch with human-readable frame descriptions), `MissingReferenceFrameError` (operation requiring a non-`None` reference frame), and `MissingCartesianFrame3DResolver` (JSON deserialization lacking a `CartesianFrame3DResolver` in `from_json` kwargs).

## Contents

- **Classes:** [`SpatialTypesError`](#class-spatialtypeserror) (0 methods), [`InsufficientVectorsError`](#class-insufficientvectorserror) (2 methods), [`ReferenceFrameMismatchError`](#class-referenceframemismatcherror) (3 methods), [`MissingReferenceFrameError`](#class-missingreferenceframeerror) (2 methods), [`MissingCartesianFrame3DResolver`](#class-missingcartesianframe3dresolver) (2 methods)

## Classes

### Class `SpatialTypesError`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L17-L20`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L17-L20) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 2 test

A spatial type was used in a way it does not support.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InsufficientVectorsError`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L24-L43`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L24-L43) | **Bases:** `SpatialTypesError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a rotation matrix is constructed from fewer than two vectors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `Vector3 \| None` | *(required)* |  |
| `y` | `Vector3 \| None` | *(required)* |  |
| `z` | `Vector3 \| None` | *(required)* |  |

#### `InsufficientVectorsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L33-L40`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L33-L40) (8 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InsufficientVectorsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L42-L43`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L42-L43) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ReferenceFrameMismatchError`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L47-L86`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L47-L86) | **Bases:** `SpatialTypesError` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 16 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_frame` | `CartesianFrame3D \| None` | *(required)* | The frame the operation requires, or `None` if it requires no frame. |
| `actual_frame` | `CartesianFrame3D \| None` | *(required)* | The frame that was found instead, or `None` if the value has no frame. |
| `context` | `str \| None` | `None` | Description of the value whose frame was checked, e.g. the argument name. |

#### `ReferenceFrameMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L63-L69`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L63-L69) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self._describe`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ReferenceFrameMismatchError._describe`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L72-L79`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L72-L79) (8 LOC)

```python
@staticmethod
def _describe(frame: CartesianFrame3D | None) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `frame`: `CartesianFrame3D | None` — The frame to describe.

**Returns:** `str` — The frame as it reads in the error message.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:68 (ReferenceFrameMismatchError.error_message)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:67 (ReferenceFrameMismatchError.error_message)`

#### `ReferenceFrameMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L81-L86`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L81-L86) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingReferenceFrameError`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L90-L105`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L90-L105) | **Bases:** `SpatialTypesError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Represents an error that occurs when a spatial type lacks a reference frame, even
though it is required for the current operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `spatial_type` | `SpatialType` | *(required)* | Spatial type that lacks a reference frame. |

#### `MissingReferenceFrameError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L101-L102`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L101-L102) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingReferenceFrameError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L104-L105`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L104-L105) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingCartesianFrame3DResolver`

**Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L112-L134`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L112-L134) | **Bases:** `SpatialTypesError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Raised when a serialized spatial type refers to a three-dimensional Cartesian frame,
but nothing was given to deserialize it with that finds the frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame_id_key` | `str` | *(required)* | Where the identifier of the frame sits in the serialized spatial type. |

#### `MissingCartesianFrame3DResolver.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L123-L128`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L123-L128) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingCartesianFrame3DResolver.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py:L130-L134`](../../../../../../domain_models/krrood_spatial_math/src/krrood_spatial_math/exceptions.py#L130-L134) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
