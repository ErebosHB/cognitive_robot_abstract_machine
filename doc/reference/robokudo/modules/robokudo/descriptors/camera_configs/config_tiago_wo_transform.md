[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_tiago_wo_transform`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_tiago_wo_transform.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_tiago_wo_transform.py) (31 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `TiagoWoTfCameraConfig` (registered as `tiago_wo_tf`), subclassing `TiagoCameraConfig` with `lookup_viewpoint = False` to run TIAGo Xtion pipelines without TF camera-pose queries.

> **Module docstring:** Camera configuration of the Xtion camera on the TIAGo robot without a TF pose lookup,
registered as `tiago_wo_tf`.

## Contents

- **Classes:** [`TiagoWoTfCameraConfig`](#class-tiagowotfcameraconfig) (0 methods)

## Classes

### Class `TiagoWoTfCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_tiago_wo_transform.py:L16-L31`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_tiago_wo_transform.py#L16-L31) | **Bases:** `TiagoCameraConfig` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 0 prod, 0 test

Configuration class for the TIAGo robot's Xtion camera without transform lookup.

This class defines the configuration parameters for the Xtion RGB-D camera
mounted on the TIAGo robot, similar to config_tiago.py but with viewpoint
lookup disabled. It includes settings for camera interface and topic names.

> **Note:**
    This configuration is identical to config_tiago.py except that
    lookup_viewpoint is set to False by default.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'tiago_wo_tf'` |  |
| `lookup_viewpoint` | `bool` | `False` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
