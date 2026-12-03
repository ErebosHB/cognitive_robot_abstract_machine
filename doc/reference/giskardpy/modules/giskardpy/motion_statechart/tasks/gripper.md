[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.tasks.gripper`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py) (229 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Defines the gripper control abstraction `MovesGripperToConfiguration` and QP-driven finger goals (`MoveFingers`, `MoveGripper` using `DistanceAlongAxis` between facing fingertip points, and `MoveFingersToJointState` using `JointPositionList`). Optionally wraps the finger task with a `Stalled` monitor in a `minimum_success=1` `Parallel` for object-grasp stall tolerance and adds a `JointVelocityLimit` when `max_joint_velocity` is configured.

> **Module docstring:** Tasks that open and close a gripper and move its fingers.

## Contents

- **Classes:** [`MovesGripperToConfiguration`](#class-movesgrippertoconfiguration) (1 methods), [`MoveFingers`](#class-movefingers) (6 methods), [`MoveGripper`](#class-movegripper) (2 methods), [`MoveFingersToJointState`](#class-movefingerstojointstate) (2 methods)

## Classes

### Class `MovesGripperToConfiguration`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L40-L62`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L40-L62) | **Bases:** `ABC` | **Class references:** 7 prod, 0 test

A node bringing a gripper into a configuration, built for any configuration the same
way, so which kind of node does it can be chosen without knowing what each one
needs.

#### `MovesGripperToConfiguration.create_gripper_goal`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L49-L62`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L49-L62) (14 LOC)

```python
@classmethod
@abstractmethod
def create_gripper_goal(cls, *, configuration: GripperConfiguration, finger_stall_minimum_time: float | None=None, tolerate_finger_stall: bool=False) -> StatechartNode
```

**Explanation:** Abstract factory classmethod providing a uniform interface to build a gripper motion node from a `GripperConfiguration` (plus stall tolerance flags), implemented by QP-based `MoveFingers` and ROS action-based `GriplinkActionServerTask` and `RobotiqGripperActionServerTask`.

**Parameters:**
- `configuration`: `GripperConfiguration` — The configuration to bring the gripper of its end effector into.
- `finger_stall_minimum_time`: `float | None` = `None` — See `giskardpy.motion_statechart.mixins.HasFingerStallMinimumTimeParameter.finger_stall_minimum_time`.
- `tolerate_finger_stall`: `bool` = `False` — See `giskardpy.motion_statechart.mixins.HasTolerateFingerStallParameter.tolerate_finger_stall`.

**Returns:** `StatechartNode` — A new node bringing the gripper into `configuration`.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.griplink.GriplinkActionServerTask.create_gripper_goal`, `giskardpy.motion_statechart.ros2_nodes.robotiq.RobotiqGripperActionServerTask.create_gripper_goal`, `giskardpy.motion_statechart.tasks.gripper.MoveFingers.create_gripper_goal`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/container.py:145 (MovesContainerByItsHandle.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:103 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:255 (GraspingAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:113 (PlaceAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:73 (SetGripperAction.create_goal)`

### Class `MoveFingers`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L69-L176`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L69-L176) | **Bases:** `GiskardTickedNode`, `Parallel`, `MovesGripperToConfiguration`, `HasMaxJointVelocityParameter`, `HasTolerateFingerStallParameter`, `HasFingerStallMinimumTimeParameter`, `ABC` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 13 prod, 28 test

Drive the fingers of an end effector to a goal.

Fingers that close on an object stop short of their goal, so the goal can be told to
settle for fingers that have stopped approaching it instead.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `list[StatechartNode]` | `field(default_factory=list, init=False)` | The finger goal, together with the speed cap if one was asked for. |

#### `MoveFingers.create_gripper_goal`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L91-L117`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L91-L117) (27 LOC)

```python
@classmethod
def create_gripper_goal(cls, *, configuration: GripperConfiguration, finger_stall_minimum_time: float | None=None, tolerate_finger_stall: bool=False) -> MoveFingers
```

