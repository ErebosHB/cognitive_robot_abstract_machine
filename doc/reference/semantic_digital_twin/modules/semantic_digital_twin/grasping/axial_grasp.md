[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.grasping.axial_grasp`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py) (81 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AxialGrasp`, a parameterization for grasping elongated objects (such as handles and cutlery) around their principal longitudinal axis.

> **Module docstring:** Grasps of elongated objects, such as handles and cutlery, around the axis they run
along.

## Contents

- **Classes:** [`AxialGrasp`](#class-axialgrasp) (2 methods)

## Classes

### Class `AxialGrasp`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:L30-L81`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py#L30-L81) | **Bases:** `ObjectRelativeGrasp` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 5 test

A grasp of an elongated object with the gripper's tool centre point on the object's
`IsGraspable.grasp_axis`, closing across it.

The gripper approaches across the axis, turned by `angle` about it from the
root body's negative z-axis, or from its negative y-axis when the axis runs mostly
along z.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `float` | *(required)* | Where along the axis the gripper closes, as a fraction of the axis from its lower end to its upper end. |
| `angle` | `float` | *(required)* | How far the approach is turned about `root_V_axis` from `root_V_reference`, in radians. |

#### `AxialGrasp.reaches_surface_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:L52-L56`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py#L52-L56) (5 LOC)

```python
def reaches_surface_of(self, *, graspable: IsGraspable) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object to take hold of.

**Returns:** `bool` — Whether `position` lies between the ends of the axis.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Overrides: `semantic_digital_twin.grasping.object_relative_grasp.ObjectRelativeGrasp.reaches_surface_of`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:59 (AxialGrasp.grasp_candidate)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:943 (test_an_axial_grasp_beyond_the_ends_of_the_axis_does_not_lie_on_the_object)`

#### `AxialGrasp.grasp_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:L58-L81`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py#L58-L81) (24 LOC)

```python
def grasp_candidate(self, *, graspable: IsGraspable) -> GraspCandidate
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object to take hold of.

**Returns:** `GraspCandidate` — This grasp as `root_T_grasp` on the object's root body, approaching along its x-axis and closing along its y-axis; its axes are those a `GraspResult` measures slip along.

**Implementation Details:**
- Key calls: `GraspCandidate`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `RotationMatrix.from_vectors`, `root_V_axis.cross`, `math.cos`, `math.sin`, `root_V_reference.scale`, `root_V_reference.dot`, `Vector3.NEGATIVE_Y`, `Vector3.NEGATIVE_Z` (+7 more)
- Raises: `GraspNotOnObjectError` (If the grasp does not `reach the surface of` the object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 4)
- Overrides: `semantic_digital_twin.grasping.object_relative_grasp.ObjectRelativeGrasp.grasp_candidate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:133 (GraspTrials.run)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:484 (IsGraspable.drawn_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:844 (test_an_axial_grasp_closes_where_along_the_axis_it_names)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:869 (test_an_axial_grasp_turns_its_approach_about_the_axis)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:926 (test_an_axial_grasp_follows_the_axis_its_object_states)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:945 (test_an_axial_grasp_beyond_the_ends_of_the_axis_does_not_lie_on_the_object)`
