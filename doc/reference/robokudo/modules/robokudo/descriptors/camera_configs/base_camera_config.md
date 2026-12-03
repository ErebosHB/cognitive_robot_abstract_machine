[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.base_camera_config`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/base_camera_config.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/base_camera_config.py) (20 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the minimal `BaseCameraConfig` base class declaring `registry_name` and `interface_type` fields inherited by every camera configuration plugin discovered by `CameraConfigRegistry`.

## Contents

- **Classes:** [`BaseCameraConfig`](#class-basecameraconfig) (0 methods)

## Classes

### Class `BaseCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/base_camera_config.py:L9-L20`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/base_camera_config.py#L9-L20) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 36 prod, 13 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | *(required)* | Name of the camera configuration in the registry.  Must be unique. |
| `interface_type` | `str` | *(required)* | Type of camera interface. |

*No methods defined directly on this class (pure data/enum/marker class).*
