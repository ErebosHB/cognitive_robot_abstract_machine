[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.camera_resolution`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_resolution.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_resolution.py) (32 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CameraResolution`, a validated pixel-dimension dataclass (`width`, `height`) shared by camera models, ray tracing, and perception adapters.

## Contents

- **Classes:** [`CameraResolution`](#class-cameraresolution) (1 methods)

## Classes

### Class `CameraResolution`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_resolution.py:L9-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_resolution.py#L9-L32) | **Decorators:** `@dataclass` | **Class references:** 39 prod, 50 test

Represents the pixel dimensions of a camera image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `int` | `field(default=512)` | Number of pixels along the image width. |
| `height` | `int` | `field(default=512)` | Number of pixels along the image height. |

#### `CameraResolution.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_resolution.py:L24-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_resolution.py#L24-L32) (9 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validates that the resolution can describe a camera image.

**Returns:** `None`

**Implementation Details:**
- Key calls: `InvalidCameraResolutionError`
- Raises: `InvalidCameraResolutionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
