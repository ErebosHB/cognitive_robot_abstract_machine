[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.constraint_collection`

- **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py) (350 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ConstraintCollection`, which gathers equality, inequality, and velocity constraints emitted by motion statechart nodes, enforces unique constraint names (`DuplicateNameException`), validates scalar `(1, 1)` expression shapes (`InvalidConstraintExpressionShapeError`), and groups constraints by `EnforcementStrategy` for `QPDataSymbolic`. Provides `merge()` for prefix-scoped composition, `link_to_motion_statechart_node()` to multiply each constraint's `quadratic_weight` by a symbolic `LifeCycleValue.RUNNING` gate, and `get_all_float_variable_names()` so `QPController` detects active DOFs.

> **Module docstring:** Collection of the constraints of a motion task, grouped by how they enter the quadratic
program.

## Contents

- **Classes:** [`ConstraintCollection`](#class-constraintcollection) (13 methods)

## Classes

### Class `ConstraintCollection`

**Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L39-L350`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L39-L350) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 25 test

Holds the equality and inequality constraints of a motion task and groups them by
the enforcement strategy that turns them into the rows of the final quadratic
program.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_constraints` | `list[GiskardConstraint]` | `field(default_factory=list, init=False)` | The constraints collected so far, in insertion order. |

#### `ConstraintCollection.get_equality_constraint_blocks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L51-L61`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L51-L61) (11 LOC)

```python
def get_equality_constraint_blocks(self) -> dict[type[EnforcementStrategy], list[GiskardEqualityConstraint]]
```

**Explanation:** Groups the equality constraints by their enforcement strategy.

**Returns:** `dict[type[EnforcementStrategy], list[GiskardEqualityConstraint]]` — Returns `result`.

**Implementation Details:**
- Key calls: `isinstance`, `result[c.enforcement_strategy].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:216 (QPDataSymbolic._assemble_equality_constraints)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:629 (test_constraint_collection_groups_constraints_by_enforcement_strategy)`

#### `ConstraintCollection.get_inequality_constraint_blocks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L63-L73`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L63-L73) (11 LOC)

```python
def get_inequality_constraint_blocks(self) -> dict[type[EnforcementStrategy], list[GiskardInequalityConstraint]]
```

**Explanation:** Groups the inequality constraints by their enforcement strategy.

**Returns:** `dict[type[EnforcementStrategy], list[GiskardInequalityConstraint]]` — Returns `result`.

**Implementation Details:**
- Key calls: `isinstance`, `result[c.enforcement_strategy].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:249 (QPDataSymbolic._assemble_inequality_constraints)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:630 (test_constraint_collection_groups_constraints_by_enforcement_strategy)`

#### `ConstraintCollection.equality_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L76-L82`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L76-L82) (7 LOC)

```python
@property
def equality_constraints(self) -> list[GiskardEqualityConstraint]
```

**Explanation:** All collected equality constraints.

**Returns:** `list[GiskardEqualityConstraint]` — Returns `[c for c in self._constraints if isinstance(c, GiskardEqualityConstraint)]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 18)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:190 (MotionStatechartNode.compute_world_access)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:127 (_equality_constraint_counts)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1967 (TestCartesianTasks.test_cartesian_position_straight_weighs_its_rows_by_its_weight)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:40 (capped_equality_bounds)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:61 (test_point_goal_writes_three_equality_constraints)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:91 (test_rotation_goal_writes_three_equality_constraints)` (+13 more)

#### `ConstraintCollection.inequality_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L85-L91`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L85-L91) (7 LOC)

```python
@property
def inequality_constraints(self) -> list[GiskardInequalityConstraint]
```

**Explanation:** All collected inequality constraints.

**Returns:** `list[GiskardInequalityConstraint]` — Returns `[c for c in self._constraints if isinstance(c, GiskardInequalityConstraint)]`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 17)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:191 (MotionStatechartNode.compute_world_access)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:644 (test_self_collision_avoidance_without_checked_body_combinations)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:910 (_weights)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:934 (test_self_collision_avoidance_avoids_every_checked_combination_in_one_task)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1019 (test_external_collision_avoidance_avoids_every_closest_object_in_one_task)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1220 (_contacts_with_data)` (+12 more)

#### `ConstraintCollection.merge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L93-L101`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L93-L101) (9 LOC)

```python
def merge(self, *, name_prefix: str, other: ConstraintCollection) -> None
```

**Explanation:** Adds the constraints of another collection, prefixing their names to keep them
unique.

**Parameters:**
- `name_prefix`: `str`
- `other`: `ConstraintCollection`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._are_names_unique`, `self._constraints.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:213 (MotionControl._combine_constraint_collections_of_nodes)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:624 (test_constraint_collection)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:628 (test_constraint_collection)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:657 (test_constraint_collection)`

#### `ConstraintCollection.add_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L103-L114`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L103-L114) (12 LOC)

```python
def add_constraint(self, *, constraint: GiskardConstraint) -> None
```

**Explanation:** Appends a constraint, assigning it an index-based name if it has none.

**Parameters:**
- `constraint`: `GiskardConstraint`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._constraints.append`, `DuplicateNameException`, `len`
- Raises: `DuplicateNameException` (if a constraint with the same name already exists.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/constraint_collection.py:209 (ConstraintCollection.add_equality_constraint)`, `giskardpy/src/giskardpy/qp/constraint_collection.py:271 (ConstraintCollection.add_inequality_constraint)`, `giskardpy/src/giskardpy/qp/constraint_collection.py:312 (ConstraintCollection.add_velocity_constraint)`, `giskardpy/src/giskardpy/qp/constraint_collection.py:350 (ConstraintCollection.add_velocity_eq_constraint)`

#### `ConstraintCollection._are_names_unique`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L116-L126`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L116-L126) (11 LOC)

```python
def _are_names_unique(self) -> None
```

**Explanation:** Verifies that all collected constraint names are unique.

**Returns:** `None`

**Implementation Details:**
- Key calls: `DuplicateNameException`, `names.add`, `set`
- Raises: `DuplicateNameException` (if two constraints share a name.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/constraint_collection.py:101 (ConstraintCollection.merge)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:654 (test_constraint_collection)`

#### `ConstraintCollection.get_all_float_variable_names`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L128-L134`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L128-L134) (7 LOC)

```python
def get_all_float_variable_names(self) -> set[str]
```

**Explanation:** The names of all free variables appearing in any constraint expression.

**Returns:** `set[str]` — Returns `{v.name for c in self._constraints for v in c.expression.free_variables()}`.

**Implementation Details:**
- Key calls: `c.expression.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:125 (QPController._set_active_degrees_of_freedom)`

#### `ConstraintCollection.link_to_motion_statechart_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L136-L148`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L136-L148) (13 LOC)

```python
def link_to_motion_statechart_node(self, *, node: MotionStatechartNode) -> None
```

**Explanation:** Scales every constraint weight so it is only active while the given node is
running.

**Parameters:**
- `node`: `MotionStatechartNode`

**Returns:** `None`

**Implementation Details:**
- Key calls: `sm.if_eq`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:167 (MotionStatechartNode.apply_artifacts)`

#### `ConstraintCollection.add_equality_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L150-L209`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L150-L209) (60 LOC)

```python
def add_equality_constraint(self, *, task_expression: sm.SymbolicScalar, equality_bound: sm.ScalarData, quadratic_weight: sm.ScalarData, cruise_velocity: sm.ScalarData, velocity_scale: sm.ScalarData, name: str | None=None, lower_slack_limit: sm.ScalarData=-LargeNumber, upper_slack_limit: sm.ScalarData=LargeNumber, bound_cap: BoundCap | None=None) -> None
```

**Explanation:** Validates that `task_expression` has scalar shape `(1, 1)` (raising `InvalidConstraintExpressionShapeError` otherwise), normalizes `None` slack limits to `-inf`/`+inf`, and constructs a `GiskardEqualityConstraint` backed by `IntegralStrategy` and `bound_cap` (defaulting to `ScalarBoundCap()`). Delegates to `add_constraint()` to assign a fallback index name if omitted and reject duplicate constraint names via `DuplicateNameException`. Primary entry point used by `GeometricConstraintBuilder` and motion tasks to register horizon-integrated equality goals.

**Contract (Docstring):** Add a task constraint to the motion problem.

This should be used for most constraints. It will not strictly stick to the
cruise velocity, but requires only a single constraint in the final
optimization problem and is therefore faster.

**Parameters:**
- `task_expression`: `sm.SymbolicScalar` — defines the task function
- `equality_bound`: `sm.ScalarData` — goal for the derivative of task_expression
- `quadratic_weight`: `sm.ScalarData` — how expensive it is to violate this constraint
- `cruise_velocity`: `sm.ScalarData` — used by Giskard to limit the error, will not be strictly enforced.
- `velocity_scale`: `sm.ScalarData` — the speed at which task_expression typically changes, which scales quadratic_weight
- `name`: `str | None` = `None` — give this constraint a name, required if you add more than one in the same goal
- `lower_slack_limit`: `sm.ScalarData` = `-LargeNumber` — how much the lower error can be violated, don't use unless you know what you are doing
- `upper_slack_limit`: `sm.ScalarData` = `LargeNumber` — how much the upper error can be violated, don't use unless you know what you are doing
- `bound_cap`: `BoundCap | None` = `None` — how the bound is limited to what may be demanded within the control horizon; caps the bound on its own if not given

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_constraint`, `GiskardEqualityConstraint`, `ScalarBoundCap`, `float`, `InvalidConstraintExpressionShapeError`, `list`
- Raises: `InvalidConstraintExpressionShapeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 10)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:81 (GeometricConstraintBuilder.add_point_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:114 (GeometricConstraintBuilder.add_position_constraint)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:153 (GeometricConstraintBuilder.add_vector_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:189 (GeometricConstraintBuilder.add_rotation_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:227 (GeometricConstraintBuilder.add_yaw_goal_constraint)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:225 (DistanceAlongAxis.build_artifacts)` (+2 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:586 (test_constraint_collection)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:605 (test_constraint_collection)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:615 (test_constraint_collection)`, `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:631 (test_constraint_collection)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:262 (test_integral_strategy_with_equality_constraints)` (+5 more)

#### `ConstraintCollection.add_inequality_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L211-L271`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L211-L271) (61 LOC)

```python
def add_inequality_constraint(self, *, cruise_velocity: sm.ScalarData, velocity_scale: sm.ScalarData, lower_error: sm.ScalarData, upper_error: sm.ScalarData, quadratic_weight: sm.ScalarData, task_expression: sm.SymbolicScalar, name: str | None=None, linear_weight: sm.ScalarData=0, lower_slack_limit: sm.ScalarData=-LargeNumber, upper_slack_limit: sm.ScalarData=LargeNumber) -> None
```

**Explanation:** Validates that `task_expression` has scalar shape `(1, 1)` (raising `InvalidConstraintExpressionShapeError` otherwise), replaces `None` slack limits with `-inf`/`+inf`, and creates a `GiskardInequalityConstraint` enforced with `IntegralStrategy` using `lower_error`, `upper_error`, `cruise_velocity`, `velocity_scale`, and quadratic/linear weights. Appends the constraint via `add_constraint()` with uniqueness enforcement. Used by collision avoidance and geometric range tasks where only bounds demanding motion (positive lower or negative upper error) are horizon-capped.

**Contract (Docstring):** Add a task constraint to the motion problem.

This should be used for most constraints. It will not strictly stick to the
cruise velocity, but requires only a single constraint in the final
optimization problem and is therefore faster.

**Parameters:**
- `cruise_velocity`: `sm.ScalarData` — used by Giskard to cap a bound that demands motion (a positive lower or a negative upper error) to what is reachable at this velocity. A bound that only permits motion is not capped. Will not be strictly enforced.
- `velocity_scale`: `sm.ScalarData` — the speed at which task_expression typically changes, which scales quadratic_weight
- `lower_error`: `sm.ScalarData` — lower bound for the error of expression
- `upper_error`: `sm.ScalarData` — upper bound for the error of expression
- `quadratic_weight`: `sm.ScalarData`
- `task_expression`: `sm.SymbolicScalar` — defines the task function
- `name`: `str | None` = `None` — give this constraint a name, required if you add more than one in the same goal
- `linear_weight`: `sm.ScalarData` = `0`
- `lower_slack_limit`: `sm.ScalarData` = `-LargeNumber` — how much the lower error can be violated, don't use unless you know what you are doing
- `upper_slack_limit`: `sm.ScalarData` = `LargeNumber` — how much the upper error can be violated, don't use unless you know what you are doing

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_constraint`, `GiskardInequalityConstraint`, `float`, `InvalidConstraintExpressionShapeError`, `list`
- Raises: `InvalidConstraintExpressionShapeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 9)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:410 (_ExternalCollisionAvoidanceTask.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:692 (_SelfCollisionAvoidanceTask.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:231 (HeightGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:279 (DistanceGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:291 (DistanceGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:374 (AngleGoal.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_motion_statechart.py:594 (test_constraint_collection)`, `test/giskardpy_test/test_qp/test_integral_bound_caps.py:52 (FarAwayFloor.build_artifacts)`, `test/giskardpy_test/test_qp/test_integral_bound_caps.py:89 (Ceiling.build_artifacts)`, `test/giskardpy_test/test_qp/test_integral_bound_caps.py:321 (pull_of_a_violated_lower_bound)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:297 (test_integral_strategy_with_inequality_constraints)` (+4 more)

#### `ConstraintCollection.add_velocity_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L273-L312`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L273-L312) (40 LOC)

```python
def add_velocity_constraint(self, *, lower_velocity_limit: sm.ScalarData, upper_velocity_limit: sm.ScalarData, quadratic_weight: sm.ScalarData, task_expression: sm.SymbolicScalar, velocity_scale: sm.ScalarData, name: str | None=None, lower_slack_limit: sm.ScalarData=-LargeNumber, upper_slack_limit: sm.ScalarData=LargeNumber) -> None
```

**Explanation:** Creates a `GiskardInequalityConstraint` configured with `VelocityStrategy`, mapping `lower_velocity_limit` and `upper_velocity_limit` onto per-step velocity bounds across the entire control horizon with `linear_weight=0` and `cruise_velocity=None`. Appends the resulting constraint through `add_constraint()` so duplicate names raise `DuplicateNameException`. Used by `JointVelocityLimit` and tasks that must cap instantaneous expression rates at every horizon step rather than only over the horizon integral.

**Contract (Docstring):** Add a velocity constraint.

Internally, this will be converted into multiple constraints, to ensure that the
velocity stays within the given bounds.

**Parameters:**
- `lower_velocity_limit`: `sm.ScalarData`
- `upper_velocity_limit`: `sm.ScalarData`
- `quadratic_weight`: `sm.ScalarData`
- `task_expression`: `sm.SymbolicScalar`
- `velocity_scale`: `sm.ScalarData` — the speed at which task_expression typically changes, which scales quadratic_weight
- `name`: `str | None` = `None`
- `lower_slack_limit`: `sm.ScalarData` = `-LargeNumber`
- `upper_slack_limit`: `sm.ScalarData` = `LargeNumber`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_constraint`, `GiskardInequalityConstraint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:127 (JointVelocityLimit.build_artifacts)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:402 (test_velocity_strategy_builds_inequality_blocks)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:620 (test_constraint_collection_groups_constraints_by_enforcement_strategy)`

#### `ConstraintCollection.add_velocity_eq_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint_collection.py:L314-L350`](../../../../../../giskardpy/src/giskardpy/qp/constraint_collection.py#L314-L350) (37 LOC)

```python
def add_velocity_eq_constraint(self, *, velocity_goal: sm.ScalarData, quadratic_weight: sm.ScalarData, task_expression: sm.SymbolicScalar, velocity_scale: sm.ScalarData, name: str | None=None, lower_slack_limit: sm.ScalarData=-LargeNumber, upper_slack_limit: sm.ScalarData=LargeNumber) -> None
```

**Explanation:** Creates a `GiskardEqualityConstraint` enforced by `VelocityStrategy`, binding `velocity_goal` to the derivative of `task_expression` at every step of the control horizon with `linear_weight=0` and `cruise_velocity=None`. Registers the constraint via `add_constraint()` with name-uniqueness validation. Used by tasks such as `RigidCoupling` that require an exact per-step velocity target across the entire horizon.

**Contract (Docstring):** Add a velocity constraint.

Internally, this will be converted into multiple constraints, to ensure that the
velocity stays within the given bounds.

**Parameters:**
- `velocity_goal`: `sm.ScalarData`
- `quadratic_weight`: `sm.ScalarData`
- `task_expression`: `sm.SymbolicScalar`
- `velocity_scale`: `sm.ScalarData` — the speed at which task_expression typically changes, which scales quadratic_weight
- `name`: `str | None` = `None`
- `lower_slack_limit`: `sm.ScalarData` = `-LargeNumber`
- `upper_slack_limit`: `sm.ScalarData` = `LargeNumber`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_constraint`, `GiskardEqualityConstraint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:990 (RigidCoupling._keep_at_rest)`
