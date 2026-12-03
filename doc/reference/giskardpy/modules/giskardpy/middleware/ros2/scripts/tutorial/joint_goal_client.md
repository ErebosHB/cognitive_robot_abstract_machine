[Master Index](../../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../../README.md)

# Module `giskardpy.middleware.ros2.scripts.tutorial.joint_goal_client`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py) (53 lines)
- **Package / Subpackage:** `giskardpy`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 1 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Tutorial ROS 2 client script demonstrating how to connect `GiskardClientExecutor`, build a minimal `Statechart` containing a `JointPositionList` goal for a Universal Robots arm paired with `EndMotion.when_true`, and execute it synchronously.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`UniversalRobotJoint`](#class-universalrobotjoint) (0 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:L24-L49`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py#L24-L49) (26 LOC)

```python
def main() -> None
```

**Explanation:** Executable tutorial client demonstrating Giskard remote execution: initializes `giskard_client`, connects `GiskardClientExecutor`, builds a `Statechart` with a `JointPositionList` targeting `SHOULDER_PAN=0.5` and `ELBOW=1.0` plus `EndMotion.when_true`, compiles and runs the goal synchronously, and shuts down the background node.

**Contract (Docstring):** Move two joints of the arm to a goal and wait until the motion ends.

**Returns:** `None`

**Implementation Details:**
- Key calls: `background_node.shutdown`, `giskard.execute`, `giskard.compile`, `motion_statechart.add_node`, `EndMotion.when_true`, `JointPositionList`, `JointState.from_str_dict`, `Statechart`, `GiskardClientExecutor`, `background_node.get_node` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:53 (<module>)`

## Classes

### Class `UniversalRobotJoint`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py:L10-L21`](../../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/joint_goal_client.py#L10-L21) | **Bases:** `JointName` | **Class references:** 2 prod, 4 test

The joints of a Universal Robots arm, in the order its velocity controller expects
its commands.

*No methods defined directly on this class (pure data/enum/marker class).*
