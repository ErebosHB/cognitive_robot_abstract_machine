[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.cluster_pose_pca`

- **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_pca.py`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_pca.py) (158 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ClusterPosePCAAnnotator`, which computes 6D poses for `ObjectHypothesis` point clouds via principal component analysis (eigenvalue decomposition of the cluster covariance matrix). It aligns the Z-axis to the largest eigenvector, X-axis to the second largest, and derives a right-handed Y-axis before appending `PoseAnnotation` and visualizing Open3D frames and oriented bounding boxes.

> **Module docstring:** 3D pose estimation using principal component analysis.

This module provides an annotator for:

* Calculating 3D poses for object hypotheses
* Using PCA for orientation estimation
* Computing oriented bounding boxes
* Generating visualization markers

The module uses:

* Principal component analysis for axes
* Eigenvalue decomposition
* Coordinate frame alignment
* Open3D visualization tools

> **Note:**
   Requires at least 10 points per object hypothesis.

## Contents

- **Classes:** [`ClusterPosePCAAnnotator`](#class-clusterposepcaannotator) (2 methods)

## Classes

### Class `ClusterPosePCAAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/cluster_pose_pca.py:L43-L158`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_pca.py#L43-L158) | **Bases:** `BaseAnnotator` | **Class references:** 4 prod, 0 test

3D pose estimation using principal component analysis.

This annotator:

* Calculates 3D poses for object point clusters
* Uses PCA for orientation estimation
* Aligns coordinate frames with principal axes
* Creates pose annotations
* Generates visualization markers

> **Note:**
   Requires minimum 10 points per object hypothesis.

#### `ClusterPosePCAAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_pca.py:L59-L66`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_pca.py#L59-L66) (8 LOC)

```python
def __init__(self, name: str='ClusterPosePCAAnnotator') -> None
```

**Explanation:** Initialize the PCA pose estimator.

**Parameters:**
- `name`: `str` = `'ClusterPosePCAAnnotator'` — Name of this annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ClusterPosePCAAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_pose_pca.py:L68-L158`](../../../../../../robokudo/src/robokudo/annotators/cluster_pose_pca.py#L68-L158) (91 LOC)

```python
def update(self) -> Status
```

**Explanation:** Scans CAS annotations for `ObjectHypothesis` instances owning an Open3D `PointCloud` with more than 10 points and computes each cluster's mean centroid and 3x3 covariance matrix via `compute_mean_and_covariance()`. Performs `numpy.linalg.eig` decomposition to assign the principal eigenvector to Z, the second eigenvector to X, and `y = -np.cross(x, z)` for a right-handed basis; appends a quaternion `PoseAnnotation` to the hypothesis and publishes coordinate frames, Open3D OBBs, and `CASViews.CLOUD` to the annotator output struct.

**Contract (Docstring):** Process object hypotheses and estimate poses.

The method:

* Loads point cloud from CAS
* For each object hypothesis:
  * Computes centroid and covariance
  * Performs eigenvalue decomposition
  * Aligns coordinate frame with principal axes
  * Creates pose annotations
  * Creates visualization markers

**Returns:** `Status` — SUCCESS after processing

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `vis_geometries.extend`, `isinstance`, `len`, `cluster_cloud.compute_mean_and_covariance`, `numpy.linalg.eig`, `copy.deepcopy`, `eigenvalues_copy.argmax` (+14 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
