[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.tracy.tracy_standalone`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py) (34 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Standalone kinematic simulation launcher for the Tracy robot running `Giskard.standalone(...)` at 33 Hz.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`main`](#main)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py:L10-L23`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py#L10-L23) (14 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a Giskard that simulates Tracy, described by the file its robot class
declares.

**Parameters:**
- `node`: `Node` — The node Giskard runs on, unused because the robot is described by a file.

**Returns:** `Giskard` — Returns `Giskard.standalone(world_source=WorldSpecification(robots=[RobotSpecification.specify_real_robot(Tracy)]), qp_controller_config=QPControllerConfig(target_frequency=33))`.

**Implementation Details:**
- Key calls: `Giskard.standalone`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `QPControllerConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py:30 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py:L26-L30`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py#L26-L30) (5 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for standalone Tracy simulation: calls `Giskard.launch(create_giskard=create_giskard)` to simulate `Tracy` at 33 Hz.

**Contract (Docstring):** Run the Giskard `create_giskard` builds as a ros node until ROS shuts down.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_standalone.py:34 (<module>)`
