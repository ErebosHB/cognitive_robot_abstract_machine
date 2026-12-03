[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.constraint_builders`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py) (261 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GeometricConstraintBuilder`, which translates high-level Cartesian and geometric motion goals (3D points with straight-line `VectorBoundCap`, scalar positions, slerped unit-vector alignment, 3-axis shortest-path quaternion rotations with `RotationBoundCap`, and pure z-axis yaw rotation) into primitive symbolic equality constraints on a `ConstraintCollection`.

> **Module docstring:** Builders of the geometric constraints motion statechart tasks hand to the controller.

## Contents

- **Classes:** [`GeometricConstraintBuilder`](#class-geometricconstraintbuilder) (8 methods)

## Classes

### Class `GeometricConstraintBuilder`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L25-L261`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L25-L261) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 21 test

Builds high-level geometric constraints (point, vector, and rotation goals, and
Cartesian velocity limits) by translating them into the primitive constraints of a
`ConstraintCollection`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collection` | `ConstraintCollection` | *(required)* | The collection the produced constraints are written into. |

#### `GeometricConstraintBuilder.quaternion_error_per_radian`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L38-L43`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L38-L43) (6 LOC)

```python
@classproperty
def quaternion_error_per_radian(cls) -> float
```

**Explanation:** How much the vector part of a quaternion error changes per radian of rotation
near the goal: half, since it is the sine of half the angle.

**Returns:** `float` — Returns `0.5`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:198 (GeometricConstraintBuilder.add_rotation_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:194 (GeometricConstraintBuilder.add_rotation_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:237 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:232 (GeometricConstraintBuilder.add_yaw_goal_constraint)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:334 (test_a_quaternion_error_is_normalized_by_how_fast_it_changes_with_the_angle)`

#### `GeometricConstraintBuilder._indexed_constraint_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L46-L53`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L46-L53) (8 LOC)

```python
@staticmethod
def _indexed_constraint_name(*, name: str | None, index: int) -> str | None
```

**Explanation:** Builds a per-axis constraint name, or None so the collection assigns an index-
based name.

**Parameters:**
- `name`: `str | None`
- `index`: `int`

**Returns:** `str | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:87 (GeometricConstraintBuilder.add_point_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:159 (GeometricConstraintBuilder.add_vector_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:195 (GeometricConstraintBuilder.add_rotation_goal_constraints)`

#### `GeometricConstraintBuilder.add_point_goal_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L55-L89`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L55-L89) (35 LOC)

```python
def add_point_goal_constraints(self, *, frame_P_current: Point3, frame_P_goal: Point3, cruise_velocity: sm.ScalarData, quadratic_weight: sm.ScalarData, name: str | None=None) -> None
```

**Explanation:** Computes the 3D position error `frame_V_error = frame_P_goal - frame_P_current`, builds a shared `VectorBoundCap` over all three components so distant goals are approached along a straight line instead of axis-clipped boxes, and adds three scalar equality constraints on `frame_P_current[0..2]` scaled by `VelocityScale.TRANSLATION` and `cruise_velocity`.

**Contract (Docstring):** Adds three constraints to move frame_P_current to frame_P_goal.

The error is capped by its length rather than per axis, so a far away goal is
approached along the straight line to it.

Make sure that both points are expressed relative to the same frame!

**Parameters:**
- `frame_P_current`: `Point3` — a vector describing a 3D point. It should depend on active dofs.
- `frame_P_goal`: `Point3` — a vector describing a 3D point
- `cruise_velocity`: `sm.ScalarData` — m/s
- `quadratic_weight`: `sm.ScalarData`
- `name`: `str | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `self.collection.add_equality_constraint`, `self._indexed_constraint_name`, `VectorBoundCap`, `sm.Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:170 (CartesianPosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:339 (CartesianPositionTrajectory.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:857 (HoldLink._hold_position)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cylinder_insertion.py:86 (StayOnLineTask.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:328 (ReachPoint.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py:102 (GraspBar.build_artifacts)` (+1 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:54 (test_point_goal_writes_three_equality_constraints)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:68 (test_point_goal_caps_the_length_of_its_error_and_keeps_its_direction)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:199 (test_node_artifacts_geometry_writes_into_its_constraints)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:214 (add_goal)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:268 (enforced_goal)` (+1 more)

#### `GeometricConstraintBuilder.add_position_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L91-L121`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L91-L121) (31 LOC)

```python
def add_position_constraint(self, *, expression_current: sm.SymbolicScalar, expression_goal: sm.ScalarData, cruise_velocity: sm.ScalarData, velocity_scale: sm.ScalarData, quadratic_weight: sm.ScalarData=DefaultWeights.WEIGHT_BELOW_COLLISION_AVOIDANCE, name: str | None=None) -> None
```

**Explanation:** Computes `error = expression_goal - expression_current` and registers a single scalar equality constraint on `self.collection` driving `expression_current` toward `expression_goal` at `cruise_velocity` with slack normalization `velocity_scale` and `quadratic_weight`.

**Contract (Docstring):** A wrapper around add_constraint.

Will add a constraint that tries to move expr_current to expr_goal.

**Parameters:**
- `expression_current`: `sm.SymbolicScalar` — a symbolic expression describing a 3D point. It should depend on active dofs.
- `expression_goal`: `sm.ScalarData` — a symbolic expression describing a 3D point
- `cruise_velocity`: `sm.ScalarData` — the speed the error is closed at
- `velocity_scale`: `sm.ScalarData` — the speed at which expression_current typically changes
- `quadratic_weight`: `sm.ScalarData` = `DefaultWeights.WEIGHT_BELOW_COLLISION_AVOIDANCE` — name relative to other constraints
- `name`: `str | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.collection.add_equality_constraint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:614 (CartesianPositionStraight.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:622 (CartesianPositionStraight.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:630 (CartesianPositionStraight.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:126 (BasePosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py:46 (MaxManipulability.build_artifacts)`

#### `GeometricConstraintBuilder.add_vector_goal_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L123-L160`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L123-L160) (38 LOC)

```python
def add_vector_goal_constraints(self, *, frame_V_current: Vector3, frame_V_goal: Vector3, cruise_velocity: sm.ScalarData, quadratic_weight: sm.ScalarData=DefaultWeights.WEIGHT_BELOW_COLLISION_AVOIDANCE, name: str | None=None) -> None
```

**Explanation:** Computes the angle between unit vectors `frame_V_current` and `frame_V_goal` via `safe_acos`, clamps the interpolation step to `VelocityScale.ROTATION` to avoid the 180-degree singularity, computes an intermediate slerped target vector via `frame_V_current.slerp(...)`, and registers three equality constraints driving each component of `frame_V_current` toward that intermediate target.

**Contract (Docstring):** Adds constraints to align frame_V_current with frame_V_goal.

Make sure that both vectors are expressed relative to the same frame and are
normalized to a length of 1.

**Parameters:**
- `frame_V_current`: `Vector3` — a vector describing a 3D vector. It should depend on active dofs.
- `frame_V_goal`: `Vector3` — a vector describing a 3D vector
- `cruise_velocity`: `sm.ScalarData` — rad/s
- `quadratic_weight`: `sm.ScalarData` = `DefaultWeights.WEIGHT_BELOW_COLLISION_AVOIDANCE`
- `name`: `str | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `self.collection.add_equality_constraint`, `self._indexed_constraint_name`, `frame_V_current.slerp`, `angle_limited.safe_division`, `sm.min`, `sm.safe_acos`, `frame_V_current.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:91 (AlignPlanes.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/grasp_bar.py:86 (GraspBar.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:66 (Pointing.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:132 (PointingCone.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:215 (add_goal)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:272 (enforced_goal)`

#### `GeometricConstraintBuilder.add_rotation_goal_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L162-L199`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L162-L199) (38 LOC)

```python
def add_rotation_goal_constraints(self, *, frame_R_current: RotationMatrix, frame_R_goal: RotationMatrix, cruise_velocity: sm.ScalarData, quadratic_weight: sm.ScalarData, name: str | None=None) -> None
```

**Explanation:** Computes the shortest-path quaternion error via `_quaternion_error(frame_R_current, frame_R_goal)`, wraps its 3D vector part `-quaternion_error[0..2]` in a shared `RotationBoundCap`, and adds three equality constraints driving the vector components to zero with `cruise_velocity` and `VelocityScale.ROTATION` scaled by `quaternion_error_per_radian` (`0.5`).

**Contract (Docstring):** Adds constraints to move frame_R_current to frame_R_goal.

Make sure that both are expressed relative to the same frame.

**Parameters:**
- `frame_R_current`: `RotationMatrix` — current rotation as rotation matrix. It should depend on active dofs.
- `frame_R_goal`: `RotationMatrix` — goal rotation as rotation matrix
- `cruise_velocity`: `sm.ScalarData` — rad/s
- `quadratic_weight`: `sm.ScalarData`
- `name`: `str | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `self.collection.add_equality_constraint`, `sm.Scalar`, `self._indexed_constraint_name`, `RotationBoundCap`, `sm.Vector`, `self._quaternion_error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:681 (CartesianOrientation.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:827 (HoldLink._hold_orientation)`, `giskardpy/src/giskardpy/motion_statechart/tasks/wiggle_insert.py:220 (WiggleInsert.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:84 (test_rotation_goal_writes_three_equality_constraints)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:111 (add_rotation_goal)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:216 (add_goal)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:276 (enforced_goal)`

#### `GeometricConstraintBuilder.add_yaw_goal_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L201-L238`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L201-L238) (38 LOC)

```python
def add_yaw_goal_constraint(self, *, frame_R_current: RotationMatrix, frame_R_goal: RotationMatrix, cruise_velocity: sm.ScalarData, quadratic_weight: sm.ScalarData, name: str | None=None) -> None
```

**Explanation:** Extracts a pure z-axis rotation matrix `frame_R_goal_yaw` from `frame_R_goal.rpy[2]`, computes its quaternion error relative to `frame_R_current` via `_quaternion_error`, and adds a single equality constraint driving `quaternion_error.z` to zero with a 1D `RotationBoundCap` and `0.5`-scaled cruise velocity and rotation velocity scale.

**Contract (Docstring):** Adds one constraint turning frame_R_current about the z-axis of the frame until
it faces the way frame_R_goal does, for a rotation that can only turn about that
axis.

Make sure that both are expressed relative to the same frame.

**Parameters:**
- `frame_R_current`: `RotationMatrix` — current rotation, turned only about the z-axis of the frame. It should depend on active dofs.
- `frame_R_goal`: `RotationMatrix` — goal rotation, of which only the yaw is reached
- `cruise_velocity`: `sm.ScalarData` — rad/s
- `quadratic_weight`: `sm.ScalarData`
- `name`: `str | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.collection.add_equality_constraint`, `sm.Scalar`, `RotationBoundCap`, `sm.Vector`, `self._quaternion_error`, `RotationMatrix.from_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:164 (DrivenBaseRotation.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:98 (test_yaw_goal_writes_one_equality_constraint)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:112 (add_rotation_goal)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:217 (add_goal)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:282 (enforced_goal)`

#### `GeometricConstraintBuilder._quaternion_error`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:L241-L261`](../../../../../../giskardpy/src/giskardpy/motion_statechart/constraint_builders.py#L241-L261) (21 LOC)

```python
@staticmethod
def _quaternion_error(*, frame_R_current: RotationMatrix, frame_R_goal: RotationMatrix) -> Quaternion
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `frame_R_current`: `RotationMatrix`
- `frame_R_goal`: `RotationMatrix`

**Returns:** `Quaternion` — The rotation from frame_R_current to frame_R_goal, the shorter way round.

**Implementation Details:**
- Key calls: `current_quaternion.diff`, `sm.if_less`, `goal_quaternion.dot`, `frame_R_current.dot`, `RotationMatrix.from_axis_angle`, `AxisAngle`, `Vector3.Z`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:180 (GeometricConstraintBuilder.add_rotation_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:224 (GeometricConstraintBuilder.add_yaw_goal_constraint)`
