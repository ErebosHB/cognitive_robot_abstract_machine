[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_foundation_stereo`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py) (42 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `FoundationStereoSource` and `FoundationStereoCameraConfig` (registered as `foundation_stereo`), subclassing `StereoCameraConfig` with default depth topic `/ffs/depth` for consuming external Fast-FoundationStereo ROS 2 metric depth output.

> **Module docstring:** Topic defaults for an external FoundationStereo ROS depth producer.

## Contents

- **Classes:** [`FoundationStereoSource`](#class-foundationstereosource) (0 methods), [`FoundationStereoCameraConfig`](#class-foundationstereocameraconfig) (1 methods)

## Classes

### Class `FoundationStereoSource`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py:L18-L23`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py#L18-L23) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Registered name of the FoundationStereo topic preset.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FoundationStereoCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py:L27-L42`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py#L27-L42) | **Bases:** `StereoCameraConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Use `StereoCameraConfig` with Fast-FoundationStereo depth output.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_depth` | `str` | `'/ffs/depth'` | Metric depth output from the external inference node. |

#### `FoundationStereoCameraConfig.registry_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py:L38-L42`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_foundation_stereo.py#L38-L42) (5 LOC)

```python
@classproperty
def registry_name(cls) -> str
```

**Explanation:** Select the FoundationStereo preset in the camera registry.

**Returns:** `str` — Returns `FoundationStereoSource.FOUNDATION_STEREO`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 1)
- Overrides: `robokudo.descriptors.camera_configs.config_stereo.StereoCameraConfig.registry_name`
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:82 (CollectionReaderDescriptorFactory._camera_interface_types)`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:280 (test_stereo_sources_share_interface)`
