[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.cluster_position`

- **Source:** [`robokudo/src/robokudo/annotators/cluster_position.py`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py) (186 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Implements `ClusterPositionAnnotator`, which estimates 3D object centroids for `ObjectHypothesis` point clouds (either directly from `ObjectHypothesis.points` or from an attached `CloudAnnotation`). It appends `PositionAnnotation` objects to each non-empty hypothesis and visualizes spherical centroid markers over the scene cloud.

> **Module docstring:** 3D position estimation for object hypotheses.

This module provides an annotator for:

* Calculating 3D positions for object hypotheses
* Supporting different analysis scopes
* Computing centroids from point clouds
* Generating visualization markers

The module uses:

* Point cloud centroid computation
* Covariance analysis
* Open3D visualization tools
* Flexible annotation types

> **Note:**
   Can analyze either ObjectHypothesis or CloudAnnotation data.

## Contents

- **Classes:** [`ClusterPositionAnnotator`](#class-clusterpositionannotator) (4 methods), [`ClusterPositionAnnotator.Descriptor`](#class-clusterpositionannotatordescriptor) (0 methods), [`ClusterPositionAnnotator.Descriptor.Parameters`](#class-clusterpositionannotatordescriptorparameters) (1 methods)

## Classes

### Class `ClusterPositionAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L41-L186`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L41-L186) | **Bases:** `BaseAnnotator` | **Class references:** 2 prod, 2 test

3D position estimation for object hypotheses.

This annotator:

* Calculates 3D positions from point clouds
* Supports multiple analysis scopes
* Computes centroids
* Creates position annotations
* Generates visualization markers

> **Note:**
   Can process either ObjectHypothesis or CloudAnnotation data.

#### `ClusterPositionAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L78-L90`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L78-L90) (13 LOC)

```python
def __init__(self, name: str='ClusterPositionAnnotator', descriptor: ClusterPositionAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the position estimator.

**Parameters:**
- `name`: `str` = `'ClusterPositionAnnotator'` — Name of this annotator instance
- `descriptor`: `ClusterPositionAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ClusterPositionAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L92-L151`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L92-L151) (60 LOC)

```python
def update(self) -> Status
```

**Explanation:** Iterates over `ObjectHypothesis` annotations in the CAS, selecting either the first attached `CloudAnnotation.points` (when `analysis_scope == CloudAnnotation`, skipping with a warning if absent) or `object_hypothesis.points`. For every non-empty point cloud, computes `cluster_cloud.get_center()`, attaches a `PositionAnnotation` via `position_annotation_from_centroid`, generates a 3D centroid sphere marker, publishes geometries with `CASViews.CLOUD`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Annotate and visualize centroids of nonempty object point clouds.

**Returns:** `Status` — SUCCESS after processing.

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `visualization_geometries.extend`, `CAS.filter_by_type`, `len`, `logger.warning`, `cluster_cloud.has_points`, `cluster_cloud.get_center`, `self.position_annotation_from_centroid` (+5 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
- Test references: `test/robokudo_test/test_cluster_position.py:48 (test_position_requires_nonempty_cloud)`

#### `ClusterPositionAnnotator.position_annotation_from_centroid`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L153-L165`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L153-L165) (13 LOC)

```python
def position_annotation_from_centroid(self, *, centroid: list[float]) -> annotation.PositionAnnotation
```

**Explanation:** Create position annotation from centroid.

**Parameters:**
- `centroid`: `list[float]` — 3D centroid coordinates

**Returns:** `annotation.PositionAnnotation` — Position annotation with centroid as translation

**Implementation Details:**
- Key calls: `self.get_class_name`, `annotation.PositionAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_position.py:132 (ClusterPositionAnnotator.update)`

#### `ClusterPositionAnnotator.add_centroid_to_visualization`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L167-L186`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L167-L186) (20 LOC)

```python
def add_centroid_to_visualization(self, *, centroid: list[float], centroids_to_visualize: list[open3d.geometry.TriangleMesh]) -> None
```

**Explanation:** Add centroid visualization marker.

Creates a colored sphere at the centroid position.

**Parameters:**
- `centroid`: `list[float]` — 3D centroid coordinates
- `centroids_to_visualize`: `list[open3d.geometry.TriangleMesh]` — List to append visualization marker to

**Returns:** `None`

**Implementation Details:**
- Key calls: `centroids_to_visualize.append`, `centroid_sphere.translate`, `centroid_sphere.paint_uniform_color`, `open3d.geometry.TriangleMesh.create_sphere`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_position.py:135 (ClusterPositionAnnotator.update)`

### Class `ClusterPositionAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L57-L76`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L57-L76) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for position estimation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClusterPositionAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L62-L76`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L62-L76) | **Class references:** 0 prod, 0 test

Parameters for configuring position estimation.

#### `ClusterPositionAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/cluster_position.py:L67-L76`](../../../../../../robokudo/src/robokudo/annotators/cluster_position.py#L67-L76) (10 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes parameters for `ClusterPositionAnnotator`, setting `analysis_scope` to `scene.ObjectHypothesis` (also supporting `annotation.CloudAnnotation` mode to read attached cloud annotations) and `visualizer_point_radius` to `0.04` meters for centroid sphere visualization.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.analysis_scope`, `self.visualizer_point_radius`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
