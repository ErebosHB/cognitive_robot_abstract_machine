[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.sage_10k.sage10k_demo`

- **Source:** [`experiments/src/experiments/sage_10k/sage10k_demo.py`](../../../../../../experiments/src/experiments/sage_10k/sage10k_demo.py) (77 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Batch entry-point runner (`run_demo` and `__main__` loop) that discovers every concrete subclass of `Sage10kAbstractDemoHSRB` via `krrood.utils.recursive_subclasses` and executes them sequentially with a `tqdm` progress bar. Spins up a background `rclpy` `SingleThreadedExecutor` and `VizMarkerPublisher`, compiles each `demo.plan` inside a `Statechart` backed by `KinematicallySimulatedPlanExecutor` and `demo.context_extensions`, executes the plan, and stops visualization markers between scenes.

> **Module docstring:** Sage10k Demos Runner
====================

This script executes all available demos in the Sage10k dataset. It iterates through
all subclasses of Sage10kAbstractDemo, setting up the simulation environment for each,
and executing the predefined robot plans.

Each demo run involves:
1. Creating the simulation world.
2. Initializing a ROS 2 node and executor.
3. Starting a visualization marker publisher for real-time feedback.
4. Performing the robot's plan in a simulated environment.

> **Warning:**
    Running this script executes all demos in sequence, which takes approximately 20 minutes to complete.

## Contents

- **Top-Level Functions:** [`run_demo`](#run_demo)

## Top-Level Functions

### `run_demo`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/sage_10k/sage10k_demo.py:L36-L70`](../../../../../../experiments/src/experiments/sage_10k/sage10k_demo.py#L36-L70) (35 LOC)

```python
def run_demo(demo: Sage10kAbstractDemoHSRB)
```

**Explanation:** Entry-point function called for each concrete `Sage10kAbstractDemoHSRB` subclass by `sage10k_demo.py`'s `__main__` loop to run one Sage10k HSRB demo end-to-end. Invokes `demo.create_world()`, initializes `rclpy` if inactive, starts a daemon `SingleThreadedExecutor` thread spinning a `"test_node"` ROS 2 node, and launches `VizMarkerPublisher` for `demo.world`. Instantiates `KinematicallySimulatedPlanExecutor` with `StatechartContext.with_extensions(world=demo.world, extensions=demo.context_extensions)` (binding `RobotAccess` and `StatementGrounding(ProbabilisticBackend())`), compiles and executes `demo.plan` inside a `Statechart`, stops the marker publisher, and releases `demo`.

**Contract (Docstring):** Runs a single Sage10k demo.

This function initializes a ROS 2 node, sets up the simulation world, starts a
visualization marker publisher, and performs the robot's plan.

**Parameters:**
- `demo`: `Sage10kAbstractDemoHSRB` — The demo instance to run.

**Implementation Details:**
- Key calls: `viz_marker_publisher.stop`, `plan_executor.execute`, `plan_executor.compile`, `statechart.add_node`, `Statechart`, `KinematicallySimulatedPlanExecutor`, `StatechartContext.with_extensions`, `VizMarkerPublisher`, `time.sleep`, `thread.start` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/sage_10k/sage10k_demo.py:77 (<module>)`
