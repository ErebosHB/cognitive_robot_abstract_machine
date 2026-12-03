[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.drive_tasks`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py) (509 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 10 classes, 0 top-level functions, 28 total functions/methods (28 active, 0 test-only, 0 unreferenced)

## Overview

Defines mobile-base navigation tasks and composite goals relative to the drive's live parent body (`DrivenBaseTask`, `BasePosition`, `DrivenBaseRotation`, `BaseOrientation`, `BaseHeading`, `BaseTurnTowardsGoalPosition`, `MobileBasePoseGoal`, `DrivenBaseGoal`, `HolonomicBaseGoal`, and the 3-step `DifferentialDriveBaseGoal` sequence: turn-in-place -> drive with heading -> final orientation). Re-roots `ForwardKinematicsBinding` automatically if the base is reparented mid-statechart.

> **Module docstring:** Tasks moving the base a drive carries along the floor and about the vertical, relative
to the parent of that drive, and the nodes putting the base of a robot at a pose.

## Contents

- **Classes:** [`DrivenBaseTask`](#class-drivenbasetask) (3 methods), [`BasePosition`](#class-baseposition) (1 methods), [`DrivenBaseRotation`](#class-drivenbaserotation) (2 methods), [`BaseOrientation`](#class-baseorientation) (1 methods), [`BaseHeading`](#class-baseheading) (2 methods), [`BaseTurnTowardsGoalPosition`](#class-baseturntowardsgoalposition) (4 methods), [`MobileBasePoseGoal`](#class-mobilebaseposegoal) (1 methods), [`DrivenBaseGoal`](#class-drivenbasegoal) (10 methods), [`HolonomicBaseGoal`](#class-holonomicbasegoal) (2 methods), [`DifferentialDriveBaseGoal`](#class-differentialdrivebasegoal) (2 methods)

## Classes

### Class `DrivenBaseTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L61-L104`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L61-L104) | **Bases:** `ConvergingTask`, `HasGoalPoseParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 4 test

Moves the base a drive carries towards `goal_pose`, relative to the parent of
the drive as it is whenever the task is built.

A base moved under another parent while the statechart runs is therefore driven
relative to that parent, and the joints above the drive are never moved for it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `driven_body` | `KinematicStructureEntity` | *(required)* | The body the drive carries. |
| `parent_T_goal_reference_frame` | `HomogeneousTransformationMatrix` | *(required)* | The pose of the reference frame of `goal_pose` relative to the parent of the drive, as the goal running this task fixed it. |

#### `DrivenBaseTask.drive_parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L82-L86`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L82-L86) (5 LOC)

```python
@property
def drive_parent(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.driven_body.parent_kinematic_structure_entity`.

**Returns:** `KinematicStructureEntity` — The body the drive carrying `driven_body` is attached to now.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:94 (DrivenBaseTask.parent_T_goal)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:103 (DrivenBaseTask.parent_T_base)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:206 (BaseHeading.parent_R_goal)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:205 (BaseHeading.parent_R_goal)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:241 (BaseTurnTowardsGoalPosition.set_up)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:258 (BaseTurnTowardsGoalPosition.build_artifacts)` (+1 more)

#### `DrivenBaseTask.parent_T_goal`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L89-L95`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L89-L95) (7 LOC)

```python
@property
def parent_T_goal(self) -> Pose
```

**Explanation:** Read-only property returning `parent_T_goal`.

**Returns:** `Pose` — `goal_pose` relative to `drive_parent`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:120 (BasePosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:186 (BaseOrientation.parent_R_goal)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:199 (BaseHeading.parent_R_goal)`

#### `DrivenBaseTask.parent_T_base`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L97-L104`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L97-L104) (8 LOC)

```python
def parent_T_base(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Implementation defined in source.

**Returns:** `HomogeneousTransformationMatrix` — The pose of `driven_body` relative to `drive_parent`, over the degrees of freedom of the drive.

**Implementation Details:**
- Key calls: `self.context.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:121 (BasePosition.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:161 (DrivenBaseRotation.build_artifacts)`

### Class `BasePosition`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L108-L136`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L108-L136) | **Bases:** `DrivenBaseTask`, `HasCruiseVelocityParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 4 test

Drives the base along the floor to below the position of `goal_pose`, with an
error in meters.

#### `BasePosition.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L114-L136`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L114-L136) (23 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`):** Add the motion constraints of this task and set
`MotionNodeArtifacts.error` to the error they drive to zero.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the distance along the floor between the base and the goal position.

