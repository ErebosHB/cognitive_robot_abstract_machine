[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.graph_node`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py) (573 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 8 classes, 1 top-level functions, 29 total functions/methods (27 active, 1 test-only, 1 unreferenced)

## Overview

Core motion statechart node hierarchy built on `cramph`: defines `DebugExpression`, `MotionNodeArtifacts` (carrying `ConstraintCollection`, scalar `error`, `debug_expressions`, and lazy `GeometricConstraintBuilder`), `MotionStatechartNode` (with constraint-aware `compute_world_access`), `Task`, `ConvergingTask` (automatically deriving threshold observation and normalized error from `artifacts.error`), `BindsGoalReferenceFrame`, `EndMotion` (settling via `velocity_convergence_expression`), and `StructureCopyMotionStatechartNode`.

> **Module docstring:** The nodes of a motion statechart and the tasks built on them.

A node hands its constraints for the QP controller and its debug expressions over in its
artifacts.

## Contents

- **Top-Level Functions:** [`velocity_convergence_expression`](#velocity_convergence_expression)
- **Classes:** [`DebugExpression`](#class-debugexpression) (2 methods), [`MotionNodeArtifacts`](#class-motionnodeartifacts) (2 methods), [`MotionStatechartNode`](#class-motionstatechartnode) (8 methods), [`StructureCopyMotionStatechartNode`](#class-structurecopymotionstatechartnode) (0 methods), [`Task`](#class-task) (1 methods), [`ConvergingTask`](#class-convergingtask) (5 methods), [`BindsGoalReferenceFrame`](#class-bindsgoalreferenceframe) (8 methods), [`EndMotion`](#class-endmotion) (2 methods)

## Top-Level Functions

### `velocity_convergence_expression`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L239-L302`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L239-L302) (64 LOC)

```python
def velocity_convergence_expression(context: StatechartContext, joint_convergence_threshold: float, minimum_threshold: float, maximum_threshold: float, degrees_of_freedom: list[DegreeOfFreedom] | None=None, minimum_time: float=1.0, reference_cycle_variable: FloatVariable | None=None) -> Scalar
```

**Explanation:** Builds a symbolic trinary `Scalar` expression that is true when elapsed simulated time (since `reference_cycle_variable` or tick 0) exceeds `minimum_time` AND every checked DOF with an upper velocity limit has `abs(velocity) < clamp(upper_vel * joint_convergence_threshold, minimum_threshold, maximum_threshold)`. Shared by `EndMotion` and `LocalMinimumReached`.

**Contract (Docstring):** Builds a trinary expression that is true once every given degree of freedom's
velocity has dropped below a threshold derived from its own maximum velocity, and at
least `minimum_time` simulated seconds of trajectory time have elapsed.

**Parameters:**
- `context`: `StatechartContext` — Supplies the world's active degrees of freedom and control cycle timing.
- `joint_convergence_threshold`: `float` — Fraction of a degree of freedom's maximum velocity below which it is considered settled.
- `minimum_threshold`: `float` — Lower bound for the per-degree-of-freedom velocity threshold.
- `maximum_threshold`: `float` — Upper bound for the per-degree-of-freedom velocity threshold.
- `degrees_of_freedom`: `list[DegreeOfFreedom] | None` = `None` — Degrees of freedom to check for convergence. Defaults to every active degree of freedom in the world when `None`. Those without an upper velocity limit are skipped, since no threshold can be derived for them.
- `minimum_time`: `float` = `1.0` — Minimum elapsed control time before the expression can become true.
- `reference_cycle_variable`: `FloatVariable | None` = `None` — Cycle count elapsed time is measured from, instead of the start of the whole motion chart. Pass a variable a caller updates in its own `on_start` so `minimum_time` gates on how long that caller has been active, not on how many cycles the entire chart has already ticked through. `None` keeps the chart-wide behaviour.

**Returns:** `Scalar` — A trinary `krrood.symbolic_math.symbolic_math.Scalar` expression, true once the given degrees of freedom have settled.

**Implementation Details:**
- Key calls: `sm.trinary_logic_and`, `sm.logic_all`, `sm.abs`, `sm.Vector`, `context.require_extension(extension_type=MotionControlContext).qp_controller_config.control_time_step.total_seconds`, `context.require_extension`, `min`, `max`, `ref.append`, `symbols.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:567 (EndMotion.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:112 (LocalMinimumReached.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_velocity_convergence.py:79 (convergence_of)`

