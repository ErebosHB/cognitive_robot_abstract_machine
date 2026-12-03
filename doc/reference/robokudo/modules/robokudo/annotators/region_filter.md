[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.region_filter`

- **Source:** [`robokudo/src/robokudo/annotators/region_filter.py`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py) (184 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RegionFilter`, a semantic-map spatial filtering annotator that queries `semantic_digital_twin` `Region` volumes from `self.world` (narrowed to `query.obj.location` when requested), transforms their OBBs into camera coordinates, attaches `RegionHypothesis` annotations for each active region, and replaces `CASViews.CLOUD` with the union of in-region points.

> **Module docstring:** Point cloud filtering based on semantic regions.

This module provides an annotator for:

* Filtering point clouds using regions from world descriptors
* Creating region hypotheses with poses
* Visualizing filtered regions and clouds

> **Note:**
   Regions are defined in a shared semantic_digital_twin World.

## Contents

- **Classes:** [`RegionFilter`](#class-regionfilter) (2 methods), [`RegionFilter.Descriptor`](#class-regionfilterdescriptor) (0 methods), [`RegionFilter.Descriptor.Parameters`](#class-regionfilterdescriptorparameters) (1 methods)

## Classes

### Class `RegionFilter`

**Source:** [`robokudo/src/robokudo/annotators/region_filter.py:L35-L184`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py#L35-L184) | **Bases:** `ThreadedAnnotator` | **Class references:** 2 prod, 0 test

Point cloud filtering using world regions.

The RegionFilter can be used to filter point clouds based on an environment model
that provides semantic_digital_twin Regions via a shared World.

#### `RegionFilter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/region_filter.py:L58-L74`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py#L58-L74) (17 LOC)

```python
def __init__(self, name: str='RegionFilter', descriptor: RegionFilter.Descriptor | None=None) -> None
```

**Explanation:** Initialize the region filter.

**Parameters:**
- `name`: `str` = `'RegionFilter'` — Name of this annotator instance
- `descriptor`: `RegionFilter.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.active_region`, `self.world_frame_name`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `RegionFilter.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/region_filter.py:L77-L184`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py#L77-L184) (108 LOC)

```python
@catch_and_raise_to_blackboard
def compute(self) -> Status
```

**Explanation:** Loads `CASViews.CLOUD`, optional `CASViews.QUERY`, and all `Region` entities from `self.world`; if `query.obj.location` specifies a non-empty location different from `self.active_region`, narrows `active_regions` to that single region (raising `Exception` if unknown). Resolves `world_to_camera_transform` (returning `Status.FAILURE` on missing viewpoint), crops points within each region's camera-frame OBB, appends a `RegionHypothesis` (with pose, cropped cloud, and name) per region, replaces `CASViews.CLOUD` with the union of matched points, and visualizes the filtered cloud, region OBBs, and world frame.

**Contract (Docstring):** Filter point cloud using semantic map regions.

The method:

* Loads point cloud and query from CAS
* Loads world descriptor and active regions
* For each active region:
  * Transforms region to camera frame
  * Creates oriented bounding box
  * Filters points within box
  * Creates region hypothesis with pose
* Updates CAS with filtered cloud

**Returns:** `Status` — SUCCESS after processing

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `visualized_geometries.append`, `world_frame.transform`, `o3d.geometry.TriangleMesh.create_coordinate_frame`, `self.get_cas().set`, `self.get_cas`, `cloud.select_by_index`, `list` (+15 more)
- Raises: `Exception` (If queried region not found in map)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`

### Class `RegionFilter.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/region_filter.py:L42-L56`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py#L42-L56) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for region filtering.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RegionFilter.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/region_filter.py:L45-L53`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py#L45-L53) | **Class references:** 1 prod, 0 test

Parameters for configuring region filtering.

#### `RegionFilter.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/region_filter.py:L48-L53`](../../../../../../robokudo/src/robokudo/annotators/region_filter.py#L48-L53) (6 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets configuration defaults for `RegionFilter`: `world_frame_name = "map"` and `active_region = ""` (tracking the currently filtered semantic region name).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.active_region`, `self.world_frame_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
