[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.camera_model_adapters`

- **Source:** [`robokudo/src/robokudo/io/camera_model_adapters.py`](../../../../../../robokudo/src/robokudo/io/camera_model_adapters.py) (147 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (2 active, 1 test-only, 0 unreferenced)

## Overview

Implements `RosCameraModelAdapter` (and Open3D camera-model adapters) translating between ROS 2 `sensor_msgs.msg.CameraInfo` messages and ROS-independent `PinholeCameraModel` / `CameraDistortion` representations.

> **Module docstring:** Conversions between semantic camera models and library boundary types.

## Contents

- **Classes:** [`RosCameraModelAdapter`](#class-roscameramodeladapter) (2 methods), [`Open3DCameraModelAdapter`](#class-open3dcameramodeladapter) (1 methods)

## Classes

### Class `RosCameraModelAdapter`

**Source:** [`robokudo/src/robokudo/io/camera_model_adapters.py:L32-L117`](../../../../../../robokudo/src/robokudo/io/camera_model_adapters.py#L32-L117) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 6 prod, 15 test

Convert pinhole calibration at the ROS message boundary.

#### `RosCameraModelAdapter.from_camera_info`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_model_adapters.py:L38-L76`](../../../../../../robokudo/src/robokudo/io/camera_model_adapters.py#L38-L76) (39 LOC)

```python
@staticmethod
def from_camera_info(*, camera_info: CameraInfo) -> PinholeCameraModel
```

**Explanation:** Parses a ROS `CameraInfo` message into a ROS-independent `PinholeCameraModel`, mapping `width`/`height` and intrinsic entries `(k[0], k[4], k[2], k[5])` and validating `distortion_model` and `d` coefficients (raising `CameraDistortionModelMissing` if nonzero coefficients lack a model name, or `UnsupportedCameraDistortionModel` for unrecognized distortion models).

**Contract (Docstring):** Return a semantic model parsed from a ROS camera-info message.

**Parameters:**
- `camera_info`: `CameraInfo` — Calibration supplied by a ROS image stream.

**Returns:** `PinholeCameraModel` — Semantic pinhole calibration.

**Implementation Details:**
- Key calls: `PinholeCameraModel`, `CameraResolution`, `Point2`, `any`, `CameraDistortionModelMissing`, `tuple`, `NoCameraDistortion`, `CameraDistortion.from_ordered_coefficients`, `UnsupportedCameraDistortionModel`
- Raises: `CameraDistortionModelMissing` (If nonzero coefficients have no model.); `UnsupportedCameraDistortionModel` (If the model is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 11)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:655 (ROSCameraInterface.store_latest_frame_observation)`, `robokudo/src/robokudo/io/camera_without_depth_interface.py:237 (OpenCVCameraWithoutDepthInterface.set_data)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:411 (RectifiedDepthCameraInterface._store_rectified_frame)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:212 (test_camera_info_conversion_preserves_effective_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:231 (test_camera_model_conversion_preserves_ros_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:284 (test_ros_frame_alias_reuses_robot_optical_body)`, `test/robokudo_test/test_camera_interface_observation.py:381 (test_mismatched_pose_child_is_rejected_at_acquisition)`, `test/robokudo_test/test_camera_interface_observation.py:420 (test_camera_observation_reuses_camera_rooted_in_stream_frame)` (+6 more)

#### `RosCameraModelAdapter.to_camera_info`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/io/camera_model_adapters.py:L79-L117`](../../../../../../robokudo/src/robokudo/io/camera_model_adapters.py#L79-L117) (39 LOC)

```python
@staticmethod
def to_camera_info(*, camera_model: PinholeCameraModel, frame_id: str) -> CameraInfo
```

**Explanation:** Test-only inverse adapter converting a `PinholeCameraModel` and `frame_id` into a ROS `CameraInfo` message with identity rectification matrix `r`, projection matrix `p`, intrinsic matrix `k`, and `plumb_bob` zero distortion coefficients when `camera_model.distortion` is `NONE`.

**Contract (Docstring):** Return a ROS camera-info message for a semantic model.

**Parameters:**
- `camera_model`: `PinholeCameraModel` — Effective image calibration.
- `frame_id`: `str` — Optical frame stored in the message header.

**Returns:** `CameraInfo` — ROS camera-info message matching the model.

**Implementation Details:**
- Key calls: `float`, `np.eye(3).reshape(9).tolist`, `np.eye(3).reshape`, `np.eye`, `camera_model.intrinsic_matrix.reshape(9).tolist`, `camera_model.intrinsic_matrix.reshape`, `list`, `camera_model.distortion.to_ordered_coefficients`, `CameraInfo`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:233 (test_camera_model_conversion_preserves_ros_calibration)`, `test/robokudo_test/test_camera_model_adapters.py:80 (test_ros_camera_model_adapter_writes_camera_info)`

### Class `Open3DCameraModelAdapter`

**Source:** [`robokudo/src/robokudo/io/camera_model_adapters.py:L124-L147`](../../../../../../robokudo/src/robokudo/io/camera_model_adapters.py#L124-L147) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 10 prod, 2 test

Convert pinhole calibration at the Open3D boundary.

#### `Open3DCameraModelAdapter.to_intrinsic`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_model_adapters.py:L130-L147`](../../../../../../robokudo/src/robokudo/io/camera_model_adapters.py#L130-L147) (18 LOC)

```python
@staticmethod
def to_intrinsic(*, camera_model: PinholeCameraModel) -> open3d.camera.PinholeCameraIntrinsic
```

**Explanation:** Return Open3D calibration matching a semantic model.

**Parameters:**
- `camera_model`: `PinholeCameraModel` — Effective image calibration.

**Returns:** `open3d.camera.PinholeCameraIntrinsic` — Open3D intrinsic object.

**Implementation Details:**
- Key calls: `open3d.camera.PinholeCameraIntrinsic`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:322 (ImageClusterExtractor._prepare_images)`, `robokudo/src/robokudo/annotators/image_preprocessor.py:138 (ImagePreprocessorAnnotator.update)`, `robokudo/src/robokudo/annotators/tsdf_annotator.py:200 (TSDFAnnotator.compute)`, `robokudo/src/robokudo/utils/annotator_helper.py:222 (scale_camera_intrinsics)`, `robokudo/src/robokudo/utils/o3d_helper.py:357 (get_cloud_from_rgb_depth_and_mask)`
- Test references: `test/robokudo_test/test_camera_model_adapters.py:106 (test_open3d_camera_model_adapter_creates_intrinsic)`