**Implementation Details:**
- Key calls: `parent_V_base_to_goal.norm`, `artifacts.geometry.add_position_constraint`, `self.parent_T_base`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `DrivenBaseRotation`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L140-L174`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L140-L174) | **Bases:** `DrivenBaseTask`, `HasCruiseAngularVelocityParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Turns the base about the vertical until it faces the way the orientation
`parent_R_goal` describes does, with an error in radians.

#### `DrivenBaseRotation.parent_R_goal`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L147-L153`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L147-L153) (7 LOC)

```python
@abstractmethod
def parent_R_goal(self, *, parent_T_base: HomogeneousTransformationMatrix) -> RotationMatrix
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `parent_T_base`: `HomogeneousTransformationMatrix` — The pose of the base relative to the drive's parent.

**Returns:** `RotationMatrix` — The orientation the base should have, relative to the drive's parent.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.drive_tasks.BaseOrientation.parent_R_goal`, `giskardpy.motion_statechart.tasks.drive_tasks.BaseHeading.parent_R_goal`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:163 (DrivenBaseRotation.build_artifacts)`

#### `DrivenBaseRotation.build_artifacts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L155-L174`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L155-L174) (20 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`):** Add the motion constraints of this task and set
`MotionNodeArtifacts.error` to the error they drive to zero.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the angle about the vertical between the orientation of the base and the goal orientation.

**Implementation Details:**
- Key calls: `sm.abs`, `sm.shortest_angular_distance`, `artifacts.geometry.add_yaw_goal_constraint`, `self.parent_R_goal`, `self.parent_T_base`, `MotionNodeArtifacts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
- Overridden by: `giskardpy.motion_statechart.tasks.drive_tasks.BaseTurnTowardsGoalPosition.build_artifacts`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:260 (BaseTurnTowardsGoalPosition.build_artifacts)`

### Class `BaseOrientation`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L178-L186`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L178-L186) | **Bases:** `DrivenBaseRotation` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 6 test

Turns the base to the orientation of `goal_pose`.

#### `BaseOrientation.parent_R_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L183-L186`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L183-L186) (4 LOC)

```python
def parent_R_goal(self, *, parent_T_base: HomogeneousTransformationMatrix) -> RotationMatrix
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent_T_base`: `HomogeneousTransformationMatrix` — The pose of the base relative to the drive's parent.

**Returns:** `RotationMatrix` — The orientation the base should have, relative to the drive's parent.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseRotation.parent_R_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseRotation.parent_R_goal`

### Class `BaseHeading`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L190-L217`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L190-L217) | **Bases:** `DrivenBaseRotation` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 4 test

Turns the front of the base towards the position of `goal_pose`, from wherever
the base is.

#### `BaseHeading.parent_R_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L196-L207`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L196-L207) (12 LOC)

```python
def parent_R_goal(self, *, parent_T_base: HomogeneousTransformationMatrix) -> RotationMatrix
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent_T_base`: `HomogeneousTransformationMatrix` — The pose of the base relative to the drive's parent.

**Returns:** `RotationMatrix` — The orientation the base should have, relative to the drive's parent.

**Implementation Details:**
- Key calls: `RotationMatrix.from_vectors`, `Vector3.Z`, `parent_V_base_to_goal.scale`, `self.parent_P_viewpoint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseRotation.parent_R_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseRotation.parent_R_goal`

#### `BaseHeading.parent_P_viewpoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L209-L217`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L209-L217) (9 LOC)

```python
def parent_P_viewpoint(self, *, parent_T_base: HomogeneousTransformationMatrix) -> Point3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent_T_base`: `HomogeneousTransformationMatrix` — The pose of the base relative to the drive's parent.

**Returns:** `Point3` — The point relative to the drive's parent the base faces the position of `goal_pose` from.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.drive_tasks.BaseTurnTowardsGoalPosition.parent_P_viewpoint`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:199 (BaseHeading.parent_R_goal)`

### Class `BaseTurnTowardsGoalPosition`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L221-L265`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L221-L265) | **Bases:** `BaseHeading` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 4 test

