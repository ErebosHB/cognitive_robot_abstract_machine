[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.outlier_removal_objecthypothesis`

- **Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py) (240 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `OutlierRemovalOnObjectHypothesisAnnotator`, a point-cloud denoising annotator that applies Open3D statistical outlier removal followed by DBSCAN clustering to every `ObjectHypothesis.points` cloud and retains only the largest spatial cluster. Supports skipping specific object classes via `skip_removal_on_classes`.

> **Module docstring:** Statistical outlier removal and clustering for object hypotheses.

This module implements statistical outlier removal based on standard deviation and
number of neighbors in point clouds, followed by clustering to refine object hypotheses.
The implementation works in-place to minimize memory usage.

Key features:

* Statistical outlier removal using point neighborhoods
* DBSCAN clustering for object refinement
* In-place point cloud modification
* Configurable parameters per object class
* Visualization of processed clusters

Authors:
* Sorin Arion
* Naser Azizi

## Contents

- **Classes:** [`OutlierRemovalOnObjectHypothesisAnnotator`](#class-outlierremovalonobjecthypothesisannotator) (4 methods), [`OutlierRemovalOnObjectHypothesisAnnotator.Descriptor`](#class-outlierremovalonobjecthypothesisannotatordescriptor) (0 methods), [`OutlierRemovalOnObjectHypothesisAnnotator.Descriptor.Parameters`](#class-outlierremovalonobjecthypothesisannotatordescriptorparameters) (1 methods)

## Classes

### Class `OutlierRemovalOnObjectHypothesisAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L59-L240`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L59-L240) | **Bases:** `BaseAnnotator` | **Class references:** 4 prod, 0 test

Annotator for statistical outlier removal and clustering refinement.

This annotator processes object hypotheses by:

* Removing statistical outliers from point clouds
* Clustering remaining points using DBSCAN
* Selecting largest cluster as refined object
* Updating object hypothesis point clouds in-place
* Providing visualization of processed clusters

The processing can be selectively disabled for specific object classes.

#### `OutlierRemovalOnObjectHypothesisAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L102-L122`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L102-L122) (21 LOC)

```python
def __init__(self, name: str='OutlierRemovalOnObjectHypothesis', descriptor: OutlierRemovalOnObjectHypothesisAnnotator.Descriptor | None=None)
```

**Explanation:** Initialize the outlier removal annotator.

**Parameters:**
- `name`: `str` = `'OutlierRemovalOnObjectHypothesis'` — Name of this annotator instance
- `descriptor`: `OutlierRemovalOnObjectHypothesisAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.node`
- Key calls: `logger.info`, `self.node.add_on_set_parameters_callback`, `vars(self.descriptor.parameters).items`, `vars`, `self.node.declare_parameter`, `ROSNodeRegistry().get`, `ROSNodeRegistry`, `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `OutlierRemovalOnObjectHypothesisAnnotator.parameters_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L125-L137`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L125-L137) (13 LOC)

```python
@called_positionally
def parameters_callback(self, params: list[Parameter]) -> SetParametersResult
```

**Explanation:** Copy every ROS parameter that names a descriptor parameter into the descriptor.

**Parameters:**
- `params`: `list[Parameter]` — The ROS parameters that were set

**Returns:** `SetParametersResult` — A successful result

**Implementation Details:**
- Key calls: `SetParametersResult`, `logger.info`, `str`, `hasattr`, `setattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:120 (OutlierRemovalOnObjectHypothesisAnnotator.__init__)`

#### `OutlierRemovalOnObjectHypothesisAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L140-L157`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L140-L157) (18 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Process object hypotheses to remove outliers and refine clusters.

**Returns:** `Status` — SUCCESS if processing completed, raises Exception if no clusters found

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `logger.warning`, `Exception`, `self.cluster_statistical_outlierremoval_pcd`
- Raises: `Exception` (If no clusters are found after processing)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `OutlierRemovalOnObjectHypothesisAnnotator.cluster_statistical_outlierremoval_pcd`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L159-L240`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L159-L240) (82 LOC)

```python
def cluster_statistical_outlierremoval_pcd(self) -> bool
```

**Explanation:** Iterates over all `ObjectHypothesis` annotations in the CAS (skipping those without points or classified in `skip_removal_on_classes`), removes statistical outliers via `remove_statistical_outlier`, runs `cluster_dbscan`, and retains only the largest cluster by point count as the hypothesis's new `points` cloud. Returns `False` if no hypothesis could be optimized (or skipped as configured); otherwise publishes the color image and cleaned clouds to the output struct and returns `True`.

**Contract (Docstring):** Perform outlier removal and clustering on each object hypothesis.

**Returns:** `bool` — True, if at least one of the object hypotheses could be optimized. False otherwise.

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `self.get_cas().get`, `self.get_cas`, `len`, `CAS.filter_by_type`, `pcd.remove_statistical_outlier`, `pcd.select_by_index`, `o3d.utility.VerbosityContextManager` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:148 (OutlierRemovalOnObjectHypothesisAnnotator.update)`

### Class `OutlierRemovalOnObjectHypothesisAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L73-L100`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L73-L100) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for outlier removal and clustering.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OutlierRemovalOnObjectHypothesisAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L76-L98`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L76-L98) | **Class references:** 1 prod, 0 test

Parameter container for outlier removal configuration.

#### `OutlierRemovalOnObjectHypothesisAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py:L79-L98`](../../../../../../robokudo/src/robokudo/annotators/outlier_removal_objecthypothesis.py#L79-L98) (20 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Configures default statistical and DBSCAN filtering parameters for `OutlierRemovalOnObjectHypothesisAnnotator`: `dbscan_neighbors = 90` (minimum samples per cluster), `dbscan_epsilon = 0.02` m, `stat_neighbors = 200`, `stat_std = 0.5`, and an empty case-sensitive `skip_removal_on_classes` allowlist.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.dbscan_epsilon`, `self.dbscan_neighbors`, `self.skip_removal_on_classes`, `self.stat_neighbors`, `self.stat_std`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
