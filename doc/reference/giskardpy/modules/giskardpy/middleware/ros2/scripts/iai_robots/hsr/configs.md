[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.hsr.configs`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py) (45 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `HSRVelocityInterface` for the Toyota HSR robot, wiring TF localization (`map` -> mobile base odometry frame), semantic robot-part inputs, `/omni_base_controller/cmd_vel` omnidirectional base control, and the 7-joint arm/head velocity topic `/realtime_body_controller_real/command`.

## Contents

- **Classes:** [`HSRVelocityInterface`](#class-hsrvelocityinterface) (1 methods)

## Classes

### Class `HSRVelocityInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:L14-L45`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py#L14-L45) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Commands the arm, head and drive of the HSR through their velocity controllers.

#### `HSRVelocityInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py:L19-L45`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/configs.py#L19-L45) (27 LOC)

```python
def setup(self)
```

**Explanation:** Configures closed-loop ROS 2 interfaces for the HSR: tracks the base `Connection6DoF` against TF (`map` -> mobile base odometry body), binds semantic robot-part input sources, attaches an `OmniDrive` twist publisher on `/omni_base_controller/cmd_vel`, and registers a 7-joint group velocity publisher on `/realtime_body_controller_real/command`.

**Inherited Contract (`giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`):** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

**Implementation Details:**
- Key calls: `self.add_joint_group_velocity_command_topic`, `self.add_drive_velocity_command_topic`, `self.world.get_connections_by_type`, `self.sync_robot_parts`, `self.sync_6dof_joint_with_tf_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`
