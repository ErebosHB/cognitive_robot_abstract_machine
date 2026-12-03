[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.cartesian_tasks`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py) (1039 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 12 classes, 0 top-level functions, 36 total functions/methods (36 active, 0 test-only, 0 unreferenced)

## Overview

Defines the primary Cartesian motion task family built on `ConvergingTask`, `Task`, and `Parallel`: `CartesianTask`, `CartesianPosition`, `DistanceAlongAxis`, `CartesianPositionTrajectory` (dense waypoint tracking with look-ahead projection), `CartesianPositionStraight` (straight-line progress + higher-weighted lateral restoration), `CartesianOrientation`, `CartesianPose`, `CartesianPoseStraight`, `HoldLink`/`HoldOrientation`/`HoldPose` (pose-holding invariants marking DOFs as held), and `RigidCoupling` (9-row zero-velocity horizon coupling).

> **Module docstring:** Tasks moving or holding a tip link relative to a root link in Cartesian space, and the
nodes limiting how fast it moves.

## Contents

- **Classes:** [`CartesianTask`](#class-cartesiantask) (4 methods), [`CartesianPosition`](#class-cartesianposition) (2 methods), [`DistanceAlongAxis`](#class-distancealongaxis) (1 methods), [`CartesianPositionTrajectory`](#class-cartesianpositiontrajectory) (11 methods), [`CartesianPositionStraight`](#class-cartesianpositionstraight) (4 methods), [`CartesianOrientation`](#class-cartesianorientation) (2 methods), [`CartesianPose`](#class-cartesianpose) (2 methods), [`HoldLink`](#class-holdlink) (5 methods), [`HoldOrientation`](#class-holdorientation) (1 methods), [`HoldPose`](#class-holdpose) (1 methods), [`RigidCoupling`](#class-rigidcoupling) (2 methods), [`CartesianPoseStraight`](#class-cartesianposestraight) (1 methods)

## Classes

### Class `CartesianTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L76-L135`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L76-L135) | **Bases:** `ConvergingTask`, `BindsGoalReferenceFrame`, `HasKinematicChainParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 9 prod, 3 test

Base class for all cartesian tasks, which drive the tip of `kinematic_chain`
towards a goal expressed relative to its root.

> **Note:** subclasses describe their goal by implementing `build_artifacts`.

#### `CartesianTask.GOAL_COLOR`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L90-L94`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L90-L94) (5 LOC)

```python
@classproperty
def GOAL_COLOR(cls) -> Color
```

**Explanation:** Class-level property returning `Color.from_rgba(red=0.0, green=1.0, blue=0.0, opacity=1.0)`.

**Returns:** `Color` — The color of the goal debug expression marker (green).

**Implementation Details:**
- Key calls: `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:126 (CartesianTask.add_goal_and_current_debug_expressions)`
- Test references: `test/giskardpy_test/test_motion_statechart/debug_expression_helpers.py:6 (<module>)`

#### `CartesianTask.CURRENT_COLOR`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L97-L101`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L97-L101) (5 LOC)

```python
@classproperty
def CURRENT_COLOR(cls) -> Color
```

**Explanation:** Class-level property returning `Color.from_rgba(red=1.0, green=0.0, blue=0.0, opacity=1.0)`.

**Returns:** `Color` — The color of the current debug expression marker (red).

**Implementation Details:**
- Key calls: `Color.from_rgba`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:133 (CartesianTask.add_goal_and_current_debug_expressions)`
- Test references: `test/giskardpy_test/test_motion_statechart/debug_expression_helpers.py:11 (<module>)`

#### `CartesianTask.goal_binding_root`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L104-L105`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L104-L105) (2 LOC)

```python
@property
def goal_binding_root(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.kinematic_chain.root`.

