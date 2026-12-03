[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.tiago.tiago_standalone`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py) (42 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Standalone kinematic simulation launcher for the TIAGo robot using `Giskard.standalone(...)` and `QPControllerConfig.create_with_simulation_defaults()`.

> **Module docstring:** Launch Giskard in standalone kinematic simulation mode for the TIAGo robot.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`main`](#main)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:L19-L31`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py#L19-L31) (13 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a standalone Giskard instance configured for the TIAGo robot.

**Parameters:**
- `node`: `Node` — The ROS 2 node Giskard runs on.

**Returns:** `Giskard` — Configured standalone Giskard instance.

**Implementation Details:**
- Key calls: `Giskard.standalone`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `QPControllerConfig.create_with_simulation_defaults`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:38 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:L34-L38`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py#L34-L38) (5 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for standalone TIAGo kinematic simulation: calls `Giskard.launch(create_giskard=create_giskard)` using `QPControllerConfig.create_with_simulation_defaults()`.

**Contract (Docstring):** Run the Giskard built by `create_giskard` as a ROS 2 node until shutdown.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_standalone.py:42 (<module>)`
