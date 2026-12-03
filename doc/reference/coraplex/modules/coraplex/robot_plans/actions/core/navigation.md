[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.core.navigation`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py) (403 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 6 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Implements base-motion, head/base orientation, free-space path-planning, and multi-floor elevator navigation actions (`DrivesBase`, `NavigateAction`, `LookAtAction`, `FaceAtAction`, `PathPlanningNavigateAction`, `ElevatorNavigation`). `DrivesBase` decouples action definitions from base kinematics via a reconfigurable `base_goal_type` (defaulting to `HolonomicBaseGoal`, swappable to `DifferentialDriveBaseGoal` or `SetOdometry`), `LookAtAction`/`FaceAtAction` wrap GiskardPy `Pointing` tasks (with live symbolic forward-kinematics tracking in `LookAtAction`), `PathPlanningNavigateAction` plans obstacle-free waypoints over `Floor.navigable_space`, and `ElevatorNavigation` synchronizes boarding/exiting via `PausedUntilTrue` joint monitors and `ReattachesBranches`.

> **Module docstring:** Actions that move a robot's base or point it at something: driving to a pose, along a
planned path or by elevator, and looking or facing at a target.

## Contents

- **Classes:** [`DrivesBase`](#class-drivesbase) (0 methods), [`NavigateAction`](#class-navigateaction) (1 methods), [`LookAtAction`](#class-lookataction) (2 methods), [`FaceAtAction`](#class-faceataction) (2 methods), [`PathPlanningNavigateAction`](#class-pathplanningnavigateaction) (6 methods), [`ElevatorNavigation`](#class-elevatornavigation) (4 methods)

## Classes

### Class `DrivesBase`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L60-L77`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L60-L77) | **Bases:** `Action`, `HasThresholdParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 12 prod, 2 test

Base class for the actions that move the robot's base to a pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `DifferentialDriveBaseGoal.threshold` | How far the base may be from a pose it drives to, in meters and in radians, to count as arrived. |
| `base_goal_type` | `type[MobileBasePoseGoal]` | `field(default=HolonomicBaseGoal, init=False)` | The kind of node putting the base at the poses this action drives it to, as set by the plan transformations configuring the action. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NavigateAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L81-L91`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L81-L91) | **Bases:** `DrivesBase`, `GoalAction`, `HasPlanarGoalPoseParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 50 prod, 50 test

Navigates the Robot to a position.

#### `NavigateAction.create_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L86-L91`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L86-L91) (6 LOC)

```python
def create_goal(self) -> StatechartNode
```

**Explanation:** Implementation defined in source.

**Returns:** `StatechartNode` — A new node reaching the goal of this action. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self.base_goal_type.moving_base_of`, `self.robot.mobile_base.pose_facing`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.GoalAction.create_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.GoalAction.create_goal`

### Class `LookAtAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L95-L123`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L95-L123) | **Bases:** `ParallelAction`, `HasLookTargetParameter`, `HasCameraParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 19 prod, 23 test

Lets the robot look at a position, following it while the look runs when it is given
relative to a body that moves.

#### `LookAtAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L101-L110`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L101-L110) (10 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self.keep_base_still`, `Pointing`, `KinematicChain`, `self.robot.get_torso`, `self._world_P_target`, `self.pointed_camera`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `LookAtAction._world_P_target`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L112-L123`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L112-L123) (12 LOC)

```python
def _world_P_target(self) -> Point3
```

**Explanation:** Implementation defined in source.

**Returns:** `Point3` — Where `look_target` is in the world frame, as an expression of where the body it is given relative to stands while the look runs.

**Implementation Details:**
- Key calls: `self.world.compose_forward_kinematics_expression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:107 (LookAtAction.create_steps)`

### Class `FaceAtAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L127-L163`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L127-L163) | **Bases:** `ParallelAction`, `HasLookTargetParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 9 prod, 18 test

Turns the robot's base on the spot until its front faces a target, of which only
the horizontal position matters.

The base keeps the position it has when the action starts, so the turn is towards
the target from wherever an earlier action left it.

#### `FaceAtAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L136-L154`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L136-L154) (19 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `Pointing`, `KinematicChain`, `self._target_at_base_height`, `Vector3`, `self.robot.mobile_base.forward_axis.to_np`, `CartesianPosition`, `Point3`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `FaceAtAction._target_at_base_height`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L156-L163`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L156-L163) (8 LOC)

```python
def _target_at_base_height(self) -> Point3
```

**Explanation:** Implementation defined in source.

