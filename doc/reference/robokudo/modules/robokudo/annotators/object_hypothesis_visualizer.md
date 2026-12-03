[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.object_hypothesis_visualizer`

- **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py) (257 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ObjectHypothesisVisualizer`, a comprehensive 2D and 3D debugging visualizer for `ObjectHypothesis` annotations. It draws labeled 2D bounding boxes (optionally filtered by active `CASViews.QUERY` object type), projects 3D bounding-box wireframes and semantic-knowledge mesh wireframes onto the color image, and publishes cluster point clouds, OBBs, coordinate frames, and posed meshes to the 3D visualizer.

> **Module docstring:** Object hypothesis visualization for RoboKudo.

This module provides an annotator for visualizing object hypotheses in both
2D (image overlays) and 3D (point clouds) representations.

## Contents

- **Classes:** [`ObjectHypothesisVisualizer`](#class-objecthypothesisvisualizer) (6 methods), [`ObjectHypothesisVisualizer.Descriptor`](#class-objecthypothesisvisualizerdescriptor) (0 methods), [`ObjectHypothesisVisualizer.Descriptor.Parameters`](#class-objecthypothesisvisualizerdescriptorparameters) (1 methods)

## Classes

### Class `ObjectHypothesisVisualizer`

**Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L49-L257`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L49-L257) | **Bases:** `BaseAnnotator` | **Class references:** 11 prod, 0 test

Annotator for visualizing object hypotheses in the CAS.

This annotator creates visualizations of detected objects by:

* Drawing bounding boxes and labels on the color image
* Displaying associated point clouds in 3D
* Optionally filtering objects based on query type

#### `ObjectHypothesisVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L75-L87`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L75-L87) (13 LOC)

```python
def __init__(self, name: str='ObjectHypothesisVisualizer', descriptor: ObjectHypothesisVisualizer.Descriptor | None=None) -> None
```

**Explanation:** Initialize the object hypothesis visualizer.

**Parameters:**
- `name`: `str` = `'ObjectHypothesisVisualizer'` — Name of the annotator instance
- `descriptor`: `ObjectHypothesisVisualizer.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._mesh_cache`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ObjectHypothesisVisualizer._iter_mesh_visuals`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L89-L91`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L89-L91) (3 LOC)

```python
def _iter_mesh_visuals(self, *, body: Body) -> list[Mesh]
```

**Explanation:** Return mesh-based visual shapes for a body.

**Parameters:**
- `body`: `Body`

**Returns:** `list[Mesh]` — Returns `[shape for shape in body.visual if isinstance(shape, Mesh)]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:239 (ObjectHypothesisVisualizer.update)`

#### `ObjectHypothesisVisualizer._mesh_cache_key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L93-L102`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L93-L102) (10 LOC)

```python
def _mesh_cache_key(self, *, shape: Mesh) -> tuple[object, ...]
```

**Explanation:** Create a stable cache key for mesh conversion results.

**Parameters:**
- `shape`: `Mesh`

**Returns:** `tuple[object, ...]`

**Implementation Details:**
- Key calls: `id`, `str`, `Path(filename).resolve`, `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:107 (ObjectHypothesisVisualizer._mesh_shape_to_o3d)`

#### `ObjectHypothesisVisualizer._mesh_shape_to_o3d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L104-L112`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L104-L112) (9 LOC)

```python
def _mesh_shape_to_o3d(self, *, shape: Mesh) -> o3d.geometry.TriangleMesh
```

**Explanation:** Convert a mesh shape to Open3D, cache the result, and apply its local origin.

**Parameters:**
- `shape`: `Mesh`

**Returns:** `o3d.geometry.TriangleMesh` — Returns `mesh_instance`.

**Implementation Details:**
- Key calls: `mesh_instance.transform`, `shape.origin.to_np`, `copy.deepcopy`, `trimesh_to_o3d_mesh`, `self._mesh_cache_key`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:240 (ObjectHypothesisVisualizer.update)`

#### `ObjectHypothesisVisualizer.draw_text_middle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L114-L141`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L114-L141) (28 LOC)

```python
def draw_text_middle(self, *, image: npt.NDArray[np.uint8], text: str, color: tuple[int, int, int]=(0, 0, 255), font: int=cv2.FONT_HERSHEY_SIMPLEX, font_scale: float=1.0, thickness: int=2) -> None
```

**Explanation:** Measures the pixel bounding box of `text` via `cv2.getTextSize`, computes centered `(text_x, text_y)` coordinates in `image`, and draws the message in-place with `cv2.putText` (used to display `"No Object Hypotheses"` when the CAS has none).

**Contract (Docstring):** Draw text in the middle of an image.

**Parameters:**
- `image`: `npt.NDArray[np.uint8]` — Image to draw on
- `text`: `str` — Text to draw
- `color`: `tuple[int, int, int]` = `(0, 0, 255)` — BGR color tuple
- `font`: `int` = `cv2.FONT_HERSHEY_SIMPLEX` — OpenCV font type
- `font_scale`: `float` = `1.0` — Font scale factor
- `thickness`: `int` = `2` — Line thickness

**Returns:** `None`

**Implementation Details:**
- Key calls: `cv2.putText`, `cv2.getTextSize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:169 (ObjectHypothesisVisualizer.update)`

#### `ObjectHypothesisVisualizer.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L144-L257`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L144-L257) (114 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Copies `CASViews.COLOR_IMAGE`, filters `ObjectHypothesis` annotations, and draws 2D bounding boxes labeled with the highest-confidence `Classification` (or `ROI-<id>`)—filtering by `CASViews.QUERY.obj.type` when `query_aware` is active—or draws centered fallback text if none exist. Collects each hypothesis's point cloud, converts `BoundingBox3DAnnotation` items to Open3D OBBs with 2D wireframe projections, creates 0.2 m coordinate frames for `PoseAnnotation` entries, transforms and projects any visual meshes from `object_hypothesis.object_knowledge`, optionally appends `CASViews.CLOUD`, and publishes image and geometries to the output struct.

**Contract (Docstring):** Update the visualization with current object hypotheses.

Creates visualizations containing:

* Color image with bounding boxes and labels for each object
* 3D point clouds, pose and bounding box annotations for each object
* Optional filtering based on query type if query_aware is True

**Returns:** `Status` — SUCCESS after creating visualizations

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `visualized_geometries.append`, `self.get_cas().get`, `self.get_cas`, `self.get_cas().filter_by_type`, `get_o3d_obb_from_bounding_box_annotation`, `draw_bounding_box_wireframe` (+15 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `ObjectHypothesisVisualizer.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L59-L73`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L59-L73) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for object hypothesis visualization.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectHypothesisVisualizer.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L62-L70`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L62-L70) | **Class references:** 1 prod, 0 test

Parameters for configuring visualization behavior.

#### `ObjectHypothesisVisualizer.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:L65-L70`](../../../../../../robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py#L65-L70) (6 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes display options for `ObjectHypothesisVisualizer`, setting `query_aware = True` (filtering 2D boxes to hypotheses whose `Classification.classname` matches `query.obj.type`) and `visualize_full_cloud = False` (controlling whether `CASViews.CLOUD` is included alongside individual object clouds).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.query_aware`, `self.visualize_full_cloud`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
