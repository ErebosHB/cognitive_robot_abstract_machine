[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.camera_model`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py) (664 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 12 classes, 0 top-level functions, 39 total functions/methods (39 active, 0 test-only, 0 unreferenced)

## Overview

Defines structured camera calibration models (`PinholeCameraModel`) and lens distortion representations (`CameraDistortion`, `CameraDistortionModel`, `NoCameraDistortion`, plumb-bob/rational/equidistant models) with ROS `CameraInfo` coefficient conversion, intrinsic matrix computation, field-of-view derivation, and resolution scaling.

> **Module docstring:** Models of how a camera projects the world into an image, and of the distortion of its
lens.

## Contents

- **Classes:** [`CameraModel`](#class-cameramodel) (3 methods), [`FieldOfViewCameraModel`](#class-fieldofviewcameramodel) (3 methods), [`PinholeCameraModel`](#class-pinholecameramodel) (7 methods), [`CameraDistortionModel`](#class-cameradistortionmodel) (1 methods), [`CameraDistortion`](#class-cameradistortion) (7 methods), [`NoCameraDistortion`](#class-nocameradistortion) (4 methods), [`RadialTangentialCameraDistortion`](#class-radialtangentialcameradistortion) (1 methods), [`PlumbBobCameraDistortion`](#class-plumbbobcameradistortion) (4 methods), [`RationalPolynomialCameraDistortion`](#class-rationalpolynomialcameradistortion) (4 methods), [`EquidistantCameraDistortion`](#class-equidistantcameradistortion) (4 methods), [`CameraRange`](#class-camerarange) (1 methods), [`CameraModality`](#class-cameramodality) (0 methods)

## Classes

### Class `CameraModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L33-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L33-L70) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Describe how a camera maps viewing rays to an image.

#### `CameraModel.field_of_view`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L40-L43`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L40-L43) (4 LOC)

```python
@property
@abstractmethod
def field_of_view(self) -> FieldOfView
```

**Explanation:** Return the angular extent represented by the model.

**Returns:** `FieldOfView`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.datastructures.camera_model.FieldOfViewCameraModel.field_of_view`, `semantic_digital_twin.datastructures.camera_model.PinholeCameraModel.field_of_view`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:690 (Camera.field_of_view)`

#### `CameraModel.resolution`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L47-L50`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L47-L50) (4 LOC)

```python
@property
@abstractmethod
def resolution(self) -> CameraResolution
```

**Explanation:** Return the image resolution represented by the model.

**Returns:** `CameraResolution`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.datastructures.camera_model.FieldOfViewCameraModel.resolution`, `semantic_digital_twin.datastructures.camera_model.PinholeCameraModel.resolution`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:697 (Camera.resolution)`

#### `CameraModel._validate_field_of_view`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L53-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L53-L70) (18 LOC)

```python
@staticmethod
def _validate_field_of_view(field_of_view: FieldOfView) -> None
```

**Explanation:** Validate that both viewing angles lie between zero and pi.

**Parameters:**
- `field_of_view`: `FieldOfView` — Angular extent to validate.

**Returns:** `None`

**Implementation Details:**
- Key calls: `InvalidCameraFieldOfViewError`
- Raises: `InvalidCameraFieldOfViewError` (If either angle is outside the valid range.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:95 (FieldOfViewCameraModel.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:189 (PinholeCameraModel.from_field_of_view)`

### Class `FieldOfViewCameraModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L74-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L74-L103) | **Bases:** `CameraModel` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 24 test

Describe an ideal camera from its angular extent and image resolution.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `angular_extent` | `FieldOfView` | `field(kw_only=True)` | Angular extent of the camera image. |
| `image_resolution` | `CameraResolution` | `field(default_factory=CameraResolution, kw_only=True)` | Pixel dimensions of images produced by the camera. |

#### `FieldOfViewCameraModel.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L91-L95`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L91-L95) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validate that both viewing angles describe a physical camera.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._validate_field_of_view`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldOfViewCameraModel.field_of_view`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L98-L99`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L98-L99) (2 LOC)

```python
@property
def field_of_view(self) -> FieldOfView
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraModel.field_of_view`):** Return the angular extent represented by the model.

Read-only property returning `self.angular_extent`.

