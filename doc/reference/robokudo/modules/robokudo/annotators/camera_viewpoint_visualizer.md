[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.camera_viewpoint_visualizer`

- **Source:** [`robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py`](../../../../../../robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py) (74 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CameraViewpointVisualizer`, a lightweight 3D diagnostic annotator that resolves the world-to-camera transform from the CAS and renders a 0.2 m Open3D coordinate frame representing the world origin alongside `CASViews.CLOUD`.

> **Module docstring:** Camera viewpoint visualization for RoboKudo.

This module provides an annotator for visualizing camera viewpoints and reference frames
in 3D space using Open3D.

## Contents

- **Classes:** [`CameraViewpointVisualizer`](#class-cameraviewpointvisualizer) (2 methods)

## Classes

### Class `CameraViewpointVisualizer`

**Source:** [`robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:L19-L74`](../../../../../../robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py#L19-L74) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for visualizing camera viewpoints and reference frames.

This annotator displays the reference frame set in the viewpoint (e.g., /map frame)
along with the point cloud data. It creates a 3D visualization showing the
coordinate frame and the point cloud in the same space.

The annotator will fail if the required viewpoint transform cannot be found in the
CAS.

#### `CameraViewpointVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:L31-L38`](../../../../../../robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py#L31-L38) (8 LOC)

```python
def __init__(self, name: str='CameraViewpointVisualizer') -> None
```

**Explanation:** Initialize the camera viewpoint visualizer.

**Parameters:**
- `name`: `str` = `'CameraViewpointVisualizer'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `CameraViewpointVisualizer.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py:L40-L74`](../../../../../../robokudo/src/robokudo/annotators/camera_viewpoint_visualizer.py#L40-L74) (35 LOC)

```python
def update(self) -> Status
```

**Explanation:** Resolves the 4x4 world-to-camera transformation matrix from the CAS via `get_world_to_camera_transform_matrix`; if the viewpoint key is missing (`KeyError`), logs a warning and returns `Status.FAILURE`. Otherwise retrieves `CASViews.CLOUD`, transforms a 0.2 m Open3D coordinate frame mesh into camera coordinates, and publishes both geometries to the annotator output struct before returning `Status.SUCCESS`.

**Contract (Docstring):** Update the visualization with the current viewpoint and point cloud data.

Creates a visualization containing:

* A coordinate frame representing the world reference frame
* The current point cloud data

**Returns:** `Status` — SUCCESS if visualization was created, FAILURE if camera to world transform not found

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `world_frame.transform`, `o3d.geometry.TriangleMesh.create_coordinate_frame`, `self.get_cas().get`, `self.get_cas`, `robokudo.utils.annotator_helper.get_world_to_camera_transform_matrix`, `logger.warning`
- Raises: `AssertionError` (If viewpoint transform is of a wrong type)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
