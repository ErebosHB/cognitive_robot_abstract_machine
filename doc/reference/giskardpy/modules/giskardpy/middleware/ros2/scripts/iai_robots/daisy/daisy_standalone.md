[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.iai_robots.daisy.daisy_standalone`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py) (68 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Standalone kinematic simulation launcher for the DAiSy robot at 33 Hz via `Giskard.standalone(...)`. Supports an optional `--interactive-marker` CLI flag to spawn an RViz `InteractiveMarkerNode` in a background thread for both DAiSy grippers.

## Contents

- **Top-Level Functions:** [`create_giskard`](#create_giskard), [`create_giskard_with_interactive_markers`](#create_giskard_with_interactive_markers), [`main`](#main)

## Top-Level Functions

### `create_giskard`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:L18-L31`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py#L18-L31) (14 LOC)

```python
def create_giskard(node: Node) -> Giskard
```

**Explanation:** Build a Giskard that simulates DAiSy, described by the file its robot class
declares.

**Parameters:**
- `node`: `Node` — The node Giskard runs on, unused because the robot is described by a file.

**Returns:** `Giskard` — Returns `Giskard.standalone(world_source=WorldSpecification(robots=[RobotSpecification.specify_real_robot(DAiSy)]), qp_controller_config=QPControllerConfig(target_frequency=33))`.

**Implementation Details:**
- Key calls: `Giskard.standalone`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `QPControllerConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:41 (create_giskard_with_interactive_markers)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:64 (main)`

### `create_giskard_with_interactive_markers`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:L34-L45`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py#L34-L45) (12 LOC)

```python
def create_giskard_with_interactive_markers(node: Node) -> Giskard
```

**Explanation:** Build the Giskard `create_giskard` builds and start the interactive marker
server that moves DAiSy's grippers through it from RViz.

**Parameters:**
- `node`: `Node` — The node Giskard runs on.

**Returns:** `Giskard` — Returns `giskard`.

**Implementation Details:**
- Key calls: `InteractiveMarkerNode.start_in_background_thread`, `create_giskard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:62 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:L48-L64`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py#L48-L64) (17 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for standalone DAiSy simulation: parses `--interactive-marker` via `parse_known_args()` (ignoring ROS 2 `--ros-args`) and launches Giskard with `Giskard.launch(...)`, passing `create_giskard_with_interactive_markers` when the flag is set or `create_giskard` otherwise.

**Contract (Docstring):** Run the Giskard `create_giskard` builds as a ros node until ROS shuts down,
with the interactive markers if `--interactive-marker` is given.

**Returns:** `None`

**Implementation Details:**
- Key calls: `Giskard.launch`, `parser.parse_known_args`, `parser.add_argument`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_standalone.py:68 (<module>)`
