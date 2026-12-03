[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.o3d_helper`

- **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py) (423 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 14 top-level functions, 14 total functions/methods (12 active, 2 test-only, 0 unreferenced)

## Overview

Provides Open3D geometry and camera-projection utilities shared across segmentation, visualization, and semantic-map annotators: OBB creation/stacking/relative positioning, 3D-to-2D point and bounding-box projection, mesh and box wireframe overlays (`draw_mesh_wireframe_on_image`, `draw_bounding_box_wireframe`), cloud-to-mask and masked RGB-D-to-cloud conversion (`get_cloud_from_rgb_depth_and_mask`), cloud concatenation, visualization primitives, and `trimesh_to_o3d_mesh`.

> **Module docstring:** Open3D helper utilities for Robokudo.

This module provides helper functions for working with Open3D geometries and cameras.
It supports:

* Oriented bounding box operations
* Point cloud manipulation
* Camera intrinsics handling
* 2D-3D projections
* Visualization utilities

The module integrates with:
* Open3D for 3D geometry operations
* OpenCV for image operations
* NumPy for numerical computations
* ROS for camera info conversion

## Contents

- **Top-Level Functions:** [`place_bounding_box_on_target`](#place_bounding_box_on_target), [`position_bounding_box_relative_to_target`](#position_bounding_box_relative_to_target), [`create_oriented_bounding_box`](#create_oriented_bounding_box), [`get_2d_corner_points_from_3d_bb`](#get_2d_corner_points_from_3d_bb), [`project_points_to_image`](#project_points_to_image), [`draw_mesh_wireframe_on_image`](#draw_mesh_wireframe_on_image), [`get_2d_bounding_rect_from_3d_bb`](#get_2d_bounding_rect_from_3d_bb), [`draw_bounding_box_wireframe`](#draw_bounding_box_wireframe), [`get_mask_from_pointcloud`](#get_mask_from_pointcloud), [`concatenate_clouds`](#concatenate_clouds), [`get_cloud_from_rgb_depth_and_mask`](#get_cloud_from_rgb_depth_and_mask), [`create_line_for_visualization`](#create_line_for_visualization), [`create_sphere_from_translation`](#create_sphere_from_translation), [`trimesh_to_o3d_mesh`](#trimesh_to_o3d_mesh)

## Top-Level Functions

### `place_bounding_box_on_target`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L46-L67`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L46-L67) (22 LOC)

```python
def place_bounding_box_on_target(input_bounding_box: open3d.geometry.OrientedBoundingBox, target_bounding_box: open3d.geometry.OrientedBoundingBox) -> open3d.geometry.OrientedBoundingBox
```

**Explanation:** Place one oriented bounding box on top of another.

The boxes share an orientation, and their centers are aligned along the target's
local vertical axis. Their faces touch along that axis.

**Parameters:**
- `input_bounding_box`: `open3d.geometry.OrientedBoundingBox` — Bounding box to place
- `target_bounding_box`: `open3d.geometry.OrientedBoundingBox` — Target bounding box to place on

**Returns:** `open3d.geometry.OrientedBoundingBox` — Transformed input bounding box

**Implementation Details:**
- Key calls: `position_bounding_box_relative_to_target`, `np.eye`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:283 (PointCloudClusterExtractor.points_and_indices_from_plane)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:117 (TestUtilsO3DHelper.test_place_bounding_box_on_target)`

### `position_bounding_box_relative_to_target`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L70-L97`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L70-L97) (28 LOC)

```python
def position_bounding_box_relative_to_target(input_bounding_box: open3d.geometry.OrientedBoundingBox, target_bounding_box: open3d.geometry.OrientedBoundingBox, transform_matrix: npt.NDArray) -> open3d.geometry.OrientedBoundingBox
```

