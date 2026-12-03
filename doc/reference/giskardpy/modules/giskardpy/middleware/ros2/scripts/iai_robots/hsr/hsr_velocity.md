[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.hsr.hsr_velocity`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py) (49 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Closed-loop ROS 2 velocity controller launcher for the real HSR (`HSRB`) robot. Reads the URDF from `/robot_description`, uses `HSRVelocityInterface`, and runs the QP controller at 40 Hz with a 0.35 s braking horizon.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`main`](#main)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:L16-L38`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py#L16-L38) (23 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a Giskard that commands the HSR, described by what the robot publishes on
`/robot_description`.

**Parameters:**
- `node`: `Node` — The node Giskard runs on, which reads the robot description.

**Returns:** `Giskard` — Returns `Giskard(world_source=WorldSpecification(robots=[RobotSpecification.specify_real_robot(HSRB, urdf=RosGraph(node).robot_description())]), robot_interface_config=HSRVelocityInterface(`.

**Implementation Details:**
- Key calls: `Giskard`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `RosGraph(node).robot_description`, `RosGraph`, `HSRVelocityInterface`, `GiskardServerConfig`, `QPControllerConfig`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:45 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:L41-L45`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py#L41-L45) (5 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for closed-loop HSR velocity control: invokes `Giskard.launch(create_giskard=create_giskard)` to bring up the 40 Hz `HSRVelocityInterface` motion server.

**Contract (Docstring):** Run the Giskard `create_giskard` builds as a ros node until ROS shuts down.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:49 (<module>)`