Turns the front of the base towards the position of `goal_pose`, as seen from
where the base stood when the task started, so that driving does not bring the base
closer to facing it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_parent_T_start_binding` | `ForwardKinematicsBinding` | `field(init=False, repr=False)` | Fixes the pose of the base relative to the drive's parent when the task starts. |

#### `BaseTurnTowardsGoalPosition.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L233-L245`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L233-L245) (13 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Bind the pose of the base, which the base faces the goal position from.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._parent_T_start_binding`
- Key calls: `self._parent_T_start_binding.bind`, `ForwardKinematicsBinding`, `PrefixedName`, `str`, `KinematicChain`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `BaseTurnTowardsGoalPosition.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L247-L248`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L247-L248) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._parent_T_start_binding.bind`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `BaseTurnTowardsGoalPosition.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L250-L260`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L250-L260) (11 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation:** Differs from `DrivenBaseRotation.build_artifacts` in first expressing the
bound start pose relative to the drive's new parent, if the drive was moved
under another parent.

**Returns:** `MotionNodeArtifacts` — The artifacts of this task, whose error is the angle about the vertical between the orientation of the base and the goal orientation.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().build_artifacts`, `super`, `self._parent_T_start_binding.change_root`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseRotation.build_artifacts, cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseRotation.build_artifacts`, `giskardpy.motion_statechart.graph_node.ConvergingTask.build_artifacts`, `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

#### `BaseTurnTowardsGoalPosition.parent_P_viewpoint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L262-L265`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L262-L265) (4 LOC)

```python
def parent_P_viewpoint(self, *, parent_T_base: HomogeneousTransformationMatrix) -> Point3
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent_T_base`: `HomogeneousTransformationMatrix` — The pose of the base relative to the drive's parent.

**Returns:** `Point3` — The point relative to the drive's parent the base faces the position of `goal_pose` from.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.BaseHeading.parent_P_viewpoint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.BaseHeading.parent_P_viewpoint`

### Class `MobileBasePoseGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L271-L288`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L271-L288) | **Bases:** `ABC` | **Class references:** 5 prod, 3 test

A node putting the base of a robot at a pose, built for any robot the same way, so
which kind of node does it can be chosen without knowing what each one needs.

#### `MobileBasePoseGoal.moving_base_of`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L279-L288`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L279-L288) (10 LOC)

```python
@classmethod
@abstractmethod
def moving_base_of(cls, *, robot: AbstractRobot, goal_pose: Pose, threshold: float) -> Self
```

**Explanation:** Abstract factory classmethod defining the uniform constructor signature `(robot, goal_pose, threshold)` shared by `DrivenBaseGoal` (`HolonomicBaseGoal`, `DifferentialDriveBaseGoal`) and `SetOdometry` so callers can switch between driving and teleporting base poses polymorphically.

**Parameters:**
- `robot`: `AbstractRobot` — The robot whose base is put at `goal_pose`.
- `goal_pose`: `Pose` — Where the root of `robot` should end up.
- `threshold`: `float` — How far the base may be from `goal_pose`, in meters and in radians, to count as arrived.

**Returns:** `Self` — A new node putting the base of `robot` at `goal_pose`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overridden by: `giskardpy.motion_statechart.monitors.overwrite_state_monitors.SetOdometry.moving_base_of`, `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.moving_base_of`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:87 (NavigateAction.create_goal)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:193 (PathPlanningNavigateAction.create_steps)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:82 (test_a_drive_goal_cannot_move_a_robot_without_a_mobile_base)`

### Class `DrivenBaseGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L295-L435`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L295-L435) | **Bases:** `BindsGoalReferenceFrame`, `SucceedsOnObservingTrue`, `FailsOnObservingFalse`, `CompositeNode`, `MobileBasePoseGoal`, `HasGoalPoseParameter`, `HasWeightParameter`, `HasThresholdParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 5 test

Drives a base along the floor and turns it about the vertical until it stands below
`goal_pose`, facing its way. Its threshold holds in meters and in radians.

The base is moved relative to the body it is attached to, as it is whenever the
tasks are built, so the goal follows a base moved under another parent while the
statechart runs. Where the goal lies is read from its reference frame as
`goal_binding_policy` says.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mobile_base` | `MobileBase` | *(required)* | The base moved, by the drive attaching its robot to its parent. |
| `root_T_goal_reference_frame` | `HomogeneousTransformationMatrix \| None` | `expanded_child_field(default=None)` | Differs from `BindsGoalReferenceFrame.root_T_goal_reference_frame` in being created by `expand` and sent along with this goal once it expanded, since the tasks of `motion` are expressed over it. |

#### `DrivenBaseGoal.goal_reference_frame`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L331-L332`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L331-L332) (2 LOC)

