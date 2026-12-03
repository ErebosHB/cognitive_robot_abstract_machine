[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.pointcloud_check`

- **Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py) (142 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PointcloudCheckAnnotator`, a guard annotator that verifies whether `CASViews.CLOUD` meets a configurable `point_threshold`. Returns configurable behavior-tree statuses above/below threshold and optionally raises `PointCloudThresholdError` on failure to short-circuit downstream pipelines.

> **Module docstring:** Point cloud validation and threshold checking.

This module provides an annotator for:

* Validating point cloud size
* Configurable threshold checking
* Customizable status responses
* Optional error raising

The annotator supports:

* Configurable point count threshold
* Different status returns for above/below threshold
* Optional exception raising on failure
* Detailed logging of check results

> **Note:**
   Point cloud must be available in CAS under CASViews.CLOUD.

## Contents

- **Classes:** [`PointcloudCheckAnnotator`](#class-pointcloudcheckannotator) (2 methods), [`PointcloudCheckAnnotator.Descriptor`](#class-pointcloudcheckannotatordescriptor) (0 methods), [`PointcloudCheckAnnotator.Descriptor.Parameters`](#class-pointcloudcheckannotatordescriptorparameters) (1 methods)

## Classes

### Class `PointcloudCheckAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py:L37-L136`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py#L37-L136) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Check if the CASViews.Cloud contains more than X points.

> **Warning:**
   Will raise exception if point cloud not found in CAS.

#### `PointcloudCheckAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py:L67-L77`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py#L67-L77) (11 LOC)

```python
def __init__(self, name: str='PointcloudcloudCheckAnnotator', descriptor: PointcloudCheckAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the point cloud checker.

**Parameters:**
- `name`: `str` = `'PointcloudcloudCheckAnnotator'` — Name of this annotator instance
- `descriptor`: `PointcloudCheckAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `PointcloudCheckAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py:L80-L136`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py#L80-L136) (57 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Reads `CASViews.CLOUD`, asserts it is an Open3D `PointCloud`, and compares `len(cloud.points)` against `descriptor.parameters.point_threshold`. Returns `status_below_threshold` or `status_above_threshold` accordingly, raising `PointCloudThresholdError` (with `BELOW` or `ABOVE` relation) whenever the selected outcome is `Status.FAILURE` and `raise_on_failure` is `True`.

**Contract (Docstring):** Check point cloud size against threshold.

The method:

* Loads point cloud from CAS
* Counts number of points
* Compares against threshold:
  * Below: Returns status_below_threshold
  * Above: Returns status_above_threshold
* Optionally raises exceptions on failure
* Logs detailed check results

**Returns:** `Status` — Configured status based on point count

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `PointCloudThresholdError`, `logger.info`, `default_timer`, `len`, `isinstance`, `self.get_cas().get`, `self.get_cas`
- Raises: `PointCloudThresholdError` (If point count fails threshold and raise_on_failure is True)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `PointcloudCheckAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py:L44-L65`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py#L44-L65) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for point cloud checking.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PointcloudCheckAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py:L47-L62`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py#L47-L62) | **Class references:** 1 prod, 0 test

Parameters for configuring point cloud validation.

#### `PointcloudCheckAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_check.py:L50-L62`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_check.py#L50-L62) (13 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes point-count gating defaults for `PointcloudCheckAnnotator`: `point_threshold = 100`, `status_below_threshold = Status.FAILURE`, `status_above_threshold = Status.SUCCESS`, and `raise_on_failure = True`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.point_threshold`, `self.raise_on_failure`, `self.status_above_threshold`, `self.status_below_threshold`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
