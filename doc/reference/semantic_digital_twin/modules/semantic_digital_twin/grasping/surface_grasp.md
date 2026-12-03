[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.grasping.surface_grasp`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py) (127 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `SurfaceGrasp`, parameterizing grasps anchored at points and normals on an object's surface mesh.

> **Module docstring:** Grasps of an object at a point on its surface.

## Contents

- **Classes:** [`SurfaceGrasp`](#class-surfacegrasp) (4 methods)

## Classes

### Class `SurfaceGrasp`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:L30-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py#L30-L127) | **Bases:** `ObjectRelativeGrasp` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 12 test

A grasp placed on the surface of an object around its root body's z-axis.

With `root_V_outward` the horizontal direction at `yaw`, `root_P_surface`
is the first point of the grasp surface that a horizontal ray hits when it comes
from `root_V_outward` at `height`. The gripper closes at
`root_P_grasp = root_P_surface - depth * root_V_outward`. The x-axis of
`root_T_grasp` is the direction of approach, straight down tilted by `pitch`
towards `-root_V_outward`; its y-axis is the closing direction, `root_V_outward`
made perpendicular to the approach and turned by `roll` about it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `yaw` | `float` | *(required)* | The yaw of `root_V_outward` about the root body's z-axis, in radians. |
| `height` | `float` | *(required)* | The height of `root_P_surface`, as a fraction of the grasp surface's bounding box from its bottom to its top. |
| `depth` | `float` | *(required)* | How far behind `root_P_surface` the gripper closes, in meters. |
| `pitch` | `float` | *(required)* | How far the direction of approach is tilted from straight down, in radians. |
| `roll` | `float` | *(required)* | How far the closing direction is turned about the direction of approach, in radians. |

#### `SurfaceGrasp.grasp_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:L69-L91`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py#L69-L91) (23 LOC)

```python
def grasp_candidate(self, *, graspable: IsGraspable) -> GraspCandidate
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object to take hold of.

**Returns:** `GraspCandidate` — This grasp as `root_T_grasp` on the object's root body, approaching along its x-axis and closing along its y-axis; its axes are those a `GraspResult` measures slip along.

**Implementation Details:**
- Key calls: `GraspCandidate`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `RotationMatrix.from_vectors`, `math.cos`, `root_V_approach.cross`, `math.sin`, `root_V_across.scale`, `root_V_outward.dot`, `Vector3.NEGATIVE_Z`, `GraspNotOnObjectError` (+2 more)
- Raises: `GraspNotOnObjectError` (If the grasp does not `reach the surface of` the object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `semantic_digital_twin.grasping.object_relative_grasp.ObjectRelativeGrasp.grasp_candidate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:133 (GraspTrials.run)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:484 (IsGraspable.drawn_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:79 (grasp_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:148 (test_a_point_above_the_object_is_not_on_its_surface)`

#### `SurfaceGrasp.reaches_surface_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:L93-L97`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py#L93-L97) (5 LOC)

```python
def reaches_surface_of(self, *, graspable: IsGraspable) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object to take hold of.

**Returns:** `bool` — Whether the object's grasp surface reaches `root_P_surface`.

**Implementation Details:**
- Key calls: `self._surface_point`, `self._outward_direction`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `semantic_digital_twin.grasping.object_relative_grasp.ObjectRelativeGrasp.reaches_surface_of`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:131 (GraspTrials.run)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:486 (IsGraspable.drawn_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:146 (test_a_point_above_the_object_is_not_on_its_surface)`

#### `SurfaceGrasp._outward_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:L99-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py#L99-L103) (5 LOC)

```python
def _outward_direction(self) -> Vector3
```

**Explanation:** Implementation defined in source.

**Returns:** `Vector3` — `root_V_outward`.

**Implementation Details:**
- Key calls: `Vector3`, `math.cos`, `math.sin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:70 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:97 (SurfaceGrasp.reaches_surface_of)`

#### `SurfaceGrasp._surface_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:L105-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py#L105-L127) (23 LOC)

```python
def _surface_point(self, graspable: IsGraspable, root_V_outward: Vector3) -> Point3 | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object whose grasp surface the ray is cast against.
- `root_V_outward`: `Vector3` — The horizontal direction the ray comes from.

**Returns:** `Point3 | None` — `root_P_surface`; `None` if the ray hits nothing.

**Implementation Details:**
- Key calls: `Point3`, `int`, `np.argmin`, `np.linalg.norm`, `len`, `mesh.ray.intersects_location`, `float`, `root_V_outward.to_np`, `graspable.grasp_surface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:71 (SurfaceGrasp.grasp_candidate)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:97 (SurfaceGrasp.reaches_surface_of)`
