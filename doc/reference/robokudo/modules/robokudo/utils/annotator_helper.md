[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.annotator_helper`

- **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py) (290 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 10 top-level functions, 10 total functions/methods (7 active, 3 test-only, 0 unreferenced)

## Overview

Provides shared geometric and image-processing utilities invoked across RoboKudo annotators: camera-to-world and world-to-camera transforms for poses and Open3D point clouds (`get_camera_to_world_transform_matrix`, `transform_pose_from_camera_to_world`, `transform_cloud_from_camera_to_world`), 2D hypothesis box drawing, intrinsics scaling, depth-aligned color resizing (`get_color_image`), and binary mask rescaling (`resize_mask`).

> **Module docstring:** Annotator utility functions for Robokudo.

This module provides helper functions for working with annotators and their data.
It supports:

* Coordinate frame transformations
* Point cloud manipulation
* Image processing
* Bounding box visualization
* Camera parameter handling

## Contents

- **Top-Level Functions:** [`transform_pose_from_camera_to_world`](#transform_pose_from_camera_to_world), [`transform_pose_from_world_to_camera`](#transform_pose_from_world_to_camera), [`transform_cloud_from_camera_to_world`](#transform_cloud_from_camera_to_world), [`transform_cloud_from_world_to_camera`](#transform_cloud_from_world_to_camera), [`get_camera_to_world_transform_matrix`](#get_camera_to_world_transform_matrix), [`get_world_to_camera_transform_matrix`](#get_world_to_camera_transform_matrix), [`draw_bounding_boxes_from_object_hypotheses`](#draw_bounding_boxes_from_object_hypotheses), [`scale_camera_intrinsics`](#scale_camera_intrinsics), [`get_color_image`](#get_color_image), [`resize_mask`](#resize_mask)

## Top-Level Functions

### `transform_pose_from_camera_to_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L45-L71`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L45-L71) (27 LOC)

```python
def transform_pose_from_camera_to_world(cas: CAS, pose: PoseAnnotation) -> PoseAnnotation
```

**Explanation:** Transforms a `PoseAnnotation` from the optical camera frame into the world reference frame using the current `CAS`'s camera-to-world matrix. Converts `pose.rotation` (quaternion) and `pose.translation` into a 4x4 homogeneous matrix via `get_transform_matrix_from_q`, left-multiplies by `get_camera_to_world_transform_matrix(cas)`, and packs the resulting rotation quaternion, translation, and original `pose.source` into a new `PoseAnnotation`.

**Contract (Docstring):** Transform pose from camera to world coordinates.

Uses transform from CAS to convert pose from camera frame to world frame.

**Parameters:**
- `cas`: `CAS` — CAS containing camera-to-world transform
- `pose`: `PoseAnnotation` — Pose in camera coordinates

**Returns:** `PoseAnnotation` — Transformed pose in world coordinates

**Implementation Details:**
- Key calls: `list`, `get_translation_from_transform_matrix`, `get_quaternion_from_transform_matrix`, `PoseAnnotation`, `np.matmul`, `get_camera_to_world_transform_matrix`, `get_transform_matrix_from_q`
- Raises: `AssertionError` (If camera-to-world transform not in CAS)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/utils/annotation_conversion.py:317 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:381 (Position2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:450 (StampedPosition2ODConverter.convert)`
- Test references: `test/robokudo_test/test_foundation_pose.py:731 (test_pose_annotation_reaches_the_world_through_the_camera_pose_of_the_cas)`, `test/robokudo_test/test_utils_annotator_helper.py:155 (TestUtilsAnnotatorHelper.test_pose_transform_helper)`, `test/robokudo_test/test_utils_annotator_helper.py:178 (TestUtilsAnnotatorHelper.test_pose_transform_helper_identy_tf)`

### `transform_pose_from_world_to_camera`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L74-L98`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L74-L98) (25 LOC)

```python
def transform_pose_from_world_to_camera(cas: CAS, pose: PoseAnnotation) -> PoseAnnotation
```

**Explanation:** Transforms a `PoseAnnotation` from world coordinates into the optical camera frame using `get_world_to_camera_transform_matrix(cas)`. Builds the 4x4 pose matrix via `get_transform_matrix_from_q`, left-multiplies by the world-to-camera matrix, and returns a new `PoseAnnotation` populated with the extracted quaternion and translation (currently exercised in unit tests).

**Contract (Docstring):** Transform pose from world to camera coordinates.

Uses transform from CAS to convert pose from world frame to camera frame.

**Parameters:**
- `cas`: `CAS` — CAS containing camera-to-world transform
- `pose`: `PoseAnnotation` — Pose in world coordinates

**Returns:** `PoseAnnotation` — Transformed pose in camera coordinates

**Implementation Details:**
- Key calls: `list`, `get_translation_from_transform_matrix`, `get_quaternion_from_transform_matrix`, `PoseAnnotation`, `np.matmul`, `get_world_to_camera_transform_matrix`, `get_transform_matrix_from_q`
- Raises: `AssertionError` (If camera-to-world transform not in CAS)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:156 (TestUtilsAnnotatorHelper.test_pose_transform_helper)`, `test/robokudo_test/test_utils_annotator_helper.py:191 (TestUtilsAnnotatorHelper.test_pose_transform_helper_identy_tf)`

### `transform_cloud_from_camera_to_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L101-L119`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L101-L119) (19 LOC)

```python
def transform_cloud_from_camera_to_world(cas: CAS, cloud: open3d.geometry.PointCloud, transform_inplace: bool=False) -> open3d.geometry.PointCloud
```

**Explanation:** Transform point cloud from camera to world coordinates.

Uses transform from CAS to convert point cloud from camera frame to world frame.

**Parameters:**
- `cas`: `CAS` — CAS containing camera-to-world transform
- `cloud`: `open3d.geometry.PointCloud` — Point cloud in camera coordinates
- `transform_inplace`: `bool` = `False` — Whether to modify input cloud directly

**Returns:** `open3d.geometry.PointCloud` — Transformed point cloud in world coordinates

**Implementation Details:**
- Key calls: `deepcopy(cloud).transform`, `deepcopy`, `cloud.transform`, `get_camera_to_world_transform_matrix`
- Raises: `KeyError` (If camera-to-world transform not in CAS)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_pose_bb.py:177 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/pointcloud_crop.py:137 (PointcloudCropAnnotator.update)`, `robokudo/src/robokudo/annotators/size_bb.py:96 (SizeBBAnnotator.update)`
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:221 (TestUtilsAnnotatorHelper.test_cloud_transform_helper)`, `test/robokudo_test/test_utils_annotator_helper.py:244 (TestUtilsAnnotatorHelper.test_cloud_transform_helper_in_place)`, `test/robokudo_test/test_utils_annotator_helper.py:270 (TestUtilsAnnotatorHelper.test_cloud_transform_helper_identy_tf)`

### `transform_cloud_from_world_to_camera`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L122-L143`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L122-L143) (22 LOC)