**Returns:** `FieldOfView` — Returns `self.angular_extent`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_model.CameraModel.field_of_view) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraModel.field_of_view`
- Test references: `test/robokudo_test/test_ray_tracing_camera_interface.py:106 (test_interface_publishes_effective_model_for_field_of_view_camera)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:276 (test_field_of_view_model_exposes_declared_value)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:267 (test_render_derives_pinhole_calibration)`

#### `FieldOfViewCameraModel.resolution`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L102-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L102-L103) (2 LOC)

```python
@property
def resolution(self) -> CameraResolution
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraModel.resolution`):** Return the image resolution represented by the model.

Read-only property returning `self.image_resolution`.

**Returns:** `CameraResolution` — Returns `self.image_resolution`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_model.CameraModel.resolution) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 17)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraModel.resolution`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:70 (test_field_of_view_camera_model_has_default_resolution)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:81 (test_field_of_view_camera_model_preserves_explicit_resolution)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:138 (test_combined_render_uses_requested_depth_convention)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:144 (test_combined_render_uses_requested_depth_convention)`, `test/semantic_digital_twin_test/test_raytracer/test_camera_rendering.py:149 (test_combined_render_uses_requested_depth_convention)` (+12 more)

### Class `PinholeCameraModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L107-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L107-L263) | **Bases:** `CameraModel` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

Describe a calibrated pinhole projection for one image stream.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `image_resolution` | `CameraResolution` | `field(kw_only=True)` | Pixel dimensions of images produced with this calibration. |
| `focal_length_x` | `float` | `field(kw_only=True)` | Horizontal focal length in pixels. |
| `focal_length_y` | `float` | `field(kw_only=True)` | Vertical focal length in pixels. |
| `principal_point` | `Point2` | `field(kw_only=True)` | Image position in pixels from the top-left corner, including fractional pixels. |
| `distortion` | `CameraDistortion` | `field(default_factory=lambda: NoCameraDistortion())` | Lens-distortion parameters associated with the calibration. |

#### `PinholeCameraModel.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L137-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L137-L155) (19 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validate the focal lengths and principal point.

**Returns:** `None`

**Implementation Details:**
- Key calls: `float`, `InvalidPinholeCameraModelError`, `any`, `math.isfinite`
- Raises: `InvalidPinholeCameraModelError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PinholeCameraModel.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L157-L172`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L157-L172) (16 LOC)

```python
def __eq__(self, other: object) -> bool
```

**Explanation:** Compare calibration values, including numeric principal-point coordinates.

**Parameters:**
- `other`: `object`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `float`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PinholeCameraModel.from_field_of_view`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L175-L202`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L175-L202) (28 LOC)

```python
@classmethod
def from_field_of_view(cls, resolution: CameraResolution, field_of_view: FieldOfView, distortion: CameraDistortion | None=None) -> PinholeCameraModel
```

**Explanation:** Validates `field_of_view` and constructs a centered `PinholeCameraModel` for `resolution` by computing `focal_length_x = width / (2 * tan(horizontal_angle / 2))` and `focal_length_y = height / (2 * tan(vertical_angle / 2))`, placing `principal_point` at `(width / 2, height / 2)`, and defaulting `distortion` to `NoCameraDistortion()`.

**Contract (Docstring):** Create a centered pinhole model for an angular image extent.

**Parameters:**
- `resolution`: `CameraResolution` — Pixel dimensions of the modeled image.
- `field_of_view`: `FieldOfView` — Horizontal and vertical angular extent.
- `distortion`: `CameraDistortion | None` = `None` — Lens distortion associated with the image.

**Returns:** `PinholeCameraModel` — Centered pinhole calibration matching the requested extent.

**Implementation Details:**
- Key calls: `cls`, `Point2`, `NoCameraDistortion`, `math.tan`, `cls._validate_field_of_view`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 21)
- Cross-package callers: `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_cylinders.py:115 (WorldDescriptor.__init__)`, `robokudo/src/robokudo/descriptors/worlds/world_semdt_raytracer_tabletop.py:174 (WorldDescriptor.__init__)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:316 (RayTracer.create_camera_rays)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:444 (RayTracer.render)`
- Test references: `test/robokudo_test/_perception_world.py:156 (camera_model)`, `test/robokudo_test/test_camera_interface_observation.py:400 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_observation.py:46 (test_cas_exposes_camera_observation_without_copying_camera)`, `test/robokudo_test/test_camera_observation.py:93 (test_camera_observation_requires_pose_for_spatial_access)`, `test/robokudo_test/test_camera_observation.py:123 (test_camera_observation_returns_copy_with_pose)` (+16 more)

#### `PinholeCameraModel.resolution`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L205-L206`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L205-L206) (2 LOC)

```python
@property
def resolution(self) -> CameraResolution
```

**Explanation:** Read-only property returning `self.image_resolution` (`CameraResolution`). Used extensively across `robokudo` camera adapters and perception annotators.

**Inherited Contract (`semantic_digital_twin.datastructures.camera_model.CameraModel.resolution`):** Return the image resolution represented by the model.

