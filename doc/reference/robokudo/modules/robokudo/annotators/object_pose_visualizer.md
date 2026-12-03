[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.object_pose_visualizer`

- **Source:** [`robokudo/src/robokudo/annotators/object_pose_visualizer.py`](../../../../../../robokudo/src/robokudo/annotators/object_pose_visualizer.py) (97 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ObjectPoseVisualizer`, a focused visualization annotator that iterates over `PoseAnnotation` entries on all `ObjectHypothesis` annotations and renders 0.2 m Open3D coordinate frames alongside the full scene point cloud and raw color image.

> **Module docstring:** Object pose visualization for RoboKudo.

This module provides an annotator for visualizing the poses of detected objects in both
2D (image overlays) and 3D (coordinate frames) representations.

## Contents

- **Classes:** [`ObjectPoseVisualizer`](#class-objectposevisualizer) (2 methods)

## Classes

### Class `ObjectPoseVisualizer`

**Source:** [`robokudo/src/robokudo/annotators/object_pose_visualizer.py:L25-L97`](../../../../../../robokudo/src/robokudo/annotators/object_pose_visualizer.py#L25-L97) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for visualizing object poses in the CAS.

This annotator creates visualizations of object poses by:

* Drawing pose information on the color image
* Creating 3D coordinate frames at each object's pose
* Displaying the coordinate frames alongside the point cloud

#### `ObjectPoseVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/object_pose_visualizer.py:L36-L43`](../../../../../../robokudo/src/robokudo/annotators/object_pose_visualizer.py#L36-L43) (8 LOC)

```python
def __init__(self, name: str='ObjectPoseVisualizer')
```

**Explanation:** Initialize the object pose visualizer.

**Parameters:**
- `name`: `str` = `'ObjectPoseVisualizer'` — Name of the annotator instance

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ObjectPoseVisualizer.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/object_pose_visualizer.py:L46-L97`](../../../../../../robokudo/src/robokudo/annotators/object_pose_visualizer.py#L46-L97) (52 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Retrieves a copy of `CASViews.COLOR_IMAGE`, `CASViews.CLOUD`, and all `ObjectHypothesis` annotations from the CAS. For every `PoseAnnotation` attached to each hypothesis, builds a 0.2 m Open3D coordinate frame transformed by its quaternion and translation (`get_transform_matrix_from_q`) and publishes all named `Pose-Obj-<id>` frames alongside the scene cloud and color image.

**Contract (Docstring):** Update the visualization with current object poses.

Creates visualizations containing:

* Color image with pose information
* 3D coordinate frames for each object's pose
* Point cloud data

**Returns:** `Status` — SUCCESS after creating visualizations

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `vis_geometries.extend`, `self.get_annotator_output_struct().set_image`, `isinstance`, `o3d.geometry.TriangleMesh.create_coordinate_frame`, `get_transform_matrix_from_q`, `np.asarray`, `cluster_frame.transform` (+5 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