**Returns:** `KinematicStructureEntity` — The frame the pose of `goal_reference_frame` is read relative to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_binding_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_binding_root`

#### `CartesianTask.add_goal_and_current_debug_expressions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L107-L135`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L107-L135) (29 LOC)

```python
def add_goal_and_current_debug_expressions(self, *, artifacts: MotionNodeArtifacts, goal: SpatialType, current: SpatialType) -> None
```

**Explanation:** Appends two `DebugExpression` entries named `<self.name>/goal` (green) and `<self.name>/current` (red) to `artifacts.debug_expressions` so goal and live tip poses/points/vectors can be visualized side by side in RViz.

**Contract (Docstring):** Register a goal and a current spatial expression for visualization.

The expressions are named `<task name>/goal` and `<task name>/current` and
colored green and red respectively, so they can be told apart in RViz.

**Parameters:**
- `artifacts`: `MotionNodeArtifacts` — The node artifacts the debug expressions are appended to.
- `goal`: `SpatialType` — The spatial expression describing the desired state.
- `current`: `SpatialType` — The spatial expression describing the current state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `artifacts.debug_expressions.append`, `DebugExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:177 (CartesianPosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:346 (CartesianPositionTrajectory.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:639 (CartesianPositionStraight.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:689 (CartesianOrientation.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:72 (Pointing.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/pointing.py:138 (PointingCone.build_artifacts)`

### Class `CartesianPosition`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L139-L182`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L139-L182) | **Bases:** `CartesianTask`, `HasGoalPointParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 50 test

Move a tip link to a goal position in 3D space, with an error in meters.

This task controls only the position (x, y, z) of the tip link, not its orientation.

> **Warning:** This task does not constrain orientation.

#### `CartesianPosition.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L151-L152`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L151-L152) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_point.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`
- Test references: `test/giskardpy_test/test_motion_statechart/test_parameter_mixins.py:516 (test_the_goal_reference_frame_is_the_frame_of_the_goal)`

#### `CartesianPosition.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L154-L182`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L154-L182) (29 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Expresses `goal_point` in `kinematic_chain.root` via `root_T_goal_reference_frame @ goal_point`, computes symbolic forward kinematics `root_P_current`, registers 3D straight-line-capped point constraints via `add_point_goal_constraints`, attaches goal/current debug expressions, and sets `artifacts.error` to their Euclidean distance.

**Contract (Docstring):** Build motion constraints for reaching the goal position.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance between the tip and the goal point.

**Implementation Details:**
- Key calls: `root_P_goal.euclidean_distance`, `self.add_goal_and_current_debug_expressions`, `artifacts.geometry.add_point_goal_constraints`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `DistanceAlongAxis`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L186-L233`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L186-L233) | **Bases:** `ConvergingTask`, `HasRootLinkParameter`, `HasTipPointParameter`, `HasReferencePointParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 14 test

Move two points, each fixed on a link of its own, until they stand a given distance
apart along an axis, leaving them free in every other direction.

Both links may move. The axis is fixed in `root_link`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis` | `Vector3` | *(required)* | The unit direction the distance is measured along, in `root_link`. |
| `distance` | `float` | *(required)* | How far, in metres, `tip_point` is to stand from `reference_point` along `axis`; negative where it is to stand against the axis. |

#### `DistanceAlongAxis.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L211-L233`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L211-L233) (23 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`):** Add the motion constraints of this task and set
`MotionNodeArtifacts.error` to the error they drive to zero.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is how far the distance along `axis` lies from `distance`.

**Implementation Details:**
- Key calls: `sm.abs`, `artifacts.constraints.add_equality_constraint`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `CartesianPositionTrajectory`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L237-L534`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L237-L534) | **Bases:** `CartesianTask`, `HasGoalPointsParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 18 test

Move a tip link along `goal_points` to the last one, with an error in meters.

> **Warning:** the trajectory is assumed to be dense and smooth.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_goal_points_np` | `np.ndarray` | `field(init=False, repr=False)` | Goal points in numpy format. |
| `maximum_skip_ahead` | `int \| None` | `None` | This limits how many points can be skipped in very dense trajectories.  Setting this number is required if your trajectory contains loops. |
| `look_ahead_distance` | `float` | `0.01` | Distance from the current position to tracking target.  Increasing this value can increase the tracking velocity, but might reduce tracking accuracy. |
| `goal_reference_frame_P_current_target_point` | `Point3` | `field(init=False, repr=False)` | Symbolic expression representing the current target point in the goal reference frame. |
| `remaining_distance` | `FloatVariable` | `field(init=False, repr=False)` | Distance left to travel along the trajectory, rewritten every control cycle. |
| `current_index` | `int` | `0` | Current index in the goal points array. |
| `_compiled_goal_reference_frame_P_tip` | `CompiledFunction` | `field(init=False, repr=False)` | Compiled function representing the goal reference frame position in the tip frame. |

#### `CartesianPositionTrajectory.goal_reference_frame`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L290-L299`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L290-L299) (10 LOC)

```python
@cached_property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Cached property returning `reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Implementation Details:**
- Key calls: `GoalPointsReferenceFrameMismatchError`
- Raises: `GoalPointsReferenceFrameMismatchError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:526 (CartesianPositionTrajectory._init_goal_reference_frame_P_current_target_point)`

#### `CartesianPositionTrajectory._goal_points_to_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L301-L304`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L301-L304) (4 LOC)

```python
def _goal_points_to_np(self)
```

**Explanation:** Converts the list of homogeneous `Point3` waypoints in `self.goal_points` into a `(N, 3)` NumPy array (`self._goal_points_np`) by dropping the homogeneous fourth coordinate from each point.

**Implementation Details:**
- Mutates state: `self._goal_points_np`
- Key calls: `np.array`, `point.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:311 (CartesianPositionTrajectory.set_up)`

#### `CartesianPositionTrajectory.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L306-L317`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L306-L317) (12 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Register the target point on the trajectory and the distance left to travel.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._init_remaining_distance`, `self._init_goal_reference_frame_P_current_target_point`, `self._goal_points_to_np`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`, `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.set_up`

#### `CartesianPositionTrajectory.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L319-L352`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L319-L352) (34 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Builds point-goal constraints pulling the tip toward the mutable `FloatVariable`-backed `goal_reference_frame_P_current_target_point`, adds goal/current debug expressions, compiles the fast NumPy tip-position evaluator via `compile_current_point_on_tick()`, and assigns `self.remaining_distance` as `artifacts.error`.

**Contract (Docstring):** Build motion constraints that pull the tip along the trajectory.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance still to travel along the trajectory, which only `on_tick` can compute because it depends on how far along the trajectory the tip already is.

**Implementation Details:**
- Key calls: `self.compile_current_point_on_tick`, `self.add_goal_and_current_debug_expressions`, `artifacts.geometry.add_point_goal_constraints`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `CartesianPositionTrajectory._init_remaining_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L354-L372`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L354-L372) (19 LOC)

```python
def _init_remaining_distance(self, *, float_variable_data: FloatVariableData) -> None
```

**Explanation:** Create the variable holding the distance left to travel along the trajectory and
seed it with the full trajectory length.

**Parameters:**
- `float_variable_data`: `FloatVariableData` — The data the variable is registered with.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.remaining_distance`
- Key calls: `float_variable_data.set_value`, `self._distance_left_from`, `float_variable_data.register_expression`, `FloatVariable`, `str`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:315 (CartesianPositionTrajectory.set_up)`

#### `CartesianPositionTrajectory._distance_left_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L374-L392`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L374-L392) (19 LOC)

```python
def _distance_left_from(self, *, index: int, goal_reference_frame_P_tip_np: np.ndarray) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `index`: `int` — Index of the trajectory point the tip is currently at.
- `goal_reference_frame_P_tip_np`: `np.ndarray` — Current tip position in the goal reference frame.

**Returns:** `float` — Distance from the tip to the trajectory point at `index`, plus the length of the trajectory remaining after it.

**Implementation Details:**
- Key calls: `float`, `segment_lengths.sum`, `np.linalg.norm`, `len`, `np.diff`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:369 (CartesianPositionTrajectory._init_remaining_distance)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:505 (CartesianPositionTrajectory.on_tick)`

#### `CartesianPositionTrajectory.compile_current_point_on_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L394-L424`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L394-L424) (31 LOC)

```python
def compile_current_point_on_tick(self) -> None
```

**Explanation:** Composes symbolic `goal_reference_frame_T_tip = root_T_goal_reference_frame.inverse() @ root_T_tip`, extracts its 3D translation, compiles it into `self._compiled_goal_reference_frame_P_tip` with memory-view bindings to `world.state.positions` and `float_variable_data` for low-overhead per-tick evaluation.

**Contract (Docstring):** Computing the current point relative to the goal reference frame is expensive,
this method turns it into a compiled expression.

> **Warning:** Every build binds a new compiled function to the float variable data, and
    `krrood.symbolic_math.float_variable_data.FloatVariableData.bind_argument`
    never releases the one bound by the previous build. A statechart that builds its nodes again
    after a change of the world structure therefore keeps one stale compiled function per rebuild.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._compiled_goal_reference_frame_P_tip`
- Key calls: `self.context.float_variable_data.bind_argument`, `self._compiled_goal_reference_frame_P_tip.bind_args_to_memory_view`, `goal_reference_frame_P_tip.compile`, `VariableParameters.from_lists`, `self.root_T_goal_reference_frame.inverse`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:350 (CartesianPositionTrajectory.build_artifacts)`

#### `CartesianPositionTrajectory._update_trajectory_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L426-L443`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L426-L443) (18 LOC)

```python
def _update_trajectory_index(self, *, goal_reference_frame_P_tip_np: np.ndarray)
```

**Explanation:** Search for the closest point in the trajectory to the current position, without
going backwards.

**Parameters:**
- `goal_reference_frame_P_tip_np`: `np.ndarray` — the current position in the goal reference frame as a 3d numpy array.

**Implementation Details:**
- Mutates state: `self.current_index`
- Key calls: `int`, `np.argmin`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:493 (CartesianPositionTrajectory.on_tick)`

#### `CartesianPositionTrajectory._compute_target_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L445-L482`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L445-L482) (38 LOC)

```python
def _compute_target_point(self, *, goal_reference_frame_P_tip_np: np.ndarray) -> np.ndarray
```

**Explanation:** Projects the current tip position onto the active trajectory segment `(p_current, p_next)` clamped to `[0, tangent_norm]` and returns a carrot target `look_ahead_distance` ahead along the unit tangent (or the final waypoint once at the end, guarding against zero-length segments).

**Contract (Docstring):** Computes a target point at a fixed distance away from the current position
projected onto the trajectory.

This ensures a constant velocity and pulls the tip onto the trajectory.

**Parameters:**
- `goal_reference_frame_P_tip_np`: `np.ndarray` — the current position in the goal reference frame as a 3d numpy array.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.clip`, `np.dot`, `np.linalg.norm`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:496 (CartesianPositionTrajectory.on_tick)`

#### `CartesianPositionTrajectory.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L484-L510`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L484-L510) (27 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation:** Evaluates the tip's current position in the goal reference frame, advances `self.current_index` monotonically via `_update_trajectory_index`, computes the look-ahead target point, and writes both `goal_reference_frame_P_current_target_point` and `_distance_left_from(...)` into `context.float_variable_data`.

**Contract (Docstring):** Update the target point on the trajectory and the distance left to travel.

The observation follows from that distance, so it is one control cycle behind.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`, `self._distance_left_from`, `self._compute_target_point`, `self._update_trajectory_index`, `self._compiled_goal_reference_frame_P_tip.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

#### `CartesianPositionTrajectory._init_goal_reference_frame_P_current_target_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L512-L534`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L512-L534) (23 LOC)

```python
def _init_goal_reference_frame_P_current_target_point(self, *, float_variable_data: FloatVariableData)
```

**Explanation:** Initialize the symbolic expression representing the current target point in the
goal reference frame.

**Parameters:**
- `float_variable_data`: `FloatVariableData` — The FloatVariableData instance to register the expression with.

**Implementation Details:**
- Mutates state: `self.goal_reference_frame_P_current_target_point`
- Key calls: `float_variable_data.set_value`, `self.goal_points[self.current_index].to_np`, `float_variable_data.register_expression`, `Point3.create_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:312 (CartesianPositionTrajectory.set_up)`

### Class `CartesianPositionStraight`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L538-L644`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L538-L644) | **Bases:** `CartesianTask`, `HasGoalPointParameter`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 21 test

