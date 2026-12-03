[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.tracy.configs`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py) (24 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `TracyVelocityInterface` for the dual-arm Tracy robot, syncing semantic robot parts and discovering `FORWARD_VELOCITY` controllers across every controller manager in `TracyControllerManager`.

## Contents

- **Classes:** [`TracyVelocityInterface`](#class-tracyvelocityinterface) (1 methods)

## Classes

### Class `TracyVelocityInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py:L13-L24`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py#L13-L24) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Commands both arms of Tracy through their forward velocity controllers.

#### `TracyVelocityInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py:L18-L24`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/configs.py#L18-L24) (7 LOC)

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
