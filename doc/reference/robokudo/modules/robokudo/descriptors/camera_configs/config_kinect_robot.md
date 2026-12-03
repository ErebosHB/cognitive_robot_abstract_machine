[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_kinect_robot`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot.py) (82 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `KinectCameraConfig` (registered as `kinect`) for robot-mounted Kinect RGB-D streams (`/kinect_head/rgb/image_color/compressed`, `/kinect_head/depth_registered/image_raw/compressedDepth`) with `hi_res_mode=True`, 0.5x `ColorToDepthRatio`, and TF lookup from `head_mount_kinect_rgb_optical_frame` to `map`.

> **Module docstring:** Camera configuration of a Kinect on a robot, registered as `kinect`.

## Contents

- **Classes:** [`KinectCameraConfig`](#class-kinectcameraconfig) (0 methods)

## Classes

### Class `KinectCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot.py:L22-L82`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot.py#L22-L82) | **Bases:** `BaseCameraConfig`, `RGBDComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 4 prod, 5 test

Configuration class for a Kinect camera setup in a robotic environment.

This class defines the configuration parameters for a Kinect camera, including
interface settings, topic names, and transformation settings. It is designed to work
with ROS topics and TF transformations.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'kinect'` | Overwrite BaseCameraConfig. |
| `interface_type` | `str` | `'Kinect'` | Overwrite BaseCameraConfig. |
| `topic_depth` | `str` | `'/kinect_head/depth_registered/image_raw/compressedDepth'` | Overwrite RGBDComponent. |
| `topic_color` | `str` | `'/kinect_head/rgb/image_color/compressed'` | Overwrite RGBDComponent. |
| `topic_camera_info` | `str` | `'/kinect_head/rgb/camera_info'` | Overwrite RGBDComponent. |
| `color_to_depth_ratio` | `ColorToDepthRatio` | `field(default_factory=lambda: ColorToDepthRatio(horizontal=0.5, vertical=0.5))` | Overwrite RGBDComponent. |
| `hi_res_mode` | `bool` | `True` | Overwrite RGBDComponent. |
| `tf_from` | `str` | `'head_mount_kinect_rgb_optical_frame'` | Overwrite TFComponent. |
| `tf_to` | `str` | `'map'` | Overwrite TFComponent. |

*No methods defined directly on this class (pure data/enum/marker class).*
