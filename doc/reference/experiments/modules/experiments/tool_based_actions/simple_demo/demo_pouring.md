[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.tool_based_actions.simple_demo.demo_pouring`

- **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py) (101 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

PR2 pouring demonstration (`main`) that places `bowl.stl` on the counter, mounts `jeroen_cup.stl` (`CUP_COLOR`, `POUR_MOUNT`) on the PR2's right arm, annotates `Bowl` and `PouringCup`, and executes a `Sequence` concluding with `PouringAction` from the cup into the bowl using `KinematicallySimulatedPlanExecutor`.

> **Module docstring:** Pouring demo: a PR2 pours from a cup held in its right gripper into a bowl on the
apartment kitchen counter.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:L38-L97`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py#L38-L97) (60 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.tool_based_actions.simple_demo.demo_pouring`) that loads `bowl.stl` on the counter, attaches `jeroen_cup.stl` to the PR2's right gripper, registers `Bowl` and `PouringCup` annotations, and executes the approach and `PouringAction` sequence under `KinematicallySimulatedPlanExecutor`.

**Contract (Docstring):** Build the demo world and run the plan on the simulated robot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `RobotDemonstrationRosSession.start`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `selected_visualizations`, `Statechart`, `statechart.add_node`, `executor.compile`, `executor.execute`, `Sequence` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_pouring.py:101 (<module>)`, `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_pouring.py:12 (main)`
