[Master Index](../../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.other_robots.garmi.garmi_standalone`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py) (46 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Standalone kinematic simulation launcher for the GARMI robot running `Giskard.standalone(...)` at 20 Hz, with an optional `--interactive-marker` flag to spawn RViz interactive markers for both FR3 TCPs.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py:L18-L42`](../../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py#L18-L42) (25 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point for standalone GARMI simulation: parses `--interactive-marker`, initializes the `giskard` background node, builds a 20 Hz `Giskard.standalone` instance for `Garmi`, optionally launches `InteractiveMarkerNode` in a background thread for both arms, and blocks in `giskard.live()`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `giskard.live`, `InteractiveMarkerNode.start_in_background_thread`, `Giskard.standalone`, `WorldSpecification`, `RobotSpecification.specify_real_robot`, `QPControllerConfig`, `background_node.init_node`, `parser.parse_known_args`, `parser.add_argument`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/other_robots/garmi/garmi_standalone.py:46 (<module>)`
