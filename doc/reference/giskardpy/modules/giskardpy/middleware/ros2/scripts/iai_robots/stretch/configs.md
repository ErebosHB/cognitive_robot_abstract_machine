[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.stretch.configs`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py) (63 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `StretchVelocityInterface` for Hello Robot Stretch, synchronizing the `map`-to-odometry 6-DoF TF frame and robot parts, publishing base twists to `/stretch/cmd_vel`, and publishing the 10-joint ordered velocity array to `/joint_velocity_cmd` with a 0.03 minimum velocity deadband exempted on `LIFT`, `ARM_L0`, and `GRIPPER_LEFT_FINGER`.

## Contents

- **Classes:** [`StretchVelocityInterface`](#class-stretchvelocityinterface) (2 methods)

## Classes

### Class `StretchVelocityInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:L15-L63`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py#L15-L63) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Commands the arm, head and drive of Stretch through their velocity controllers.

#### `StretchVelocityInterface.velocity_controlled_joint_names`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:L21-L38`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py#L21-L38) (18 LOC)

```python
@staticmethod
def velocity_controlled_joint_names() -> list[StretchJoint]
```

**Explanation:** The joints driven by the velocity group controller.

Their order matches the controller's command layout, so it is significant.

**Returns:** `list[StretchJoint]` — Returns `[StretchJoint.ARM_L0, StretchJoint.LIFT, StretchJoint.WRIST_YAW, StretchJoint.WRIST_PITCH, StretchJoint.WRIST_ROLL, StretchJoint.HEAD_PAN, StretchJoint.HEAD_TILT, StretchJoint.GRIP`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:56 (StretchVelocityInterface.setup)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_stretch_configs.py:37 (test_velocity_controlled_joints_exist_in_the_world)`, `test/giskardpy_test/test_ros2_stuff/test_stretch_configs.py:65 (test_velocity_interface_sets_up_against_the_robot_description)`

#### `StretchVelocityInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py:L40-L63`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/configs.py#L40-L63) (24 LOC)

```python
def setup(self)
```

**Explanation (Inherited from `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`):** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.add_joint_group_velocity_command_topic`, `self.velocity_controlled_joint_names`, `self.add_drive_velocity_command_topic`, `self.world.get_connections_by_type`, `self.sync_robot_parts`, `self.sync_6dof_joint_with_tf_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`
