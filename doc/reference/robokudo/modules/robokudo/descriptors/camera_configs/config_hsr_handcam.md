[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_hsr_handcam`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py) (55 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (0 active, 0 test-only, 1 unreferenced)

## Overview

Defines `HsrHandCameraConfig` for the Toyota HSR wrist/hand RGB-only camera (`ROSCameraWithoutDepthInterface`), setting `rotate_image = ImageRotation.COUNTERCLOCKWISE_90` and TF lookup from `hand_camera_frame` to `map`.

> **Module docstring:** The camera configuration of the HSR's hand camera.

## Contents

- **Classes:** [`HsrHandCameraConfig`](#class-hsrhandcameraconfig) (1 methods)

## Classes

### Class `HsrHandCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py:L25-L55`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py#L25-L55) | **Bases:** `BaseCameraConfig`, `ColorComponent`, `TfComponent`, `StableViewpointComponent`, `WorldDescriptorComponent` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 0 prod, 0 test

Camera config for the camera-in-hand on the Toyota HSR robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rotate_image` | `ImageRotation \| None` | `ImageRotation.COUNTERCLOCKWISE_90` | Optional rotation applied to the delivered image and calibration. |
| `interface_type` | `str` | `'ROSCameraWithoutDepthInterface'` |  |
| `topic_color` | `str` | `'hsrb/head_rgbd_sensor/rgb/image_raw/compressed'` |  |
| `topic_camera_info` | `str` | `'hsrb/head_rgbd_sensor/rgb/camera_info'` |  |
| `tf_from` | `str` | `'hand_camera_frame'` |  |
| `tf_to` | `str` | `'map'` |  |

#### `HsrHandCameraConfig.registry_name`

- **Kind:** `classproperty` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py:L37-L41`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_hsr_handcam.py#L37-L41) (5 LOC)

```python
@classproperty
def registry_name(cls) -> str
```

**Explanation:** Identifier selecting this camera configuration.

**Returns:** `str` — Returns `'hsr_handcam'`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
