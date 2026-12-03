[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.tool_based_actions.simple_demo.demo_cutting`

- **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py) (108 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

PR2 cutting demonstration (`main`) built on `coraplex` tool-based actions. Loads `bread.stl` on the apartment kitchen counter, mounts `big-knife.stl` on the PR2's right gripper via `attach_tool` with `CUT_MOUNT`, annotates `Bread` and `CuttingKnife`, and executes a `Sequence` ending in `CuttingAction` (`CuttingTechnique.SLICE`, 3 cuts of 3 cm thickness) under `KinematicallySimulatedPlanExecutor` with optional ROS 2 visualization.

> **Module docstring:** Cutting demo: a PR2 slices a bread on the apartment kitchen counter with a knife mounted
on its right gripper.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:L42-L104`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py#L42-L104) (63 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.tool_based_actions.simple_demo.demo_cutting`) that constructs the apartment world with a dyed `bread.stl` on the counter and `big-knife.stl` mounted on the PR2's right gripper, annotates `Bread` and `CuttingKnife`, and executes a `Sequence` ending in a 3-slice `CuttingAction` under `KinematicallySimulatedPlanExecutor` inside a `RobotDemonstrationRosSession`.

**Contract (Docstring):** Build the demo world and run the plan on the simulated robot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `RobotDemonstrationRosSession.start`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `selected_visualizations`, `Statechart`, `statechart.add_node`, `executor.compile`, `executor.execute`, `Sequence` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_cutting.py:108 (<module>)`, `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_cutting.py:12 (main)`