**Returns:** `CameraResolution`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 4, dynamic: 3, tests: 63)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraModel.resolution`
- Cross-package callers: `robokudo/src/robokudo/io/camera_model_adapters.py:93 (RosCameraModelAdapter.to_camera_info)`, `robokudo/src/robokudo/io/camera_model_adapters.py:94 (RosCameraModelAdapter.to_camera_info)`, `robokudo/src/robokudo/io/camera_model_adapters.py:142 (Open3DCameraModelAdapter.to_intrinsic)`, `robokudo/src/robokudo/io/camera_model_adapters.py:141 (Open3DCameraModelAdapter.to_intrinsic)`, `robokudo/src/robokudo/types/camera.py:110 (CameraObservation.resolution)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:139 (TexturedColorRenderingMode.validate_camera_model)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_rendering.py:158 (TexturedColorRenderingMode.render)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:244 (RayTracer.create_segmentation_and_depth)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/raytracer.py:324 (RayTracer.create_camera_rays)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:214 (test_camera_info_conversion_preserves_effective_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:428 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:651 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:684 (test_rgb_only_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:749 (test_rgb_only_rotation_updates_effective_calibration)` (+58 more)

#### `PinholeCameraModel.field_of_view`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L209-L228`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L209-L228) (20 LOC)

```python
@property
def field_of_view(self) -> FieldOfView
```

**Explanation:** Computes the exact horizontal and vertical angular extent as `FieldOfView` by summing `atan(cx / fx) + atan((width - cx) / fx)` and `atan(cy / fy) + atan((height - cy) / fy)`, accurately handling off-center principal points.

**Contract (Docstring):** Calculate the angular extent represented by the calibration.

**Returns:** `FieldOfView`

**Implementation Details:**
- Key calls: `FieldOfView`, `math.atan`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 5)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraModel.field_of_view`
- Cross-package callers: `robokudo/src/robokudo/types/camera.py:117 (CameraObservation.field_of_view)`
- Test references: `test/robokudo_test/test_camera_observation.py:76 (test_cas_exposes_camera_observation_without_copying_camera)`, `test/robokudo_test/test_raytracer_optical_observation.py:78 (rectangular_frame)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:48 (test_pinhole_camera_model_from_field_of_view_preserves_projection)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:52 (test_pinhole_camera_model_from_field_of_view_preserves_projection)`, `test/semantic_digital_twin_test/test_robots/test_camera_annotation.py:67 (test_camera_can_be_added_without_a_robot)`

#### `PinholeCameraModel.intrinsic_matrix`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L231-L241`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L231-L241) (11 LOC)

```python
@property
def intrinsic_matrix(self) -> np.ndarray
```

**Explanation:** Builds and returns the 3x3 pinhole camera calibration matrix `K = [[fx, 0, cx], [0, fy, cy], [0, 0, 1]]` as a NumPy array. Heavily consumed cross-package by `robokudo` pose estimators (e.g., FoundationPose) and point-cloud ROI extractors.

**Contract (Docstring):** Return the pinhole calibration matrix.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:440 (PoseVisualization.draw_axes)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1029 (FoundationPoseAnnotator.is_plausible_track)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:131 (FoundationPoseEstimator.estimate_pose)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:146 (FoundationPoseEstimator.track_pose)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:85 (generate_roi_with_mask_from_points)`, `robokudo/src/robokudo/annotators/sift_annotator.py:166 (SIFTAnnotator._keypoints_to_point_cloud)` (+5 more)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:745 (test_rgb_only_rotation_updates_effective_calibration)`, `test/robokudo_test/test_camera_model_adapters.py:49 (test_ros_camera_model_adapter_reads_camera_info)`, `test/robokudo_test/test_camera_model_adapters.py:89 (test_ros_camera_model_adapter_writes_camera_info)`, `test/robokudo_test/test_camera_model_adapters.py:110 (test_open3d_camera_model_adapter_creates_intrinsic)`, `test/robokudo_test/test_foundation_pose.py:991 (test_axes_are_drawn_in_color_image_pixels_from_the_depth_image_calibration)` (+7 more)

#### `PinholeCameraModel.scaled`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L243-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L243-L263) (21 LOC)

```python
def scaled(self, scale_x: float, scale_y: float) -> PinholeCameraModel
```

**Explanation:** Returns a new `PinholeCameraModel` adjusted for an image resized by `(scale_x, scale_y)`, scaling `image_resolution` (truncated to `int`), `focal_length_x`, `focal_length_y`, and `principal_point` while preserving `self.distortion`. Widely used in `robokudo` image preprocessors and depth alignment.

**Contract (Docstring):** Return the calibration for an image scaled along both axes.