**Returns:** `Point3` — `look_target` moved vertically to the height of the base, which can only turn about the vertical and so can only point level.

**Implementation Details:**
- Key calls: `self.world.transform`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:142 (FaceAtAction.create_steps)`

### Class `PathPlanningNavigateAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L167-L287`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L167-L287) | **Bases:** `DrivesBase`, `SequentialAction`, `HasPlanarGoalPoseParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 20 test

Navigates the robot to a pose along a path through the environment's free space.

The free space is decomposed into a graph of convex sets, so the robot drives around
the furniture and walls between it and the target instead of straight at them.

This works for obstacles which are known in the environment beforehand, not for
those added during navigation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `obstacle_clearance` | `float` | `0.0` | How much further than its radius the base keeps away from obstacles, in m. |
| `floor_top_tolerance` | `float` | `0.01` | How far below the top of a floor the robot's base may lie, in m, and still stand on it, as a simulated base that has settled into its floor does. |

#### `PathPlanningNavigateAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L191-L197`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L191-L197) (7 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `self.base_goal_type.moving_base_of`, `self._path`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `PathPlanningNavigateAction._floor`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L200-L217`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L200-L217) (18 LOC)

```python
@property
def _floor(self) -> Floor
```

**Explanation:** The floor the robot stands on, whose free space the path is laid out in.

A world with several storeys puts more than one floor below the robot; the one
it stands on is the topmost of those it stands within the footprint of.

**Returns:** `Floor` — The floor the robot drives on.

**Implementation Details:**
- Key calls: `max`, `self._extent_of`, `NoFloorBelowRobot`, `self.world.get_semantic_annotations_by_type`, `self._stands_on`
- Raises: `NoFloorBelowRobot` (If the robot stands over no annotated floor.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:279 (PathPlanningNavigateAction._waypoints)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:949 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1034 (test_gcs_navigation_plans_on_the_floor_a_robot_has_sunk_into)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1056 (test_gcs_navigation_does_not_plan_on_a_floor_above_the_robot)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1071 (place_robot_inside_an_obstacle_margin)`

#### `PathPlanningNavigateAction._extent_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L219-L226`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L219-L226) (8 LOC)

```python
def _extent_of(self, *, floor: Floor) -> VolumetricBoundingBox
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `floor`: `Floor` — The floor to measure.

**Returns:** `VolumetricBoundingBox` — The floor's bounding box in the world's root frame.

**Implementation Details:**
- Key calls: `floor.as_bounding_box_collection_at_origin(HomogeneousTransformationMatrix(reference_frame=self.world.root)).bounding_bo`, `floor.as_bounding_box_collection_at_origin`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:217 (PathPlanningNavigateAction._floor)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:234 (PathPlanningNavigateAction._stands_on)`

#### `PathPlanningNavigateAction._stands_on`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L228-L240`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L228-L240) (13 LOC)

```python
def _stands_on(self, *, floor: Floor) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `floor`: `Floor` — The floor to test.

**Returns:** `bool` — Whether the robot's base rests within this floor's footprint and no more than `floor_top_tolerance` below its top.

**Implementation Details:**
- Key calls: `float`, `self._extent_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:213 (PathPlanningNavigateAction._floor)`

#### `PathPlanningNavigateAction._path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L242-L269`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L242-L269) (28 LOC)

```python
def _path(self) -> list[Pose2D]
```

**Explanation:** Converts the raw 2D free-space waypoints returned by `self._waypoints()` into an ordered list of oriented `Pose2D` navigation targets. It skips the starting point (`waypoints[0]`), assigns each intermediate waypoint a yaw angle computed via `np.arctan2` pointing its base x-axis toward the subsequent waypoint to avoid unnecessary in-place turns between legs, and appends `self.planar_goal_pose` as the final goal.

**Contract (Docstring):** The poses the robot drives to, one per leg of the path.

Each pose faces the waypoint after it, so no leg begins by turning. The first
waypoint is left out, and the last pose is the requested target.

> **Note:**
    The orientation aims the base's x-axis, which is the axis a drive travels
    along, rather than the base's
    `semantic_digital_twin.robots.robot_parts.MobileBase.forward_axis`.
    The two differ on a base whose front is not its direction of travel, and it
    is travel that these orientations exist to line up.

**Returns:** `list[Pose2D]` — The poses to drive to, in order.

**Implementation Details:**
- Key calls: `Pose2D`, `np.arctan2`, `float`, `zip`, `self._waypoints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:196 (PathPlanningNavigateAction.create_steps)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:917 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:982 (test_gcs_navigation_takes_a_waypoints_height_from_that_waypoints_frame)`

#### `PathPlanningNavigateAction._waypoints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L271-L287`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L271-L287) (17 LOC)

```python
def _waypoints(self) -> list[Point2]
```

**Explanation:** The points the robot travels through to get from where it stands to the target.

**Returns:** `list[Point2]` — The path through the space the base keeps `obstacle_clearance` in, beginning at the free point of it nearest the robot's own position, which is that position where it is free, and ending at the target's.

**Implementation Details:**
- Key calls: `navigable_space.path_from_to`, `navigable_space.nearest_free_point`, `Point2.from_pose`, `self._floor.navigable_space`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:258 (PathPlanningNavigateAction._path)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:916 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:961 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1103 (test_gcs_navigation_leaves_from_the_free_point_nearest_a_robot_too_close_to_an_obstacle)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1134 (test_gcs_navigation_keeps_the_obstacle_clearance)`