**Explanation:** Creates a new Open3D `OrientedBoundingBox` preserving `input_bounding_box.extent` while repositioning its center and rotation relative to `target_bounding_box`. Composes the target's 4x4 pose matrix (`get_transform_matrix(target_bounding_box.R, target_bounding_box.center)`) with `transform_matrix` via `np.matmul` and constructs the output box from the resulting rotation block and translation vector.

**Contract (Docstring):** Position a bounding box relative to the target's center and orientation.

Preserve the input box's extent and replace its pose with the
supplied relative transform composed with the target's pose.

**Parameters:**
- `input_bounding_box`: `open3d.geometry.OrientedBoundingBox` — Bounding box whose extent is preserved
- `target_bounding_box`: `open3d.geometry.OrientedBoundingBox` — Reference bounding box
- `transform_matrix`: `npt.NDArray` — 4x4 transform matrix relative to target center

**Returns:** `open3d.geometry.OrientedBoundingBox` — Transformed bounding box

**Implementation Details:**
- Key calls: `open3d.geometry.OrientedBoundingBox`, `np.matmul`, `get_transform_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/utils/o3d_helper.py:65 (place_bounding_box_on_target)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:146 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_rotation)`, `test/robokudo_test/test_utils_o3d_helper.py:164 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_identity_transform)`, `test/robokudo_test/test_utils_o3d_helper.py:186 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_non_identity_target_rotation)`, `test/robokudo_test/test_utils_o3d_helper.py:205 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_invalid_transform_matrix)`

### `create_oriented_bounding_box`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L100-L114`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L100-L114) (15 LOC)

```python
def create_oriented_bounding_box(bounding_box_extent: npt.NDArray, transform_matrix: npt.NDArray) -> open3d.geometry.OrientedBoundingBox
```

**Explanation:** Create an oriented bounding box from size and transform.

**Parameters:**
- `bounding_box_extent`: `npt.NDArray` — Side lengths along the box's local axes
- `transform_matrix`: `npt.NDArray` — 4x4 numpy array

**Returns:** `open3d.geometry.OrientedBoundingBox` — Oriented bounding box

**Implementation Details:**
- Key calls: `open3d.geometry.OrientedBoundingBox`, `get_translation_from_transform_matrix`, `get_rotation_from_transform_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:366 (PoseVisualization.bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:374 (PoseVisualization.bounding_box)`, `robokudo/src/robokudo/annotators/static_object_detector.py:273 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/utils/type_conversion.py:180 (get_o3d_obb_from_bounding_box_annotation)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:212 (TestUtilsO3DHelper.test_create_oriented_bounding_box_basic)`, `test/robokudo_test/test_utils_o3d_helper.py:223 (TestUtilsO3DHelper.test_create_oriented_bounding_box_translated)`, `test/robokudo_test/test_utils_o3d_helper.py:241 (TestUtilsO3DHelper.test_create_oriented_bounding_box_rotated)`, `test/robokudo_test/test_utils_o3d_helper.py:252 (TestUtilsO3DHelper.test_create_oriented_bounding_box_invalid_size)`, `test/robokudo_test/test_utils_o3d_helper.py:258 (TestUtilsO3DHelper.test_create_oriented_bounding_box_invalid_transform)`

### `get_2d_corner_points_from_3d_bb`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L117-L138`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L117-L138) (22 LOC)

```python
def get_2d_corner_points_from_3d_bb(cas: CAS, object_bb: open3d.geometry.OrientedBoundingBox) -> cv2t.Rect
```

**Explanation:** Project 3D bounding box corners to 2D image points.

**Parameters:**
- `cas`: `CAS` — CAS containing camera parameters
- `object_bb`: `open3d.geometry.OrientedBoundingBox` — 3D bounding box to project

**Returns:** `cv2t.Rect` — Array of 2D corner points