## Classes

### Class `DebugExpression`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L60-L100`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L60-L100) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 19 prod, 9 test

Symbolic expressions used for debugging only.

Allows you to keep track of any expression and evaluate them later in debug mode.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Name used for this expression in some debugging tools. |
| `expression` | `Scalar \| Point3 \| Vector3 \| Quaternion \| RotationMatrix \| HomogeneousTransformationMatrix \| Pose` | *(required)* | The tracked expression; spatial types are additionally rendered as RViz markers. |
| `color` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=1, green=0, blue=0, opacity=1))` | The color used when this expression is rendered in visualization tools. |

#### `DebugExpression.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L92-L93`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L92-L93) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns `self.name` so debug expressions display concisely in logs, REPLs, and debugger tables.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DebugExpression.evaluated`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L96-L100`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L96-L100) (5 LOC)

```python
@property
def evaluated(self) -> np.ndarray
```

**Explanation:** Read-only property returning `self.expression.evaluate()`.

**Returns:** `np.ndarray` — The current value of the tracked expression.

**Implementation Details:**
- Key calls: `self.expression.evaluate`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `MotionNodeArtifacts`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L104-L148`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L104-L148) | **Bases:** `NodeArtifacts` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 13 test

The artifacts of a node that takes part in motion control.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `constraints` | `ConstraintCollection` | `field(default_factory=ConstraintCollection)` | A collection of constraints that describe a motion task. |
| `error` | `Scalar \| None` | `field(default=None)` | How far this node is from its goal.  Set by `ConvergingTask`, which derives `observation` from it, and used to watch whether the node is still converging. |
| `debug_expressions` | `list[DebugExpression]` | `field(default_factory=list)` | A list of symbolic expressions used for debugging only.  While in debug mode, you can call .evaluate() on them to get their current value. |

#### `MotionNodeArtifacts.from_node_artifacts`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L130-L138`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L130-L138) (9 LOC)

```python
@classmethod
def from_node_artifacts(cls, *, artifacts: NodeArtifacts) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `artifacts`: `NodeArtifacts` — The artifacts a node built.

**Returns:** `Self` — `artifacts` itself if it already describes motion, otherwise motion artifacts with the same observation and nothing else.

**Implementation Details:**
- Key calls: `cls`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:166 (MotionStatechartNode.apply_artifacts)`

#### `MotionNodeArtifacts.geometry`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L141-L148`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L141-L148) (8 LOC)

```python
@cached_property
def geometry(self) -> GeometricConstraintBuilder
```

**Explanation:** Builder for high-level geometric constraints (point, vector, and rotation goals,
and Cartesian velocity limits) that writes into `constraints`.

**Returns:** `GeometricConstraintBuilder` — The builder for this collection of artifacts.

**Implementation Details:**
- Key calls: `GeometricConstraintBuilder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (20 sites) (cross-pkg: 0, intra-pkg: 20, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:91 (AlignPlanes.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:170 (CartesianPosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:339 (CartesianPositionTrajectory.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:614 (CartesianPositionStraight.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:622 (CartesianPositionStraight.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:630 (CartesianPositionStraight.build_artifacts)` (+14 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:199 (test_node_artifacts_geometry_writes_into_its_constraints)`

### Class `MotionStatechartNode`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L152-L236`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L152-L236) | **Bases:** `GiskardTickedNode` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 50 prod, 18 test

A node of a motion statechart, which may contribute constraints, an error signal and
debug expressions to motion control.

#### `MotionStatechartNode.create_structure_copy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L158-L159`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L158-L159) (2 LOC)

```python
def create_structure_copy(self) -> MotionStatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `MotionStatechartNode` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `StructureCopyMotionStatechartNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.create_structure_copy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.create_structure_copy`
- Overridden by: `giskardpy.motion_statechart.graph_node.Task.create_structure_copy`

#### `MotionStatechartNode.artifacts`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L162-L163`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L162-L163) (2 LOC)

