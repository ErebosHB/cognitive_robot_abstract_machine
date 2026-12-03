[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.garden`

- **Source:** [`robokudo/src/robokudo/garden.py`](../../../../../robokudo/src/robokudo/garden.py) (93 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `grow_tree`, the central RoboKudo behavior-tree bootstrapper that initializes visualization double-buffers and trigger flags on the `Blackboard`, optionally wraps the pipeline in `OneShot` (`run_once=True`) and/or a parallel `VisualizationManager` (`include_gui=True`), and invokes `BehaviourTree.setup`.

> **Module docstring:** Tree initialization utilities for RoboKudo.

This module provides functionality to initialize and set up behavior trees in RoboKudo.
It handles the creation of visualization structures, blackboard initialization, and
proper tree setup.

The module is responsible for:

* Setting up the blackboard with required data structures
* Initializing visualization components when needed
* Supporting single-shot execution for testing
* Configuring proper tree structure with or without GUI

## Contents

- **Top-Level Functions:** [`grow_tree`](#grow_tree)

## Top-Level Functions

### `grow_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/garden.py:L33-L93`](../../../../../robokudo/src/robokudo/garden.py#L33-L93) (61 LOC)

```python
def grow_tree(tree: Behaviour, node: Node, include_gui: bool=True, run_once: bool=False, visualizer_types: list[type] | None=None) -> BehaviourTree
```

**Explanation:** Prepares a RoboKudo `BehaviourTree` for execution: initializes double-buffered visualization maps (`annotator_output_pipeline_map_visualized` and `annotator_output_pipeline_map_buffer`) and `pipeline_trigger` on the `Blackboard`, optionally wraps `tree` in a `OneShot` decorator when `run_once=True`, optionally pairs it in an unsynchronized `Parallel` root with `VisualizationManager` when `include_gui=True`, and calls `behavior_tree.setup(node=node, timeout=Duration.INFINITE)`.

**Contract (Docstring):** Initialize a behavior tree with all required RoboKudo data structures.

Sets up the blackboard with visualization maps and creates proper tree structure.
Can optionally wrap the tree in a OneShot decorator for testing or add GUI
visualization support.

**Parameters:**
- `tree`: `Behaviour` — The behavior tree to initialize
- `node`: `Node` — The ROS node to use for tree setup
- `include_gui`: `bool` = `True` — Whether to include visualization support, defaults to True
- `run_once`: `bool` = `False` — Whether to wrap tree in OneShot for single execution, defaults to False
- `visualizer_types`: `list[type] | None` = `None` — Visualizer backends the GUI should instantiate, forwarded to `robokudo.vis.visualizer_manager.VisualizationManager`. Defaults to all of them. Has no effect when `include_gui` is False.

**Returns:** `BehaviourTree` — The initialized behavior tree

**Implementation Details:**
- Key calls: `behavior_tree.setup`, `Parallel`, `ParallelPolicy.SuccessOnAll`, `root.add_child`, `VisualizationManager`, `BehaviourTree`, `OneShot`, `blackboard.set`, `AnnotatorOutputPerPipelineMap`, `Blackboard`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/process.py:201 (RoboKudo.start)`, `robokudo/src/robokudo/utils/tree_execution.py:129 (run_tree_once)`, `robokudo/src/robokudo/utils/tree_execution.py:171 (run_tree_until_successful_cas_count)`
- Test references: `test/robokudo_test/test_garden.py:41 (test_grow_tree_forwards_visualizer_types_to_the_visualization_manager)`
