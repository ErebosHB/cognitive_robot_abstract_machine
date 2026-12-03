[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.location`

- **Source:** [`robokudo/src/robokudo/annotators/location.py`](../../../../../../robokudo/src/robokudo/annotators/location.py) (174 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `LocationAnnotator`, a threaded semantic-map spatial reasoning annotator that queries `semantic_digital_twin` `Region` entities from `self.world`, transforms their oriented bounding boxes into camera coordinates, and attaches `LocationAnnotation` entries to `ObjectHypothesis` clusters whose point-containment ratio meets the configured percentage threshold.

> **Module docstring:** Location annotator for RoboKudo.

This module provides an annotator for determining object locations relative to world regions.
It supports:

* World descriptor integration
* Region-based location analysis
* Percentage-based containment checks
* World frame transformations
* Multi-region handling

The module is used for:

* Object localization
* Spatial reasoning
* Scene understanding
* Region-based filtering

## Contents

- **Classes:** [`LocationAnnotator`](#class-locationannotator) (3 methods), [`LocationAnnotator.Descriptor`](#class-locationannotatordescriptor) (0 methods), [`LocationAnnotator.Descriptor.Parameters`](#class-locationannotatordescriptorparameters) (1 methods)

## Classes

### Class `LocationAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/location.py:L42-L174`](../../../../../../robokudo/src/robokudo/annotators/location.py#L42-L174) | **Bases:** `ThreadedAnnotator` | **Class references:** 1 prod, 0 test

Determine object locations within semantic regions.

The purpose of this location annotator is to receive a list of intriguing regions and incorporate the
corresponding region names into the location annotations for objects that reside within those specific regions.

The annotator:

* Loads and manages world descriptor data
* Transforms regions between world and camera frames
* Checks object containment in regions
* Creates location annotations for contained objects
* Supports filtering by desired regions
* Handles coordinate frame transformations

#### `LocationAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/location.py:L77-L87`](../../../../../../robokudo/src/robokudo/annotators/location.py#L77-L87) (11 LOC)

```python
def __init__(self, name: str='LocationAnnotator', descriptor: LocationAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the location annotator.

**Parameters:**
- `name`: `str` = `'LocationAnnotator'` — Annotator name
- `descriptor`: `LocationAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `LocationAnnotator.add_location_in_object_hypotheses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/location.py:L89-L128`](../../../../../../robokudo/src/robokudo/annotators/location.py#L89-L128) (40 LOC)

```python
def add_location_in_object_hypotheses(self, *, region: Region, world_to_camera_transform_matrix: npt.NDArray, object_hypotheses: Iterable[ObjectHypothesis]) -> None
```

**Explanation:** Computes the camera-frame Open3D `OrientedBoundingBox` of a `semantic_digital_twin` `Region` via `region_obb_in_camera_coordinates` and evaluates how many points of each `ObjectHypothesis.points` fall inside it. Whenever the inside-point percentage reaches `descriptor.parameters.percentage`, appends a `LocationAnnotation` referencing the `Region` and its string name to the hypothesis.

**Contract (Docstring):** Add location annotations to objects within a region.

For each object hypothesis:

* Transforms region to camera frame
* Checks point containment in region
* Calculates containment percentage
* Creates location annotation if above threshold

**Parameters:**
- `region`: `Region` — Semantic map region entry
- `world_to_camera_transform_matrix`: `npt.NDArray` — Transform from world to camera frame
- `object_hypotheses`: `Iterable[ObjectHypothesis]` — List of object hypotheses to check

**Returns:** `None`

**Implementation Details:**
- Key calls: `obb.get_point_indices_within_bounding_box`, `len`, `LocationAnnotation`, `str`, `object_hypothesis.annotations.append`, `region_obb_in_camera_coordinates`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/location.py:166 (LocationAnnotator.compute)`, `robokudo/src/robokudo/annotators/location.py:159 (LocationAnnotator.compute)`

#### `LocationAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/location.py:L131-L174`](../../../../../../robokudo/src/robokudo/annotators/location.py#L131-L174) (44 LOC)

```python
@catch_and_raise_to_blackboard
def compute(self) -> Status
```

**Explanation:** Queries all `Region` entities from `self.world`, computes `world_to_camera_transform_matrix` from the CAS, and retrieves all `ObjectHypothesis` annotations. Delegates to `add_location_in_object_hypotheses` for every world region if `desired_regions` is empty, or only for regions listed in `desired_regions`, logging runtime and returning `Status.SUCCESS`.

**Contract (Docstring):** Process object hypotheses to determine their locations.

The method:

* Loads and updates world descriptor
* Gets camera to world transform
* For each active region:
    * Checks if region is in desired list
    * Processes objects in region
    * Adds location annotations

**Returns:** `Status` — SUCCESS after processing

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `active_regions.items`, `len`, `self.add_location_in_object_hypotheses`, `self.get_cas().filter_annotations_by_type`, `self.get_cas`, `get_world_to_camera_transform_matrix`, `str`, `self.world.get_kinematic_structure_entity_by_type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`

### Class `LocationAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/location.py:L58-L75`](../../../../../../robokudo/src/robokudo/annotators/location.py#L58-L75) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for location annotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LocationAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/location.py:L61-L72`](../../../../../../robokudo/src/robokudo/annotators/location.py#L61-L72) | **Class references:** 1 prod, 0 test

Parameter container for location configuration.

#### `LocationAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/location.py:L64-L72`](../../../../../../robokudo/src/robokudo/annotators/location.py#L64-L72) (9 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets default spatial-containment parameters for `LocationAnnotator`: `percentage = 50` (minimum percent of object points inside a region OBB), `world_frame_name = "map"`, and `desired_regions = ["kitchen_island"]` (an empty list evaluates all world regions).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.desired_regions`, `self.percentage`, `self.world_frame_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
