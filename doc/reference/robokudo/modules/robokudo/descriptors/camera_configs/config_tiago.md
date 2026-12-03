[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_tiago`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_tiago.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_tiago.py) (52 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `TiagoCameraConfig` (registered as `tiago`) for the PAL TIAGo robot's Xtion RGB-D camera (`/xtion/rgb/image_raw/compressed`, `/xtion/depth_registered/image_raw/compressedDepth`) with TF lookup from `/xtion_rgb_optical_frame` to `/odom`.

> **Module docstring:** Camera configuration of the Xtion camera on the TIAGo robot, registered as `tiago`.

## Contents

- **Classes:** [`TiagoCameraConfig`](#class-tiagocameraconfig) (0 methods)

## Classes

### Class `TiagoCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_tiago.py:L21-L52`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_tiago.py#L21-L52) | **Bases:** `BaseCameraConfig`, `RGBDComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 4 prod, 0 test

Configuration class for the TIAGo robot's Xtion camera.

This class defines the configuration parameters for the Xtion RGB-D camera
mounted on the TIAGo robot. It includes settings for camera interface,
topic names, and transformation settings.

> **Note:**
    The configuration uses the Kinect interface type for compatibility with
    the Xtion camera, as both cameras use similar RGB-D data formats.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'tiago'` |  |
| `interface_type` | `str` | `'Kinect'` |  |
| `topic_depth` | `str` | `'/xtion/depth_registered/image_raw/compressedDepth'` |  |
| `topic_camera_info` | `str` | `'/xtion/rgb/camera_info'` |  |
| `topic_color` | `str` | `'/xtion/rgb/image_raw/compressed'` |  |
| `tf_from` | `str` | `'/xtion_rgb_optical_frame'` |  |
| `tf_to` | `str` | `'/odom'` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
