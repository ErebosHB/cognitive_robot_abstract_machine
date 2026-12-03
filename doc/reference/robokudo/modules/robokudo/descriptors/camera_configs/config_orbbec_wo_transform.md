[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_orbbec_wo_transform`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_orbbec_wo_transform.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_orbbec_wo_transform.py) (23 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the transform-free `OrbbecCameraConfig` variant (registered as `orbbec_wo_tf`) inheriting Orbbec Astra topics while disabling TF viewpoint lookups (`lookup_viewpoint = False`).

> **Module docstring:** Camera configuration of the Orbbec Astra without a TF pose lookup, registered as
`orbbec_wo_tf`.

## Contents

- **Classes:** [`OrbbecCameraConfig`](#class-orbbeccameraconfig) (0 methods)

## Classes

### Class `OrbbecCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_orbbec_wo_transform.py:L16-L23`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_orbbec_wo_transform.py#L16-L23) | **Bases:** `OrbbecCameraConfig` | **Decorators:** `@dataclass(slots=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Configuration class for the OrbBec Astra camera without transform lookup.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registry_name` | `ClassVar[str]` | `'orbbec_wo_tf'` |  |
| `lookup_viewpoint` | `bool` | `False` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