Move a tip link to a goal position along a straight line, with an error in meters.

Unlike CartesianPosition, this task constrains the tip link to move in a straight
line towards the goal, useful for tasks requiring linear trajectories.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Cost of falling behind on the line; leaving the line costs `lateral_weight_factor` times as much. |
| `_line_start_binding` | `ForwardKinematicsBinding` | `field(init=False)` | Binding for the tip pose the line starts at. |
| `lateral_weight_factor` | `float` | `2` | How much more expensive leaving the line is than falling behind on it. |

#### `CartesianPositionStraight.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L549-L550`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L549-L550) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_point.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `CartesianPositionStraight.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L566-L576`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L566-L576) (11 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Bind the pose the line starts at, which the constraints are described against.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._line_start_binding`
- Key calls: `self._line_start_binding.bind`, `ForwardKinematicsBinding`, `PrefixedName`, `str`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`, `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.set_up`

#### `CartesianPositionStraight.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L578-L587`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L578-L587) (10 LOC)

```python
def on_start(self) -> None
```

**Explanation:** Start the line at the pose the tip has now.

A line starts where the tip is when the motion begins, no matter how much
earlier the statechart was built, and independently of
`goal_binding_policy`, which only decides when the goal is computed.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._line_start_binding.bind`, `super().on_start`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`, `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.on_start`

#### `CartesianPositionStraight.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L589-L644`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L589-L644) (56 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Constructs an orthonormal line frame `root_R_line` whose x-axis points from the start-bound tip position `_line_start_binding` to `root_P_goal`, transforms travelled displacement into that frame, and adds three scalar position constraints: progress along x (`weight`) and zero lateral deviation along y and z (`weight * lateral_weight_factor`), with Euclidean distance to goal as `artifacts.error`.

**Contract (Docstring):** Build motion constraints for reaching the goal along a straight line.

The tip is driven along the line from the pose the motion starts at to the goal,
and back onto that line whenever it strays.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance between the tip and the goal point.

**Implementation Details:**
- Key calls: `root_P_goal.euclidean_distance`, `self.add_goal_and_current_debug_expressions`, `artifacts.geometry.add_position_constraint`, `root_R_line.inverse`, `RotationMatrix.from_x_axis`, `root_V_line.scale`, `root_V_line.norm`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `CartesianOrientation`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L648-L698`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L648-L698) | **Bases:** `CartesianTask`, `HasGoalOrientationParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 35 test

Rotate a tip link to match a goal orientation, with an error in radians.

This task controls only the orientation (roll, pitch, yaw) of the tip link,
not its position.

> **Warning:** This task does not constrain position.

#### `CartesianOrientation.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L661-L662`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L661-L662) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_orientation.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `CartesianOrientation.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L664-L698`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L664-L698) (35 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Transforms `goal_orientation` into `kinematic_chain.root`, computes symbolic tip orientation `root_R_current`, registers quaternion rotation constraints via `add_rotation_goal_constraints`, attaches goal/current pose debug frames anchored at the tip's current position, and sets `artifacts.error` to `abs(rotational_distance)`.

**Contract (Docstring):** Build motion constraints for reaching the goal orientation.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the angle between the tip orientation and the goal orientation.

**Implementation Details:**
- Key calls: `sm.abs`, `root_R_current.rotational_distance`, `self.add_goal_and_current_debug_expressions`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `artifacts.geometry.add_rotation_goal_constraints`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `CartesianPose`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L702-L760`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L702-L760) | **Bases:** `GiskardTickedNode`, `Parallel`, `HasKinematicChainParameter`, `HasGoalPoseParameter`, `HasGoalBindingPolicyParameter`, `HasPositionThresholdParameter`, `HasOrientationThresholdParameter`, `HasCruiseLinearVelocityParameter`, `HasCruiseAngularVelocityParameter`, `HasWeightParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 29 prod, 50 test

This goal will use `kinematic_chain` to move its tip into the 6D
`goal_pose`.

Position and orientation are separate tasks, because an error in meters and an error
in radians cannot be compared against one threshold. This goal is the parallel
holding both, together with any node it is handed, such as a speed cap or a
collision allowance accompanying the motion.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The position and the orientation task, followed by the nodes this goal was handed. |

#### `CartesianPose.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L729-L735`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L729-L735) (7 LOC)

```python
def expand(self) -> None
```

**Explanation:** Create the position and the orientation task, before the nodes this goal was
handed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `self.create_tasks`, `self._insert_at`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `CartesianPose.create_tasks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L737-L760`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L737-L760) (24 LOC)

```python
def create_tasks(self) -> list[MotionStatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[MotionStatechartNode]` — The position and the orientation task.

**Implementation Details:**
- Key calls: `CartesianPosition`, `CartesianOrientation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPoseStraight.create_tasks`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:734 (CartesianPose.expand)`

### Class `HoldLink`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L764-L864`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L764-L864) | **Bases:** `Task`, `HasKinematicChainParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 0 test

Keeps the tip of `kinematic_chain` as it was relative to its root when this
task started, and observes whether it still is. It holds an invariant rather than
closing on a goal, so it reports no progress.

> **Note:** Unlike `CartesianPose`, it names no pose: the pose to keep is the
    one the link is already at.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Above collision avoidance by default, because a link is held against whatever would otherwise move it, and buying clearance by moving it is the motion this prevents. |
| `_pose_to_keep` | `ForwardKinematicsBinding` | `field(init=False, repr=False)` | The pose of the link bound when this task starts. |

#### `HoldLink.compute_world_access`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L785-L791`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L785-L791) (7 LOC)

```python
def compute_world_access(self) -> WorldAccess
```

**Explanation:** Implementation defined in source.

**Returns:** `WorldAccess` — What `giskardpy.motion_statechart.graph_node.MotionStatechartNode.compute_world_access` returns, with what its constraints move counted as held, since they keep it where it was.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().compute_world_access().treat_moved_as_held`, `super().compute_world_access`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.MotionStatechartNode.compute_world_access, cramph.node.StatechartNode.compute_world_access) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.compute_world_access`, `cramph.node.StatechartNode.compute_world_access`

#### `HoldLink.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L793-L803`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L793-L803) (11 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Bind the pose the link is held at.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._pose_to_keep`
- Key calls: `self._pose_to_keep.bind`, `ForwardKinematicsBinding`, `PrefixedName`, `str`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `HoldLink.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L805-L806`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L805-L806) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._pose_to_keep.bind`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `HoldLink._hold_orientation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L808-L836`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L808-L836) (29 LOC)

```python
def _hold_orientation(self, *, artifacts: MotionNodeArtifacts, cruise_velocity: float, threshold: float) -> Scalar
```

**Explanation:** Reads symbolic `root_R_tip` and the start-bound orientation `_pose_to_keep.root_T_tip.rotation_matrix`, registers rotation constraints named `orientation` to restore any drift, and returns a boolean symbolic expression checking whether rotational distance stays within `threshold`.

**Contract (Docstring):** Constrain the chain to the orientation bound when this task started.

**Parameters:**
- `artifacts`: `MotionNodeArtifacts` — The artifacts the constraints are added to.
- `cruise_velocity`: `float` — How fast the orientation is restored, in rad/s.
- `threshold`: `float` — The angle in radians up to which the link counts as held.

**Returns:** `Scalar` — Whether the link is within `threshold` of that orientation.

**Implementation Details:**
- Key calls: `sm.abs`, `root_R_tip.rotational_distance`, `artifacts.geometry.add_rotation_goal_constraints`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:884 (HoldOrientation.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:912 (HoldPose.build_artifacts)`

