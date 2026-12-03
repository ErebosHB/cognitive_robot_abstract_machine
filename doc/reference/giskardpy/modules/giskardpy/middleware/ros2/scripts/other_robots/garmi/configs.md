[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.other_robots.garmi.configs`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py) (72 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines ROS 2 configuration types for the dual-arm mobile GARMI robot: `GarmiInteractiveMarkerChain` (left/right FR3 TCPs) and `GarmiVelocityInterface`, which syncs TF localization, `/r100_0603/platform/odom/filtered`, and `/garmi/joint_states`, and commands the omni base via `TwistStampedFormat` and both arms via `MultiDOFCommandFormat`.

## Contents

- **Classes:** [`GarmiInteractiveMarkerChain`](#class-garmiinteractivemarkerchain) (0 methods), [`GarmiVelocityInterface`](#class-garmivelocityinterface) (1 methods)

## Classes

### Class `GarmiInteractiveMarkerChain`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:L23-L29`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py#L23-L29) | **Bases:** `Enum` | **Class references:** 4 prod, 0 test

The kinematic chains controllable via interactive markers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GarmiVelocityInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:L33-L72`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py#L33-L72) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Closed-loop velocity interface for the real GARMI robot.

Synchronizes the world state from the merged whole-robot joint state topic and sends
arm joint velocities to the per-arm group controllers, as documented in
garmi_description's docs/real_robot.md (the public interface contract).

#### `GarmiVelocityInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py:L42-L72`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/configs.py#L42-L72) (31 LOC)

```python
def setup(self) -> None
```

**Explanation:** Configures closed-loop ROS 2 interfaces for GARMI: tracks the base `Connection6DoF` via TF, subscribes to `/r100_0603/platform/odom/filtered` for the `OmniDrive`, publishes stamped base twists to `/r100_0603/joy_teleop/cmd_vel`, syncs whole-robot joint states from `/garmi/joint_states`, and creates `MultiDOFCommandFormat` publishers for both left and right FR3 arm controllers.

**Inherited Contract (`giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`):** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.add_joint_group_velocity_command_topic`, `GarmiJoint.right_arm`, `MultiDOFCommandFormat`, `GarmiJoint.left_arm`, `self.sync_joint_state_topic`, `self.add_drive_velocity_command_topic`, `TwistStampedFormat`, `self.sync_odometry_topic`, `self.world.get_connections_by_type`, `self.sync_6dof_joint_with_tf_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`
