[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.spatial_computations.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py) (57 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines ray-tracing exceptions `RayPointShapeMismatch` and `UnsupportedCameraProjection` raised by `RayTracer` on invalid ray arrays or distorted camera models.

> **Module docstring:** Errors in spatial ray queries.

## Contents

- **Classes:** [`RayPointShapeMismatch`](#class-raypointshapemismatch) (2 methods), [`UnsupportedCameraProjection`](#class-unsupportedcameraprojection) (2 methods)

## Classes

### Class `RayPointShapeMismatch`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py:L14-L38`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py#L14-L38) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Ray origins and targets describe different numbers of spatial points.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `origin_shape` | `tuple[int, ...]` | *(required)* | Shape of the ray-origin point array. |
| `target_shape` | `tuple[int, ...]` | *(required)* | Shape of the ray-target point array. |

#### `RayPointShapeMismatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py:L28-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py#L28-L32) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Identify the incompatible ray-point arrays.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RayPointShapeMismatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py:L34-L38`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py#L34-L38) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Describe matching ray query inputs.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedCameraProjection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py:L43-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py#L43-L57) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 3 test

The requested projection cannot be represented by the rendering mode.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | Projection constraint violated by the camera calibration. |

#### `UnsupportedCameraProjection.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py:L53-L54`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py#L53-L54) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedCameraProjection.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py:L56-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/spatial_computations/exceptions.py#L56-L57) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