#### `HoldLink._hold_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L838-L864`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L838-L864) (27 LOC)

```python
def _hold_position(self, *, artifacts: MotionNodeArtifacts, cruise_velocity: float, threshold: float) -> Scalar
```

**Explanation:** Reads symbolic `root_P_tip` and the start-bound position `_pose_to_keep.root_T_tip.position`, registers 3D point constraints named `position` to resist positional drift, and returns a boolean symbolic expression checking whether Euclidean distance stays within `threshold`.

**Contract (Docstring):** Constrain the chain to the position bound when this task started.

**Parameters:**
- `artifacts`: `MotionNodeArtifacts` — The artifacts the constraints are added to.
- `cruise_velocity`: `float` — How fast the position is restored, in m/s.
- `threshold`: `float` — The distance in meters up to which the link counts as held.

**Returns:** `Scalar` — Whether the link is within `threshold` of that position.

**Implementation Details:**
- Key calls: `root_P_tip_when_started.euclidean_distance`, `artifacts.geometry.add_point_goal_constraints`, `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:917 (HoldPose.build_artifacts)`

### Class `HoldOrientation`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L868-L889`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L868-L889) | **Bases:** `HoldLink`, `HasThresholdParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 16 test

Keeps a link in the orientation it had when this task started, leaving it free to
move.