```python
@property
def goal_reference_frame(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.goal_pose.reference_frame`.

**Returns:** `KinematicStructureEntity` — The frame the goal of this node is given in.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_reference_frame`

#### `DrivenBaseGoal.driven_body`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L335-L339`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L335-L339) (5 LOC)

```python
@property
def driven_body(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.mobile_base.drive.child`.

**Returns:** `KinematicStructureEntity` — The body the drive of `mobile_base` carries.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:377 (DrivenBaseGoal._drive_parent)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:402 (DrivenBaseGoal.expand)`

#### `DrivenBaseGoal.motion`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L343-L346`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L343-L346) (4 LOC)

```python
@property
@abstractmethod
def motion(self) -> StatechartNode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `StatechartNode` — The node running the tasks, once `_create_motion` created it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.drive_tasks.HolonomicBaseGoal.motion`, `giskardpy.motion_statechart.tasks.drive_tasks.DifferentialDriveBaseGoal.motion`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:409 (DrivenBaseGoal.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:410 (DrivenBaseGoal.expand)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:431 (DrivenBaseGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:430 (DrivenBaseGoal.build_artifacts)`

#### `DrivenBaseGoal._create_motion`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L349-L354`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L349-L354) (6 LOC)

```python
@abstractmethod
def _create_motion(self, *, task_parameters: dict[str, Any]) -> None
```

**Explanation:** Creates the node running the tasks that move `driven_body`.

**Parameters:**
- `task_parameters`: `dict[str, Any]` — The parameters every task is created with.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.drive_tasks.HolonomicBaseGoal._create_motion`, `giskardpy.motion_statechart.tasks.drive_tasks.DifferentialDriveBaseGoal._create_motion`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:400 (DrivenBaseGoal.expand)`

#### `DrivenBaseGoal.moving_base_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L357-L370`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L357-L370) (14 LOC)

```python
@classmethod
def moving_base_of(cls, *, robot: AbstractRobot, goal_pose: Pose, threshold: float) -> Self
```

**Explanation:** Validates that `robot` implements `HasMobileBase` with a non-`None` `mobile_base` (raising `RobotWithoutMobileBaseError` otherwise) and returns a concrete `DrivenBaseGoal` instance configured with `robot.mobile_base`, `goal_pose`, and `threshold`.

**Contract (Docstring):** Differs from `MobileBasePoseGoal.moving_base_of` in requiring `robot` to
have a mobile base.

**Parameters:**
- `robot`: `AbstractRobot` — The robot whose base is put at `goal_pose`.
- `goal_pose`: `Pose` — Where the root of `robot` should end up.
- `threshold`: `float` — How far the base may be from `goal_pose`, in meters and in radians, to count as arrived.

**Returns:** `Self` — A new node putting the base of `robot` at `goal_pose`.

**Implementation Details:**
- Key calls: `cls`, `isinstance`, `RobotWithoutMobileBaseError`
- Raises: `RobotWithoutMobileBaseError` (If `robot` has no mobile base.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.MobileBasePoseGoal.moving_base_of`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:87 (NavigateAction.create_goal)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:193 (PathPlanningNavigateAction.create_steps)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:51 (test_a_holonomic_base_goal_moves_the_root_of_the_robot)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:66 (test_a_differential_drive_goal_drives_the_drive_of_the_robot)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:82 (test_a_drive_goal_cannot_move_a_robot_without_a_mobile_base)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:134 (test_a_holonomic_base_goal_constrains_only_x_y_and_yaw)`, `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:175 (test_a_holonomic_base_goal_reaches_the_pose_on_the_floor_below_its_target)`

#### `DrivenBaseGoal._drive_parent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L373-L377`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L373-L377) (5 LOC)

```python
@property
def _drive_parent(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self.driven_body.parent_kinematic_structure_entity`.

**Returns:** `KinematicStructureEntity` — The body `driven_body` is attached to now.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:381 (DrivenBaseGoal.goal_binding_root)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:425 (DrivenBaseGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:422 (DrivenBaseGoal.build_artifacts)`

#### `DrivenBaseGoal.goal_binding_root`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L380-L381`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L380-L381) (2 LOC)

```python
@property
def goal_binding_root(self) -> KinematicStructureEntity
```

**Explanation:** Read-only property returning `self._drive_parent`.

**Returns:** `KinematicStructureEntity` — The frame the pose of `goal_reference_frame` is read relative to.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_binding_root) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame.goal_binding_root`

#### `DrivenBaseGoal._root_T_goal_reference_frame_to_bind`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L383-L389`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L383-L389) (7 LOC)

