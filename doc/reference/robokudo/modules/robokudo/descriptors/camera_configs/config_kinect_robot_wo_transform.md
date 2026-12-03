[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_kinect_robot_wo_transform`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot_wo_transform.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot_wo_transform.py) (37 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `KinectWoTfCameraConfig` (registered as `kinect_wo_tf`), subclassing `KinectCameraConfig` with `lookup_viewpoint = False` for benchtop or demo setups without a TF tree.

> **Module docstring:** Camera configuration of a Kinect on a robot without a TF pose lookup, registered as
`kinect_wo_tf`.

## Contents

- **Classes:** [`KinectWoTfCameraConfig`](#class-kinectwotfcameraconfig) (0 methods)

## Classes

### Class `KinectWoTfCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot_wo_transform.py:L16-L37`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_kinect_robot_wo_transform.py#L16-L37) | **Bases:** `KinectCameraConfig` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Configuration class for a Kinect camera setup without transform lookup.

This class defines the configuration parameters for a Kinect camera in a robotic
setup, similar to config_kinect_robot.py but with viewpoint lookup disabled.
It includes interface settings, topic names, and transformation settings.

> **Note:**
    This configuration is identical to config_kinect_robot.py except that
    lookup_viewpoint is set to False by default.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'kinect_wo_tf'` | Overwrite KinectCameraConfig. |
| `lookup_viewpoint` | `bool` | `False` | Overwrite KinectCameraConfig. |

*No methods defined directly on this class (pure data/enum/marker class).*