```python
@property
def artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Read-only property returning `super().artifacts`.

**Returns:** `MotionNodeArtifacts` — What this node built.

**Implementation Details:**
- Key calls: `super`
- Raises: `NodeNotBuiltError` (If this node has not been built yet.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.artifacts`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:186 (MotionStatechartNode.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:222 (MotionStatechartNode.constraint_collection)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:229 (MotionStatechartNode.debug_expressions)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:236 (MotionStatechartNode.error_signal)`

#### `MotionStatechartNode.apply_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L165-L168`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L165-L168) (4 LOC)

```python
def apply_artifacts(self, *, artifacts: NodeArtifacts) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.apply_artifacts`):** Keeps what `build` returned, reading the observation from it.

A node without an observation expression keeps the observation of its last
tick, unless `on_tick` overwrites it.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `artifacts`: `NodeArtifacts` — What `build` returned.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().apply_artifacts`, `super`, `motion_artifacts.constraints.link_to_motion_statechart_node`, `MotionNodeArtifacts.from_node_artifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.apply_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.apply_artifacts`

#### `MotionStatechartNode.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L170-L177`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L170-L177) (8 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Describe this node in terms of constraints, observation and debug expressions.

**Returns:** `MotionNodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.monitors.cartesian_monitors.PoseReached.build_artifacts`, `giskardpy.motion_statechart.monitors.cartesian_monitors.PositionReached.build_artifacts`, `giskardpy.motion_statechart.monitors.cartesian_monitors.OrientationReached.build_artifacts`, `giskardpy.motion_statechart.monitors.cartesian_monitors.PointingAt.build_artifacts`, `giskardpy.motion_statechart.monitors.cartesian_monitors.VectorsAligned.build_artifacts`, `giskardpy.motion_statechart.monitors.cartesian_monitors.DistanceToLine.build_artifacts`, `giskardpy.motion_statechart.monitors.collision_monitors.ExternalCollisionDistanceMonitor.build_artifacts` (+42 more)

#### `MotionStatechartNode.compute_world_access`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L179-L215`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L179-L215) (37 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Inspects every DOF referenced by symbolic expressions in `artifacts.constraints.equality_constraints` and `inequality_constraints`, intersecting them with DOFs of connections that have active DOFs to classify `moved_degrees_of_freedom`, and recording `artifacts.error` DOFs plus non-moved constraint DOFs as `read_degrees_of_freedom`, then unions with `super().compute_world_access()`.

**Returns:** `WorldAccess` — What `cramph.node.StatechartNode.compute_world_access` returns, with the degrees of freedom of a connection with an active one that its constraints move, and the degrees of freedom its error reads or its constraints depend on but cannot move.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compute_world_access().union_with`, `super().compute_world_access`, `super`, `WorldAccess`, `WorldAccess.degrees_of_freedom_in_expression`, `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.compute_world_access`
- Overridden by: `giskardpy.motion_statechart.monitors.overwrite_state_monitors.SetOdometry.compute_world_access`, `giskardpy.motion_statechart.tasks.cartesian_tasks.HoldLink.compute_world_access`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:100 (SetOdometry.compute_world_access)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:791 (HoldLink.compute_world_access)`

#### `MotionStatechartNode.constraint_collection`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L218-L222`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L218-L222) (5 LOC)

```python
@property
def constraint_collection(self) -> ConstraintCollection
```

**Explanation:** Read-only property returning `self.artifacts.constraints`.

**Returns:** `ConstraintCollection` — The constraints this node built.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 8)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_control.py:214 (MotionControl._combine_constraint_collections_of_nodes)`, `giskardpy/src/giskardpy/qp/qp_controller.py:99 (QPController.__post_init__)`, `giskardpy/src/giskardpy/qp/qp_controller.py:125 (QPController._set_active_degrees_of_freedom)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:216 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:249 (QPDataSymbolic._assemble_inequality_constraints)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:127 (_equality_constraint_counts)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:644 (test_self_collision_avoidance_without_checked_body_combinations)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:910 (_weights)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:934 (test_self_collision_avoidance_avoids_every_checked_combination_in_one_task)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1019 (test_external_collision_avoidance_avoids_every_closest_object_in_one_task)` (+3 more)

#### `MotionStatechartNode.debug_expressions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L225-L229`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L225-L229) (5 LOC)

```python
@property
def debug_expressions(self) -> list[DebugExpression]
```

**Explanation:** Read-only property returning `self.artifacts.debug_expressions`.

**Returns:** `list[DebugExpression]` — The debug expressions registered by this node during build.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 14)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/debug_expression_publisher.py:259 (DebugExpressionPublishing.after_compile)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:88 (AlignPlanes.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/align_planes.py:89 (AlignPlanes.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:124 (CartesianTask.add_goal_and_current_debug_expressions)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:129 (CartesianTask.add_goal_and_current_debug_expressions)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:139 (FeatureFunctionGoal.build)` (+2 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2628 (TestDebugExpressions.test_cartesian_position)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2630 (TestDebugExpressions.test_cartesian_position)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2653 (TestDebugExpressions.test_cartesian_position_straight)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2655 (TestDebugExpressions.test_cartesian_position_straight)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2680 (TestDebugExpressions.test_cartesian_orientation)` (+9 more)

#### `MotionStatechartNode.error_signal`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L232-L236`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L232-L236) (5 LOC)