**Parameters:**
- `scale_x`: `float` — Horizontal image scale.
- `scale_y`: `float` — Vertical image scale.

**Returns:** `PinholeCameraModel` — Calibration matching the scaled image.

**Implementation Details:**
- Key calls: `PinholeCameraModel`, `CameraResolution`, `int`, `Point2`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 0, dynamic: 1, tests: 3)
- Cross-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:433 (PoseVisualization.draw_axes)`, `robokudo/src/robokudo/annotators/foundation_pose.py:906 (FoundationPoseAnnotator.color_and_depth_frame)`, `robokudo/src/robokudo/annotators/human_and_pose.py:375 (HumanAndPoseAnnotator._depth_frame)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:317 (ImageClusterExtractor._prepare_images)`, `robokudo/src/robokudo/annotators/image_preprocessor.py:133 (ImagePreprocessorAnnotator.update)`, `robokudo/src/robokudo/annotators/static_object_detector.py:426 (StaticObjectDetectorAnnotator.update)` (+2 more)
- Test references: `test/robokudo_test/test_foundation_pose.py:982 (test_axes_are_drawn_in_color_image_pixels_from_the_depth_image_calibration)`, `test/robokudo_test/test_static_object_detector.py:144 (observed_offset_body)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:124 (test_pinhole_camera_model_scales_projection_and_preserves_distortion)`

### Class `CameraDistortionModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L269-L299`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L269-L299) | **Bases:** `StrEnum` | **Class references:** 25 prod, 18 test

Identify the mathematical model used for lens distortion.

#### `CameraDistortionModel.coefficient_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L295-L299`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L295-L299) (5 LOC)

```python
@property
def coefficient_count(self) -> int
```

**Explanation:** Property that looks up the concrete `CameraDistortion` subclass registered for this enum member via `CameraDistortion.get_type_for_model(self)` and returns its `coefficient_count`.

**Contract (Docstring):** Return the number of coefficients defined by this model.

**Returns:** `int`

**Implementation Details:**
- Key calls: `CameraDistortion.get_type_for_model`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/camera_model_adapters.py:97 (RosCameraModelAdapter.to_camera_info)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:390 (CameraDistortion.from_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:386 (CameraDistortion.from_ordered_coefficients)`
- Test references: `test/robokudo_test/test_camera_model_adapters.py:63 (test_ros_camera_model_adapter_accepts_empty_model_with_zero_coefficients)`

### Class `CameraDistortion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L303-L394`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L303-L394) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 8 prod, 9 test

Describe lens distortion using ROS `CameraInfo` model conventions.

#### `CameraDistortion.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L308-L318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L308-L318) (11 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validate that every coefficient is finite.

**Returns:** `None`

**Implementation Details:**
- Key calls: `all`, `math.isfinite`, `self.to_ordered_coefficients`, `InvalidCameraDistortionError`
- Raises: `InvalidCameraDistortionError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CameraDistortion.model`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L322-L325`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L322-L325) (4 LOC)

```python
@property
@abstractmethod
def model(self) -> CameraDistortionModel
```

**Explanation:** Abstract property returning the `CameraDistortionModel` enum member identifying the distortion parameterization implemented by a concrete subclass.

**Contract (Docstring):** Return the mathematical model represented by this value.

**Returns:** `CameraDistortionModel`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 1, tests: 2)
- Overridden by: `semantic_digital_twin.datastructures.camera_model.NoCameraDistortion.model`, `semantic_digital_twin.datastructures.camera_model.PlumbBobCameraDistortion.model`, `semantic_digital_twin.datastructures.camera_model.RationalPolynomialCameraDistortion.model`, `semantic_digital_twin.datastructures.camera_model.EquidistantCameraDistortion.model`
- Cross-package callers: `robokudo/src/robokudo/io/camera_model_adapters.py:99 (RosCameraModelAdapter.to_camera_info)`, `robokudo/src/robokudo/io/camera_model_adapters.py:95 (RosCameraModelAdapter.to_camera_info)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:316 (CameraDistortion.__post_init__)`
- Test references: `test/robokudo_test/test_camera_model_adapters.py:91 (test_ros_camera_model_adapter_writes_camera_info)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:217 (test_distortion_factory_roundtrips_subclass_coefficients)`

#### `CameraDistortion.to_ordered_coefficients`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L328-L331`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L328-L331) (4 LOC)

```python
@abstractmethod
def to_ordered_coefficients(self) -> tuple[float, ...]
```

**Explanation:** Abstract method that serializes the distortion parameters into a tuple of floats ordered according to the ROS `sensor_msgs/CameraInfo` convention for `self.model`.

