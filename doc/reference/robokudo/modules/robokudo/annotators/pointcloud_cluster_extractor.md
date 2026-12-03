[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.pointcloud_cluster_extractor`

- **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py) (648 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 2 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Implements tabletop and full-cloud DBSCAN 3D segmentation annotators (`PointCloudClusterExtractor` and `NaivePointCloudClusterExtractor`) along with projection helpers (`generate_roi_with_mask_from_points`, `cluster_points`). Segments points above a detected `Plane` (or directly across the scene cloud), creates `ObjectHypothesis` annotations with projected 2D ROIs and dilated masks, and renders tab20-colored clusters.

> **Module docstring:** Point cloud clustering and object detection.

This module provides annotators for:

* Extracting object clusters from point clouds above detected planes
* Generating ROIs and masks for detected clusters
* Visualizing detected clusters with unique colors

The module uses DBSCAN clustering and oriented bounding boxes (OBB) for object detection.

> **Note:**
   The clustering process requires a plane annotation in the CAS to function.

## Contents

- **Top-Level Functions:** [`generate_roi_with_mask_from_points`](#generate_roi_with_mask_from_points), [`cluster_points`](#cluster_points)
- **Classes:** [`PointCloudClusterExtractor`](#class-pointcloudclusterextractor) (3 methods), [`PointCloudClusterExtractor.Descriptor`](#class-pointcloudclusterextractordescriptor) (0 methods), [`PointCloudClusterExtractor.Descriptor.Parameters`](#class-pointcloudclusterextractordescriptorparameters) (1 methods), [`NaivePointCloudClusterExtractor`](#class-naivepointcloudclusterextractor) (2 methods), [`NaivePointCloudClusterExtractor.Descriptor`](#class-naivepointcloudclusterextractordescriptor) (0 methods), [`NaivePointCloudClusterExtractor.Descriptor.Parameters`](#class-naivepointcloudclusterextractordescriptorparameters) (1 methods)

## Top-Level Functions

### `generate_roi_with_mask_from_points`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L58-L109`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L58-L109) (52 LOC)

```python
def generate_roi_with_mask_from_points(image_height: int, image_width: int, pointcloud_camera_model: PinholeCameraModel, cloud: open3d.geometry.PointCloud, color_to_depth_ratio: ColorToDepthRatio) -> tuple[ImageROI, npt.NDArray]
```

**Explanation:** Projects 3D points of `cloud` into depth pixel coordinates via `pointcloud_camera_model.intrinsic_matrix` (`uvd = pts @ K.T`), maps them into color-image coordinates via `color_to_depth_ratio.color_pixels`, and marks them on a `(image_height, image_width)` binary mask. Builds a tight `ImageROI` bounding box, crops `roi.mask`, dilates it once with `DILATION_KERNEL` to bridge point sparsity, and returns `(roi, full_mask)`.

**Contract (Docstring):** Generate ROI and mask from projected point cloud points.

Projects 3D points to image plane and creates:

* ROI bounding the projected points
* Binary mask of projected points
* Dilated mask to account for point sparsity

**Parameters:**
- `image_height`: `int` — Height of the target image
- `image_width`: `int` — Width of the target image
- `pointcloud_camera_model`: `PinholeCameraModel` — Projection model used to create the point cloud.
- `cloud`: `open3d.geometry.PointCloud` — Point cloud to project
- `color_to_depth_ratio`: `ColorToDepthRatio` — Size of the depth image relative to the color image.

**Returns:** `tuple[ImageROI, npt.NDArray]` — Tuple of (ROI with mask, full image mask)

**Implementation Details:**
- Key calls: `cv2.dilate`, `y_scaled.max`, `y_scaled.min`, `x_scaled.max`, `x_scaled.min`, `ImageROI`, `np.zeros`, `color_to_depth_ratio.color_pixels`, `np.stack`, `(uvd[:, 1] / uvd[:, 2]).astype` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:410 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:598 (NaivePointCloudClusterExtractor.compute)`

### `cluster_points`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L112-L148`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L112-L148) (37 LOC)

```python
def cluster_points(input_cloud: open3d.geometry.PointCloud, eps: float, min_points: int) -> list[int]
```

**Explanation:** Clusters `input_cloud` using Open3D's `cluster_dbscan(eps=eps, min_points=min_points)` (enabling progress printing only when logger verbosity is below `DEBUG`). Excludes DBSCAN noise points (`label == -1`) and returns a list of NumPy index arrays, one per cluster ID `0..max_label`.

**Contract (Docstring):** Cluster points using DBSCAN algorithm.

> **Note:**
   Points labeled as noise (label=-1) are ignored in the output.

**Parameters:**
- `input_cloud`: `open3d.geometry.PointCloud` — Point cloud to cluster
- `eps`: `float` — DBSCAN epsilon parameter (density threshold)
- `min_points`: `int` — Minimum points for a cluster