**Explanation:** Inspects `configuration.end_effector`: returns a `MoveGripper` width-based goal using `end_effector.separation_at(configuration.joint_state)` for `HasTwoFingers` grippers, or a `MoveFingersToJointState` goal for arbitrary multi-finger hands, forwarding finger velocity and stall-tolerance parameters.

**Parameters:**
- `configuration`: `GripperConfiguration` — The configuration to bring the gripper of its end effector into.
- `finger_stall_minimum_time`: `float | None` = `None` — See `giskardpy.motion_statechart.mixins.HasFingerStallMinimumTimeParameter.finger_stall_minimum_time`.
- `tolerate_finger_stall`: `bool` = `False` — See `giskardpy.motion_statechart.mixins.HasTolerateFingerStallParameter.tolerate_finger_stall`.

**Returns:** `MoveFingers` — A new goal driving the fingers into `configuration` at its finger velocity: to the width its fingertips stand apart in its joint state for a two-finger gripper, to its joint state for any other hand.

**Implementation Details:**
- Key calls: `MoveFingersToJointState`, `isinstance`, `MoveGripper`, `end_effector.separation_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 5, tests: 6)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MovesGripperToConfiguration.create_gripper_goal`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/griplink.py:238 (GriplinkActionServerTask.create_gripper_goal)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:107 (RobotiqGripperActionServerTask.create_gripper_goal)`
- Test references: `test/coraplex_test/test_plan/test_griplink_grippers.py:130 (test_a_daisy_driven_by_a_standalone_giskard_moves_its_fingers_with_a_giskard_goal)`, `test/coraplex_test/test_plan/test_plan_transformations.py:179 (gripper_goal)`, `test/coraplex_test/test_plan/test_robotiq_grippers.py:98 (test_a_simulated_robot_moves_its_fingers_with_a_giskard_goal)`, `test/coraplex_test/test_plan/test_robotiq_grippers.py:125 (test_a_real_robot_whose_grippers_take_other_action_messages_keeps_its_finger_goals)`, `test/giskardpy_test/test_ros2_stuff/test_griplink_tasks.py:209 (test_a_configuration_of_no_griplink_kind_is_reached_with_a_finger_goal)` (+1 more)

#### `MoveFingers.finger_connections`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L121-L124`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L121-L124) (4 LOC)

```python
@property
@abstractmethod
def finger_connections(self) -> list[ActiveConnection1DOF]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `list[ActiveConnection1DOF]` — The connections that move the fingers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `giskardpy.motion_statechart.tasks.gripper.MoveGripper.finger_connections`, `giskardpy.motion_statechart.tasks.gripper.MoveFingersToJointState.finger_connections`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:140 (MoveFingers.expand)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1479 (test_set_gripper_drives_the_gripper_it_names)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1480 (test_set_gripper_drives_the_gripper_it_names)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:218 (test_gripper_speed_cap_limits_the_finger_joints)`

#### `MoveFingers.create_finger_task`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L127-L130`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L127-L130) (4 LOC)

```python
@abstractmethod
def create_finger_task(self) -> MotionStatechartNode
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `MotionStatechartNode` — A new task driving the fingers to the goal.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.motion_statechart.tasks.gripper.MoveGripper.create_finger_task`, `giskardpy.motion_statechart.tasks.gripper.MoveFingersToJointState.create_finger_task`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:153 (MoveFingers._finger_goal)`

#### `MoveFingers.expand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L132-L143`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L132-L143) (12 LOC)

```python
def expand(self) -> None
```

**Explanation:** Create the finger goal and the speed cap, after the nodes this goal was handed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_node`, `JointVelocityLimit`, `self._finger_goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.CompositeNode.expand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.CompositeNode.expand`

#### `MoveFingers._finger_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L145-L159`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L145-L159) (15 LOC)