**Contract (Docstring):** Return coefficients in the ROS order defined by `model`.

**Returns:** `tuple[float, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 7)
- Overridden by: `semantic_digital_twin.datastructures.camera_model.NoCameraDistortion.to_ordered_coefficients`, `semantic_digital_twin.datastructures.camera_model.PlumbBobCameraDistortion.to_ordered_coefficients`, `semantic_digital_twin.datastructures.camera_model.RationalPolynomialCameraDistortion.to_ordered_coefficients`, `semantic_digital_twin.datastructures.camera_model.EquidistantCameraDistortion.to_ordered_coefficients`
- Cross-package callers: `robokudo/src/robokudo/io/camera_model_adapters.py:100 (RosCameraModelAdapter.to_camera_info)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:313 (CameraDistortion.__post_init__)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:222 (test_camera_info_conversion_preserves_effective_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:461 (test_camera_observation_creates_standalone_camera_without_world_pose)`, `test/robokudo_test/test_camera_model_adapters.py:51 (test_ros_camera_model_adapter_reads_camera_info)`, `test/robokudo_test/test_camera_model_adapters.py:92 (test_ros_camera_model_adapter_writes_camera_info)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:174 (test_plumb_bob_distortion_names_ordered_coefficients)` (+2 more)

#### `CameraDistortion.coefficient_count`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L335-L338`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L335-L338) (4 LOC)

```python
@property
@abstractmethod
def coefficient_count(self) -> int
```

**Explanation:** Abstract property declaring the exact number of scalar distortion coefficients required by a concrete `CameraDistortion` model.

**Contract (Docstring):** Return the number of coefficients required by this distortion model.

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overridden by: `semantic_digital_twin.datastructures.camera_model.NoCameraDistortion.coefficient_count`, `semantic_digital_twin.datastructures.camera_model.PlumbBobCameraDistortion.coefficient_count`, `semantic_digital_twin.datastructures.camera_model.RationalPolynomialCameraDistortion.coefficient_count`, `semantic_digital_twin.datastructures.camera_model.EquidistantCameraDistortion.coefficient_count`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/camera_model_adapters.py:97 (RosCameraModelAdapter.to_camera_info)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:299 (CameraDistortionModel.coefficient_count)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:390 (CameraDistortion.from_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:386 (CameraDistortion.from_ordered_coefficients)`

#### `CameraDistortion._from_ordered_coefficients`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L342-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L342-L347) (6 LOC)

```python
@classmethod
@abstractmethod
def _from_ordered_coefficients(cls, ordered_coefficients: tuple[float, ...]) -> Self
```

**Explanation:** Construct distortion from coefficients with a validated count and ROS order.

**Parameters:**
- `ordered_coefficients`: `tuple[float, ...]`

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.datastructures.camera_model.NoCameraDistortion._from_ordered_coefficients`, `semantic_digital_twin.datastructures.camera_model.PlumbBobCameraDistortion._from_ordered_coefficients`, `semantic_digital_twin.datastructures.camera_model.RationalPolynomialCameraDistortion._from_ordered_coefficients`, `semantic_digital_twin.datastructures.camera_model.EquidistantCameraDistortion._from_ordered_coefficients`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:394 (CameraDistortion.from_ordered_coefficients)`

#### `CameraDistortion.get_type_for_model`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L350-L368`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L350-L368) (19 LOC)

```python
@staticmethod
def get_type_for_model(model: CameraDistortionModel) -> type[CameraDistortion]
```

**Explanation:** Find the concrete distortion implementation declaring the model identifier.

**Parameters:**
- `model`: `CameraDistortionModel` — Mathematical model to resolve.

**Returns:** `type[CameraDistortion]` — The unique concrete implementation of the model.

