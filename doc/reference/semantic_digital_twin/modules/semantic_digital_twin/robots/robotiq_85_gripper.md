[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.robots.robotiq_85_gripper`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py) (110 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines the Robotiq 85 two-finger parallel gripper semantic part and `HasParallelGripperCommandServer` mixin declaring the ROS parallel-gripper action topic and commanded 1-DOF connection.

> **Module docstring:** The Robotiq 2F-85 gripper.

## Contents

- **Classes:** [`HasParallelGripperCommandServer`](#class-hasparallelgrippercommandserver) (3 methods), [`Robotiq85Gripper`](#class-robotiq85gripper) (3 methods)

## Classes

### Class `HasParallelGripperCommandServer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L35-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L35-L57) | **Bases:** `HasGripperActionServers`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 0 test

A gripper whose driver serves a `control_msgs/ParallelGripperCommand` action,
which brings the real gripper into every state.

#### `HasParallelGripperCommandServer.parallel_gripper_command_topic`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L43-L46`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L43-L46) (4 LOC)

```python
@classproperty
@abstractmethod
def parallel_gripper_command_topic(cls) -> str
```

**Explanation:** The name the driver serves the parallel gripper command action under.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.tiago.TiagoLeftGripper.parallel_gripper_command_topic`, `semantic_digital_twin.robots.tiago.TiagoRightGripper.parallel_gripper_command_topic`, `semantic_digital_twin.robots.tracy.TracyLeftGripper.parallel_gripper_command_topic`, `semantic_digital_twin.robots.tracy.TracyRightGripper.parallel_gripper_command_topic`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:57 (HasParallelGripperCommandServer.action_topic_serving)`

#### `HasParallelGripperCommandServer.commanded_connection`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L50-L54`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L50-L54) (5 LOC)

```python
@property
@abstractmethod
def commanded_connection(self) -> ActiveConnection1DOF
```

**Explanation:** Abstract property identifying the single `ActiveConnection1DOF` driven by the parallel gripper command action server.

**Contract (Docstring):** The connection the driver's controller commands, whose position, in its own
units, a goal of the parallel gripper command action gives.

**Returns:** `ActiveConnection1DOF`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.tiago.TiagoGripper.commanded_connection`, `semantic_digital_twin.robots.tracy.TracyLeftGripper.commanded_connection`, `semantic_digital_twin.robots.tracy.TracyRightGripper.commanded_connection`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:117 (RobotiqGripperActionServerTask.create_gripper_goal)`

#### `HasParallelGripperCommandServer.action_topic_serving`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L56-L57`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L56-L57) (2 LOC)

```python
def action_topic_serving(self, state_type: JointStateType | None) -> str
```

**Explanation:** Returns `self.parallel_gripper_command_topic` for any `state_type`, routing all parallel-gripper state commands to the single ROS action topic.

**Parameters:**
- `state_type`: `JointStateType | None` — The state to bring the gripper into.

**Returns:** `str` — The name the driver serves the action bringing the gripper into `state_type` under, None if it serves none for that state.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.robots.robot_parts.HasGripperActionServers.action_topic_serving`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/robotiq.py:113 (RobotiqGripperActionServerTask.create_gripper_goal)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_daisy.py:54 (test_daisy_grippers_serve_each_state_under_the_topic_of_its_griplink_endpoint)`, `test/semantic_digital_twin_test/test_robots/test_daisy.py:63 (test_daisy_grippers_serve_no_state_without_a_griplink_endpoint)`

### Class `Robotiq85Gripper`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L64-L110`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L64-L110) | **Bases:** `EndEffector`, `HasTwoFingers[TGenericLeftFinger, TGenericRightFinger]`, `ServoedRobotPart`, `Generic[TGenericLeftFinger, TGenericRightFinger]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 0 test

A Robotiq 2F-85 parallel gripper: two fingers coupled by a mimic linkage, driven by
the knuckle joint of the thumb.

Knows what a grasp and a physical simulation need from it: the joint that drives
the fingers and the servo driving it; the pads that meet an object are the tips of
its thumb and finger.

The servo is raised empirically, since no pre-tuned reference exists for the
Robotiq 2F-85; its armature gives the coupled mechanism the numerical damping that
keeps it from chattering under load.

#### `Robotiq85Gripper.knuckle_joint`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L85-L90`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L85-L90) (6 LOC)

```python
@property
def knuckle_joint(self) -> ActiveConnection1DOF
```

**Explanation:** The joint that actually drives the gripper; every other finger joint in the
mimic linkage follows it.

**Returns:** `ActiveConnection1DOF` — Returns `self.thumb.root.parent_connection`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:261 (TracyLeftGripper.commanded_connection)`, `semantic_digital_twin/src/semantic_digital_twin/robots/tracy.py:326 (TracyRightGripper.commanded_connection)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robotiqgripper_actionserver.py:141 (test_a_configuration_is_reached_through_the_parallel_gripper_command_server_of_its_gripper)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:215 (test_gripper_geometry_names_the_pads_and_the_driving_joint)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:217 (test_gripper_geometry_names_the_pads_and_the_driving_joint)`

#### `Robotiq85Gripper.holds_its_own_weight`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L93-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L93-L94) (2 LOC)

```python
@classproperty
def holds_its_own_weight(cls) -> bool
```

**Explanation (Inherited from `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.holds_its_own_weight`):** Whether a physical simulation carries the weight of this part's bodies, see
`_compensate_gravity`.

Class-level property returning `True`.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.holds_its_own_weight) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.holds_its_own_weight`

#### `Robotiq85Gripper.drive_of_each_joint`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py:L97-L110`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/robots/robotiq_85_gripper.py#L97-L110) (14 LOC)

```python
@property
def drive_of_each_joint(self) -> dict[str, JointDrive]
```

**Explanation:** Every finger joint of the linkage, with the same drive.

**Returns:** `dict[str, JointDrive]` — Returns `{connection.name.name: finger_drive for connection in self.active_connections if isinstance(connection, ActiveConnection1DOF)}`.

**Implementation Details:**
- Key calls: `isinstance`, `JointDrive`, `ServoGains`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.robots.robot_parts.ServoedRobotPart.drive_of_each_joint`
