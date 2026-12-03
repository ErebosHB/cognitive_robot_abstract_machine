[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.tool_based_actions.simple_demo.demo_mixing`

- **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py) (93 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

PR2 mixing demonstration (`main`) that spawns `bowl.stl` on the kitchen counter, attaches `whisk.stl` to the right gripper (`MIX_MOUNT`), adds `Bowl` and `Whisk` semantic annotations, and runs a `Sequence` closing the gripper, parking arms, raising the torso, navigating in front of the counter, and executing `MixingAction` in kinematic simulation.

> **Module docstring:** Mixing demo: a PR2 mixes the contents of a bowl on the apartment kitchen counter with a
whisk mounted on its right gripper.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:L37-L89`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py#L37-L89) (53 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.tool_based_actions.simple_demo.demo_mixing`) that places `bowl.stl` on the counter, mounts `whisk.stl` onto the PR2's right gripper, adds `Bowl` and `Whisk` annotations, and runs `SetGripperAction -> ParkArmsAction -> MoveTorsoAction -> NavigateAction -> MixingAction` in kinematic simulation with ROS visualization.

**Contract (Docstring):** Build the demo world and run the plan on the simulated robot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `RobotDemonstrationRosSession.start`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `selected_visualizations`, `Statechart`, `statechart.add_node`, `executor.compile`, `executor.execute`, `Sequence` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_mixing.py:93 (<module>)`, `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_mixing.py:12 (main)`