```python
def _finger_goal(self) -> StatechartNode
```

**Explanation:** The stall monitor sits beside the finger task rather than replacing its
observation, because fingers that stopped short have not reached the goal.

**Returns:** `StatechartNode` — The node that is done once the fingers arrived, which with `tolerate_finger_stall` is also done once they stopped short of it.

**Implementation Details:**
- Key calls: `Parallel`, `self._stall_monitor`, `self.create_finger_task`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:136 (MoveFingers.expand)`

#### `MoveFingers._stall_monitor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L161-L176`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L161-L176) (16 LOC)

```python
def _stall_monitor(self, *, finger_task: MotionStatechartNode) -> Stalled
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `finger_task`: `MotionStatechartNode` — The task driving the fingers to the goal.

**Returns:** `Stalled` — A monitor that observes `finger_task` no longer approaching its goal for long enough.

**Implementation Details:**
- Key calls: `Stalled`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:157 (MoveFingers._finger_goal)`

### Class `MoveGripper`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L180-L211`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L180-L211) | **Bases:** `MoveFingers`, `HasTwoFingerGripperParameter`, `HasWidthParameter`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 7 prod, 47 test

Open or close a two-finger gripper until its fingertips' facing surfaces stand
`width` apart, with an error in metres.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `threshold` | `float` | `0.001` | A millimetre by default. |

#### `MoveGripper.finger_connections`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L194-L195`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L194-L195) (2 LOC)

```python
@property
def finger_connections(self) -> list[ActiveConnection1DOF]
```

**Explanation:** Read-only property returning `self.two_finger_gripper.finger_connections`.

**Returns:** `list[ActiveConnection1DOF]` — The connections that move the fingers.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.gripper.MoveFingers.finger_connections) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MoveFingers.finger_connections`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1479 (test_set_gripper_drives_the_gripper_it_names)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1480 (test_set_gripper_drives_the_gripper_it_names)`, `test/giskardpy_test/test_motion_statechart/test_gripper.py:218 (test_gripper_speed_cap_limits_the_finger_joints)`

#### `MoveGripper.create_finger_task`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L197-L211`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L197-L211) (15 LOC)

```python
def create_finger_task(self) -> DistanceAlongAxis
```

**Explanation:** Implementation defined in source.

**Returns:** `DistanceAlongAxis` — A new task bringing the facing points of the fingertips `width` apart along the axis the fingers close along.

**Implementation Details:**
- Key calls: `DistanceAlongAxis`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.gripper.MoveFingers.create_finger_task) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MoveFingers.create_finger_task`

### Class `MoveFingersToJointState`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L215-L229`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L215-L229) | **Bases:** `MoveFingers`, `HasGoalStateParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 8 test

Drive the fingers of a hand to the joint state `goal_state`, for a hand whose
fingers do not close to a single width.

#### `MoveFingersToJointState.finger_connections`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L222-L223`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L222-L223) (2 LOC)

```python
@property
def finger_connections(self) -> list[ActiveConnection1DOF]
```

**Explanation:** Read-only property returning `list(self.goal_state.connections)`.

**Returns:** `list[ActiveConnection1DOF]` — The connections that move the fingers.

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.gripper.MoveFingers.finger_connections) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MoveFingers.finger_connections`
- Test references: `test/giskardpy_test/test_motion_statechart/test_gripper.py:218 (test_gripper_speed_cap_limits_the_finger_joints)`

#### `MoveFingersToJointState.create_finger_task`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py:L225-L229`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/tasks/gripper.py#L225-L229) (5 LOC)

```python
def create_finger_task(self) -> JointPositionList
```

**Explanation:** Implementation defined in source.

**Returns:** `JointPositionList` — A new task driving the fingers to `goal_state`.

**Implementation Details:**
- Key calls: `JointPositionList`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.tasks.gripper.MoveFingers.create_finger_task) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MoveFingers.create_finger_task`