```python
def transform_cloud_from_world_to_camera(cas: CAS, cloud: open3d.geometry.PointCloud, transform_inplace: bool=False) -> open3d.geometry.PointCloud
```

**Explanation:** Transform point cloud from world to camera coordinates.

Uses transform from CAS to convert point cloud from world frame to camera frame.

**Parameters:**
- `cas`: `CAS` — CAS containing camera-to-world transform
- `cloud`: `open3d.geometry.PointCloud` — Point cloud in world coordinates
- `transform_inplace`: `bool` = `False` — This bool will control if the given 'cloud' is deepcopied before the transformation is done. Set this value to True, if it is OK that the given cloud variable is changed. Set this to value to False (default), if a deepcopy should performed beforehand.

**Returns:** `open3d.geometry.PointCloud` — Transformed point cloud in camera coordinates

**Implementation Details:**
- Key calls: `deepcopy(cloud).transform`, `deepcopy`, `cloud.transform`, `get_world_to_camera_transform_matrix`
- Raises: `KeyError` (If camera-to-world transform not in CAS)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_crop.py:155 (PointcloudCropAnnotator.update)`
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:224 (TestUtilsAnnotatorHelper.test_cloud_transform_helper)`, `test/robokudo_test/test_utils_annotator_helper.py:251 (TestUtilsAnnotatorHelper.test_cloud_transform_helper_in_place)`, `test/robokudo_test/test_utils_annotator_helper.py:277 (TestUtilsAnnotatorHelper.test_cloud_transform_helper_identy_tf)`

### `get_camera_to_world_transform_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L146-L155`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L146-L155) (10 LOC)

```python
def get_camera_to_world_transform_matrix(cas: CAS) -> npt.NDArray
```

**Explanation:** Get camera-to-world transform matrix from CAS.

