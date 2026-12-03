[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.daisy.configs`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py) (35 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines ROS 2 configuration types for the dual-arm DAiSy robot: `DAiSyInteractiveMarkerChain` enumerating the left/right gripper Cartesian marker chains, and `DAiSyVelocityInterface` (subclassing `ClosedLoopRobotInterfaceConfig`), which synchronizes robot parts and discovers both arms' forward velocity controllers via `ros2_control`.

## Contents

- **Classes:** [`DAiSyInteractiveMarkerChain`](#class-daisyinteractivemarkerchain) (0 methods), [`DAiSyVelocityInterface`](#class-daisyvelocityinterface) (1 methods)

## Classes

### Class `DAiSyInteractiveMarkerChain`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py:L13-L19`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py#L13-L19) | **Bases:** `Enum` | **Class references:** 2 prod, 0 test

The kinematic chains controllable via interactive markers.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DAiSyVelocityInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py:L23-L35`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py#L23-L35) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Commands both arms of DAiSy through their forward velocity controllers.

#### `DAiSyVelocityInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py:L28-L35`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/configs.py#L28-L35) (8 LOC)

```python
def setup(self)
```

**Explanation (Inherited from `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`):** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `self.discover_interfaces_from_controller_manager`, `self.sync_robot_parts`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 15)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:391 (test_a_controller_manager_in_a_namespace_yields_its_velocity_controller)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:419 (test_an_inactive_velocity_controller_is_not_commanded)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:448 (test_a_whitelist_limits_the_commanded_controllers)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:476 (test_a_whitelisted_controller_that_is_not_loaded_raises)`, `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:498 (test_a_whitelisted_controller_that_is_not_active_raises)` (+10 more)
