[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.scripts.main`

- **Source:** [`robokudo/src/robokudo/scripts/main.py`](../../../../../../robokudo/src/robokudo/scripts/main.py) (228 lines)
- **Package / Subpackage:** `robokudo`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 0 classes, 1 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Primary ROS 2 command-line executable (`main`) that launches a RoboKudo perception process. Parses `_`-prefixed CLI flags (`_ae`, `_ros_pkg`, `_headless`, `_no3d`, `_nodesuffix`, `_tickrate`, world discovery/fetch timeouts, `_debugmode`), initializes the main node and `QueryActionServer` on separate executors, loads the requested `AnalysisEngine` via `ModuleLoader`, boots `RoboKudo`, and manages deterministic teardown on exit.

> **Module docstring:** The command line program that runs a RoboKudo analysis engine as a ROS node.

## Contents

- **Top-Level Functions:** [`main`](#main)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`robokudo/src/robokudo/scripts/main.py:L40-L224`](../../../../../../robokudo/src/robokudo/scripts/main.py#L40-L224) (185 LOC)

```python
def main() -> None
```

**Explanation:** Primary CLI entry point for running RoboKudo as a ROS 2 perception node. Parses `_`-prefixed arguments (`_ae`, `_ros_pkg`, `_headless`, `_no3d`, `_nodesuffix`, `_tickrate`, `_world_discovery_timeout`, `_world_fetch_timeout`, `_debugmode`), initializes `rclpy` and YAML logging (`logging_levels.yaml`), registers the main `robokudo` ROS node with snapshot-stream parameters, and starts a background `MultiThreadedExecutor` serving `QueryActionServer` (stored on the `py_trees` `Blackboard`). Loads the target `AnalysisEngine` via `ModuleLoader.load_ae`, instantiates `RoboKudo` (with `publishes_own_world=True`), optionally excludes Open3D via `_no3d`, starts and ticks the behavior tree, and cleanly closes `RoboKudo`, executors, and ROS nodes in a `finally` block.

**Contract (Docstring):** Entry point for the RoboKudo system, setting up ROS, parsing arguments, loading the
requested Analysis Engine, and spinning the ROS executors.

**Returns:** `None`

**Implementation Details:**
- Key calls: `robokudo.run`, `logger.info`, `robokudo.close`, `executor_asrv.shutdown`, `thread_asrv.join`, `node_registry.clear`, `node1.destroy_node`, `query_action_server.destroy_node`, `rclpy.ok`, `rclpy.shutdown` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/scripts/main.py:228 (<module>)`

#### `main.<locals>.spin_executor`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/scripts/main.py:L170-L174`](../../../../../../robokudo/src/robokudo/scripts/main.py#L170-L174) (5 LOC)

```python
def spin_executor(exec_: rclpy.Executor) -> None
```

**Explanation:** Background thread target defined inside `robokudo.scripts.main.main` that runs `exec_.spin()` for the `QueryActionServer`'s `MultiThreadedExecutor`. Catches and suppresses `KeyboardInterrupt` so shutdown can proceed cleanly from the main thread's `finally` handler.

**Parameters:**
- `exec_`: `rclpy.Executor`

**Returns:** `None`

**Implementation Details:**
- Key calls: `exec_.spin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `main` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
