[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_unreal_vision_bridge`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_unreal_vision_bridge.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_unreal_vision_bridge.py) (32 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `UnrealVisionBridgeCameraConfig` (registered as `unreal_vision_bridge`), providing minimal descriptor metadata (`interface_type='UnrealVisionBridge'`) for ingesting simulated Unreal Engine camera streams.

> **Module docstring:** Camera configuration of simulated cameras in Unreal Engine, read through the Unreal
Vision Bridge, registered as `unreal_vision_bridge`.

## Contents

- **Classes:** [`UnrealVisionBridgeCameraConfig`](#class-unrealvisionbridgecameraconfig) (0 methods)

## Classes

### Class `UnrealVisionBridgeCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_unreal_vision_bridge.py:L16-L32`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_unreal_vision_bridge.py#L16-L32) | **Bases:** `BaseCameraConfig` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 0 prod, 0 test

Configuration class for the Unreal Vision Bridge interface.

This class defines the minimal configuration required for connecting to
a camera interface in the Unreal Engine environment through the Vision Bridge.
It is used for simulated camera data in Unreal Engine-based simulations.

> **Note:**
    This is a minimal configuration that only specifies the interface type.
    Additional parameters may be required depending on the specific Unreal
    Engine simulation setup.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'unreal_vision_bridge'` |  |
| `interface_type` | `str` | `'UnrealVisionBridge'` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
