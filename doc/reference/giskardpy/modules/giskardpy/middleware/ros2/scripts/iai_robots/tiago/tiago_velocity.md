[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.tiago.tiago_velocity`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py) (50 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Closed-loop ROS 2 velocity controller launcher for the real TIAGo robot, pairing `TiagoVelocityInterface` with a 40 Hz QP controller configured with a 0.9 s braking time.

> **Module docstring:** Launch Giskard with closed-loop velocity control for the TIAGo robot.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`main`](#main)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py:L21-L39`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py#L21-L39) (19 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a Giskard that commands TIAGo, described by what the robot publishes on
`/robot_description`.

**Parameters:**
- `node`: `Node` — The node Giskard runs on, which reads the robot description.

**Returns:** `Giskard` — Configured closed-loop Giskard instance.

**Implementation Details:**
- Key calls: `Giskard`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `TiagoVelocityInterface`, `GiskardServerConfig`, `QPControllerConfig`, `timedelta`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py:46 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py:L42-L46`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py#L42-L46) (5 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for closed-loop TIAGo velocity control: calls `Giskard.launch(create_giskard=create_giskard)` to launch the 40 Hz `TiagoVelocityInterface` server.

**Contract (Docstring):** Run the Giskard `create_giskard` builds as a ros node until ROS shuts down.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tiago/tiago_velocity.py:50 (<module>)`
