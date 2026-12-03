[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.size_bb`

- **Source:** [`robokudo/src/robokudo/annotators/size_bb.py`](../../../../../../robokudo/src/robokudo/annotators/size_bb.py) (204 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SizeBBAnnotator`, which estimates 3D bounding-box extents (`BoundingBox3D`) for `ObjectHypothesis` point clouds by projecting clusters onto the world XY plane, fitting a minimum-area rectangle (`cv2.minAreaRect`), transforming the oriented bounding box back to camera coordinates, and annotating `(x, y, z)` dimensions on both the hypothesis and visualization image.

> **Module docstring:** Size estimation of object hypotheses from 3D oriented bounding boxes.

## Contents

- **Classes:** [`SizeBBAnnotator`](#class-sizebbannotator) (2 methods)

## Classes

### Class `SizeBBAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/size_bb.py:L48-L204`](../../../../../../robokudo/src/robokudo/annotators/size_bb.py#L48-L204) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

A class to analyze 3D point clouds and compute oriented bounding box sizes.

This annotator processes object hypotheses by computing their oriented 3D bounding
boxes and storing size information as annotations. It performs coordinate
transformations and uses minimum area rectangles to determine object dimensions.

#### `SizeBBAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/size_bb.py:L57-L64`](../../../../../../robokudo/src/robokudo/annotators/size_bb.py#L57-L64) (8 LOC)

```python
def __init__(self, name: str='SizeBBAnnotator') -> None
```

**Explanation:** Default construction.

Minimal one-time init!

**Parameters:**
- `name`: `str` = `'SizeBBAnnotator'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `SizeBBAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/size_bb.py:L66-L204`](../../../../../../robokudo/src/robokudo/annotators/size_bb.py#L66-L204) (139 LOC)

```python
def update(self) -> Status
```

**Explanation:** Iterates over `ObjectHypothesis` clouds with more than 10 points, transforms copies to world coordinates (returning `Status.FAILURE` if the camera viewpoint is absent), fits a 2D `cv2.minAreaRect` on world XY coordinates (scaled to millimeters), and transforms the resulting world-Z-aligned OBB back to camera coordinates. Computes axis extents from `get_max_bound() - get_min_bound()`, appends a `BoundingBox3D` annotation, draws `(x, y, z)` dimensions over each 2D ROI, and publishes OBBs, clouds, and the annotated color image.

**Contract (Docstring):** Process object hypotheses to compute and annotate their 3D bounding box sizes.

For each object hypothesis with sufficient points:

* Transforms point cloud to world coordinates
* Projects points to 2D and finds minimum area rectangle
* Computes 3D oriented bounding box
* Annotates size information
* Updates visualization

**Returns:** `Status` — SUCCESS if processing completed, FAILURE if camera viewpoint not found

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `default_timer`, `isinstance`, `len`, `copy.deepcopy`, `transform_cloud_from_camera_to_world`, `self.get_cas`, `logger.warning` (+15 more)
- Raises: `Exception` (If camera viewpoint transform cannot be found in CAS)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