**Implementation Details:**
- Key calls: `cas.color_to_depth_ratio.color_pixels`, `np.stack`, `(uvd[:, 1] / uvd[:, 2]).astype`, `(uvd[:, 0] / uvd[:, 2]).astype`, `np.any`, `BoundingBoxDepthMissing`, `np.asarray`, `object_bb.get_box_points`
- Raises: `BoundingBoxDepthMissing`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/utils/o3d_helper.py:211 (get_2d_bounding_rect_from_3d_bb)`, `robokudo/src/robokudo/utils/o3d_helper.py:226 (draw_bounding_box_wireframe)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:265 (TestUtilsO3DHelper.test_get_2d_corner_points_from_3d_bb_basic_case)`, `test/robokudo_test/test_utils_o3d_helper.py:293 (TestUtilsO3DHelper.test_get_2d_corner_points_from_3d_bb_with_scaling)`, `test/robokudo_test/test_utils_o3d_helper.py:316 (TestUtilsO3DHelper.test_get_2d_corner_points_from_3d_bb_far_from_camera)`, `test/robokudo_test/test_utils_o3d_helper.py:347 (TestUtilsO3DHelper.test_get_2d_corner_points_from_3d_bb_requires_camera_model)`, `test/robokudo_test/test_utils_o3d_helper.py:355 (TestUtilsO3DHelper.test_get_2d_corner_points_from_3d_bb_zero_depth)`

### `project_points_to_image`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L141-L164`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L141-L164) (24 LOC)

```python
def project_points_to_image(cas: CAS, points_camera: npt.NDArray) -> tuple[npt.NDArray, npt.NDArray]
```

**Explanation:** Project 3D camera-frame points to 2D image pixels and validity mask.

**Parameters:**
- `cas`: `CAS` — Point cloud calibration and color-to-depth image scale.
- `points_camera`: `npt.NDArray` — Point coordinates in the point cloud camera frame, one per row.

**Returns:** `tuple[npt.NDArray, npt.NDArray]` — Color image pixel coordinates for valid points and a validity mask over all input points.

**Implementation Details:**
- Key calls: `color_to_depth_ratio.color_pixels`, `np.stack`, `(uvd[valid, 1] / z[valid]).astype`, `(uvd[valid, 0] / z[valid]).astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/o3d_helper.py:183 (draw_mesh_wireframe_on_image)`

### `draw_mesh_wireframe_on_image`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L167-L197`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L167-L197) (31 LOC)

```python
def draw_mesh_wireframe_on_image(image: npt.NDArray, mesh_shape: Mesh, object_transform: npt.NDArray, cas: CAS, color: tuple[int, int, int]=(0, 255, 0), thickness: int=1) -> None
```

**Explanation:** Projects a `semantic_digital_twin` `Mesh` shape onto a 2D OpenCV `image` in place as a wireframe overlay. Copies `mesh_shape.mesh`, applies `mesh_shape.origin` followed by `object_transform` to obtain camera-frame vertices, projects vertices into pixel coordinates via `project_points_to_image(cas, vertices)`, maps valid indices, and draws each unique triangle mesh edge (`tm.edges_unique`) whose both endpoints project cleanly in front of the camera.

**Contract (Docstring):** Draw the mesh wireframe by projecting its edges into the image.

**Parameters:**
- `image`: `npt.NDArray`
- `mesh_shape`: `Mesh`
- `object_transform`: `npt.NDArray`
- `cas`: `CAS`
- `color`: `tuple[int, int, int]` = `(0, 255, 0)`
- `thickness`: `int` = `1`

**Returns:** `None`

**Implementation Details:**
- Key calls: `tuple`, `cv2.line`, `np.arange`, `len`, `np.where`, `np.ones`, `project_points_to_image`, `np.asarray`, `tm.apply_transform`, `mesh_shape.origin.to_np` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:243 (ObjectHypothesisVisualizer.update)`

### `get_2d_bounding_rect_from_3d_bb`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L200-L213`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L200-L213) (14 LOC)

```python
def get_2d_bounding_rect_from_3d_bb(cas: CAS, object_bb: open3d.geometry.OrientedBoundingBox) -> cv2t.Rect
```

**Explanation:** Get a cv2.boundingRect which represents the space taken by a open3d boundingbox.
Perspective projection and color-to-depth ratio are taken into account.