```python
def _root_T_goal_reference_frame_to_bind(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Differs from
`BindsGoalReferenceFrame._root_T_goal_reference_frame_to_bind` in binding
the matrix `expand` created, which the tasks are expressed over.

**Returns:** `HomogeneousTransformationMatrix` — The matrix `set_up` binds, or None to bind one over new variables.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame._root_T_goal_reference_frame_to_bind) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.BindsGoalReferenceFrame._root_T_goal_reference_frame_to_bind`

#### `DrivenBaseGoal.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L391-L410`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L391-L410) (20 LOC)

```python
def expand(self) -> None
```

**Explanation:** Add the node running the tasks.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.root_T_goal_reference_frame`
- Key calls: `self._succeed_at_its_goal`, `self._add_child_to_statechart`, `self._create_motion`, `dict`, `HomogeneousTransformationMatrix.create_with_variables`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `DrivenBaseGoal.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L412-L435`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L412-L435) (24 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation:** Report the outcome of `motion`, and express
`root_T_goal_reference_frame` relative to the new parent of the base if it
was moved under another parent, since the tasks are rebuilt against it.

Where the goal's reference frame was bound is kept.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `trinary_if_cases`, `Scalar.const_true`, `Scalar.const_false`, `Scalar.const_trinary_unknown`, `self._goal_reference_frame_binding.change_root`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build_artifacts`

### Class `HolonomicBaseGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L439-L461`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L439-L461) | **Bases:** `DrivenBaseGoal` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 17 test

Moves the base to the pose in whatever direction it lies, sideways included, while
turning it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parallel` | `Parallel` | `expanded_child_field()` | The parallel running the position and the orientation task. |

#### `HolonomicBaseGoal.motion`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L451-L452`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L451-L452) (2 LOC)

```python
@property
def motion(self) -> StatechartNode
```

**Explanation:** Read-only property returning `self.parallel`.

**Returns:** `StatechartNode` — The node running the tasks, once `_create_motion` created it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.motion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.motion`

#### `HolonomicBaseGoal._create_motion`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L454-L461`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L454-L461) (8 LOC)

```python
def _create_motion(self, *, task_parameters: dict[str, Any]) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._create_motion`):** Creates the node running the tasks that move `driven_body`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `task_parameters`: `dict[str, Any]` — The parameters every task is created with.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.parallel`
- Key calls: `Parallel`, `BasePosition`, `BaseOrientation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._create_motion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._create_motion`

### Class `DifferentialDriveBaseGoal`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L465-L509`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L465-L509) | **Bases:** `DrivenBaseGoal` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 30 test

Moves the robot to a goal pose using a differential drive, running these steps in
one `cramph.composites.Sequence`:

1. Turn towards the goal position, without driving
2. Drive to goal position, steering towards it
3. Orient to goal orientation

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mobile_base` | `MobileBase[DifferentialDrive]` | *(required)* | The base moved, by the differential drive attaching its robot to its parent. |
| `sequence` | `Sequence` | `expanded_child_field()` | The sequence running the three steps. |

#### `DifferentialDriveBaseGoal.motion`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L486-L487`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L486-L487) (2 LOC)

```python
@property
def motion(self) -> StatechartNode
```

**Explanation:** Read-only property returning `self.sequence`.

**Returns:** `StatechartNode` — The node running the tasks, once `_create_motion` created it.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.motion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal.motion`

#### `DifferentialDriveBaseGoal._create_motion`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:L489-L509`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py#L489-L509) (21 LOC)

```python
def _create_motion(self, *, task_parameters: dict[str, Any]) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._create_motion`):** Creates the node running the tasks that move `driven_body`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `task_parameters`: `dict[str, Any]` — The parameters every task is created with.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.sequence`
- Key calls: `Sequence`, `BaseTurnTowardsGoalPosition`, `Parallel`, `BasePosition`, `BaseHeading`, `BaseOrientation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._create_motion) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.drive_tasks.DrivenBaseGoal._create_motion`
