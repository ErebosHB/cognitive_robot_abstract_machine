[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.camera_configs.config_stereo`

- **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py) (147 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DepthCameraSource` and `StereoCameraConfig` (registered as `stereo`), combining `TfComponent` and `StaticCameraTransformComponent` for `RectifiedDepthCameraInterface` with per-stream ROS 2 QoS reliability, bounded `history_depth`, `synchronization_queue_size`, `max_depth`, and `__post_init__` validation.

> **Module docstring:** Configuration for rectified ROS stereo depth from any upstream processor.

## Contents

- **Classes:** [`DepthCameraSource`](#class-depthcamerasource) (0 methods), [`StereoCameraConfig`](#class-stereocameraconfig) (2 methods)

## Classes

### Class `DepthCameraSource`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py:L33-L39`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py#L33-L39) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

Registered source and interface identifiers for rectified depth.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StereoCameraConfig`

**Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py:L46-L147`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py#L46-L147) | **Bases:** `BaseCameraConfig`, `TfComponent`, `StaticCameraTransformComponent` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 19 test

Read aligned metric depth and a rectified left image from a ROS producer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interface_type` | `str` | `DepthCameraSource.RECTIFIED_DEPTH` | Interface identifier for rectified metric depth. |
| `topic_color` | `str` | `'/left/image_rect_color'` | Rectified left image topic. |
| `topic_depth` | `str` | `'/stereo/depth'` | Float32 meter depth topic aligned to the left image. |
| `topic_camera_info` | `str` | `'/left/camera_info'` | Per-frame left calibration topic. |
| `tf_from` | `str` | `'left_optical_frame'` | Rectified optical frame shared by all input messages. |
| `tf_to` | `str` | `'map'` | Global frame to transform the rectified optical frame to. |
| `lookup_viewpoint` | `bool` | `True` | Whether to require acquisition-time TF before consuming a frame. |
| `color_reliability` | `ReliabilityPolicy` | `ReliabilityPolicy.RELIABLE` | Requested reliability for camera images. |
| `depth_reliability` | `ReliabilityPolicy` | `ReliabilityPolicy.RELIABLE` | Requested reliability for inferred depth. |
| `calibration_reliability` | `ReliabilityPolicy` | `ReliabilityPolicy.RELIABLE` | Requested reliability for calibration messages. |
| `history_depth` | `int` | `2` | DDS history length for each subscription. |
| `synchronization_queue_size` | `int` | `30` | Maximum messages per stream retained for delayed depth matching. |
| `calibration_tolerance` | `float` | `0.03` | Maximum calibration timestamp difference in seconds. |
| `max_depth` | `float` | `10.0` | Maximum valid depth in meters. |

#### `StereoCameraConfig.registry_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py:L122-L126`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py#L122-L126) (5 LOC)

```python
@classproperty
def registry_name(cls: type[StereoCameraConfig]) -> str
```

**Explanation:** The camera source name recognized by the descriptor factory.

**Returns:** `str` — Returns `DepthCameraSource.STEREO`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 1)
- Overridden by: `robokudo.descriptors.camera_configs.config_foundation_stereo.FoundationStereoCameraConfig.registry_name`, `robokudo.descriptors.camera_configs.config_zed.ZedCameraConfig.registry_name`
- Intra-package callers: `robokudo/src/robokudo/descriptors/factories/cr_descriptor_factory.py:81 (CollectionReaderDescriptorFactory._camera_interface_types)`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:280 (test_stereo_sources_share_interface)`

#### `StereoCameraConfig.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py:L128-L147`](../../../../../../../robokudo/src/robokudo/descriptors/camera_configs/config_stereo.py#L128-L147) (20 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Reject unbounded buffering and contradictory transform settings.

**Returns:** `None`

**Implementation Details:**
- Key calls: `StereoPoseSourcesConflict`, `StereoOpticalFrameMissing`, `isfinite`, `InvalidStereoCalibrationTolerance`, `InvalidStereoMaximumDepth`, `InvalidStereoSynchronizationQueueSize`, `InvalidStereoHistoryDepth`
- Raises: `InvalidStereoCalibrationTolerance`; `InvalidStereoHistoryDepth`; `InvalidStereoMaximumDepth`; `InvalidStereoSynchronizationQueueSize`; `StereoOpticalFrameMissing`; `StereoPoseSourcesConflict`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