**Parameters:**
- `cas`: `CAS`
- `object_bb`: `open3d.geometry.OrientedBoundingBox`

**Returns:** `cv2t.Rect` — cv2.boundingRect

**Implementation Details:**
- Key calls: `cv2.boundingRect`, `get_2d_corner_points_from_3d_bb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:276 (StaticObjectDetectorAnnotator.detect_from_body)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:363 (TestUtilsO3DHelper.test_get_2d_bounding_rect_from_3d_bb)`

### `draw_bounding_box_wireframe`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L216-L245`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L216-L245) (30 LOC)

```python
def draw_bounding_box_wireframe(cas: CAS, image: npt.NDArray, bounding_box: open3d.geometry.OrientedBoundingBox) -> None
```

**Explanation:** Renders the 12 edges of an Open3D `OrientedBoundingBox` as green 2-pixel lines (`(0, 255, 0)`) directly onto `image`. Projects the 8 box vertices into 2D pixel space via `get_2d_corner_points_from_3d_bb(cas, bounding_box)` and connects the bottom face, top face, and vertical corner pairs according to Open3D's corner ordering.

**Contract (Docstring):** Draw a projected bounding box wireframe into an image.

**Parameters:**
- `cas`: `CAS` — CAS containing camera parameters
- `image`: `npt.NDArray` — Image to draw on
- `bounding_box`: `open3d.geometry.OrientedBoundingBox` — 3D bounding box to visualize

**Returns:** `None`

**Implementation Details:**
- Key calls: `tuple`, `cv2.line`, `get_2d_corner_points_from_3d_bb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:222 (ObjectHypothesisVisualizer.update)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:376 (TestUtilsO3DHelper.test_draw_bounding_box_wireframe)`

### `get_mask_from_pointcloud`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L248-L300`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L248-L300) (53 LOC)

```python
def get_mask_from_pointcloud(input_cloud: open3d.geometry.PointCloud, ref_image: npt.NDArray, camera_intrinsics: PinholeCameraModel, mask_scale_factor: float=None, crop_to_ref: bool=None) -> npt.NDArray
```

**Explanation:** Generates a 2D binary mask matching `ref_image` by perspective-projecting every 3D point in `input_cloud` through `camera_intrinsics.intrinsic_matrix` (`uvd = pts @ K.T`, clipping `(u/d, v/d)` to image bounds and painting `(255, 255, 255)`). Optionally upscales the mask with `cv2.INTER_NEAREST` by `mask_scale_factor` (for sensors whose RGB resolution exceeds depth resolution, such as Kinect 2x) and crops back to `(0:height, 0:width)` when `crop_to_ref` is set.

**Contract (Docstring):** Generate a binary mask image by projecting the input_cloud to the ref_image mask.

**Parameters:**
- `input_cloud`: `open3d.geometry.PointCloud` — 3d points which should be projected to the result mask image
- `ref_image`: `npt.NDArray` — A reference image for the dimensionality of the mask
- `camera_intrinsics`: `PinholeCameraModel` — Camera intrinsics that have been used to generate input_cloud
- `mask_scale_factor`: `float` = `None` — If your color and depth image size mismatches, you might have to scale your depth-based mask image to the dimensions of your color image. Please provide that factor here. Example: Kinect has 1280x images were as the depth images are only 640x . This would require a scale factor of 2.0
- `crop_to_ref`: `bool` = `None` — This is usually set to True, if mask_scale_factor has been set. Crop the result of the scale operation to the size of ref_image (0:height) and (0:width)

**Returns:** `npt.NDArray` — A binary mask image for OpenCV

