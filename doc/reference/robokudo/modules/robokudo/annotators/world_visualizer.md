[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.world_visualizer`

- **Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py) (136 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WorldVisualizer`, a threaded 3D visualization annotator that renders camera-frame oriented bounding boxes for `PredefinedObject` bodies and `Region` entities currently present in `self.world` alongside `CASViews.CLOUD` and the transformed world origin coordinate frame.

> **Module docstring:** World visualization for RoboKudo.

This annotator visualizes predefined objects and regions from a world descriptor.

## Contents

- **Classes:** [`WorldVisualizer`](#class-worldvisualizer) (3 methods), [`WorldVisualizer.Descriptor`](#class-worldvisualizerdescriptor) (0 methods), [`WorldVisualizer.Descriptor.Parameters`](#class-worldvisualizerdescriptorparameters) (1 methods)

## Classes

### Class `WorldVisualizer`

**Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L28-L136`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L28-L136) | **Bases:** `robokudo.annotators.core.ThreadedAnnotator` | **Class references:** 2 prod, 0 test

Visualize predefined objects and regions from the shared world.

#### `WorldVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L41-L46`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L41-L46) (6 LOC)

```python
def __init__(self, name: str='WorldVisualizer', descriptor: WorldVisualizer.Descriptor | None=None) -> None
```

**Explanation (Inherited from `robokudo.annotators.core.ThreadedAnnotator.__init__`):** Initialize the ThreadedAnnotator.

Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` = `'WorldVisualizer'` — Name of the annotator instance
- `descriptor`: `WorldVisualizer.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `WorldVisualizer._body_size`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L49-L65`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L49-L65) (17 LOC)

```python
@staticmethod
def _body_size(*, body: Body) -> np.ndarray | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body`

**Returns:** `np.ndarray | None` — The extent of the bounding box around the collision shapes of *body*, or around its visual shapes if it has no collision shapes, or `None` if it has neither.

**Implementation Details:**
- Key calls: `np.array`, `shape_collection.as_bounding_box_collection_in_frame(body).bounding_box`, `shape_collection.as_bounding_box_collection_in_frame`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_visualizer.py:100 (WorldVisualizer.compute)`

#### `WorldVisualizer.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L68-L136`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L68-L136) (69 LOC)

```python
@robokudo.utils.error_handling.catch_and_raise_to_blackboard
def compute(self) -> py_trees.common.Status
```

**Explanation:** Retrieves `CASViews.CLOUD` and `world_to_camera_transform` (returning `Status.FAILURE` on missing viewpoint), then constructs camera-frame Open3D `OrientedBoundingBox` wireframes for every `PredefinedObject` body (if `visualize_objects` is enabled) and every `Region` entity (if `visualize_regions` is enabled) in `self.world`. Publishes those boxes together with the scene cloud and a 0.2 m world-origin coordinate frame.

**Contract (Docstring):** Visualize the bounding boxes of the world's bodies together with the point
cloud.

Overrides `ThreadedAnnotator.compute`.

**Returns:** `py_trees.common.Status`

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `visualized_geometries.append`, `world_frame.transform`, `open3d.geometry.TriangleMesh.create_coordinate_frame`, `self.world.get_kinematic_structure_entity_by_type`, `region_obb_in_camera_coordinates`, `str`, `self.world.get_semantic_annotations_by_type` (+7 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`

### Class `WorldVisualizer.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L33-L39`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L33-L39) | **Bases:** `robokudo.annotators.core.BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldVisualizer.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L34-L37`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L34-L37) | **Class references:** 1 prod, 0 test

#### `WorldVisualizer.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/world_visualizer.py:L35-L37`](../../../../../../robokudo/src/robokudo/annotators/world_visualizer.py#L35-L37) (3 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes toggle flags for `WorldVisualizer`, enabling both `visualize_objects = True` (`PredefinedObject` bodies) and `visualize_regions = True` (`Region` entities) by default.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.visualize_objects`, `self.visualize_regions`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