Its threshold is an angle in radians.

#### `HoldOrientation.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L878-L889`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L878-L889) (12 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, which observes whether the link is within `threshold` of the orientation it started at.

**Implementation Details:**
- Key calls: `self._hold_orientation`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `HoldPose`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L893-L923`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L893-L923) | **Bases:** `HoldLink`, `HasPositionThresholdParameter`, `HasOrientationThresholdParameter`, `HasCruiseLinearVelocityParameter`, `HasCruiseAngularVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 24 test

Keeps a link at the pose it had when this task started.

#### `HoldPose.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L904-L923`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L904-L923) (20 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, which observes whether the link is within `position_threshold` and `orientation_threshold` of the pose it started at.

**Implementation Details:**
- Key calls: `sm.logic_and`, `self._hold_orientation`, `self._hold_position`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `RigidCoupling`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L927-L996`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L927-L996) | **Bases:** `Task`, `HasKinematicChainParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 4 test

Keeps the tip of `kinematic_chain` at rest relative to its root at every step
of the predicted trajectory, so that neither moves without the other.

An invariant rather than a goal: it observes nothing and is always true.

> **Warning:** It adds one constraint per step of the prediction horizon for each of
    its nine rows, which makes the optimization problem larger.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Task priority relative to other tasks. |

