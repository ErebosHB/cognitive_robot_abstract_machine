[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.camera_model`

- **Source:** [`robokudo/src/robokudo/utils/camera_model.py`](../../../../../../robokudo/src/robokudo/utils/camera_model.py) (80 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 1 top-level functions, 1 total functions/methods (0 active, 1 test-only, 0 unreferenced)

## Overview

Defines `PinholeCameraParameters` and `pinhole_camera_parameters_from_horizontal_field_of_view`, computing isotropic focal lengths and principal point coordinates from image dimensions and horizontal FOV for synthetic and uncalibrated camera interfaces.

> **Module docstring:** Camera model calculations shared by camera interfaces.

## Contents

- **Top-Level Functions:** [`pinhole_camera_parameters_from_horizontal_field_of_view`](#pinhole_camera_parameters_from_horizontal_field_of_view)
- **Classes:** [`PinholeCameraParameters`](#class-pinholecameraparameters) (0 methods)

## Top-Level Functions

### `pinhole_camera_parameters_from_horizontal_field_of_view`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/camera_model.py:L48-L80`](../../../../../../robokudo/src/robokudo/utils/camera_model.py#L48-L80) (33 LOC)

```python
def pinhole_camera_parameters_from_horizontal_field_of_view(width: int, height: int, horizontal_field_of_view_degrees: float) -> PinholeCameraParameters
```

**Explanation:** Computes symmetric pinhole intrinsic parameters (`PinholeCameraParameters`) from image `(width, height)` and `horizontal_field_of_view_degrees`. Validates positive image dimensions and an FOV strictly within `(0, 180)` degrees (raising `ValueError` otherwise), derives isotropic focal length `f = (0.5 * width) / tan(0.5 * fov_rad)`, and centers the principal point at `((width - 1) / 2, (height - 1) / 2)`.

**Contract (Docstring):** Calculate pinhole intrinsics from image size and horizontal field of view.

**Parameters:**
- `width`: `int` — Image width in pixels.
- `height`: `int` — Image height in pixels.
- `horizontal_field_of_view_degrees`: `float` — Horizontal camera field of view.

**Returns:** `PinholeCameraParameters` — Pinhole camera intrinsic parameters.

**Implementation Details:**
- Key calls: `PinholeCameraParameters`, `tan`, `radians`, `ValueError`
- Raises: `ValueError` (If the image size or field of view is invalid.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_camera_model.py:20 (TestUtilsCameraModel.test_pinhole_camera_parameters_from_horizontal_field_of_view)`, `test/robokudo_test/test_utils_camera_model.py:44 (TestUtilsCameraModel.test_pinhole_camera_parameters_from_horizontal_field_of_view_rejects_invalid_values)`

## Classes

### Class `PinholeCameraParameters`

**Source:** [`robokudo/src/robokudo/utils/camera_model.py:L12-L45`](../../../../../../robokudo/src/robokudo/utils/camera_model.py#L12-L45) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Intrinsic pinhole camera parameters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `width` | `int` | *(required)* | Image width in pixels. |
| `height` | `int` | *(required)* | Image height in pixels. |
| `focal_length_x` | `float` | *(required)* | Horizontal focal length in pixels. |
| `focal_length_y` | `float` | *(required)* | Vertical focal length in pixels. |
| `center_x` | `float` | *(required)* | Horizontal principal point in pixels. |
| `center_y` | `float` | *(required)* | Vertical principal point in pixels. |

*No methods defined directly on this class (pure data/enum/marker class).*