**Returns:** `list[int]` — List of point indices for each cluster

**Implementation Details:**
- Key calls: `range`, `labels.max`, `np.where`, `all_cluster_indices.append`, `logger.debug`, `np.array`, `input_cloud.cluster_dbscan`, `logger.getEffectiveLevel`, `logging.getLevelNamesMapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:360 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:556 (NaivePointCloudClusterExtractor.compute)`

## Classes

### Class `PointCloudClusterExtractor`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L151-L468`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L151-L468) | **Bases:** `ThreadedAnnotator` | **Class references:** 30 prod, 16 test

Annotator for object detection.

The main idea is to look for the Plane annotation in the CAS extract the points that belong to the plane,
constructs an oriented bounding box around it, pull it up to create volume above the plane and
then extract all the inlier points. After that, a clustering process is executed
and each cluster is annotated in the CAS.

> **Warning:**
   Requires a Plane annotation in the CAS to function.

#### `PointCloudClusterExtractor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L198-L209`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L198-L209) (12 LOC)

```python
def __init__(self, name: str='PointCloudClusterExtractor', descriptor: PointCloudClusterExtractor.Descriptor | None=None) -> None
```

**Explanation:** Initialize the cluster extractor.

**Parameters:**
- `name`: `str` = `'PointCloudClusterExtractor'` — The name of this annotator instance
- `descriptor`: `PointCloudClusterExtractor.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `PointCloudClusterExtractor.points_and_indices_from_plane`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L211-L314`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L211-L314) (104 LOC)

```python
def points_and_indices_from_plane(self, *, plane_model: Plane, cloud: open3d.geometry.PointCloud) -> tuple[open3d.geometry.OrientedBoundingBox, open3d.geometry.OrientedBoundingBox, open3d.geometry.PointCloud, list[int], open3d.geometry.PointCloud]
```

**Explanation:** Separates `cloud` into plane inliers and non-plane `outlier_cloud` using `plane_model.inliers`, computes the plane's `OrientedBoundingBox`, and flips its orientation 180 degrees around X if its Z-normal points away from the camera origin (`dot(center, normal) > 0`). Constructs a 0.8 m tall `on_plane_obb` above the plane, crops `outlier_cloud` to that volume (raising `PointCloudTooSmallForClustering` if fewer than `min_on_plane_point_count` points remain), and returns `(plane_obb, on_plane_obb, on_plane_cloud, on_plane_cloud_indices, outlier_cloud)`.

**Contract (Docstring):** Extract points above a detected plane.

Based on an input cloud and a plane model, extract all the points that are above that plane in the input cloud.
Returns various data structures for further analysis and visualization.

> **Note:**
   The function ensures the plane normal points upward by rotating
   the OBB if necessary.

**Parameters:**
- `plane_model`: `Plane`
- `cloud`: `open3d.geometry.PointCloud`

**Returns:** `tuple[open3d.geometry.OrientedBoundingBox, open3d.geometry.OrientedBoundingBox, open3d.geometry.PointCloud, list[int], open3d.geometry.PointCloud]` — A tuple consisting of: plane_obb = The OBB around the points belonging to the plane_model in cloud on_plane_obb = The OBB put above plane_obb, with the same width and depth, but extended upwards on_plane_cloud = Points found in on_plane_obb on_plane_cloud_indices = Indices of Points found in on_plane_obb outlier_cloud = All points that do not belong to the plane/table itself.

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `PointCloudTooSmallForClustering`, `len`, `isinstance`, `InvalidAnalysisData`, `type`, `on_plane_obb.get_point_indices_within_bounding_box`, `outlier_cloud.crop`, `place_bounding_box_on_target`, `np.array`, `open3d.geometry.OrientedBoundingBox` (+7 more)
- Raises: `InvalidAnalysisData`; `PointCloudTooSmallForClustering` (If insufficient points are found above the plane)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:357 (PointCloudClusterExtractor.compute)`

#### `PointCloudClusterExtractor.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L317-L468`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L317-L468) (152 LOC)

```python
@catch_and_raise_to_blackboard
def compute(self) -> Status
```

**Explanation:** Retrieves `CASViews.CLOUD`, `CASViews.COLOR_IMAGE`, `color_to_depth_ratio`, `pointcloud_camera_model`, and the first `Plane` annotation from the CAS (raising `PlaneModelMissing` if absent). Extracts above-plane points via `points_and_indices_from_plane`, clusters them via `cluster_points`, filters clusters smaller than `min_cluster_count`, creates `ObjectHypothesis` annotations with projected ROIs/masks via `generate_roi_with_mask_from_points`, returns `Status.FAILURE` if no valid clusters exist, and otherwise publishes concatenated tab20-colored 3D clouds, plane OBBs/normals, and a 2D blended mask/bbox visualization.

**Contract (Docstring):** Process point cloud to detect and annotate object clusters.

The method:

* Extracts points above detected plane
* Clusters points using DBSCAN
* Creates ObjectHypothesis annotations for each cluster
* Generates ROIs and masks for visualization
* Visualizes clusters with unique colors

**Returns:** `Status` — SUCCESS if clusters are found, FAILURE if no clusters or errors

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `logger.info`, `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `draw_bounding_boxes_from_object_hypotheses`, `len`, `cv2.addWeighted`, `np.stack`, `cv2.dilate`, `self.get_annotator_output_struct().set_geometries` (+15 more)
- Raises: `PlaneModelMissing` (If no plane model exists in CAS); `PointCloudCameraModelMissing` (If the CAS lacks the point cloud camera model); `PointCloudTooSmallForClustering` (If insufficient points are found above the plane)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_annotation_source.py:235 (test_renamed_point_cloud_cluster_extractor_names_its_class)`

### Class `PointCloudClusterExtractor.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L164-L196`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L164-L196) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for point cloud clustering.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PointCloudClusterExtractor.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L169-L193`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L169-L193) | **Class references:** 0 prod, 0 test

