[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.tree_execution`

- **Source:** [`robokudo/src/robokudo/utils/tree_execution.py`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py) (198 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 4 top-level functions, 6 total functions/methods (2 active, 0 test-only, 4 unreferenced)

## Overview

Provides rate-limited ROS 2 `py_trees` execution utilities (`_tick_tree_until`, `run_tree_once`, `run_tree_until_successful_cas_count`) that manage a local `MultiThreadedExecutor` for the main node and `QueryActionServer` while ticking until one-shot completion or a target number of distinct `CAS` passes.

> **Module docstring:** Tree execution utilities for RoboKudo.

This module provides utilities for executing behavior trees in ROS environments.
It supports:

* One-shot tree execution with GUI option
* Rate-limited tree ticking
* Status monitoring and completion detection
* ROS time handling

Dependencies:

* py_trees for behavior tree functionality
* rospy for ROS integration

## Contents

- **Top-Level Functions:** [`_query_is_active`](#_query_is_active), [`_tick_tree_until`](#_tick_tree_until), [`run_tree_once`](#run_tree_once), [`run_tree_until_successful_cas_count`](#run_tree_until_successful_cas_count)

## Top-Level Functions

### `_query_is_active`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree_execution.py:L43-L52`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py#L43-L52) (10 LOC)

```python
def _query_is_active() -> bool
```

**Explanation:** Check whether the current behavior tree is handling a query.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `query_server.is_active`, `blackboard.get`, `blackboard.exists`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/tree_execution.py:139 (run_tree_once.stop_condition)`

### `_tick_tree_until`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree_execution.py:L55-L102`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py#L55-L102) (48 LOC)

```python
def _tick_tree_until(ae_root: BehaviourTree, node: Node, stop_condition: Callable[[int], _T | None], tick_rate: int) -> _T | None
```

**Explanation:** Executes a pre-configured `py_trees.trees.BehaviourTree` in a paced loop at `tick_rate` Hz until `stop_condition(tick_count)` returns a non-`None` result or `node.context` shuts down. Registers `node` and (if present on the `Blackboard`) `BBIdentifier.QUERY_SERVER` on a local 2-thread `MultiThreadedExecutor`, ticks the tree, spins ROS callbacks once per tick period, sleeps for any leftover interval, and cleanly removes nodes and shuts down the executor in `finally`.

**Contract (Docstring):** Tick an already setup tree until `stop_condition` returns a result.

**Parameters:**
- `ae_root`: `BehaviourTree`
- `node`: `Node`
- `stop_condition`: `Callable[[int], _T | None]`
- `tick_rate`: `int`

**Returns:** `_T | None`

**Implementation Details:**
- Key calls: `executor.add_node`, `executor_nodes.append`, `Blackboard`, `blackboard.exists`, `blackboard.get`, `rclpy.ok`, `time.monotonic`, `ae_root.tick`, `stop_condition`, `executor.spin_once` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/tree_execution.py:146 (run_tree_once)`, `robokudo/src/robokudo/utils/tree_execution.py:197 (run_tree_until_successful_cas_count)`

### `run_tree_once`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/tree_execution.py:L105-L146`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py#L105-L146) (42 LOC)

```python
def run_tree_once(tree: Behaviour, node: Node, include_gui: bool=False, max_iterations: int=500, tick_rate: int=5) -> Status | None
```

**Explanation:** Convenience runner (currently unreferenced in production) that executes a RoboKudo behavior tree through a single completed pass. Wraps `tree` in `grow_tree(..., run_once=True)` (producing a `OneShot` root), initializes descendants via `setup_with_descendants_rk`, and delegates ticking to `_tick_tree_until` with a `stop_condition` that waits for `OneShot` completion while deferring termination if a query is still active.

**Contract (Docstring):** Execute a behavior tree once with monitoring.

This function:
* Grows the tree with optional GUI
* Sets up all descendants
* Ticks the tree at specified rate
* Monitors for completion via OneShot decorator
* Handles ROS time exceptions

**Parameters:**
- `tree`: `Behaviour` — Root behavior of tree to execute
- `node`: `Node` — a ros node
- `include_gui`: `bool` = `False` — Whether to show GUI visualization, defaults to False
- `max_iterations`: `int` = `500` — Maximum number of ticks before timeout, defaults to 500
- `tick_rate`: `int` = `5` — Rate to tick tree in Hz, defaults to 5

**Returns:** `Status | None` — Final tree status (SUCCESS/FAILURE) or None if timed out

**Implementation Details:**
- Key calls: `_tick_tree_until`, `isinstance`, `setup_with_descendants_rk`, `grow_tree`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `run_tree_once.<locals>.stop_condition`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/tree_execution.py:L135-L144`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py#L135-L144) (10 LOC)

```python
def stop_condition(tick_count: int) -> Status | None
```

**Explanation:** Closure inside `run_tree_once` evaluating per-tick termination against `max_iterations` and `one_shot.status`. Returns `one_shot.status` upon hitting `max_iterations` or reaching `SUCCESS`/`FAILURE`, except when `one_shot.status is Status.SUCCESS` and `_query_is_active()` is still `True` (keeping ticks running until the action server finishes replying).

**Parameters:**
- `tick_count`: `int`

**Returns:** `Status | None`

**Implementation Details:**
- Key calls: `_query_is_active`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `run_tree_once` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `run_tree_until_successful_cas_count`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/tree_execution.py:L149-L198`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py#L149-L198) (50 LOC)

```python
def run_tree_until_successful_cas_count(tree: Behaviour, node: Node, expected_cas_count: int, include_gui: bool=False, max_iterations: int=500, tick_rate: int=20, on_successful_cas: Callable[[CAS], None] | None=None) -> list
```

**Explanation:** Continuous tree-execution helper (currently unreferenced in production) that runs a non-`OneShot` pipeline until `expected_cas_count` distinct successful `CAS` instances have been produced. Validates `expected_cas_count >= 0`, builds and sets up the tree via `grow_tree(..., run_once=False)` and `setup_with_descendants_rk`, invokes optional `on_successful_cas(cas)` callbacks on each newly completed `cas.cas_id`, and returns the collected `CAS` list (raising `TimeoutError` after `max_iterations` ticks).

**Contract (Docstring):** Execute a tree until a requested number of distinct successful CASes exist.

The tree is setup once without a `OneShot` wrapper so continuously running
pipelines can process multiple percepts using the same ROS node.
`on_successful_cas` is called immediately after each new successful CAS is
observed.

**Parameters:**
- `tree`: `Behaviour`
- `node`: `Node`
- `expected_cas_count`: `int`
- `include_gui`: `bool` = `False`
- `max_iterations`: `int` = `500`
- `tick_rate`: `int` = `20`
- `on_successful_cas`: `Callable[[CAS], None] | None` = `None`

**Returns:** `list`

**Implementation Details:**
- Key calls: `_tick_tree_until`, `set`, `setup_with_descendants_rk`, `grow_tree`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `run_tree_until_successful_cas_count.<locals>.stop_condition`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/tree_execution.py:L177-L195`](../../../../../../robokudo/src/robokudo/utils/tree_execution.py#L177-L195) (19 LOC)

```python
def stop_condition(tick_count: int) -> list | None
```

**Explanation:** Closure inside `run_tree_until_successful_cas_count` that tracks unique `tree.cas.cas_id` values whenever `tree.status is Status.SUCCESS`, invokes `on_successful_cas`, returns the collected list once `expected_cas_count` is reached, and raises `TimeoutError` if `tick_count >= max_iterations`.

**Parameters:**
- `tick_count`: `int`

**Returns:** `list | None`

**Implementation Details:**
- Key calls: `TimeoutError`, `len`, `seen_cas_ids.add`, `successful_cas_instances.append`, `on_successful_cas`
- Raises: `TimeoutError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `run_tree_until_successful_cas_count` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