```python
@property
def error_signal(self) -> Scalar | None
```

**Explanation:** Read-only property returning `self.artifacts.error`.

**Returns:** `Scalar | None` — The error signal produced during build, if any.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overridden by: `giskardpy.motion_statechart.graph_node.ConvergingTask.error_signal`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:381 (ConvergingTask.error_signal)`

### Class `StructureCopyMotionStatechartNode`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L306-L310`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L306-L310) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 5 test

Stands in for a motion statechart node in a structure copy, see
`cramph.statechart.Statechart.create_structure_copy`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Task`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L314-L327`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L314-L327) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `HasWeightParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 8 prod, 12 test

Tasks are MotionStatechartNodes that add motion constraints.

A task stops holding what it reached the moment it is released, so its owner decides
when it succeeded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `plot_specifications` | `NodePlotSpec` | `plot_specification_field(NodePlotSpec.create_task_style)` |  |

#### `Task.create_structure_copy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L326-L327`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L326-L327) (2 LOC)

```python
def create_structure_copy(self) -> Task
```

**Explanation:** Implementation defined in source.

**Returns:** `Task` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `Task`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.create_structure_copy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.create_structure_copy`, `cramph.node.StatechartNode.create_structure_copy`

### Class `ConvergingTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L331-L397`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L331-L397) | **Bases:** `Task`, `HasThresholdParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 35 prod, 6 test

A task that drives a single scalar error towards zero and counts as having reached
its goal once that error is within `threshold`.

Reaching the goal is not by itself a reason to end: the same task is a milestone in
a sequence and an invariant to hold inside a goal that grasps something. Whatever
ends it reads what the task observes to decide whether it succeeded.

Subclasses declare the error rather than the observation, so that "reached the goal"
is defined in one place, and so that how fast the goal is being approached can be
measured. Tasks that enforce an invariant instead of converging, such as a velocity
limit or a collision predicate, are plain `Task` and write their own
observation.

#### `ConvergingTask.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L347-L358`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L347-L358) (12 LOC)

```python
def build(self) -> MotionNodeArtifacts
```

**Explanation:** Build the task and derive its observation from its error.

Being within `threshold` is what this task observes about the world, and
succeeding means reaching it, which is what any node is judged by.

**Returns:** `MotionNodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.goal_reached_at`, `isinstance`, `MissingErrorSignalError`, `super().build`, `super`
- Raises: `MissingErrorSignalError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Overrides: `cramph.node.StatechartNode.build`
- Overridden by: `giskardpy.motion_statechart.tasks.feature_functions.FeatureFunctionGoal.build`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:138 (FeatureFunctionGoal.build)`
- Test references: `test/coraplex_test/test_perception.py:1112 (test_detection_in_a_chart_corrects_a_reach_planned_before_it)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1963 (TestCartesianTasks.test_cartesian_position_straight_weighs_its_rows_by_its_weight)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2626 (TestDebugExpressions.test_cartesian_position)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2651 (TestDebugExpressions.test_cartesian_position_straight)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2678 (TestDebugExpressions.test_cartesian_orientation)` (+6 more)

#### `ConvergingTask.goal_reached_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L360-L365`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L360-L365) (6 LOC)

```python
def goal_reached_at(self, *, error: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `error`: `Scalar` — An error of this task, in its own units.

**Returns:** `Scalar` — Whether this task observes its goal as reached at that error.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:357 (ConvergingTask.build)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:204 (NoMonitoredTaskApproachingItsGoal._not_approaching)`

#### `ConvergingTask.build_artifacts`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L368-L374`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L368-L374) (7 LOC)