Parameters for configuring cluster extraction.

#### `PointCloudClusterExtractor.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L174-L193`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L174-L193) (20 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Configures clustering thresholds for `PointCloudClusterExtractor`: `dbscan_min_cluster_count = 90`, `min_cluster_count = 1000` (post-DBSCAN cluster filter), `min_on_plane_point_count = 90`, and `eps = 0.04` m.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.dbscan_min_cluster_count`, `self.eps`, `self.min_cluster_count`, `self.min_on_plane_point_count`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `NaivePointCloudClusterExtractor`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L471-L648`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L471-L648) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 5 test

Annotator for object detection. Simply takes an input cloud and clusters it.

> **Note:**
   Unlike PointCloudClusterExtractor, this does not require a plane model.

#### `NaivePointCloudClusterExtractor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L513-L524`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L513-L524) (12 LOC)

```python
def __init__(self, name: str='NaivePointCloudClusterExtractor', descriptor: NaivePointCloudClusterExtractor.Descriptor | None=None) -> None
```

**Explanation:** Initialize the naive cluster extractor.

**Parameters:**
- `name`: `str` = `'NaivePointCloudClusterExtractor'` — The name of this annotator instance
- `descriptor`: `NaivePointCloudClusterExtractor.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `NaivePointCloudClusterExtractor.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L527-L648`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L527-L648) (122 LOC)

```python
@catch_and_raise_to_blackboard
def compute(self) -> Status
```

**Explanation:** Runs plane-free DBSCAN clustering directly on `CASViews.CLOUD` (raising `EmptyPointCloud` if empty), filters clusters with fewer than `min_cluster_count` points, paints visualization copies from matplotlib's `tab20` colormap, and appends `ObjectHypothesis` annotations with projected ROIs and masks to the CAS. Publishes 3D cluster geometries and an alpha-blended 2D mask overlay with `ROI-<id>(<count>)` bounding boxes before returning `Status.SUCCESS`.

**Contract (Docstring):** Process point cloud to detect and annotate object clusters.

The method:

* Clusters points directly using DBSCAN
* Creates ObjectHypothesis annotations for each cluster
* Generates ROIs and masks for visualization
* Visualizes clusters with unique colors

**Returns:** `Status` — SUCCESS if clusters found, FAILURE if no clusters or errors

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `logger.info`, `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `draw_bounding_boxes_from_object_hypotheses`, `len`, `cv2.addWeighted`, `np.stack`, `cv2.dilate`, `self.get_annotator_output_struct().set_geometries` (+15 more)
- Raises: `EmptyPointCloud` (If the input cloud is empty); `PointCloudCameraModelMissing` (If the CAS lacks the point cloud camera model)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_annotation_source.py:208 (test_renamed_naive_point_cloud_cluster_extractor_names_its_class)`

### Class `NaivePointCloudClusterExtractor.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L479-L511`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L479-L511) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for naive point cloud clustering.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NaivePointCloudClusterExtractor.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L484-L508`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L484-L508) | **Class references:** 2 prod, 0 test

Parameters for configuring cluster extraction.

#### `NaivePointCloudClusterExtractor.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:L489-L508`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py#L489-L508) (20 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets DBSCAN and minimum-size parameters for `NaivePointCloudClusterExtractor`: `dbscan_min_cluster_count = 90`, `min_cluster_count = 1000`, `min_on_plane_point_count = 90`, and `eps = 0.04` m.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.dbscan_min_cluster_count`, `self.eps`, `self.min_cluster_count`, `self.min_on_plane_point_count`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
