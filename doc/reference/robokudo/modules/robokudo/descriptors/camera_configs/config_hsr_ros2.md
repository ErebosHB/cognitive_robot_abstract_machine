[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_hsr_ros2`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr_ros2.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr_ros2.py) (44 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `HsrRos2CameraConfig` (registered as `hsr_ros2`) configuring the Toyota HSR head RGB-D sensor on native ROS 2 topics (`/head_rgbd_sensor/rgb/image_rect_color/compressed`, `/head_rgbd_sensor/depth_registered/image/compressedDepth`, `/head_rgbd_sensor/rgb/camera_info`).

> **Module docstring:** Camera configuration of the HSR robot on ROS 2, registered as `hsr_ros2`.

## Contents

- **Classes:** [`HsrRos2CameraConfig`](#class-hsrros2cameraconfig) (0 methods)

## Classes

### Class `HsrRos2CameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr_ros2.py:L21-L44`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr_ros2.py#L21-L44) | **Bases:** `BaseCameraConfig`, `RGBDComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Camera config for the HSR robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'hsr_ros2'` |  |
| `interface_type` | `str` | `'Kinect'` |  |
| `topic_depth` | `str` | `'/head_rgbd_sensor/depth_registered/image/compressedDepth'` |  |
| `topic_color` | `str` | `'/head_rgbd_sensor/rgb/image_rect_color/compressed'` |  |
| `topic_camera_info` | `str` | `'/head_rgbd_sensor/rgb/camera_info'` |  |
| `tf_from` | `str` | `'head_rgbd_sensor_rgb_optical_frame'` |  |
| `tf_to` | `str` | `'map'` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