```python
@abstractmethod
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Add the motion constraints of this task and set
`MotionNodeArtifacts.error` to the error they drive to zero.

**Returns:** `MotionNodeArtifacts` — The artifacts describing this task.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `giskardpy.motion_statechart.tasks.align_planes.AlignPlanes.build_artifacts`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPosition.build_artifacts`, `giskardpy.motion_statechart.tasks.cartesian_tasks.DistanceAlongAxis.build_artifacts`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionTrajectory.build_artifacts`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionStraight.build_artifacts`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianOrientation.build_artifacts`, `giskardpy.motion_statechart.tasks.cylinder_insertion.StayOnLineTask.build_artifacts`, `giskardpy.motion_statechart.tasks.drive_tasks.BasePosition.build_artifacts` (+13 more)

#### `ConvergingTask.error_signal`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L377-L384`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L377-L384) (8 LOC)

```python
@property
def error_signal(self) -> Scalar
```

**Explanation:** Read-only property returning `error_signal`.

**Returns:** `Scalar` — The error signal produced during build.

**Implementation Details:**
- Key calls: `MissingErrorSignalError`, `super`
- Raises: `MissingErrorSignalError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 2)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.error_signal`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:397 (ConvergingTask.normalized_error)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:201 (NoMonitoredTaskApproachingItsGoal._not_approaching)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:565 (TestStallDetection.test_a_task_at_its_goal_is_not_approaching_one)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:878 (TestErrorDrivesObservation.test_normalized_error_is_one_at_the_threshold)`

#### `ConvergingTask.normalized_error`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L387-L397`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L387-L397) (11 LOC)

```python
@property
def normalized_error(self) -> Scalar
```

**Explanation:** The error divided by `threshold`, so that a value of at most 1 means the
goal is reached.

Dividing out the threshold makes errors of different tasks, and of different
units, comparable against a single convergence rate.

**Returns:** `Scalar` — The threshold relative error of this task.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:879 (TestErrorDrivesObservation.test_normalized_error_is_one_at_the_threshold)`

### Class `BindsGoalReferenceFrame`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L404-L527`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L404-L527) | **Bases:** `GiskardTickedNode`, `HasGoalBindingPolicyParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 0 test

A node whose goal is given in a frame that may move, and which reads where that
frame lies as `goal_binding_policy` says.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root_T_goal_reference_frame` | `HomogeneousTransformationMatrix \| None` | `field(default=None, init=False, repr=False)` | The pose of `goal_reference_frame` relative to `goal_binding_root`, as `goal_binding_policy` fixes it; None until this node is set up. |
| `_goal_reference_frame_binding` | `ForwardKinematicsBinding` | `field(init=False, repr=False)` | Fixes `root_T_goal_reference_frame` to the current pose of `goal_reference_frame`. |
| `_goal_binding_world_access` | `WorldAccess` | `field(default_factory=WorldAccess, init=False, repr=False)` | The degrees of freedom and frames the latest binding of the goal reference frame read. |

#### `BindsGoalReferenceFrame.goal_reference_frame`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L438-L441`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L438-L441) (4 LOC)

```python
@property
@abstractmethod
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.monitors.cartesian_monitors.PoseReached.goal_reference_frame`, `giskardpy.motion_statechart.monitors.cartesian_monitors.PositionReached.goal_reference_frame`, `giskardpy.motion_statechart.monitors.cartesian_monitors.OrientationReached.goal_reference_frame`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPosition.goal_reference_frame`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionTrajectory.goal_reference_frame`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionStraight.goal_reference_frame`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianOrientation.goal_reference_frame`, `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.goal_reference_frame` (+2 more)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:475 (BindsGoalReferenceFrame.set_up)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:501 (BindsGoalReferenceFrame._bind_goal_reference_frame)`

#### `BindsGoalReferenceFrame.goal_binding_root`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L445-L448`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L445-L448) (4 LOC)

```python
@property
@abstractmethod
def goal_binding_root(self) -> KinematicStructureEntity
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `KinematicStructureEntity` — The frame the pose of `goal_reference_frame` is read relative to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.monitors.cartesian_monitors.RootRelativeGoalMonitor.goal_binding_root`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianTask.goal_binding_root`, `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.goal_binding_root`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:475 (BindsGoalReferenceFrame.set_up)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:501 (BindsGoalReferenceFrame._bind_goal_reference_frame)`

#### `BindsGoalReferenceFrame._goal_reference_frame_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L451-L456`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L451-L456) (6 LOC)

```python
@property
def _goal_reference_frame_name(self) -> PrefixedName
```

**Explanation:** Read-only property returning `PrefixedName('root_T_goal_ref', str(self.name))`.

