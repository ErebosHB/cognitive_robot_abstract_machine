[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.variables`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py) (36 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 1 test-only, 0 unreferenced)

## Overview

Defines the `SpatialVariables` enum wrapping `random_events` continuous variables for 3D coordinates `x`, `y`, `z` and convenience `SortedSet` pairs (`xy`, `xz`, `yz`) used in probabilistic spatial queries and bounding boxes.

> **Module docstring:** The random events variables of space: the coordinates x, y and z and their combinations.

## Contents

- **Classes:** [`SpatialVariables`](#class-spatialvariables) (3 methods)

## Classes

### Class `SpatialVariables`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py:L15-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py#L15-L36) | **Bases:** `Enum` | **Class references:** 50 prod, 33 test

Enum for spatial variables used in the semantic digital twin.

Used in the context of random events.

#### `SpatialVariables.xy`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py:L27-L28`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py#L27-L28) (2 LOC)

```python
@classproperty
def xy(cls)
```

**Explanation:** Classproperty returning a `SortedSet` containing the `x` and `y` continuous spatial variables for 2D horizontal-plane queries.

**Implementation Details:**
- Key calls: `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:694 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:980 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:987 (HasSupportingSurface._2d_surface_sample_space_excluding_objects)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:786 (PlanarGraphOfBoundingBoxes.free_space_from_bounding_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:794 (PlanarGraphOfBoundingBoxes.free_space_from_bounding_boxes)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:845 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`
- Test references: `test/semantic_digital_twin_test/test_spatial_variables/test_spatial_variables.py:35 (TestSpatialVariables.test_xy_contains_correct_members)`

#### `SpatialVariables.xz`

- **Kind:** `classproperty` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py:L31-L32`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py#L31-L32) (2 LOC)

```python
@classproperty
def xz(cls)
```

**Explanation:** Test-only classproperty returning a `SortedSet` containing the `x` and `z` continuous spatial variables.

**Implementation Details:**
- Key calls: `SortedSet`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_spatial_variables/test_spatial_variables.py:42 (TestSpatialVariables.test_xz_contains_correct_members)`

#### `SpatialVariables.yz`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py:L35-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/variables.py#L35-L36) (2 LOC)

```python
@classproperty
def yz(cls)
```

**Explanation:** Classproperty returning a `SortedSet` containing the `y` and `z` continuous spatial variables for sagittal-plane queries.

**Implementation Details:**
- Key calls: `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:233 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:85 (door_from_body_in_world)`
- Test references: `test/semantic_digital_twin_test/test_spatial_variables/test_spatial_variables.py:49 (TestSpatialVariables.test_yz_contains_correct_members)`