**Implementation Details:**
- Key calls: `cv2.resize`, `np.zeros`, `np.clip`, `(uvd[:, 1] / uvd[:, 2]).astype`, `(uvd[:, 0] / uvd[:, 2]).astype`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_crop.py:163 (PointcloudCropAnnotator.update)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:391 (TestUtilsO3DHelper.test_get_mask_from_pointcloud_basic)`, `test/robokudo_test/test_utils_o3d_helper.py:407 (TestUtilsO3DHelper.test_get_mask_from_pointcloud_with_scale_factor)`, `test/robokudo_test/test_utils_o3d_helper.py:422 (TestUtilsO3DHelper.test_get_mask_from_pointcloud_with_crop)`, `test/robokudo_test/test_utils_o3d_helper.py:439 (TestUtilsO3DHelper.test_get_mask_from_pointcloud_empty_cloud)`

### `concatenate_clouds`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L303-L321`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L303-L321) (19 LOC)

```python
def concatenate_clouds(clouds: list[open3d.geometry.PointCloud]) -> open3d.geometry.PointCloud
```

**Explanation:** Combine multiple point clouds into one.

Concatenates points and colors from input clouds.

**Parameters:**
- `clouds`: `list[open3d.geometry.PointCloud]` — List of point clouds to combine

**Returns:** `open3d.geometry.PointCloud` — Combined point cloud

**Implementation Details:**
- Key calls: `open3d.utility.Vector3dVector`, `np.concatenate`, `open3d.geometry.PointCloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:526 (HumanAndPoseAnnotator._visualize)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:433 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:621 (NaivePointCloudClusterExtractor.compute)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:448 (TestUtilsO3DHelper.test_concatenate_clouds_single_cloud)`, `test/robokudo_test/test_utils_o3d_helper.py:468 (TestUtilsO3DHelper.test_concatenate_clouds_multiple_clouds)`

### `get_cloud_from_rgb_depth_and_mask`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L324-L358`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L324-L358) (35 LOC)

```python
def get_cloud_from_rgb_depth_and_mask(rgb_image: npt.NDArray, depth_image: npt.NDArray, mask: npt.NDArray, camera_model: PinholeCameraModel, depth_truncate: float=9.0, mask_true_value: int=255) -> open3d.geometry.PointCloud
```

**Explanation:** Builds a colored Open3D `PointCloud` exclusively from pixels where `mask == mask_true_value`. Zeroes out all unmasked pixels in `depth_image` via `np.where`, wraps `rgb_image` and the masked millimeter depth array into `open3d.geometry.RGBDImage.create_from_color_and_depth` (with `convert_rgb_to_intensity=False` and `depth_trunc=depth_truncate`), and unprojects using `Open3DCameraModelAdapter.to_intrinsic(camera_model=camera_model)`.

**Contract (Docstring):** Build the colored point cloud of the depth measurements a mask marks.

The color image, the depth image and the mask must have the same resolution.

**Parameters:**
- `rgb_image`: `npt.NDArray` — Color image in RGB order.
- `depth_image`: `npt.NDArray` — Depth image in millimeters.
- `mask`: `npt.NDArray` — Mask on the depth image.
- `camera_model`: `PinholeCameraModel` — Projection model at the depth image resolution.
- `depth_truncate`: `float` = `9.0` — Distance in meters beyond which measurements are left out.
- `mask_true_value`: `int` = `255` — Value of the mask pixels whose depth measurements the cloud is built from.

**Returns:** `open3d.geometry.PointCloud` — The colored point cloud of the masked depth measurements.