#### `RigidCoupling.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L946-L975`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L946-L975) (30 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Composes symbolic `root_T_tip` and calls `_keep_at_rest` on `position`, `x_axis`, and `y_axis` to add nine zero-velocity equality constraints enforced across every prediction horizon step, while setting `artifacts.observation = const_true()`.

**Contract (Docstring):** Constrain the velocity of the position and of two axes of the tip of
`kinematic_chain`, relative to its root, to zero.

**Returns:** `MotionNodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `sm.Scalar.const_true`, `self._keep_at_rest`, `root_R_tip.y_vector`, `root_R_tip.x_vector`, `self.context.world.compose_forward_kinematics_expression`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `RigidCoupling._keep_at_rest`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L977-L996`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L977-L996) (20 LOC)

```python
def _keep_at_rest(self, *, artifacts: MotionNodeArtifacts, vector: Point3 | Vector3, velocity_scale: float, name: str) -> None
```

**Explanation:** Constrain the velocity of every coordinate of `vector` to zero at every step of
the predicted trajectory.

**Parameters:**
- `artifacts`: `MotionNodeArtifacts`
- `vector`: `Point3 | Vector3`
- `velocity_scale`: `float`
- `name`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `artifacts.constraints.add_velocity_eq_constraint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:956 (RigidCoupling.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:962 (RigidCoupling.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:968 (RigidCoupling.build_artifacts)`

