[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.plane`

- **Source:** [`robokudo/src/robokudo/annotators/plane.py`](../../../../../../robokudo/src/robokudo/annotators/plane.py) (205 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 1 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PlaneAnnotator`, a threaded RANSAC plane segmentation annotator that fits the dominant supporting plane (`a*x + b*y + c*z + d = 0`) on `CASViews.CLOUD` via Open3D `segment_plane` (with optional deterministic seeding). Publishes a `Plane` annotation containing model coefficients and inlier indices along with optional plane-mesh visualization.

> **Module docstring:** Plane detection and visualization in point clouds.

This module provides an annotator for:

* Detecting dominant planes using RANSAC
* Creating plane model annotations
* Visualizing detected planes and inliers
* Supporting threaded execution

The plane detection uses:

* RANSAC for robust model fitting, seeded on request so that the same cloud gives the
  same plane every time
* Distance threshold for inlier selection
* Plane equation in ax + by + cz + d = 0 form

> **Note:**
   Plane visualization includes both inlier points and a mesh model.

## Contents

- **Top-Level Functions:** [`_deterministic_ransac`](#_deterministic_ransac)
- **Classes:** [`PlaneAnnotator`](#class-planeannotator) (2 methods), [`PlaneAnnotator.Descriptor`](#class-planeannotatordescriptor) (0 methods), [`PlaneAnnotator.Descriptor.Parameters`](#class-planeannotatordescriptorparameters) (1 methods)

## Top-Level Functions

### `_deterministic_ransac`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/plane.py:L43-L63`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L43-L63) (21 LOC)

```python
@contextmanager
def _deterministic_ransac(seed: int) -> Iterator[None]
```

**Explanation:** Make Open3D's RANSAC-based geometry fitting reproducible for one call.

Seeding Open3D's random generator is not enough on its own: Open3D
distributes RANSAC's iterations across threads, and the reduction that
picks the best-scoring candidate among several near-tied ones depends on
the order in which those threads finish, which OS scheduling makes
unpredictable. Restricting Open3D to a single thread for the call removes
that source of nondeterminism; the previous thread limit is restored
afterwards.

**Parameters:**
- `seed`: `int` — Seed for the random samples RANSAC draws.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `open3d.utility.set_max_threads`, `open3d.utility.get_max_threads`, `open3d.utility.random.seed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/plane.py:156 (PlaneAnnotator.compute)`

## Classes

### Class `PlaneAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/plane.py:L66-L205`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L66-L205) | **Bases:** `ThreadedAnnotator` | **Class references:** 32 prod, 17 test

Plane detector and visualizer for point clouds.

This annotator:

* Detects largest plane using RANSAC
* Creates plane model annotations
* Visualizes plane inliers and model
* Runs in a separate thread

> **Note:**
   Uses Open3D's plane segmentation with configurable parameters.

#### `PlaneAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/plane.py:L116-L127`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L116-L127) (12 LOC)

```python
def __init__(self, name: str='PlaneAnnotator', descriptor: PlaneAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the plane detector.

**Parameters:**
- `name`: `str` = `'PlaneAnnotator'` — Name of this annotator instance
- `descriptor`: `PlaneAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `PlaneAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/plane.py:L129-L205`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L129-L205) (77 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Loads `CASViews.CLOUD` and runs Open3D `cloud.segment_plane` with 3-point RANSAC using configured `distance_threshold`, `num_iterations`, and optional `_deterministic_ransac(random_seed)` context. Appends a `Plane` annotation (`model` and `inliers`) to `CAS.annotations`, extracts the inlier plane cloud, and when `visualize_plane_model` is enabled transforms a centered red 1x1x0.01 m plane box mesh via `get_transform_from_plane_equation` and publishes both geometries to the output struct.

**Contract (Docstring):** Detect and annotate dominant plane in point cloud.

The method:

* Loads point cloud from CAS
* Detects plane using RANSAC:
  * Distance threshold: 0.02
  * Sample size: 3 points
  * Iterations: 50
* Creates plane annotation with:
  * Model parameters (a, b, c, d)
  * Inlier point indices
* Visualizes results:
  * Inlier points in original cloud
  * Optional plane model mesh

**Returns:** `Status` — SUCCESS after processing

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `logger.info`, `default_timer`, `open3d.geometry.TriangleMesh.create_box`, `plane_model_mesh.translate`, `np.array`, `plane_model_mesh.paint_uniform_color`, `get_transform_from_plane_equation`, `plane_model_mesh.transform`, `visualized_geometries.append`, `self.get_annotator_output_struct().set_geometries` (+9 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_plane.py:92 (_detected_plane)`

### Class `PlaneAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/plane.py:L81-L114`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L81-L114) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for plane detection.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PlaneAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/plane.py:L86-L111`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L86-L111) | **Class references:** 1 prod, 0 test

Parameters for configuring plane detection.

#### `PlaneAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/plane.py:L91-L111`](../../../../../../robokudo/src/robokudo/annotators/plane.py#L91-L111) (21 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes RANSAC plane segmentation defaults for `PlaneAnnotator`: `visualize_plane_model = True`, `distance_threshold = 0.02` m, `num_iterations = 50`, and `random_seed = None` (allowing optional deterministic RANSAC runs when seeded).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.distance_threshold`, `self.num_iterations`, `self.random_seed`, `self.visualize_plane_model`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