**Returns:** `PrefixedName` — The name the variables of `root_T_goal_reference_frame` are created under.

**Implementation Details:**
- Key calls: `PrefixedName`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:473 (BindsGoalReferenceFrame.set_up)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:397 (DrivenBaseGoal.expand)`

#### `BindsGoalReferenceFrame._root_T_goal_reference_frame_to_bind`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L458-L465`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L458-L465) (8 LOC)

```python
def _root_T_goal_reference_frame_to_bind(self) -> HomogeneousTransformationMatrix | None
```

**Explanation:** Implementation defined in source.

**Returns:** `HomogeneousTransformationMatrix | None` — The matrix `set_up` binds, or None to bind one over new variables.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._root_T_goal_reference_frame_to_bind`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:478 (BindsGoalReferenceFrame.set_up)`

#### `BindsGoalReferenceFrame.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L467-L481`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L467-L481) (15 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Bind `root_T_goal_reference_frame`.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._goal_reference_frame_binding`, `self.root_T_goal_reference_frame`
- Key calls: `self._bind_goal_reference_frame`, `ForwardKinematicsBinding`, `KinematicChain`, `self._root_T_goal_reference_frame_to_bind`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`
- Overridden by: `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionTrajectory.set_up`, `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionStraight.set_up`

#### `BindsGoalReferenceFrame.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L483-L491`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L483-L491) (9 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Differs from the inherited `on_start` in also binding the goal reference frame
again under `GoalBindingPolicy.Bind_on_start`, so the goal is read from
where that frame is each time the node starts.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._bind_goal_reference_frame`, `super().on_start`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`
- Overridden by: `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPositionStraight.on_start`

#### `BindsGoalReferenceFrame._bind_goal_reference_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L493-L515`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L493-L515) (23 LOC)

```python
def _bind_goal_reference_frame(self) -> None
```

**Explanation:** Fix `root_T_goal_reference_frame` to where the goal reference frame lies
now, and remember the degrees of freedom and frames between
`goal_binding_root` and `goal_reference_frame` that this read.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._goal_binding_world_access`
- Key calls: `WorldAccess`, `frozenset`, `self.context.world.compute_split_chain_of_connections`, `self._goal_reference_frame_binding.bind`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:481 (BindsGoalReferenceFrame.set_up)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:491 (BindsGoalReferenceFrame.on_start)`

#### `BindsGoalReferenceFrame.compute_world_access`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L517-L527`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L517-L527) (11 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldAccess` — What `cramph.node.StatechartNode.compute_world_access` returns, with the degrees of freedom and frames the latest binding of the goal reference frame read.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compute_world_access().union_with`, `super().compute_world_access`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.compute_world_access) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.compute_world_access`

### Class `EndMotion`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L531-L573`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L531-L573) | **Bases:** `EndStatechart` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 14 prod, 50 test

Ends the motion once the world has settled.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_convergence_threshold` | `float` | `0.01` | Fraction of a degree of freedom's maximum velocity below which it is considered settled.  Only used while at least one active degree of freedom exists; see `build`. |
| `minimum_threshold` | `float` | `0.01` | Lower bound for the per-degree-of-freedom velocity threshold. |
| `maximum_threshold` | `float` | `0.06` | Upper bound for the per-degree-of-freedom velocity threshold. |

#### `EndMotion.create_structure_copy`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L554-L555`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L554-L555) (2 LOC)

```python
def create_structure_copy(self) -> EndMotion
```

**Explanation:** Implementation defined in source.

**Returns:** `EndMotion` — A node of the base class of this node's kind, with the same name and owners, see `cramph.statechart.Statechart.create_structure_copy`.

**Implementation Details:**
- Key calls: `EndMotion`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.create_structure_copy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.EndStatechart.create_structure_copy`, `cramph.node.StatechartNode.create_structure_copy`

#### `EndMotion.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/graph_node.py:L557-L573`](../../../../../../giskardpy/src/giskardpy/motion_statechart/graph_node.py#L557-L573) (17 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Reports "done" only once the world has actually settled, so the motion isn't cut
short while the controller is still commanding nonzero velocity.

> **Note:** If the world has no active degrees of freedom, there is nothing to
    converge, so this reports done immediately once running, same as before.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `NodeArtifacts`, `velocity_convergence_expression`, `super().build_artifacts`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.EndStatechart.build_artifacts, cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.EndStatechart.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
