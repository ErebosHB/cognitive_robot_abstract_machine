[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.tool_based_actions.simple_demo.demo_wiping`

- **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py) (84 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

PR2 wiping demonstration (`main`) that attaches a primitive yellow box sponge (`attach_sponge`) to the PR2's right tool frame, annotates it as `Sponge`, and executes a `Sequence` navigating to the kitchen counter and running `WipingAction` over `TARGET_POSITION_XYZ` in kinematic simulation.

> **Module docstring:** Wiping demo: a PR2 wipes a patch of the apartment kitchen counter with a sponge mounted
on its right gripper.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:L32-L80`](../../../../../../../experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py#L32-L80) (49 LOC)

```python
def main() -> None
```

**Explanation:** CLI entry point (`python -m experiments.tool_based_actions.simple_demo.demo_wiping`) that builds the apartment world, mounts a primitive yellow box sponge via `attach_sponge`, annotates it as `Sponge`, and executes a `Sequence` navigating to the counter and performing `WipingAction` at `TARGET_POSITION_XYZ`.

**Contract (Docstring):** Build the demo world and run the plan on the simulated robot.

**Returns:** `None`

**Implementation Details:**
- Key calls: `RobotDemonstrationRosSession.start`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `RobotAccess`, `selected_visualizations`, `Statechart`, `statechart.add_node`, `executor.compile`, `executor.execute`, `Sequence` (+14 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/tool_based_actions/simple_demo/demo_wiping.py:84 (<module>)`, `experiments/src/experiments/tool_based_actions/simple_demo/test_demo_wiping.py:12 (main)`