**Implementation Details:**
- Key calls: `len`, `InvalidCameraDistortionError`, `concrete_subclasses`
- Raises: `InvalidCameraDistortionError` (If no unique implementation exists.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:299 (CameraDistortionModel.coefficient_count)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:384 (CameraDistortion.from_ordered_coefficients)`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:195 (test_distortion_model_requires_unique_implementation)`

#### `CameraDistortion.from_ordered_coefficients`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L371-L394`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L371-L394) (24 LOC)

```python
@staticmethod
def from_ordered_coefficients(model: CameraDistortionModel, coefficients: Sequence[float]) -> CameraDistortion
```

**Explanation:** Static factory that resolves the concrete `CameraDistortion` class for `model`, validates that `len(coefficients)` equals `distortion_type.coefficient_count` (raising `InvalidCameraDistortionError` on mismatch), and delegates construction to `distortion_type._from_ordered_coefficients`.

**Contract (Docstring):** Parse a coefficient sequence ordered according to ROS `CameraInfo`.

**Parameters:**
- `model`: `CameraDistortionModel` — Mathematical model defining coefficient order.
- `coefficients`: `Sequence[float]` — Coefficients ordered according to `model`.

**Returns:** `CameraDistortion` — Structured distortion value.

**Implementation Details:**
- Key calls: `distortion_type._from_ordered_coefficients`, `len`, `InvalidCameraDistortionError`, `tuple`, `CameraDistortion.get_type_for_model`
- Raises: `InvalidCameraDistortionError` (If the coefficient count is invalid or the model has no unique concrete implementation.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `robokudo/src/robokudo/io/camera_model_adapters.py:58 (RosCameraModelAdapter.from_camera_info)`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:154 (test_camera_distortion_rejects_wrong_coefficient_count)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:163 (test_plumb_bob_distortion_names_ordered_coefficients)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:216 (test_distortion_factory_roundtrips_subclass_coefficients)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:237 (test_distortion_factory_delegates_to_subclass_parser)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:248 (test_equidistant_distortion_names_ordered_coefficients)`

### Class `NoCameraDistortion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L398-L418`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L398-L418) | **Bases:** `CameraDistortion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 7 prod, 6 test

Represent an image without modeled lens distortion.

#### `NoCameraDistortion.model`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L404-L405`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L404-L405) (2 LOC)

```python
@classproperty
def model(cls) -> CameraDistortionModel
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`):** Return the mathematical model represented by this value.

Class-level property returning `CameraDistortionModel.NONE`.

**Returns:** `CameraDistortionModel` — Returns `CameraDistortionModel.NONE`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:361 (CameraDistortion.get_type_for_model)`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:217 (test_distortion_factory_roundtrips_subclass_coefficients)`

#### `NoCameraDistortion.coefficient_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L408-L409`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L408-L409) (2 LOC)

```python
@classproperty
def coefficient_count(cls) -> int
```

**Explanation:** Classproperty returning `0` since the distortion-free camera model carries no lens distortion coefficients.

**Inherited Contract (`semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`):** Return the number of coefficients required by this distortion model.

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/camera_model_adapters.py:97 (RosCameraModelAdapter.to_camera_info)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:299 (CameraDistortionModel.coefficient_count)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:390 (CameraDistortion.from_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:386 (CameraDistortion.from_ordered_coefficients)`
- Test references: `test/robokudo_test/test_camera_model_adapters.py:63 (test_ros_camera_model_adapter_accepts_empty_model_with_zero_coefficients)`

#### `NoCameraDistortion._from_ordered_coefficients`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L412-L415`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L412-L415) (4 LOC)

```python
@classmethod
def _from_ordered_coefficients(cls, ordered_coefficients: tuple[float, ...]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`):** Construct distortion from coefficients with a validated count and ROS order.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `ordered_coefficients`: `tuple[float, ...]`

**Returns:** `Self` — Returns `cls()`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:394 (CameraDistortion.from_ordered_coefficients)`

#### `NoCameraDistortion.to_ordered_coefficients`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L417-L418`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L417-L418) (2 LOC)

```python
def to_ordered_coefficients(self) -> tuple[float, ...]
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`):** Return coefficients in the ROS order defined by `model`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[float, ...]` — Returns `()`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`

### Class `RadialTangentialCameraDistortion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L422-L466`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L422-L466) | **Bases:** `CameraDistortion`, `ABC` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Provide coefficients shared by ROS radial-tangential models.

ROS names the tangential terms `t1` and `t2`. They are the coefficients commonly
written as `p1` and `p2` in camera-model equations.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radial_coefficient_1` | `float` | `0.0` | First radial distortion coefficient, conventionally `k1`. |
| `radial_coefficient_2` | `float` | `0.0` | Second radial distortion coefficient, conventionally `k2`. |
| `tangential_coefficient_1` | `float` | `0.0` | First tangential coefficient, conventionally `p1` and named `t1` by ROS. |
| `tangential_coefficient_2` | `float` | `0.0` | Second tangential coefficient, conventionally `p2` and named `t2` by ROS. |
| `radial_coefficient_3` | `float` | `0.0` | Third radial distortion coefficient, conventionally `k3`. |

#### `RadialTangentialCameraDistortion.radial_tangential_coefficients`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L456-L466`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L456-L466) (11 LOC)

```python
@property
def radial_tangential_coefficients(self) -> tuple[float, ...]
```

**Explanation:** Return the coefficients shared by radial-tangential models.

