[Master Index](../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.tutorial.universal_robot_velocity`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py) (57 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 2 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Tutorial ROS 2 server script demonstrating `ControllerManagerInterface` (auto-discovering controllers from `ros2_control` via `discover_interfaces_from_controller_manager`) to launch closed-loop 50 Hz velocity control for a `MinimalRobot` parsed from `/robot_description`.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`main`](#main)
- **Classes:** [`ControllerManagerInterface`](#class-controllermanagerinterface) (1 methods)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:L28-L46`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py#L28-L46) (19 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a Giskard that commands the robot described on `/robot_description` through
its controller manager.

**Parameters:**
- `node`: `Node` — The node Giskard runs on, which reads the robot description.

**Returns:** `Giskard` — Returns `Giskard(world_source=WorldSpecification(robots=[RobotSpecification.specify_real_robot(MinimalRobot, urdf=RosGraph(node).robot_description())]), robot_interface_config=ControllerMan`.

**Implementation Details:**
- Key calls: `Giskard`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `RosGraph(node).robot_description`, `RosGraph`, `ControllerManagerInterface`, `GiskardServerConfig`, `QPControllerConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:53 (main)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_universal_robot.py:147 (connected_giskard)`, `test/giskardpy_test/test_ros2_stuff/test_integration_universal_robot.py:184 (ControllerManagerRobotTester.setup_giskard)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:L49-L53`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py#L49-L53) (5 LOC)

```python
def main() -> None
```

**Explanation:** Executable tutorial server launching `create_giskard` via `Giskard.launch`, bringing up a 50 Hz closed-loop velocity controller discovered automatically from `ros2_control` for any URDF published on `/robot_description`.

**Contract (Docstring):** Run the Giskard `create_giskard` builds as a ros node until ROS shuts down.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:57 (<module>)`

## Classes

### Class `ControllerManagerInterface`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:L18-L25`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py#L18-L25) | **Bases:** `ClosedLoopRobotInterfaceConfig` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Reads and commands a robot through the active controllers of its ros2_control
controller manager.

#### `ControllerManagerInterface.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:L24-L25`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py#L24-L25) (2 LOC)

```python
def setup(self) -> None
```

**Explanation (Inherited from `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`):** Implement this method to configure how Giskard reads the state of the robot and
how it sends commands, using the `sync_*` and `add_*` methods.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.discover_interfaces_from_controller_manager`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.middleware.ros2.robot_interface_config.ClosedLoopRobotInterfaceConfig.setup`
