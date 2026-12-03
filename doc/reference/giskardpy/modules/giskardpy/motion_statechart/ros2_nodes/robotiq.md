[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.ros2_nodes.robotiq`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py) (171 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RobotiqGripperActionServerTask` (subclassing `ActionServerTask` and `MovesGripperToConfiguration`) to command Robotiq grippers via `control_msgs/ParallelGripperCommand`, treating both `reached_goal` and object-grasp `stalled` results as `ObservationStateValue.TRUE` and falling back to `MoveFingers` for non-Robotiq grippers.

> **Module docstring:** Driving Robotiq grippers through the `control_msgs/ParallelGripperCommand` action
their drivers serve.

> **Note:** Importing this module needs `control_msgs`.

## Contents

- **Classes:** [`RobotiqGripperActionServerTask`](#class-robotiqgripperactionservertask) (6 methods)

## Classes

### Class `RobotiqGripperActionServerTask`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L36-L171`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L36-L171) | **Bases:** `ActionServerTask[ParallelGripperCommand, ParallelGripperCommand.Goal, ParallelGripperCommand.Result, ParallelGripperCommand.Feedback]`, `MovesGripperToConfiguration` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 17 test

Node for calling a Robotiq ROS2 action server using the
control_msgs/ParallelGripperCommand interface.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `message_type` | `type[ParallelGripperCommand]` | `field(default=ParallelGripperCommand, kw_only=True)` | The ROS2 action interface type. |
| `target_position` | `float` | *(required)* | The position to bring the connection the server's controller commands to, in that connection's own units: radians for the knuckle joint of a Robotiq 2F-85. |
| `target_velocity` | `float` | `10.0` | Desired gripper joint velocity in radians per second. |
| `target_effort` | `float` | `50.0` | Maximum gripping force or effort applied by the fingers (in Newtons / effort units, up to 125.0). |
| `_goal_accepted` | `bool` | `field(init=False, default=False)` | Whether the server accepted the goal last sent. |
| `_done` | `bool` | `field(init=False, default=False)` | Whether the server answered the goal last sent, by rejecting it or with a result. |

#### `RobotiqGripperActionServerTask.create_gripper_goal`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L85-L119`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L85-L119) (35 LOC)

```python
@classmethod
def create_gripper_goal(cls, *, configuration: GripperConfiguration, finger_stall_minimum_time: float | None=None, tolerate_finger_stall: bool=False) -> StatechartNode
```

**Explanation:** Checks whether `configuration.end_effector` implements `HasParallelGripperCommandServer`; if not, delegates to `MoveFingers.create_gripper_goal`, and otherwise returns a `RobotiqGripperActionServerTask` configured with the gripper's action topic and target joint position.

**Contract (Docstring):** Differs from `MovesGripperToConfiguration.create_gripper_goal` in driving
a `HasParallelGripperCommandServer` through its server, to the position
`configuration` gives its
`HasParallelGripperCommandServer.commanded_connection`; a stall always
counts as done.

Any other configuration is reached as `MoveFingers.create_gripper_goal`
reaches it.

**Parameters:**
- `configuration`: `GripperConfiguration` — The configuration to bring the gripper of its end effector into.
- `finger_stall_minimum_time`: `float | None` = `None` — See `giskardpy.motion_statechart.mixins.HasFingerStallMinimumTimeParameter.finger_stall_minimum_time`.
- `tolerate_finger_stall`: `bool` = `False` — See `giskardpy.motion_statechart.mixins.HasTolerateFingerStallParameter.tolerate_finger_stall`.

**Returns:** `StatechartNode` — A new node bringing the gripper into `configuration`.

**Implementation Details:**
- Key calls: `cls`, `end_effector.action_topic_serving`, `configuration.joint_state.target_value`, `isinstance`, `MoveFingers.create_gripper_goal`
- Raises: `ConnectionNotInJointStateError` (If `configuration` sets no position for the commanded connection.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 2)
- Overrides: `giskardpy.motion_statechart.tasks.gripper.MovesGripperToConfiguration.create_gripper_goal`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/container.py:145 (MovesContainerByItsHandle.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:103 (ReachAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:255 (GraspingAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/placing.py:113 (PlaceAction.create_steps)`, `coraplex/src/coraplex/robot_plans/actions/core/robot_body.py:73 (SetGripperAction.create_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:134 (test_a_configuration_is_reached_through_the_parallel_gripper_command_server_of_its_gripper)`, `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:152 (test_a_gripper_without_a_parallel_gripper_command_server_is_reached_with_a_finger_goal)`

#### `RobotiqGripperActionServerTask.build_action_goal`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L121-L125`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L121-L125) (5 LOC)

```python
def build_action_goal(self) -> None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`):** Build the goal message this node sends to the action server.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._action_goal`
- Key calls: `float`, `ParallelGripperCommand.Goal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.build_action_goal`

#### `RobotiqGripperActionServerTask.send_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L127-L134`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L127-L134) (8 LOC)

```python
def send_goal(self) -> None
```

**Explanation:** Resets `_goal_accepted` and `_done` to `False` before delegating to `ActionServerTask.send_goal()` so re-sent goals after reset or unpause start with a clean observation state.

**Contract (Docstring):** Differs from `ActionServerTask.send_goal` in forgetting whether the server
accepted and answered the goal sent before.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._done`, `self._goal_accepted`
- Key calls: `super().send_goal`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.send_goal`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/perception.py:379 (RoboKudoPerception.look_for)`

#### `RobotiqGripperActionServerTask.record_goal_response`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L136-L143`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L136-L143) (8 LOC)

```python
def record_goal_response(self, *, accepted: bool) -> None
```

**Explanation:** Differs from `ActionServerTask.record_goal_response` in keeping whether
the server accepted the goal, and counting a rejected goal as answered.

**Parameters:**
- `accepted`: `bool`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._done`, `self._goal_accepted`
- Key calls: `super().record_goal_response`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.record_goal_response) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.record_goal_response`

#### `RobotiqGripperActionServerTask.result_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L145-L156`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L145-L156) (12 LOC)

```python
def result_callback(self, *, future: Future) -> None
```

**Explanation:** Differs from `ActionServerTask.result_callback` in marking the goal as
answered.

**Parameters:**
- `future`: `Future`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._done`
- Key calls: `logger.info`, `super().result_callback`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.result_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.action_servers.ActionServerTask.result_callback`

#### `RobotiqGripperActionServerTask.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:L158-L171`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py#L158-L171) (14 LOC)

```python
def on_tick(self) -> ObservationStateValue
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_tick`):** Triggered when the node is ticked.
> **Warning:** This method is called inside a control loop, make sure it is fast.
> **Warning:** Only happens while the node is in state RUNNING.
> **Warning:** The result of this method takes precedence over the observation expression created in build().

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue` — `TRUE` once the server reported the fingers at the goal or stalled on an object or their limit, `FALSE` once it rejected the goal or reported neither, and `UNKNOWN` until it answered.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:194 (test_robotiq_task_observes_result)`, `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:213 (test_robotiq_task_handles_goal_rejection)`
