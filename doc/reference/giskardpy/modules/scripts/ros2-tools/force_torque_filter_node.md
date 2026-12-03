[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.scripts.ros2-tools.force_torque_filter_node`

- **Source:** [`giskardpy/scripts/ros2-tools/force_torque_filter_node.py`](../../../../../../giskardpy/scripts/ros2-tools/force_torque_filter_node.py) (22 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Executable CLI entry point for launching the standalone ROS 2 `ForceTorqueFilterNode` from `giskardpy.ros2_tools.force_torque_filter_node`. It initializes `rclpy`, instantiates `ForceTorqueFilterNode` with a default `FilterConfig`, spins the node to process wrench topics, and cleanly destroys the node and shuts down ROS 2 on exit.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/scripts/ros2-tools/force_torque_filter_node.py:L9-L18`](../../../../../../giskardpy/scripts/ros2-tools/force_torque_filter_node.py#L9-L18) (10 LOC)

```python
def main()
```

**Explanation:** CLI entry point for the standalone ROS 2 force-torque filter script: initializes `rclpy`, creates a `ForceTorqueFilterNode` using default `FilterConfig()` parameters, spins it until interrupted, and unconditionally destroys the node and shuts down `rclpy` in a `finally` block.

**Implementation Details:**
- Key calls: `rclpy.spin`, `node.destroy_node`, `rclpy.shutdown`, `ForceTorqueFilterNode`, `FilterConfig`, `rclpy.init`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/scripts/ros2-tools/force_torque_filter_node.py:22 (<module>)`