**Implementation Details:**
- Key calls: `open3d.geometry.PointCloud.create_from_rgbd_image`, `Open3DCameraModelAdapter.to_intrinsic`, `open3d.geometry.RGBDImage.create_from_color_and_depth`, `open3d.geometry.Image`, `np.where`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 10)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:170 (DepthFrame._masked_cloud)`, `robokudo/src/robokudo/annotators/static_object_detector.py:571 (StaticObjectDetectorAnnotator.get_cloud_from_2d_bb_roi)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:532 (YoloAnnotator._point_cloud)`
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:503 (TestUtilsO3DHelper.test_get_cloud_from_rgb_depth_and_mask)`, `test/robokudo_test/test_utils_o3d_helper.py:535 (TestUtilsO3DHelper.test_get_cloud_from_rgb_depth_and_mask_depth_truncate)`, `test/robokudo_test/test_utils_o3d_helper.py:551 (TestUtilsO3DHelper.test_get_cloud_from_rgb_depth_and_mask_keeps_pixels_of_mask_true_value)`, `test/robokudo_test/test_utils_o3d_helper.py:565 (TestUtilsO3DHelper.test_get_cloud_from_rgb_depth_and_mask_leaves_depth_image_unchanged)`, `test/robokudo_test/test_utils_o3d_helper.py:607 (TestUtilsO3DHelper.test_get_cloud_from_rgb_depth_and_mask_pc_color)` (+5 more)

### `create_line_for_visualization`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L361-L380`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L361-L380) (20 LOC)

```python
def create_line_for_visualization(origin: tuple[float, float, float], target: tuple[float, float, float], color: tuple[float, float, float]) -> open3d.geometry.LineSet
```

**Explanation:** Create a LineSet that you can use to visualize a line between two points.

**Parameters:**
- `origin`: `tuple[float, float, float]` — 3 element list: [x,y,z]
- `target`: `tuple[float, float, float]` — 3 element list: [x,y,z]
- `color`: `tuple[float, float, float]` — 3 element list: [r,g,b]

**Returns:** `open3d.geometry.LineSet` — Line segment geometry

**Implementation Details:**
- Key calls: `open3d.utility.Vector3dVector`, `open3d.utility.Vector2iVector`, `open3d.geometry.LineSet`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:737 (TestUtilsO3DHelper.test_create_line_for_visualization)`, `test/robokudo_test/test_utils_o3d_helper.py:755 (TestUtilsO3DHelper.test_create_line_for_visualization_invalid_inputs)`

### `create_sphere_from_translation`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L383-L397`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L383-L397) (15 LOC)

```python
def create_sphere_from_translation(origin: npt.NDArray, color: tuple[float, float, float], radius: float) -> open3d.geometry.TriangleMesh
```

**Explanation:** Create an open3d sphere for visualization.

**Parameters:**
- `origin`: `npt.NDArray` — 3d translation vector
- `color`: `tuple[float, float, float]` — 3 element list with entries 0-1 for RGB
- `radius`: `float` — radius of the sphere in meters

**Returns:** `open3d.geometry.TriangleMesh` — open3d sphere mesh

**Implementation Details:**
- Key calls: `sphere.translate`, `sphere.paint_uniform_color`, `open3d.geometry.TriangleMesh.create_sphere`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_o3d_helper.py:763 (TestUtilsO3DHelper.test_create_sphere_from_translation)`, `test/robokudo_test/test_utils_o3d_helper.py:811 (TestUtilsO3DHelper.test_create_sphere_from_translation_invalid_inputs)`

### `trimesh_to_o3d_mesh`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/o3d_helper.py:L400-L423`](../../../../../../robokudo/src/robokudo/utils/o3d_helper.py#L400-L423) (24 LOC)

```python
def trimesh_to_o3d_mesh(mesh: trimesh.Trimesh) -> open3d.geometry.TriangleMesh
```

**Explanation:** Convert the standard mesh representation of semantic_digital_twin (trimesh) to a
type that the O3DVisualizer can show.

**Parameters:**
- `mesh`: `trimesh.Trimesh` — The mesh to convert

**Returns:** `open3d.geometry.TriangleMesh` — An open3d compatible triangle mesh

**Implementation Details:**
- Key calls: `triangle_mesh.compute_vertex_normals`, `getattr`, `hasattr`, `np.asarray`, `len`, `colors.max`, `open3d.utility.Vector3dVector`, `open3d.utility.Vector3iVector`, `open3d.geometry.TriangleMesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:483 (PoseVisualization.posed_mesh)`, `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:109 (ObjectHypothesisVisualizer._mesh_shape_to_o3d)`
