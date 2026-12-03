[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.tiago.configs`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py) (120 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines `TiagoVelocityInterface` for the dual-arm TIAGo robot, providing ordered joint-name tables and wiring TF base localization, semantic robot parts, `/cmd_vel` differential drive commands, and separate joint group velocity topics for left arm, right arm, torso, and head.

> **Module docstring:** Robot interface configurations for the TIAGo robot in ROS 2.

## Contents

- **Classes:** [`TiagoVelocityInterface`](#class-tiagovelocityinterface) (5 methods)

## Classes

### Class `TiagoVelocityInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:L20-L120`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py#L20-L120) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Commands the dual arms, torso, head, and mobile base of TIAGo through their velocity
controllers.

#### `TiagoVelocityInterface.left_arm_velocity_joint_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:L27-L41`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py#L27-L41) (15 LOC)

```python
@staticmethod
def left_arm_velocity_joint_names() -> list[TiagoJoint]
```

**Explanation:** Joints driven by /arm_left_velocity_controller/command.

Their order matches the controller's YAML command layout, so it is significant.

**Returns:** `list[TiagoJoint]` — Returns `[TiagoJoint.LEFT_ARM_1, TiagoJoint.LEFT_ARM_2, TiagoJoint.LEFT_ARM_3, TiagoJoint.LEFT_ARM_4, TiagoJoint.LEFT_ARM_5, TiagoJoint.LEFT_ARM_6, TiagoJoint.LEFT_ARM_7]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:100 (TiagoVelocityInterface.setup)`

#### `TiagoVelocityInterface.right_arm_velocity_joint_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:L44-L58`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py#L44-L58) (15 LOC)

```python
@staticmethod
def right_arm_velocity_joint_names() -> list[TiagoJoint]
```

**Explanation:** Joints driven by /arm_right_velocity_controller/command.

Their order matches the controller's YAML command layout, so it is significant.

**Returns:** `list[TiagoJoint]` — Returns `[TiagoJoint.RIGHT_ARM_1, TiagoJoint.RIGHT_ARM_2, TiagoJoint.RIGHT_ARM_3, TiagoJoint.RIGHT_ARM_4, TiagoJoint.RIGHT_ARM_5, TiagoJoint.RIGHT_ARM_6, TiagoJoint.RIGHT_ARM_7]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:106 (TiagoVelocityInterface.setup)`

#### `TiagoVelocityInterface.torso_velocity_joint_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:L61-L69`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py#L61-L69) (9 LOC)

```python
@staticmethod
def torso_velocity_joint_names() -> list[TiagoJoint]
```

**Explanation:** Joints driven by /torso_velocity_controller/command.

Their order matches the controller's YAML command layout, so it is significant.

**Returns:** `list[TiagoJoint]` — Returns `[TiagoJoint.TORSO_LIFT]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:112 (TiagoVelocityInterface.setup)`

#### `TiagoVelocityInterface.head_velocity_joint_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:L72-L81`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py#L72-L81) (10 LOC)

```python
@staticmethod
def head_velocity_joint_names() -> list[TiagoJoint]
```

**Explanation:** Joints driven by /head_velocity_controller/command.

Their order matches the controller's YAML command layout, so it is significant.

**Returns:** `list[TiagoJoint]` — Returns `[TiagoJoint.HEAD_1, TiagoJoint.HEAD_2]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:118 (TiagoVelocityInterface.setup)`

#### `TiagoVelocityInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py:L83-L120`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/configs.py#L83-L120) (38 LOC)

```python
def setup(self) -> None
```

**Explanation:** Configures closed-loop ROS 2 interfaces for the dual-arm TIAGo: tracks the `map`-to-odometry `Connection6DoF` via TF, syncs robot parts, registers `/cmd_vel` for the `DifferentialDrive`, and attaches four `JointGroupVelocityCommandPublisher` instances for `/arm_left_velocity_controller/command`, `/arm_right_velocity_controller/command`, `/torso_velocity_controller/command`, and `/head_velocity_controller/command`.

**Inherited Contract (`giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`):** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_joint_group_velocity_command_topic`, `self.head_velocity_joint_names`, `self.torso_velocity_joint_names`, `self.right_arm_velocity_joint_names`, `self.left_arm_velocity_joint_names`, `self.add_drive_velocity_command_topic`, `self.world.get_connections_by_type`, `self.sync_robot_parts`, `self.sync_6dof_joint_with_tf_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`