### Class `CartesianPoseStraight`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L1003-L1039`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L1003-L1039) | **Bases:** `CartesianPose` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 17 test

Differs from
`giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose` in moving
the tip link along a straight line towards the goal position.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `weight` | `float` | `DefaultWeights.WEIGHT_ABOVE_COLLISION_AVOIDANCE` | Above collision avoidance by default. |

#### `CartesianPoseStraight.create_tasks`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:L1015-L1039`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py#L1015-L1039) (25 LOC)

```python
def create_tasks(self) -> list[MotionStatechartNode]
```

**Explanation:** Overrides `CartesianPose.create_tasks` to return a `CartesianPositionStraight` task paired with a `CartesianOrientation` task sharing the goal pose, binding policy, thresholds, cruise velocities, and weight. Invoked cross-package by `coraplex` (`MoveStretchToolCenterPointInAStraightLine.apply`).

**Returns:** `list[MotionStatechartNode]` — New position and orientation tasks reaching `goal_pose`, the position along a straight line.

**Implementation Details:**
- Key calls: `CartesianPositionStraight`, `CartesianOrientation`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.cartesian_tasks.CartesianPose.create_tasks`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/robot_specific_plan_transformations.py:205 (MoveStretchToolCenterPointInAStraightLine.apply)`