**Returns:** `tuple[float, ...]` — Returns `(self.radial_coefficient_1, self.radial_coefficient_2, self.tangential_coefficient_1, self.tangential_coefficient_2, self.radial_coefficient_3)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:496 (PlumbBobCameraDistortion.to_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:545 (RationalPolynomialCameraDistortion.to_ordered_coefficients)`

### Class `PlumbBobCameraDistortion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L470-L496`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L470-L496) | **Bases:** `RadialTangentialCameraDistortion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 0 prod, 14 test

Represent radial-tangential distortion using the plumb-bob model.

#### `PlumbBobCameraDistortion.model`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L476-L477`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L476-L477) (2 LOC)

```python
@classproperty
def model(cls) -> CameraDistortionModel
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`):** Return the mathematical model represented by this value.

Class-level property returning `CameraDistortionModel.PLUMB_BOB`.

**Returns:** `CameraDistortionModel` — Returns `CameraDistortionModel.PLUMB_BOB`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:361 (CameraDistortion.get_type_for_model)`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:217 (test_distortion_factory_roundtrips_subclass_coefficients)`, `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:238 (test_distortion_factory_delegates_to_subclass_parser)`

#### `PlumbBobCameraDistortion.coefficient_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L480-L481`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L480-L481) (2 LOC)

```python
@classproperty
def coefficient_count(cls) -> int
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`):** Return the number of coefficients required by this distortion model.

Class-level property returning `5`.

**Returns:** `int` — Returns `5`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:299 (CameraDistortionModel.coefficient_count)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:390 (CameraDistortion.from_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:386 (CameraDistortion.from_ordered_coefficients)`
- Test references: `test/robokudo_test/test_camera_model_adapters.py:63 (test_ros_camera_model_adapter_accepts_empty_model_with_zero_coefficients)`

#### `PlumbBobCameraDistortion._from_ordered_coefficients`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L484-L493`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L484-L493) (10 LOC)

```python
@classmethod
def _from_ordered_coefficients(cls, ordered_coefficients: tuple[float, ...]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`):** Construct distortion from coefficients with a validated count and ROS order.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `ordered_coefficients`: `tuple[float, ...]`

**Returns:** `Self` — Returns `cls(radial_coefficient_1=ordered_coefficients[0], radial_coefficient_2=ordered_coefficients[1], tangential_coefficient_1=ordered_coefficients[2], tangential_coefficient_2=ordered_c`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:394 (CameraDistortion.from_ordered_coefficients)`

#### `PlumbBobCameraDistortion.to_ordered_coefficients`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L495-L496`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L495-L496) (2 LOC)

```python
def to_ordered_coefficients(self) -> tuple[float, ...]
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`):** Return coefficients in the ROS order defined by `model`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[float, ...]` — Returns `self.radial_tangential_coefficients`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`

### Class `RationalPolynomialCameraDistortion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L500-L549`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L500-L549) | **Bases:** `RadialTangentialCameraDistortion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 0 prod, 7 test

Represent radial-tangential distortion with rational radial terms.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radial_coefficient_4` | `float` | `0.0` | Fourth radial distortion coefficient, conventionally `k4`. |
| `radial_coefficient_5` | `float` | `0.0` | Fifth radial distortion coefficient, conventionally `k5`. |
| `radial_coefficient_6` | `float` | `0.0` | Sixth radial distortion coefficient, conventionally `k6`. |

#### `RationalPolynomialCameraDistortion.model`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L521-L522`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L521-L522) (2 LOC)

```python
@classproperty
def model(cls) -> CameraDistortionModel
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`):** Return the mathematical model represented by this value.

Class-level property returning `CameraDistortionModel.RATIONAL_POLYNOMIAL`.

**Returns:** `CameraDistortionModel` — Returns `CameraDistortionModel.RATIONAL_POLYNOMIAL`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:361 (CameraDistortion.get_type_for_model)`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:217 (test_distortion_factory_roundtrips_subclass_coefficients)`

#### `RationalPolynomialCameraDistortion.coefficient_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L525-L526`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L525-L526) (2 LOC)

```python
@classproperty
def coefficient_count(cls) -> int
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`):** Return the number of coefficients required by this distortion model.

Class-level property returning `8`.

**Returns:** `int` — Returns `8`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:299 (CameraDistortionModel.coefficient_count)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:390 (CameraDistortion.from_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:386 (CameraDistortion.from_ordered_coefficients)`

#### `RationalPolynomialCameraDistortion._from_ordered_coefficients`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L529-L541`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L529-L541) (13 LOC)

```python
@classmethod
def _from_ordered_coefficients(cls, ordered_coefficients: tuple[float, ...]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`):** Construct distortion from coefficients with a validated count and ROS order.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `ordered_coefficients`: `tuple[float, ...]`

