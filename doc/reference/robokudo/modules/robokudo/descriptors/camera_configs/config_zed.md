[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_zed`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_zed.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_zed.py) (57 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ZedSource` and `ZedCameraConfig` (registered as `zed`), subclassing `StereoCameraConfig` with ZED Mini / ZED 2i ROS 2 wrapper 5.1+ default topics (`/zed/zed_node/left/color/rect/image`, `/zed/zed_node/depth/depth_registered`, `zed_left_camera_optical_frame`).

> **Module docstring:** Topic defaults shared by ZED Mini and ZED 2i ROS 2 wrappers.

## Contents

- **Classes:** [`ZedSource`](#class-zedsource) (0 methods), [`ZedCameraConfig`](#class-zedcameraconfig) (1 methods)

## Classes

### Class `ZedSource`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_zed.py:L18-L23`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_zed.py#L18-L23) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Registered name of the ZED topic preset.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ZedCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_zed.py:L27-L57`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_zed.py#L27-L57) | **Bases:** `StereoCameraConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Use `StereoCameraConfig` with ZED wrapper 5.1+ topic names.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_color` | `str` | `'/zed/zed_node/left/color/rect/image'` | Rectified left color stream in the default wrapper namespace. |
| `topic_camera_info` | `str` | `'/zed/zed_node/left/color/rect/camera_info'` | Per-acquisition calibration of the rectified left pixel grid. |
| `topic_depth` | `str` | `'/zed/zed_node/depth/depth_registered'` | SDK depth aligned to the left image; configure float32 meters. |
| `tf_from` | `str` | `'zed_left_camera_optical_frame'` | Left optical frame for the default camera name; override when renamed. |

#### `ZedCameraConfig.registry_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_zed.py:L53-L57`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_zed.py#L53-L57) (5 LOC)

```python
@classproperty
def registry_name(cls) -> str
```

**Explanation:** Select the ZED preset in the camera registry.

**Returns:** `str` — Returns `ZedSource.ZED`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 1)
- Overrides: `robokudo.descriptors.camera_configs.config_stereo.StereoCameraConfig.registry_name`
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:83 (CollectionReaderDescriptorFactory._camera_interface_types)`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:280 (test_stereo_sources_share_interface)`
