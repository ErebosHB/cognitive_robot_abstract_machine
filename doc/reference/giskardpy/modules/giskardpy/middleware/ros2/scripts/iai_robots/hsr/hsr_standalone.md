[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.hsr.hsr_standalone`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py) (35 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Standalone kinematic simulation launcher for the HSR (`HSRB`) robot running `Giskard.standalone(...)` at 20 Hz using the robot's packaged URDF specification.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`main`](#main)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:L11-L24`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py#L11-L24) (14 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a Giskard that simulates the HSR, described by the file its robot class
declares.

**Parameters:**
- `node`: `Node` — The node Giskard runs on, unused because the robot is described by a file.

**Returns:** `Giskard` — Returns `Giskard.standalone(world_source=WorldSpecification(robots=[RobotSpecification.specify_real_robot(HSRB)]), qp_controller_config=QPControllerConfig(target_frequency=20))`.

**Implementation Details:**
- Key calls: `Giskard.standalone`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `QPControllerConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:31 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:L27-L31`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py#L27-L31) (5 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for standalone HSR kinematic simulation: invokes `Giskard.launch(create_giskard=create_giskard)` to run `Giskard.standalone` for `HSRB` at 20 Hz.

**Contract (Docstring):** Run the Giskard `create_giskard` builds as a ros node until ROS shuts down.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_standalone.py:35 (<module>)`
