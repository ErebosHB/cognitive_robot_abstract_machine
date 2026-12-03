[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.icp_pose_refinement`

- **Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py) (321 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ICPPoseRefinementAnnotator`, a threaded Open3D point-to-point ICP refinement annotator that loads reference `.ply` object models from a local or ROS-package directory and refines existing `PoseAnnotation` estimates on `ObjectHypothesis` clusters. It evaluates both the initial pose and an upside-down (180-degree X-rotated) pose variant, retaining the lower-RMSE fit.

> **Module docstring:** Pose refinement using iterative closest point (ICP).

This module provides an annotator for:

* Refining object pose estimates using ICP
* Matching against reference point cloud models
* Supporting multiple initial pose variants
* Evaluating registration quality

The module uses:

* Open3D ICP implementation
* Point-to-point registration
* Multiple pose hypotheses
* PLY model loading
* Visualization tools

> **Warning:**
   Currently limited to refining against a single pre-loaded model.

## Contents

- **Classes:** [`ICPPoseRefinementAnnotator`](#class-icpposerefinementannotator) (3 methods), [`ICPPoseRefinementAnnotator.Descriptor`](#class-icpposerefinementannotatordescriptor) (0 methods), [`ICPPoseRefinementAnnotator.Descriptor.Parameters`](#class-icpposerefinementannotatordescriptorparameters) (1 methods)

## Classes

### Class `ICPPoseRefinementAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L49-L321`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L49-L321) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 0 test

Pose refinement using iterative closest point (ICP).

This annotator:

* Refines object pose estimates using ICP
* Matches against reference point cloud models
* Evaluates multiple initial pose variants
* Selects best registration result
* Creates refined pose annotations

> **Note:**
   Point cloud models can be generated from meshes using CloudCompare's
   "Sample points on a mesh" feature.

> **Warning:**
   Currently limited to refining against a single pre-loaded model.

#### `ICPPoseRefinementAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L84-L108`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L84-L108) (25 LOC)

```python
def __init__(self, name: str='ICPPoseRefinementAnnotator', descriptor: ICPPoseRefinementAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Calls `ThreadedAnnotator.__init__`, initializes `self.class_name_to_ply_model`, and attempts to resolve and load the hardcoded `"JeroenCup"` `.ply` point cloud via `get_model_path` and `o3d.io.read_point_cloud`. If the model file cannot be found, logs an error and sets `self.annotator_deactivated = True` so later ticks pass through without crashing the pipeline.

**Contract (Docstring):** Initialize the ICP pose refiner.

**Parameters:**
- `name`: `str` = `'ICPPoseRefinementAnnotator'` — Name of this annotator instance
- `descriptor`: `ICPPoseRefinementAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.annotator_deactivated`, `self.class_name_to_ply_model`
- Key calls: `ply_path.exists`, `logger.error`, `o3d.io.read_point_cloud`, `str`, `self.get_model_path`, `dict`, `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ICPPoseRefinementAnnotator.get_model_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L111-L150`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L111-L150) (40 LOC)

```python
def get_model_path(self, *, class_name: str='') -> Path | None
```

**Explanation:** Resolves the filesystem `Path` to `<class_name>.ply` either inside a ROS package via `FileLoader.get_path_to_file_in_ros_package` (when `ros_pkg_path` is configured, asserting `data_path` is also set) or directly from `data_path` after verifying the directory exists. Returns `None` on invalid configuration or missing directory and logs an error if the target `.ply` file does not exist.

**Contract (Docstring):** Get path to PLY model file.

Resolves model path using:

* ROS package path if provided
* Direct data path otherwise

**Parameters:**
- `class_name`: `str` = `''` — Name of object class to load model for

**Returns:** `Path | None` — Path to PLY file or None if not found

**Implementation Details:**
- Key calls: `ply_path.exists`, `logger.error`, `data_folder_path.joinpath`, `FileLoader.get_path_to_file_in_ros_package`, `Path`, `data_folder_path.exists`, `data_folder_path.is_dir`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/icp_pose_refinement.py:101 (ICPPoseRefinementAnnotator.__init__)`

#### `ICPPoseRefinementAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L152-L321`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L152-L321) (170 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Returns `Status.SUCCESS` immediately with a warning if deactivated; otherwise iterates through every `ObjectHypothesis` with a non-empty Open3D `PointCloud` and every attached `PoseAnnotation`. For each initial pose, builds two variants (the original pose and a 180-degree X-axis upside-down flip), registers the reference `"JeroenCup"` model to `cluster_cloud` via Open3D point-to-point ICP (2 cm threshold, up to 100 iterations), picks a variant only if its `inlier_rmse` beats the current best by at least 10%, composes the refined 4x4 transform, appends a new `PoseAnnotation`, and publishes initial (red) and refined (green) model clouds alongside `CASViews.CLOUD`.

**Contract (Docstring):** Process object hypotheses and refine poses.

The method:

* Loads point cloud and object hypotheses
* For each hypothesis with pose:
  * Creates initial pose variants
  * Performs ICP registration for each variant
  * Selects best registration result
  * Creates refined pose annotation
  * Generates visualization markers

**Returns:** `Status` — SUCCESS after processing, even if annotator deactivated

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `vis_geometries.extend`, `isinstance`, `len`, `get_transform_matrix_from_q`, `np.asarray`, `get_transform_matrix_for_rotation_around_axis`, `initial_pose_variants.append` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`

### Class `ICPPoseRefinementAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L68-L82`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L68-L82) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for ICP refinement.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ICPPoseRefinementAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L71-L79`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L71-L79) | **Class references:** 1 prod, 0 test

Parameters for configuring model loading.

#### `ICPPoseRefinementAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/icp_pose_refinement.py:L74-L79`](../../../../../../robokudo/src/robokudo/annotators/icp_pose_refinement.py#L74-L79) (6 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes model-lookup parameters for `ICPPoseRefinementAnnotator`, setting `ros_pkg_path` and `data_path` to `None`. Callers configure either a standalone `data_path` or a ROS package name paired with a relative `data_path` containing `.ply` reference point clouds.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.data_path`, `self.ros_pkg_path`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
