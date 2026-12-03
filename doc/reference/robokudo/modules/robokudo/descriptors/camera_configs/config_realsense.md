[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_realsense`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_realsense.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_realsense.py) (55 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `RealsenseCameraConfig` (registered as `realsense`) for Intel RealSense D435 cameras using aligned compressed depth (`/camera/aligned_depth_to_color/image_raw/compressedDepth`), compressed RGB, `camera_color_optical_frame` to `map` TF lookup, and blur filtering disabled.

> **Module docstring:** Camera configuration of an Intel RealSense camera with aligned depth, registered as
`realsense`.

## Contents

- **Classes:** [`RealsenseCameraConfig`](#class-realsensecameraconfig) (0 methods)

## Classes

### Class `RealsenseCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_realsense.py:L22-L55`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_realsense.py#L22-L55) | **Bases:** `BaseCameraConfig`, `RGBDComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Configuration class for Intel RealSense cameras.

This class defines the configuration parameters for RealSense cameras,
particularly tested with the D435 model. It assumes the use of aligned depth
data and requires the RealSense ROS driver to be running.

> **Note:**
    Requires the RealSense ROS driver to be running with aligned depth:
    roslaunch realsense2_camera rs_aligned_depth.launch

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'realsense'` |  |
| `interface_type` | `str` | `'Kinect'` |  |
| `topic_depth` | `str` | `'/camera/aligned_depth_to_color/image_raw/compressedDepth'` |  |
| `topic_color` | `str` | `'/camera/color/image_raw/compressed'` |  |
| `topic_camera_info` | `str` | `'/camera/color/camera_info'` |  |
| `tf_from` | `str` | `'camera_color_optical_frame'` |  |
| `tf_to` | `str` | `'map'` |  |
| `filter_blurred_images` | `bool` | `False` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
