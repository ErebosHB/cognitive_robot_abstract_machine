[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.cas`

- **Source:** [`robokudo/src/robokudo/cas.py`](../../../../../robokudo/src/robokudo/cas.py) (401 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 31 total functions/methods (30 active, 1 test-only, 0 unreferenced)

## Overview

Defines the Common Analysis Structure (`CAS`) and `CASViews` registry that serve as the central shared blackboard payload exchanged across every annotator in a RoboKudo perception tick. Manages typed RGB-D/cloud/query/observation views, annotation filtering by type and attribute criteria, timestamp bookkeeping, and `ColorToDepthRatio` alignment metadata.

> **Module docstring:** Common Analysis Structure (CAS) for RoboKudo.

This module provides the core data structure used throughout RoboKudo for storing
and managing data during pipeline execution. The CAS (Common Analysis Structure)
holds sensor data, annotations, and other information that is shared between
annotators.

The module provides:

* Standard view definitions for common data types
* Methods for storing and retrieving data
* Support for annotations and filtering
* Timestamp management

## Contents

- **Classes:** [`CASViews`](#class-casviews) (0 methods), [`CAS`](#class-cas) (29 methods)

## Classes

### Class `CASViews`

**Source:** [`robokudo/src/robokudo/cas.py:L47-L116`](../../../../../robokudo/src/robokudo/cas.py#L47-L116) | **Bases:** `StrEnum` | **Class references:** 50 prod, 50 test

Standard view definitions for the Common Analysis Structure.

This class defines the standard keys used to store and access different types
of data in the CAS. These keys ensure consistent access to common data types
like images, point clouds, and camera observations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CAS`

**Source:** [`robokudo/src/robokudo/cas.py:L121-L401`](../../../../../robokudo/src/robokudo/cas.py#L121-L401) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

The main data representation in RoboKudo.

This class provides the central data structure used by annotators to store and
retrieve information. Each pipeline has its own CAS instance that maintains
views (singular data like sensor readings) and annotations (multiple descriptors
of the same data).

Views can be extended during runtime as they are supposed to be flexibly extended by different Annotators.
However, some views are prevalent in most pipelines and can be accessed directly via @property.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `timestamp` | `float` | `field(default_factory=time.time_ns)` | Unix timestamp when this CAS was created. In Nanoseconds since Epoch. |
| `timestamp_readable` | `str` | `field(init=False)` | Human readable timestamp string. |
| `views` | `dict[str, Any]` | `field(default_factory=dict)` | Dictionary storing view data, each view stores data that is typically singular for a single CAS.  Example: Sensor data, a camera observation, and a point cloud. |
| `annotations` | `list[Annotation]` | `field(default_factory=list)` | List of annotations, each annotation describes a certain part of the acquired sensor data. In contrast to views there can be multiple annotations for the same 'thing' in the data. |

#### `CAS.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/cas.py:L157-L161`](../../../../../robokudo/src/robokudo/cas.py#L157-L161) (5 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Dataclass post-initialization hook on `CAS` that converts the nanosecond integer `self.timestamp` into a UTC `datetime` and formats `self.timestamp_readable` as `"%Y-%m-%d %H:%M:%S"` for human-readable logging and serialization.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.timestamp_readable`
- Key calls: `dt_timestamp.strftime`, `datetime`, `timedelta`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CAS.color_image`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L164-L165`](../../../../../robokudo/src/robokudo/cas.py#L164-L165) (2 LOC)

```python
@property
def color_image(self) -> np.ndarray | None
```

**Explanation:** Typed property accessor returning the `CASViews.COLOR_IMAGE` NumPy array from `self.views`, or `None` if no color image has been populated yet.

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 11)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:412 (PoseVisualization.draw_bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:439 (PoseVisualization.draw_axes)`, `robokudo/src/robokudo/annotators/foundation_pose.py:469 (PoseVisualization.draw_line)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1087 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:128 (FoundationPoseEstimator.estimate_pose)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:143 (FoundationPoseEstimator.track_pose)` (+3 more)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:740 (test_rgb_only_rotation_updates_effective_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:789 (test_rgbd_high_resolution_crop_updates_effective_resolution)`, `test/robokudo_test/test_camera_interface_observation.py:1151 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_file_writer.py:70 (test_file_writer_and_reader_roundtrip_recorded_camera_metadata)`, `test/robokudo_test/test_foundation_pose.py:480 (test_frame_rejects_images_of_different_resolutions)` (+6 more)

#### `CAS.color_image[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L168-L169`](../../../../../robokudo/src/robokudo/cas.py#L168-L169) (2 LOC)

```python
@color_image.setter
def color_image(self, value: np.ndarray) -> None
```

**Explanation:** Typed property setter that stores the given NumPy color image array directly into `self.views[CASViews.COLOR_IMAGE]`.

**Parameters:**
- `value`: `np.ndarray`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 11)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/foundation_pose.py:412 (PoseVisualization.draw_bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:439 (PoseVisualization.draw_axes)`, `robokudo/src/robokudo/annotators/foundation_pose.py:469 (PoseVisualization.draw_line)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1087 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:128 (FoundationPoseEstimator.estimate_pose)`, `robokudo/src/robokudo/annotators/foundation_pose_estimator.py:143 (FoundationPoseEstimator.track_pose)` (+3 more)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:740 (test_rgb_only_rotation_updates_effective_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:789 (test_rgbd_high_resolution_crop_updates_effective_resolution)`, `test/robokudo_test/test_camera_interface_observation.py:1151 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_file_writer.py:70 (test_file_writer_and_reader_roundtrip_recorded_camera_metadata)`, `test/robokudo_test/test_foundation_pose.py:480 (test_frame_rejects_images_of_different_resolutions)` (+6 more)

#### `CAS.depth_image`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L172-L173`](../../../../../robokudo/src/robokudo/cas.py#L172-L173) (2 LOC)

```python
@property
def depth_image(self) -> np.ndarray | None
```

**Explanation:** Typed property accessor returning the `CASViews.DEPTH_IMAGE` NumPy array from `self.views`, or `None` if no depth image is stored.

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 9, tests: 8)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:314 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:1152 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_camera_interface_observation.py:1164 (TestCameraFrameFromMessages.test_frame_without_depth_image_has_no_depth)`, `test/robokudo_test/test_file_writer.py:71 (test_file_writer_and_reader_roundtrip_recorded_camera_metadata)`, `test/robokudo_test/test_foundation_pose.py:481 (test_frame_rejects_images_of_different_resolutions)`, `test/robokudo_test/test_foundation_pose_estimator.py:76 (PlateOnPlane.plane_depth)` (+3 more)

#### `CAS.depth_image[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L176-L177`](../../../../../robokudo/src/robokudo/cas.py#L176-L177) (2 LOC)

```python
@depth_image.setter
def depth_image(self, value: np.ndarray) -> None
```

**Explanation:** Typed property setter that stores the given NumPy depth image array directly into `self.views[CASViews.DEPTH_IMAGE]`.

**Parameters:**
- `value`: `np.ndarray`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 9, tests: 8)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:314 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:1152 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_camera_interface_observation.py:1164 (TestCameraFrameFromMessages.test_frame_without_depth_image_has_no_depth)`, `test/robokudo_test/test_file_writer.py:71 (test_file_writer_and_reader_roundtrip_recorded_camera_metadata)`, `test/robokudo_test/test_foundation_pose.py:481 (test_frame_rejects_images_of_different_resolutions)`, `test/robokudo_test/test_foundation_pose_estimator.py:76 (PlateOnPlane.plane_depth)` (+3 more)

#### `CAS.color_to_depth_ratio`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L180-L189`](../../../../../robokudo/src/robokudo/cas.py#L180-L189) (10 LOC)

```python
@property
def color_to_depth_ratio(self) -> ColorToDepthRatio
```

**Explanation:** Return required color-to-depth scaling.

**Returns:** `ColorToDepthRatio` — Returns `ratio`.

**Implementation Details:**
- Key calls: `ColorToDepthRatioMissing`, `self.views.get`
- Raises: `ColorToDepthRatioMissing` (If scaling is absent or unset.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 14, tests: 8)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:905 (FoundationPoseAnnotator.color_and_depth_frame)`, `robokudo/src/robokudo/annotators/foundation_pose.py:973 (FoundationPoseAnnotator.depth_image_mask)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1070 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/human_and_pose.py:367 (HumanAndPoseAnnotator._depth_frame)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:315 (ImageClusterExtractor._prepare_images)`, `robokudo/src/robokudo/annotators/image_preprocessor.py:131 (ImagePreprocessorAnnotator.update)` (+13 more)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:640 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:782 (test_rgbd_high_resolution_crop_updates_effective_resolution)`, `test/robokudo_test/test_cas_color2depth_ratio.py:28 (test_missing_color_to_depth_ratio_raises)`, `test/robokudo_test/test_cas_color2depth_ratio.py:36 (test_color_to_depth_ratio_returns_stored_value)`, `test/robokudo_test/test_cas_color2depth_ratio.py:37 (test_color_to_depth_ratio_returns_stored_value)` (+3 more)

#### `CAS.color_to_depth_ratio[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L192-L193`](../../../../../robokudo/src/robokudo/cas.py#L192-L193) (2 LOC)

```python
@color_to_depth_ratio.setter
def color_to_depth_ratio(self, value: ColorToDepthRatio | None) -> None
```

**Explanation:** Typed property setter that records a `ColorToDepthRatio` (or `None`) into `self.views[CASViews.COLOR_TO_DEPTH_RATIO]`, establishing the scale relationship between color and depth pixels used across annotators.

**Parameters:**
- `value`: `ColorToDepthRatio | None`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 14, tests: 8)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:905 (FoundationPoseAnnotator.color_and_depth_frame)`, `robokudo/src/robokudo/annotators/foundation_pose.py:973 (FoundationPoseAnnotator.depth_image_mask)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1070 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/human_and_pose.py:367 (HumanAndPoseAnnotator._depth_frame)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:315 (ImageClusterExtractor._prepare_images)`, `robokudo/src/robokudo/annotators/image_preprocessor.py:131 (ImagePreprocessorAnnotator.update)` (+13 more)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:640 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:782 (test_rgbd_high_resolution_crop_updates_effective_resolution)`, `test/robokudo_test/test_cas_color2depth_ratio.py:28 (test_missing_color_to_depth_ratio_raises)`, `test/robokudo_test/test_cas_color2depth_ratio.py:36 (test_color_to_depth_ratio_returns_stored_value)`, `test/robokudo_test/test_cas_color2depth_ratio.py:37 (test_color_to_depth_ratio_returns_stored_value)` (+3 more)

#### `CAS.camera_observation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L196-L200`](../../../../../robokudo/src/robokudo/cas.py#L196-L200) (5 LOC)

```python
@property
def camera_observation(self) -> CameraObservation | None
```

**Explanation:** Return the semantic camera metadata for the current frame.

**Returns:** `CameraObservation | None` — Returns `self.views.get(CASViews.CAMERA_OBSERVATION)`.

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 79)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:412 (StaticObjectDetectorAnnotator.update)`, `robokudo/src/robokudo/annotators/world_updating.py:52 (WorldUpdatingAnnotator.update)`, `robokudo/src/robokudo/cas.py:216 (CAS.require_camera_observation)`, `robokudo/src/robokudo/io/camera_interface.py:355 (CameraInterface.store_camera_observation)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:122 (RayTracingCameraInterface._write_frame_to_cas)`, `robokudo/src/robokudo/io/storage_reader_interface.py:297 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_annotation_source.py:254 (test_renamed_tsdf_annotator_names_its_class)`, `test/robokudo_test/test_camera_interface_observation.py:427 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:428 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:432 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:433 (test_camera_observation_reuses_camera_rooted_in_stream_frame)` (+74 more)

#### `CAS.camera_observation[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L203-L207`](../../../../../robokudo/src/robokudo/cas.py#L203-L207) (5 LOC)

```python
@camera_observation.setter
def camera_observation(self, value: CameraObservation) -> None
```

**Explanation:** Store camera metadata by reference to preserve semantic identity.

**Parameters:**
- `value`: `CameraObservation`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 79)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:412 (StaticObjectDetectorAnnotator.update)`, `robokudo/src/robokudo/annotators/world_updating.py:52 (WorldUpdatingAnnotator.update)`, `robokudo/src/robokudo/cas.py:216 (CAS.require_camera_observation)`, `robokudo/src/robokudo/io/camera_interface.py:355 (CameraInterface.store_camera_observation)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:122 (RayTracingCameraInterface._write_frame_to_cas)`, `robokudo/src/robokudo/io/storage_reader_interface.py:297 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_annotation_source.py:254 (test_renamed_tsdf_annotator_names_its_class)`, `test/robokudo_test/test_camera_interface_observation.py:427 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:428 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:432 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:433 (test_camera_observation_reuses_camera_rooted_in_stream_frame)` (+74 more)

#### `CAS.require_camera_observation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L209-L219`](../../../../../robokudo/src/robokudo/cas.py#L209-L219) (11 LOC)

```python
def require_camera_observation(self) -> CameraObservation
```

**Explanation:** Return camera metadata required by frame-dependent processing.

**Returns:** `CameraObservation` — Camera observation for the current frame.

**Implementation Details:**
- Key calls: `CameraObservationMissing`
- Raises: `CameraObservationMissing` (If no camera interface supplied metadata.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (17 sites) (cross-pkg: 0, intra-pkg: 17, dynamic: 1, tests: 22)
- Intra-package callers: `robokudo/src/robokudo/annotators/byte_track_annotator.py:69 (ByteTrackAnnotator.update)`, `robokudo/src/robokudo/annotators/core.py:443 (BaseAnnotator.publish_variables)`, `robokudo/src/robokudo/annotators/file_writer.py:153 (FileWriter.update)`, `robokudo/src/robokudo/annotators/foundation_pose.py:906 (FoundationPoseAnnotator.color_and_depth_frame)`, `robokudo/src/robokudo/annotators/human_and_pose.py:375 (HumanAndPoseAnnotator._depth_frame)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:317 (ImageClusterExtractor._prepare_images)` (+11 more)
- Test references: `test/robokudo_test/test_camera_interface_observation.py:291 (test_ros_frame_alias_reuses_robot_optical_body)`, `test/robokudo_test/test_camera_interface_observation.py:490 (test_camera_observation_connects_new_camera_in_rooted_world_without_pose)`, `test/robokudo_test/test_camera_interface_observation.py:573 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:610 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_observation.py:73 (test_cas_exposes_camera_observation_without_copying_camera)` (+17 more)

#### `CAS.pointcloud_camera_model`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L222-L231`](../../../../../robokudo/src/robokudo/cas.py#L222-L231) (10 LOC)

```python
@property
def pointcloud_camera_model(self) -> PinholeCameraModel
```

**Explanation:** Return the calibration required for the current point cloud.

**Returns:** `PinholeCameraModel` — Returns `camera_model`.

**Implementation Details:**
- Key calls: `PointCloudCameraModelMissing`, `self.views.get`
- Raises: `PointCloudCameraModelMissing` (If point cloud calibration is absent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_preprocessor.py:170 (ImagePreprocessorAnnotator.update)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:338 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:545 (NaivePointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_crop.py:133 (PointcloudCropAnnotator.update)`, `robokudo/src/robokudo/utils/o3d_helper.py:128 (get_2d_corner_points_from_3d_bb)`, `robokudo/src/robokudo/utils/o3d_helper.py:153 (project_points_to_image)`
- Test references: `test/robokudo_test/test_annotation_source.py:94 (_place_cloud_in_cas)`, `test/robokudo_test/test_cas_pointcloud_camera_model.py:24 (test_missing_pointcloud_camera_model_raises)`, `test/robokudo_test/test_cas_pointcloud_camera_model.py:34 (test_pointcloud_camera_model_preserves_identity)`, `test/robokudo_test/test_cas_pointcloud_camera_model.py:35 (test_pointcloud_camera_model_preserves_identity)`, `test/robokudo_test/test_pointcloud_crop.py:102 (cas_with_cloud_at_world_origin)` (+4 more)

#### `CAS.pointcloud_camera_model[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L234-L238`](../../../../../robokudo/src/robokudo/cas.py#L234-L238) (5 LOC)

```python
@pointcloud_camera_model.setter
def pointcloud_camera_model(self, value: PinholeCameraModel) -> None
```

**Explanation:** Store the calibration used to generate the current point cloud.

**Parameters:**
- `value`: `PinholeCameraModel`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_preprocessor.py:170 (ImagePreprocessorAnnotator.update)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:338 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:545 (NaivePointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_crop.py:133 (PointcloudCropAnnotator.update)`, `robokudo/src/robokudo/utils/o3d_helper.py:128 (get_2d_corner_points_from_3d_bb)`, `robokudo/src/robokudo/utils/o3d_helper.py:153 (project_points_to_image)`
- Test references: `test/robokudo_test/test_annotation_source.py:94 (_place_cloud_in_cas)`, `test/robokudo_test/test_cas_pointcloud_camera_model.py:24 (test_missing_pointcloud_camera_model_raises)`, `test/robokudo_test/test_cas_pointcloud_camera_model.py:34 (test_pointcloud_camera_model_preserves_identity)`, `test/robokudo_test/test_cas_pointcloud_camera_model.py:35 (test_pointcloud_camera_model_preserves_identity)`, `test/robokudo_test/test_pointcloud_crop.py:102 (cas_with_cloud_at_world_origin)` (+4 more)

#### `CAS.cloud`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L241-L242`](../../../../../robokudo/src/robokudo/cas.py#L241-L242) (2 LOC)

```python
@property
def cloud(self) -> open3d.geometry.PointCloud | None
```

**Explanation:** Typed property accessor returning the `CASViews.CLOUD` Open3D `PointCloud` from `self.views`, or `None` if no scene cloud has been constructed.

**Returns:** `open3d.geometry.PointCloud | None`

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1084 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1082 (FoundationPoseAnnotator.visualize)`
- Test references: `test/robokudo_test/test_static_object_detector.py:167 (observed_offset_body)`

#### `CAS.cloud[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L245-L246`](../../../../../robokudo/src/robokudo/cas.py#L245-L246) (2 LOC)

```python
@cloud.setter
def cloud(self, value: open3d.geometry.PointCloud) -> None
```

**Explanation:** Typed property setter that stores an Open3D `PointCloud` directly into `self.views[CASViews.CLOUD]`.

**Parameters:**
- `value`: `open3d.geometry.PointCloud`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1084 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/foundation_pose.py:1082 (FoundationPoseAnnotator.visualize)`
- Test references: `test/robokudo_test/test_static_object_detector.py:167 (observed_offset_body)`

#### `CAS.query`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L249-L250`](../../../../../robokudo/src/robokudo/cas.py#L249-L250) (2 LOC)

```python
@property
def query(self) -> Any | None
```

**Explanation:** Typed property accessor returning the active `CASViews.QUERY` object (typically a `Query.Goal`) from `self.views`, or `None` if the pipeline is not servicing a query.

**Returns:** `Any | None`

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 11, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/collection_reader.py:131 (CollectionReaderAnnotator.update)`
- Test references: `test/robokudo_test/test_collection_reader.py:188 (test_collection_reader_preserves_query)`, `test/robokudo_test/test_collection_reader.py:190 (test_collection_reader_preserves_query)`

#### `CAS.query[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L253-L254`](../../../../../robokudo/src/robokudo/cas.py#L253-L254) (2 LOC)

```python
@query.setter
def query(self, value: Any) -> None
```

**Explanation:** Typed property setter that stores the active perception query into `self.views[CASViews.QUERY]`.

**Parameters:**
- `value`: `Any`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 11, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/collection_reader.py:131 (CollectionReaderAnnotator.update)`
- Test references: `test/robokudo_test/test_collection_reader.py:188 (test_collection_reader_preserves_query)`, `test/robokudo_test/test_collection_reader.py:190 (test_collection_reader_preserves_query)`

#### `CAS.cas_id`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L257-L258`](../../../../../robokudo/src/robokudo/cas.py#L257-L258) (2 LOC)

```python
@property
def cas_id(self) -> int | None
```

**Explanation:** Typed property accessor returning the monotonic integer `CASViews.CAS_ID` identifier from `self.views`, or `None` if unassigned.

**Returns:** `int | None`

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/statechart/perception_frame_context.py:50 (PerceptionFrameContext.replace_perception_frame)`
- Test references: `test/robokudo_test/test_collection_reader.py:150 (test_collection_reader_commits_only_successful_acquisition)`, `test/robokudo_test/test_collection_reader.py:175 (test_collection_reader_populates_fresh_cas)`, `test/robokudo_test/test_full_ae_execution.py:178 (TestFullAEExecution.test_run_file_reader_ae_keeps_the_perceived_object_in_the_semantic_digital_twin)`, `test/robokudo_test/test_statechart/test_perception_frames.py:66 (test_every_new_perception_frame_takes_the_next_id)`

#### `CAS.cas_id[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L261-L262`](../../../../../robokudo/src/robokudo/cas.py#L261-L262) (2 LOC)

```python
@cas_id.setter
def cas_id(self, value: int) -> None
```

**Explanation:** Typed property setter that assigns the integer `CASViews.CAS_ID` entry in `self.views`.

**Parameters:**
- `value`: `int`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/statechart/perception_frame_context.py:50 (PerceptionFrameContext.replace_perception_frame)`
- Test references: `test/robokudo_test/test_collection_reader.py:150 (test_collection_reader_commits_only_successful_acquisition)`, `test/robokudo_test/test_collection_reader.py:175 (test_collection_reader_populates_fresh_cas)`, `test/robokudo_test/test_full_ae_execution.py:178 (TestFullAEExecution.test_run_file_reader_ae_keeps_the_perceived_object_in_the_semantic_digital_twin)`, `test/robokudo_test/test_statechart/test_perception_frames.py:66 (test_every_new_perception_frame_takes_the_next_id)`

#### `CAS.ground_truth_world_ref`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/cas.py:L265-L266`](../../../../../robokudo/src/robokudo/cas.py#L265-L266) (2 LOC)

```python
@property
def ground_truth_world_ref(self) -> World | None
```

**Explanation:** Test-only typed property accessor returning the optional `CASViews.GROUND_TRUTH_WORLD_REFERENCE` `semantic_digital_twin` `World` reference from `self.views`, or `None` if unset.

**Returns:** `World | None`

**Implementation Details:**
- Key calls: `self.views.get`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_ray_tracing_camera_interface.py:60 (test_interface_publishes_aligned_body_color_rgbd_frame)`

#### `CAS.ground_truth_world_ref[setter]`

- **Kind:** `property_setter` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/cas.py:L269-L270`](../../../../../robokudo/src/robokudo/cas.py#L269-L270) (2 LOC)

```python
@ground_truth_world_ref.setter
def ground_truth_world_ref(self, value: World) -> None
```

**Explanation:** Typed property setter storing a reference `semantic_digital_twin` `World` under `CASViews.GROUND_TRUTH_WORLD_REFERENCE` for ground-truth evaluation or synthetic camera rendering tests.

**Parameters:**
- `value`: `World`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_ray_tracing_camera_interface.py:60 (test_interface_publishes_aligned_body_color_rgbd_frame)`

#### `CAS.get`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L272-L280`](../../../../../robokudo/src/robokudo/cas.py#L272-L280) (9 LOC)

```python
def get(self, *, view_name: str) -> Any
```

**Explanation:** Get a view by name.

**Parameters:**
- `view_name`: `str` — Name of the view to retrieve

**Returns:** `Any` — The view data

**Implementation Details:**
- Raises: `KeyError` (If the view does not exist)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (55 sites) (cross-pkg: 0, intra-pkg: 55, dynamic: 0, tests: 18)
- Intra-package callers: `robokudo/src/robokudo/annotators/blur.py:100 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/blur.py:101 (BlurAnnotator.update)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:163 (ByteTrackAnnotator.visualize)`, `robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:64 (CameraViewpointVisualizer.update)`, `robokudo/src/robokudo/annotators/cluster_color.py:376 (ClusterColorAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_color.py:377 (ClusterColorAnnotator.update)` (+49 more)
- Test references: `test/robokudo_test/test_foundation_pose.py:881 (test_object_mask_is_placed_at_depth_image_resolution)`, `test/robokudo_test/test_foundation_pose.py:890 (test_object_mask_is_placed_at_depth_image_resolution)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:70 (test_detector_receives_rgb_numpy_image)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:85 (test_target_sizes_use_numpy_image_height_and_width)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:99 (test_mask_predictor_receives_original_bgr_numpy_image)` (+13 more)

#### `CAS.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L282-L289`](../../../../../robokudo/src/robokudo/cas.py#L282-L289) (8 LOC)

```python
def contains(self, *, view_name: str) -> bool
```

**Explanation:** Check if a view exists.

**Parameters:**
- `view_name`: `str` — Name of the view to check

**Returns:** `bool` — True if the view exists

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:162 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/annotators/query.py:379 (GenerateQueryResult.update)`, `robokudo/src/robokudo/annotators/region_filter.py:98 (RegionFilter.compute)`
- Test references: `test/robokudo_test/test_camera_replay.py:486 (test_explicit_full_world_replay_restores_recorded_objects)`

#### `CAS.get_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L291-L299`](../../../../../robokudo/src/robokudo/cas.py#L291-L299) (9 LOC)

```python
def get_copy(self, *, view_name: str) -> Any
```

**Explanation:** Get a deep copy of a view.

**Parameters:**
- `view_name`: `str` — Name of the view to copy

**Returns:** `Any` — Deep copy of the view data

**Implementation Details:**
- Key calls: `copy.deepcopy`
- Raises: `KeyError` (If the view does not exist)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1069 (FoundationPoseAnnotator.visualize)`, `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:157 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/annotators/object_pose_visualizer.py:60 (ObjectPoseVisualizer.update)`, `robokudo/src/robokudo/annotators/sift_annotator.py:64 (SIFTAnnotator.compute)`, `robokudo/src/robokudo/annotators/sift_annotator.py:65 (SIFTAnnotator.compute)`, `robokudo/src/robokudo/annotators/size_bb.py:82 (SizeBBAnnotator.update)` (+4 more)
- Test references: `test/robokudo_test/test_foundation_pose.py:909 (visualization_of)`, `test/robokudo_test/test_foundation_pose.py:980 (test_axes_are_drawn_in_color_image_pixels_from_the_depth_image_calibration)`

#### `CAS.set`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L301-L308`](../../../../../robokudo/src/robokudo/cas.py#L301-L308) (8 LOC)

```python
def set(self, *, view_name: str, value: Any) -> None
```

**Explanation:** Put data in the CAS index by a given view name. This method will make a deepcopy of value.

**Parameters:**
- `view_name`: `str` — The name of the view which should be selected from constants in the CASView class.
- `value`: `Any` — The value that will be placed in the CAS under view_name by making a deepcopy of it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (23 sites) (cross-pkg: 0, intra-pkg: 23, dynamic: 0, tests: 40)
- Intra-package callers: `robokudo/src/robokudo/annotators/query.py:150 (QueryAnnotator.update)`, `robokudo/src/robokudo/annotators/region_filter.py:165 (RegionFilter.compute)`, `robokudo/src/robokudo/io/camera_interface.py:971 (KinectCameraInterface.set_data)`, `robokudo/src/robokudo/io/camera_interface.py:970 (KinectCameraInterface.set_data)`, `robokudo/src/robokudo/io/camera_interface.py:969 (KinectCameraInterface.set_data)`, `robokudo/src/robokudo/io/camera_without_depth_interface.py:225 (OpenCVCameraWithoutDepthInterface.set_data)` (+17 more)
- Test references: `test/robokudo_test/test_foundation_pose.py:206 (FlatSurfaceScene.fill_cas)`, `test/robokudo_test/test_foundation_pose.py:210 (FlatSurfaceScene.fill_cas)`, `test/robokudo_test/test_foundation_pose.py:882 (test_object_mask_is_placed_at_depth_image_resolution)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:60 (numpy_image_annotator)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:162 (test_precision_mask_preserves_color_coordinates)` (+35 more)

#### `CAS.set_ref`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L310-L318`](../../../../../robokudo/src/robokudo/cas.py#L310-L318) (9 LOC)

```python
def set_ref(self, *, view_name: str, value: Any) -> None
```

**Explanation:** Put data in the CAS index by a given view name. In contrast to set(), this will not make a copy but just
does an assignment.

**Parameters:**
- `view_name`: `str` — The name of the view which should be selected from constants in the CASView class.
- `value`: `Any` — The value that will be placed in the CAS under view_name by making assigning it.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_preprocessor.py:172 (ImagePreprocessorAnnotator.update)`, `robokudo/src/robokudo/annotators/pointcloud_crop.py:159 (PointcloudCropAnnotator.update)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:118 (RayTracingCameraInterface._write_frame_to_cas)`
- Test references: `test/robokudo_test/test_plane.py:60 (cas_with_a_noisy_plane)`, `test/robokudo_test/test_pointcloud_cluster_extractor.py:31 (test_cluster_extractor_requires_pointcloud_camera_model)`, `test/robokudo_test/test_pointcloud_cluster_extractor.py:32 (test_cluster_extractor_requires_pointcloud_camera_model)`, `test/robokudo_test/test_pointcloud_crop.py:98 (cas_with_cloud_at_world_origin)`

#### `CAS.filter_by_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L323-L333`](../../../../../robokudo/src/robokudo/cas.py#L323-L333) (11 LOC)

```python
@staticmethod
def filter_by_type(*, type_to_include: type[T], input_list: list[Any]) -> list[T]
```

**Explanation:** Filter a list to include only objects of a specific type.

**Parameters:**
- `type_to_include`: `type[T]` — Type to filter for
- `input_list`: `list[Any]` — List to filter

**Returns:** `list[T]` — Filtered list containing only objects of the specified type

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/annotators/byte_track_annotator.py:125 (ByteTrackAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_position.py:113 (ClusterPositionAnnotator.update)`, `robokudo/src/robokudo/annotators/foundation_pose.py:933 (FoundationPoseAnnotator.pose_request)`, `robokudo/src/robokudo/annotators/foundation_pose.py:946 (FoundationPoseAnnotator.pose_request)`, `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:224 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:215 (ObjectHypothesisVisualizer.update)` (+4 more)
- Test references: `test/robokudo_test/test_cas.py:34 (TestCASObject.test_annotations)`, `test/robokudo_test/test_cas.py:38 (TestCASObject.test_annotations)`, `test/robokudo_test/test_full_ae_execution.py:218 (TestFullAEExecution.test_run_file_reader_ae_keeps_the_perceived_object_in_the_semantic_digital_twin)`, `test/robokudo_test/test_full_ae_execution.py:214 (TestFullAEExecution.test_run_file_reader_ae_keeps_the_perceived_object_in_the_semantic_digital_twin)`, `test/robokudo_test/test_full_ae_execution.py:301 (TestFullAEExecution.test_run_semdt_raytracer_ae_successfully)` (+1 more)

#### `CAS.filter_annotations_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L335-L344`](../../../../../robokudo/src/robokudo/cas.py#L335-L344) (10 LOC)

```python
def filter_annotations_by_type(self, *, type_to_include: type[T]) -> list[T]
```

**Explanation:** Filter annotations to include only those of a specific type.

**Parameters:**
- `type_to_include`: `type[T]` — Type to filter for

**Returns:** `list[T]` — A filtered list of annotations in CAS

**Implementation Details:**
- Key calls: `CAS.filter_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (21 sites) (cross-pkg: 0, intra-pkg: 21, dynamic: 0, tests: 11)
- Intra-package callers: `robokudo/src/robokudo/annotators/byte_track_annotator.py:78 (ByteTrackAnnotator.update)`, `robokudo/src/robokudo/annotators/cas_check.py:85 (any_of_type_present)`, `robokudo/src/robokudo/annotators/cluster_color.py:416 (ClusterColorAnnotator.create_color_annotations)`, `robokudo/src/robokudo/annotators/cluster_color_histogram.py:146 (ClusterColorHistogramAnnotator.create_color_histogram_annotations)`, `robokudo/src/robokudo/annotators/cluster_pose_bb.py:162 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_position.py:103 (ClusterPositionAnnotator.update)` (+15 more)
- Test references: `test/robokudo_test/test_annotation_source.py:210 (test_renamed_naive_point_cloud_cluster_extractor_names_its_class)`, `test/robokudo_test/test_annotation_source.py:237 (test_renamed_point_cloud_cluster_extractor_names_its_class)`, `test/robokudo_test/test_full_ae_execution.py:142 (TestFullAEExecution.test_run_file_reader_ae_keeps_the_perceived_object_in_the_semantic_digital_twin.assert_current_cas_keeps_a_single_object)`, `test/robokudo_test/test_full_ae_execution.py:208 (TestFullAEExecution.test_run_file_reader_ae_keeps_the_perceived_object_in_the_semantic_digital_twin)`, `test/robokudo_test/test_full_ae_execution.py:294 (TestFullAEExecution.test_run_semdt_raytracer_ae_successfully)` (+6 more)

#### `CAS._filter_objects`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L347-L380`](../../../../../robokudo/src/robokudo/cas.py#L347-L380) (34 LOC)

```python
@staticmethod
def _filter_objects(*, objects: list[Any], criteria: dict[str, tuple[str, Any]]) -> list[Any]
```

**Explanation:** Static helper filtering `objects` to those satisfying every `(operator, expected_value)` predicate in `criteria` (mapping attribute names to `"=="`, `">"`, `"<"`, `">="`, or `"<="` comparisons via local `matches_criteria` and `compare` functions, raising `ValueError` on unsupported operators). Called internally by `CAS.filter_by_type_and_criteria`.

**Contract (Docstring):** Filters a list of objects based on specified criteria.

**Parameters:**
- `objects`: `list[Any]` — List of objects to be filtered.
- `criteria`: `dict[str, tuple[str, Any]]` — A dictionary where keys are attribute names and values are tuples containing the comparison operator as a string ("==", ">", "<", ">=", "<=") and the value to compare against.

**Returns:** `list[Any]` — Filtered list of objects matching all criteria

**Implementation Details:**
- Key calls: `matches_criteria`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/cas.py:401 (CAS.filter_by_type_and_criteria)`

##### `CAS._filter_objects.<locals>.matches_criteria`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L359-L364`](../../../../../robokudo/src/robokudo/cas.py#L359-L364) (6 LOC)

```python
def matches_criteria(obj)
```

**Explanation:** Local predicate inside `CAS._filter_objects` that inspects each `(attr, (op, value))` entry in `criteria` using `getattr(obj, attr, None)` and returns `True` only when every comparison succeeds.

**Parameters:**
- `obj`

**Implementation Details:**
- Key calls: `criteria.items`, `getattr`, `compare`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_filter_objects` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `CAS._filter_objects.<locals>.compare`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L366-L378`](../../../../../robokudo/src/robokudo/cas.py#L366-L378) (13 LOC)

```python
def compare(attr_value, op, value)
```

**Explanation:** Local comparison dispatcher inside `CAS._filter_objects` evaluating `==`, `>`, `<`, `>=`, or `<=` between `attr_value` and `value`, raising `ValueError` for any unsupported operator string.

**Parameters:**
- `attr_value`
- `op`
- `value`

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_filter_objects` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CAS.filter_by_type_and_criteria`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/cas.py:L382-L401`](../../../../../robokudo/src/robokudo/cas.py#L382-L401) (20 LOC)

```python
def filter_by_type_and_criteria(self, *, type_to_include: type, input_list: list[Any], criteria: dict[str, tuple[str, Any]]) -> list[Any]
```

**Explanation:** Filters a list of objects based on specified criteria. Objects must be of type 'type_to_include'

**Parameters:**
- `type_to_include`: `type` — All the returned objects must be of this type.
- `input_list`: `list[Any]` — List of objects to be filtered.
- `criteria`: `dict[str, tuple[str, Any]]` — A dictionary where keys are attribute names and values are tuples containing the comparison operator as a string ("==", ">", "<", ">=", "<=") and the value to compare against.

**Returns:** `list[Any]` — A list of objects of type 'type_to_include' that match all specified attribute values.

**Implementation Details:**
- Key calls: `self._filter_objects`, `self.filter_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:194 (ObjectHypothesisVisualizer.update)`
- Test references: `test/robokudo_test/test_cas.py:65 (TestCASObject.test_ohs_with_criteria)`, `test/robokudo_test/test_cas.py:73 (TestCASObject.test_ohs_with_criteria)`, `test/robokudo_test/test_cas.py:81 (TestCASObject.test_ohs_with_criteria)`, `test/robokudo_test/test_cas.py:88 (TestCASObject.test_ohs_with_criteria)`
