[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_cv_camera_without_depth`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_cv_camera_without_depth.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_cv_camera_without_depth.py) (107 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `OpenCVCameraConfig` (registered as `opencv`) for RGB-only OpenCV `VideoCapture` sources (`interface_type='OpenCV'`). Configures device index or media path, `api_preference`, `loop_mode`, RGB contrast normalization, synthetic `camera_frame` / `camera_intrinsic`, and whether to toggle `global_with_depth`.

> **Module docstring:** This is the camera config for a openCV camera without depth information.

## Contents

- **Classes:** [`OpenCVCameraConfig`](#class-opencvcameraconfig) (1 methods)

## Classes

### Class `OpenCVCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_cv_camera_without_depth.py:L23-L107`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_cv_camera_without_depth.py#L23-L107) | **Bases:** `BaseCameraConfig` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Configuration class for OpenCV-based cameras without depth information.

This class defines the configuration parameters for cameras that can be accessed
through OpenCV's video capture interface. It supports various input sources
including physical cameras, video files, image sequences, and network streams.

> **Note:**
    When using image sequences as input, the first image must have a number
    between 0 and 4, and there cannot be any gaps in the sequence numbering.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interface_type` | `str` | `'OpenCV'` |  |
| `device` | `int \| str` | `0` | Input source identifier (camera index, file path, or URL).  device (integer for I/O device or path to image/video file) and flag integer:  id of the video capturing device to open           Use 0 to open default camera using default backend string:   path to a video file           path to image sequence (e.g. 'my/path/img_%02d.jpg').               Note: First image needs number between 0 and 4 and the following numbers cannot contain any gaps.           URL of video/camera stream or image |
| `api_preference` | `int` | `cv2.CAP_ANY` | Preferred OpenCV capture API backend. |
| `device_driver_flag` | `int` | `0` | Flag argument to use when retrieving/reading the frames. |
| `normalize_rgb` | `bool` | `True` | Normalize/stabilise rgb image contrast/brightness. |
| `loop_mode` | `int` | `-1` | Loop after iterating over all frames of the video file > 0: number of repetitions before to stop = 0: never loop < 0: infinite loop  ... note::     Only works with a file as source |
| `depth` | `npt.NDArray \| None` | `None` | Static depth image, which is used as depth image for all rgb images. |
| `update_global_with_depth_parameter` | `bool` | `True` | Flag to update global depth parameters. |
| `camera_info` | `CameraInfo \| None` | `None` | Calibration matching the configured capture resolution. |
| `camera_frame` | `str` | `'opencv_optical_frame'` | Optical frame used when `camera_info` declares no frame. |
| `color_to_depth_ratio` | `ColorToDepthRatio` | `field(default_factory=ColorToDepthRatio)` | Size of the depth image relative to the color image. |

#### `OpenCVCameraConfig.registry_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_cv_camera_without_depth.py:L37-L41`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_cv_camera_without_depth.py#L37-L41) (5 LOC)

```python
@classproperty
def registry_name(cls) -> str
```

**Explanation:** Identifier selecting this camera configuration.

**Returns:** `str` — Returns `'opencv'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:75 (CollectionReaderDescriptorFactory._camera_interface_types)`