### Class `ElevatorNavigation`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L291-L403`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L291-L403) | **Bases:** `ReattachesBranches`, `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 7 test

Navigates a robot to another level of a building using an elevator, the robot drives
in the elevator and waits there until the doors open again and the elevator is at
the right level.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `elevator` | `Elevator` | *(required)* | Elevator the robot rides. |
| `target_floor` | `Level` | *(required)* | Level of the building the robot should end up on. |
| `exit_clearance` | `float` | `0.5` | Distance the robot keeps from the elevator's opening after driving out, on top of half the cabin's depth. |
| `arrival_threshold` | `float` | `0.01` | Position error within which the elevator's drive and doors count as having arrived. |

#### `ElevatorNavigation.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L319-L336`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L319-L336) (18 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `NavigateAction`, `PausedUntilTrue`, `self._elevator_open_at_floor`, `Pose2D`, `self.reattach`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

#### `ElevatorNavigation._current_floor`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L339-L361`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L339-L361) (23 LOC)

```python
@property
def _current_floor(self) -> Level
```

**Explanation:** Finds the floor the robot is currently on, based on its position in the world.

Raises `WrongLevelException` if the robot is not on any floor or on
multiple floors at once.

**Returns:** `Level` — The semantic annotation for the floor

**Implementation Details:**
- Key calls: `len`, `NotOnASingleLevelException`, `self.world.get_semantic_annotations_by_type`, `InsideOf(body=self.robot.bodies_with_collision[0], other=floor.root)`, `InsideOf`
- Raises: `NotOnASingleLevelException`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:323 (ElevatorNavigation.create_steps)`

#### `ElevatorNavigation._pose_infront_of_elevator`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L364-L372`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L364-L372) (9 LOC)

```python
@property
def _pose_infront_of_elevator(self) -> Pose2D
```

**Explanation:** Where the robot stands in front of the cabin's opening.

**Returns:** `Pose2D` — Returns `Pose2D.from_xy_yaw(x=self.elevator.hole_direction[0] * (self.elevator.scale.x / 2 + self.exit_clearance), reference_frame=self.elevator.root)`.

**Implementation Details:**
- Key calls: `Pose2D.from_xy_yaw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:332 (ElevatorNavigation.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:321 (ElevatorNavigation.create_steps)`

#### `ElevatorNavigation._elevator_open_at_floor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/core/navigation.py:L374-L403`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/core/navigation.py#L374-L403) (30 LOC)

```python
def _elevator_open_at_floor(self, *, target_floor: Level) -> Parallel
```

**Explanation:** Builds a `Parallel` composite monitor that observes `True` once the elevator cabin has reached `target_floor` and every cabin door is fully open. It validates that each door in `self.elevator.doors` and `self.elevator` itself have a `movable_joint` (raising `MissingMovableJointError` otherwise), adding `JointPositionReached` monitors at each door's upper limit and at `self.elevator.drive_position_for_floor(target_floor)` within `self.arrival_threshold`.

**Contract (Docstring):** Observes True once the cabin serves `target_floor` with its doors open.

**Parameters:**
- `target_floor`: `Level`

**Returns:** `Parallel`

**Implementation Details:**
- Key calls: `Parallel`, `nodes.append`, `JointPositionReached`, `self.elevator.drive_position_for_floor`, `MissingMovableJointError`
- Raises: `MissingMovableJointError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:330 (ElevatorNavigation.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:323 (ElevatorNavigation.create_steps)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1225 (test_elevator_navigation_needs_doors_that_can_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1254 (test_elevator_navigation_needs_a_cabin_that_can_move)`