**Returns:** `Self` — Returns `cls(radial_coefficient_1=ordered_coefficients[0], radial_coefficient_2=ordered_coefficients[1], tangential_coefficient_1=ordered_coefficients[2], tangential_coefficient_2=ordered_c`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:394 (CameraDistortion.from_ordered_coefficients)`

#### `RationalPolynomialCameraDistortion.to_ordered_coefficients`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L543-L549`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L543-L549) (7 LOC)

```python
def to_ordered_coefficients(self) -> tuple[float, ...]
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`):** Return coefficients in the ROS order defined by `model`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[float, ...]` — Returns `(*self.radial_tangential_coefficients, self.radial_coefficient_4, self.radial_coefficient_5, self.radial_coefficient_6)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`

### Class `EquidistantCameraDistortion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L553-L603`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L553-L603) | **Bases:** `CameraDistortion` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 0 prod, 3 test

Represent fisheye distortion using the equidistant model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radial_coefficient_1` | `float` | `0.0` | First equidistant distortion coefficient, conventionally `k1`. |
| `radial_coefficient_2` | `float` | `0.0` | Second equidistant distortion coefficient, conventionally `k2`. |
| `radial_coefficient_3` | `float` | `0.0` | Third equidistant distortion coefficient, conventionally `k3`. |
| `radial_coefficient_4` | `float` | `0.0` | Fourth equidistant distortion coefficient, conventionally `k4`. |

#### `EquidistantCameraDistortion.model`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L579-L580`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L579-L580) (2 LOC)

```python
@classproperty
def model(cls) -> CameraDistortionModel
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`):** Return the mathematical model represented by this value.

Class-level property returning `CameraDistortionModel.EQUIDISTANT`.

**Returns:** `CameraDistortionModel` — Returns `CameraDistortionModel.EQUIDISTANT`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.model`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:361 (CameraDistortion.get_type_for_model)`
- Test references: `test/semantic_digital_twin_test/test_datastructures/test_camera_model.py:217 (test_distortion_factory_roundtrips_subclass_coefficients)`

#### `EquidistantCameraDistortion.coefficient_count`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L583-L584`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L583-L584) (2 LOC)

```python
@classproperty
def coefficient_count(cls) -> int
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`):** Return the number of coefficients required by this distortion model.

Class-level property returning `4`.

**Returns:** `int` — Returns `4`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.coefficient_count`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:299 (CameraDistortionModel.coefficient_count)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:390 (CameraDistortion.from_ordered_coefficients)`, `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:386 (CameraDistortion.from_ordered_coefficients)`

#### `EquidistantCameraDistortion._from_ordered_coefficients`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L587-L595`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L587-L595) (9 LOC)

```python
@classmethod
def _from_ordered_coefficients(cls, ordered_coefficients: tuple[float, ...]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`):** Construct distortion from coefficients with a validated count and ROS order.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `ordered_coefficients`: `tuple[float, ...]`

**Returns:** `Self` — Returns `cls(radial_coefficient_1=ordered_coefficients[0], radial_coefficient_2=ordered_coefficients[1], radial_coefficient_3=ordered_coefficients[2], radial_coefficient_4=ordered_coefficie`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion._from_ordered_coefficients`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:394 (CameraDistortion.from_ordered_coefficients)`

#### `EquidistantCameraDistortion.to_ordered_coefficients`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L597-L603`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L597-L603) (7 LOC)

```python
def to_ordered_coefficients(self) -> tuple[float, ...]
```

**Explanation (Inherited from `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`):** Return coefficients in the ROS order defined by `model`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[float, ...]` — Returns `(self.radial_coefficient_1, self.radial_coefficient_2, self.radial_coefficient_3, self.radial_coefficient_4)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.datastructures.camera_model.CameraDistortion.to_ordered_coefficients`

### Class `CameraRange`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L607-L638`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L607-L638) | **Decorators:** `@dataclass` | **Class references:** 9 prod, 9 test

Describe the usable distance interval of a camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_distance` | `float` | `0.0` | Nearest usable distance in meters. |
| `maximum_distance` | `float` | `math.inf` | Farthest usable distance in meters. |

#### `CameraRange.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L622-L638`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L622-L638) (17 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validate the distance interval.

**Returns:** `None`

**Implementation Details:**
- Key calls: `math.isnan`, `InvalidCameraRangeError`, `math.isfinite`
- Raises: `InvalidCameraRangeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CameraModality`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py:L641-L664`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/camera_model.py#L641-L664) | **Bases:** `StrEnum` | **Class references:** 23 prod, 19 test

Identify a kind of image data produced by a camera.

*No methods defined directly on this class (pure data/enum/marker class).*