**Parameters:**
- `cas`: `CAS` — CAS containing camera-to-world transform

**Returns:** `npt.NDArray` — 4x4 camera-to-world transform matrix

**Implementation Details:**
- Key calls: `cas.require_camera_observation().world_T_camera_or_raise().to_np`, `cas.require_camera_observation().world_T_camera_or_raise`, `cas.require_camera_observation`
- Raises: `CameraObservationMissing` (If the CAS has no camera observation.); `CameraPoseMissing` (If the observation has no sampled pose.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/annotator_helper.py:60 (transform_pose_from_camera_to_world)`, `robokudo/src/robokudo/utils/annotator_helper.py:115 (transform_cloud_from_camera_to_world)`
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:291 (TestUtilsAnnotatorHelper.test_get_camera_to_world_transform_matrix)`, `test/robokudo_test/test_utils_annotator_helper.py:322 (TestUtilsAnnotatorHelper.test_get_camera_to_world_transform_matrix_identity_tf)`

### `get_world_to_camera_transform_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L158-L167`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L158-L167) (10 LOC)

```python
def get_world_to_camera_transform_matrix(cas: CAS) -> npt.NDArray
```

**Explanation:** Get world-to-camera transform matrix from CAS.

**Parameters:**
- `cas`: `CAS` — CAS containing camera-to-world transform

**Returns:** `npt.NDArray` — 4x4 world-to-camera transform matrix

**Implementation Details:**
- Key calls: `cas.require_camera_observation().camera_T_world.to_np`, `cas.require_camera_observation`
- Raises: `CameraObservationMissing` (If the CAS has no camera observation.); `CameraPoseMissing` (If the observation has no sampled pose.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_pose_bb.py:227 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/location.py:150 (LocationAnnotator.compute)`, `robokudo/src/robokudo/annotators/region_filter.py:126 (RegionFilter.compute)`, `robokudo/src/robokudo/annotators/size_bb.py:144 (SizeBBAnnotator.update)`, `robokudo/src/robokudo/utils/annotator_helper.py:88 (transform_pose_from_world_to_camera)`, `robokudo/src/robokudo/utils/annotator_helper.py:139 (transform_cloud_from_world_to_camera)`
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:328 (TestUtilsAnnotatorHelper.test_get_world_to_camera_transform_matrix)`, `test/robokudo_test/test_utils_annotator_helper.py:361 (TestUtilsAnnotatorHelper.test_get_world_to_camera_transform_matrix_identity_tf)`

### `draw_bounding_boxes_from_object_hypotheses`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L170-L202`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L170-L202) (33 LOC)

```python
def draw_bounding_boxes_from_object_hypotheses(img: npt.NDArray, object_hypotheses: list[ObjectHypothesis], text_function: Callable[[ObjectHypothesis], str]) -> None
```

**Explanation:** Draws 2D red bounding-box rectangles and text labels in place onto an OpenCV image `img` for every `ObjectHypothesis` in `object_hypotheses`. Skips non-`ObjectHypothesis` entries, extracts `(x, y, width, height)` from `oh.roi.roi`, invokes `text_function(oh)` to format each label placed 5 pixels above the top-left corner in `cv2.FONT_HERSHEY_COMPLEX`, and draws a 2-pixel-thick red rectangle `(0, 0, 255)`.

**Contract (Docstring):** Draw bounding boxes for object hypotheses on the image.

Draws rectangles and labels for each object hypothesis ROI.

**Parameters:**
- `img`: `npt.NDArray` — Input image to draw on
- `object_hypotheses`: `list[ObjectHypothesis]` — List of object hypotheses
- `text_function`: `Callable[[ObjectHypothesis], str]` — Function to generate label text from hypothesis

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `cv2.putText`, `text_function`, `cv2.rectangle`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:208 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:203 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:455 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:635 (NaivePointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:557 (YoloAnnotator._visualize)`
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:376 (TestUtilsAnnotatorHelper.test_draw_bounding_boxes)`, `test/robokudo_test/test_utils_annotator_helper.py:389 (TestUtilsAnnotatorHelper.test_draw_bounding_boxes_empty_list)`, `test/robokudo_test/test_utils_annotator_helper.py:396 (TestUtilsAnnotatorHelper.test_draw_bounding_boxes_invalid_objects)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:427 (test_visualization_draws_labelled_bounding_box_of_each_detection)`

### `scale_camera_intrinsics`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L205-L224`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L205-L224) (20 LOC)

```python
def scale_camera_intrinsics(annotator: BaseAnnotator) -> None
```

**Explanation:** Scale the camera intrinsics of an annotator to the depth image resolution.

If the depth image has a different resolution than the color image, the color image
is usually scaled to the depth image resolution, which requires the camera
intrinsics to be scaled as well.

**Parameters:**
- `annotator`: `BaseAnnotator` — Annotator whose `camera_intrinsics` attribute is replaced by the scaled intrinsics.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Open3DCameraModelAdapter.to_intrinsic`, `cas.require_camera_observation().effective_camera_model.scaled`, `cas.require_camera_observation`, `annotator.get_cas`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:427 (TestUtilsAnnotatorHelper.test_scale_camera_intrinsics)`

### `get_color_image`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L227-L257`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L227-L257) (31 LOC)

```python
def get_color_image(annotator: BaseAnnotator) -> npt.NDArray
```

**Explanation:** Fetches a deep copy of `CASViews.COLOR_IMAGE` from `annotator.get_cas()` and, when `annotator.descriptor.parameters.global_with_depth` is enabled, scales it to depth resolution via `get_scaled_color_image_for_depth_image`. Logs an error and returns `None` if `ColorToDepthRatioMissing` is raised during scaling; when depth is disabled, returns the unmodified color image copy.

**Contract (Docstring):** Load and potentially resize the color image from the CAS.

This is useful, as the resolution of the RGB image might differ from the resolution
of the depth image. This function resizes the color image to the resolution of the
depth image.

This is important later on when we want to create a point cloud from the depth image
and the color image and crop the point cloud to the bounding box of the object
hypothesis, which is defined in the color image coordinate system.

**Parameters:**
- `annotator`: `BaseAnnotator` — Annotator to get image from

**Returns:** `npt.NDArray` — The resized color image.

**Implementation Details:**
- Key calls: `get_scaled_color_image_for_depth_image`, `annotator.get_cas`, `logger.error`, `annotator.get_cas().get_copy`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:474 (TestUtilsAnnotatorHelper.test_get_color_image)`, `test/robokudo_test/test_utils_annotator_helper.py:492 (TestUtilsAnnotatorHelper.test_get_color_image_no_depth)`, `test/robokudo_test/test_utils_annotator_helper.py:509 (TestUtilsAnnotatorHelper.test_get_color_image_invalid_depth)`

### `resize_mask`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/annotator_helper.py:L260-L290`](../../../../../../robokudo/src/robokudo/utils/annotator_helper.py#L260-L290) (31 LOC)

```python
def resize_mask(annotator: BaseAnnotator, mask: npt.NDArray) -> npt.NDArray
```

**Explanation:** Upscales a binary segmentation `mask` created in depth-aligned color space back to the original full color-image resolution using `CAS.color_to_depth_ratio`. Returns `mask` unchanged when `global_with_depth` is `False` or `color_to_depth_ratio.is_identity` is `True`, raises `ColorToDepthRatioMissing` if the ratio is unset, and otherwise resizes via `cv2.resize` with `fx=1/horizontal`, `fy=1/vertical`, and `cv2.INTER_NEAREST` to preserve binary mask labels.

**Contract (Docstring):** Resize mask to match color image resolution.

The mask is potentially created after the input image has been scaled down (see
get_scaled_color_image_for_depth_image, we usually scale the RGB down). If that's
the case, we have to bring it back to the original resolution. This method checks
some usual error cases and decides if we need to resize at all.

**Parameters:**
- `annotator`: `BaseAnnotator` — Annotator containing resolution info
- `mask`: `npt.NDArray` — A binary image.

**Returns:** `npt.NDArray` — The mask scaled back by the color-to-depth ratio.

**Implementation Details:**
- Key calls: `cv2.resize`, `ColorToDepthRatioMissing`, `annotator.get_cas`
- Raises: `ColorToDepthRatioMissing`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/yolo_annotator.py:489 (YoloAnnotator._create_hypothesis)`
- Test references: `test/robokudo_test/test_utils_annotator_helper.py:537 (TestUtilsAnnotatorHelper.test_resize_mask)`, `test/robokudo_test/test_utils_annotator_helper.py:552 (TestUtilsAnnotatorHelper.test_resize_mask_invalid_depth)`, `test/robokudo_test/test_utils_annotator_helper.py:563 (TestUtilsAnnotatorHelper.test_resize_mask_no_depth)`
