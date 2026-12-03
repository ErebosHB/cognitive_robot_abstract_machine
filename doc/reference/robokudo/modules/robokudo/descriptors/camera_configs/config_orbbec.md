[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_orbbec`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_orbbec.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_orbbec.py) (48 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `OrbbecCameraConfig` (registered as `orbbec`) for Orbbec Astra cameras (`Kinect` interface) reading raw depth (`/camera/depth/image_raw`, `depth_hints='raw'`) and compressed color (`/camera/color/image_raw/compressed`) with TF from `camera_color_optical_frame` to `map`.

> **Module docstring:** Camera configuration of the Orbbec Astra, registered as `orbbec`.

## Contents

- **Classes:** [`OrbbecCameraConfig`](#class-orbbeccameraconfig) (0 methods)

## Classes

### Class `OrbbecCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_orbbec.py:L21-L48`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_orbbec.py#L21-L48) | **Bases:** `BaseCameraConfig`, `RGBDComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 4 prod, 0 test

Configuration class for the OrbBec Astra camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'orbbec'` |  |
| `interface_type` | `str` | `'Kinect'` |  |
| `topic_depth` | `str` | `'/camera/depth/image_raw'` |  |
| `topic_color` | `str` | `'/camera/color/image_raw/compressed'` |  |
| `topic_camera_info` | `str` | `'/camera/color/camera_info'` |  |
| `tf_from` | `str` | `'camera_color_optical_frame'` |  |
| `tf_to` | `str` | `'map'` |  |
| `depth_hints` | `str` | `'raw'` |  |
| `filter_blurred_images` | `bool` | `False` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
