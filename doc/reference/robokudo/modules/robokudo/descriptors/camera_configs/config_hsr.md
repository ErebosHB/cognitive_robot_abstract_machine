[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_hsr`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr.py) (44 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `HsrCameraConfig` (registered as `hsr`) configuring the Toyota HSR head RGB-D sensor (`Kinect` interface) with ROS 1/bridge `hsrb/head_rgbd_sensor/...` compressed topics, `head_rgbd_sensor_rgb_optical_frame` to `map` TF lookup, and viewpoint stability filtering.

> **Module docstring:** Camera configuration of the HSR robot, registered as `hsr`.

## Contents

- **Classes:** [`HsrCameraConfig`](#class-hsrcameraconfig) (0 methods)

## Classes

### Class `HsrCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr.py:L21-L44`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr.py#L21-L44) | **Bases:** `BaseCameraConfig`, `RGBDComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 0 prod, 0 test

Camera config for the HSR robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'hsr'` |  |
| `interface_type` | `str` | `'Kinect'` |  |
| `topic_depth` | `str` | `'hsrb/head_rgbd_sensor/depth_registered/image/compressedDepth'` |  |
| `topic_color` | `str` | `'hsrb/head_rgbd_sensor/rgb/image_raw/compressed'` |  |
| `topic_camera_info` | `str` | `'hsrb/head_rgbd_sensor/rgb/camera_info'` |  |
| `tf_from` | `str` | `'head_rgbd_sensor_rgb_optical_frame'` |  |
| `tf_to` | `str` | `'map'` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
