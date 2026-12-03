[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.object_observation`

- **Source:** [`robokudo/src/robokudo/annotators/object_observation.py`](../../../../../../robokudo/src/robokudo/annotators/object_observation.py) (86 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines ROS-independent RGB-D observation value types consumed by 6D pose estimators: `ColorAndDepthFrame` (validating matching color/depth resolutions alongside a `PinholeCameraModel`) and `ObjectObservation` (pairing a `ColorAndDepthFrame` with a binary object `mask` and providing `mask_region` cropping).

> **Module docstring:** An object marked by a mask in a color and depth frame.

## Contents

- **Classes:** [`ColorAndDepthFrame`](#class-coloranddepthframe) (1 methods), [`ObjectObservation`](#class-objectobservation) (1 methods)

## Classes

### Class `ColorAndDepthFrame`

**Source:** [`robokudo/src/robokudo/annotators/object_observation.py:L27-L61`](../../../../../../robokudo/src/robokudo/annotators/object_observation.py#L27-L61) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 2 test

A color and a depth image of the same resolution, taken by one camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_image` | `numpy_typing.NDArray[numpy.uint8]` | *(required)* | Color image in RGB channel order. |
| `depth_image` | `numpy_typing.NDArray[numpy.float32]` | *(required)* | Depth image in meters; pixels without a measurement are zero. |
| `camera_model` | `PinholeCameraModel` | *(required)* | Calibration of the camera at the resolution of the images. |

#### `ColorAndDepthFrame.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/object_observation.py:L47-L61`](../../../../../../robokudo/src/robokudo/annotators/object_observation.py#L47-L61) (15 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Runs post-initialization validation and derived-state setup after dataclass construction.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ImageResolutionMismatch`, `CameraResolution`
- Raises: `ImageResolutionMismatch` (If the images differ in resolution.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ObjectObservation`

**Source:** [`robokudo/src/robokudo/annotators/object_observation.py:L65-L86`](../../../../../../robokudo/src/robokudo/annotators/object_observation.py#L65-L86) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 8 test

One object in a frame, marked by a mask.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame` | `ColorAndDepthFrame` | *(required)* | The frame the object is seen in. |
| `mask` | `numpy_typing.NDArray[numpy.bool_]` | *(required)* | Pixels of `frame` that show the object. |

#### `ObjectObservation.mask_region`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_observation.py:L81-L86`](../../../../../../robokudo/src/robokudo/annotators/object_observation.py#L81-L86) (6 LOC)

```python
@cached_property
def mask_region(self) -> Rect
```

**Explanation:** The smallest rectangle containing every pixel of `mask`.

**Returns:** `Rect` — Returns `Rect(pos=Point2D(x=left, y=top), width=width, height=height)`.

**Implementation Details:**
- Key calls: `Rect`, `Point2D`, `cv2.boundingRect`, `self.mask.astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:706 (TrackingPoseUpdateMode.previous_frame_tracking_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1030 (FoundationPoseAnnotator.is_plausible_track)`
- Test references: `test/robokudo_test/test_foundation_pose.py:892 (test_object_mask_is_placed_at_depth_image_resolution)`, `test/robokudo_test/test_foundation_pose_estimator.py:59 (PlateOnPlane.__post_init__)`, `test/robokudo_test/test_foundation_pose_estimator.py:74 (PlateOnPlane.plane_depth)`
