[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.cluster_pose_bb`

- **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py) (304 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ClusterPoseBBAnnotator`, which estimates 6D object poses and 3D oriented bounding boxes for `ObjectHypothesis` point clouds by projecting them onto the world XY plane and fitting a minimum-area 2D rectangle (`cv2.minAreaRect`). It transforms the resulting box back to camera coordinates, optionally reorients axes by descending box extent, and emits both `PoseAnnotation` and `BoundingBox3DAnnotation` records.

> **Module docstring:** 3D pose estimation using oriented bounding boxes.

This module provides an annotator for:

* Calculating 3D poses for object hypotheses
* Using z-axis aligned oriented bounding boxes
* Supporting world frame alignment
* Generating visualization markers

The module uses:

* 2D projection for rotation estimation
* Minimum area rectangles for orientation
* Coordinate frame transformations
* Open3D visualization tools

> **Note:**
   By default, z-axis is aligned with world frame up direction.

## Contents

- **Classes:** [`ClusterPoseBBAnnotator`](#class-clusterposebbannotator) (3 methods), [`ClusterPoseBBAnnotator.Descriptor`](#class-clusterposebbannotatordescriptor) (0 methods), [`ClusterPoseBBAnnotator.Descriptor.Parameters`](#class-clusterposebbannotatordescriptorparameters) (1 methods)

## Classes

### Class `ClusterPoseBBAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L54-L304`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L54-L304) | **Bases:** `BaseAnnotator` | **Class references:** 14 prod, 4 test

3D pose estimation using oriented bounding boxes.

This annotator:

* Calculates 3D poses for object point clusters
* Uses z-axis aligned oriented bounding boxes
* Projects points to 2D for rotation estimation
* Creates pose and bounding box annotations
* Supports axis alignment by box extents

> **Note:**
   Default behavior aligns z-axis with world frame up direction.

#### `ClusterPoseBBAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L91-L102`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L91-L102) (12 LOC)

```python
def __init__(self, name: str='ClusterPoseBBAnnotator', descriptor: ClusterPoseBBAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the pose estimator.

**Parameters:**
- `name`: `str` = `'ClusterPoseBBAnnotator'` — Name of this annotator instance
- `descriptor`: `ClusterPoseBBAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ClusterPoseBBAnnotator.adjust_bb_orientation_by_bb_size`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L104-L138`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L104-L138) (35 LOC)

```python
def adjust_bb_orientation_by_bb_size(self, *, pose_orientation: npt.NDArray, bounding_box_extents: list) -> tuple[npt.NDArray, list]
```

**Explanation:** Reorders a bounding box's 3x3 orientation matrix and extent dimensions `[x, y, z]` so that X corresponds to the largest extent, Y to the second largest, and Z to the smallest. Computes descending sort indices over `bounding_box_extents`, permutes the extents list accordingly, and delegates to `construct_rotation_matrix` to build a properly oriented right-handed rotation matrix.

**Contract (Docstring):** Align bounding box axes with extent dimensions.

Reorients the bounding box so that:

* X-axis aligns with longest dimension
* Y-axis aligns with second longest
* Z-axis aligns with shortest dimension

**Parameters:**
- `pose_orientation`: `npt.NDArray` — Current orientation as 3x3 rotation matrix
- `bounding_box_extents`: `list` — Current box dimensions [x,y,z]

**Returns:** `tuple[npt.NDArray, list]` — Tuple of (aligned orientation matrix, reordered extents)

**Implementation Details:**
- Key calls: `construct_rotation_matrix`, `sorted`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_pose_bb.py:242 (ClusterPoseBBAnnotator.update)`

#### `ClusterPoseBBAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L140-L304`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L140-L304) (165 LOC)

```python
def update(self) -> Status
```

**Explanation:** Iterates over `ObjectHypothesis` clusters with more than 10 points, deep-copies each point cloud, and transforms it into world coordinates (returning `Status.FAILURE` if camera-to-world transform lookup fails). Projects XY points (scaled to millimeters) into `cv2.minAreaRect` to extract a world-Z-aligned yaw and 2D footprint, combines them with world Z bounds to form a 3D box, transforms the pose back into camera coordinates, optionally aligns axes by descending extent via `adjust_bb_orientation_by_bb_size`, appends `PoseAnnotation` and `BoundingBox3DAnnotation` to the hypothesis, and publishes coordinate frames, OBBs, and the scene cloud for visualization.

**Contract (Docstring):** Process object hypotheses and estimate poses.

The method:

* Loads point cloud from CAS
* For each object hypothesis:
  * Transforms points to world frame
  * Projects to 2D for orientation estimation
  * Calculates minimum area rectangle
  * Creates oriented bounding box
  * Generates pose and box annotations
  * Creates visualization markers

**Returns:** `Status` — SUCCESS after processing, FAILURE if transform not found

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `vis_geometries.extend`, `len`, `copy.deepcopy`, `transform_cloud_from_camera_to_world`, `self.get_cas`, `logger.warning`, `numpy.asarray(cluster_cloud_in_world.points).min` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `ClusterPoseBBAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L69-L89`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L69-L89) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for pose estimation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClusterPoseBBAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L72-L86`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L72-L86) | **Class references:** 1 prod, 0 test

Parameters for configuring pose estimation.

#### `ClusterPoseBBAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_bb.py:L75-L86`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_bb.py#L75-L86) (12 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets configuration defaults for `ClusterPoseBBAnnotator`: `align_x_axis_by_max_bbox_extent = False` (keeping the Z-axis aligned upward with world Z by default instead of reorienting X along the longest box edge) and `bounding_box_visualization_color = (0, 0, 0)` for Open3D bounding-box wireframes.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.align_x_axis_by_max_bbox_extent`, `self.bounding_box_visualization_color`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
