[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.vis.visualizer_manager`

- **Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py) (183 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `VisualizationManager`, a `py_trees` behavior scheduled in parallel with perception pipelines by `grow_tree`. Swaps blackboard double-buffers (`annotator_output_pipeline_map_buffer` to `annotator_output_pipeline_map_visualized`) on `redraw`, lazily constructs configured `Visualizer` backends per pipeline, drives their tick lifecycle, and returns `Status.FAILURE` upon termination request.

> **Module docstring:** Showing the annotator outputs of RoboKudo pipelines in the OpenCV, Open3D and ROS
visualizers.

## Contents

- **Classes:** [`VisualizationManager`](#class-visualizationmanager) (5 methods)

## Classes

### Class `VisualizationManager`

**Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py:L25-L183`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py#L25-L183) | **Bases:** `Behaviour` | **Class references:** 2 prod, 4 test

Behaviour tree node that gives every pipeline of its tree one visualizer of each
type and shows the pipeline's latest annotator outputs in them.

#### `VisualizationManager.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py:L31-L57`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py#L31-L57) (27 LOC)

```python
def __init__(self, name: str, visualizer_types: list[type] | None=None) -> None
```

**Explanation:** Initializes the `VisualizationManager` `py_trees` behavior that coordinates all visualization backends across every `Pipeline` in an analysis engine. Configures `visualizer_types` (defaulting to `[CVVisualizer, O3DVisualizer, SharedROSVisualizer, AllAnnotatorROSVisualizer]`) and allocates empty `pipelines` and `visualizers` registries populated during setup and runtime.

**Contract (Docstring):** Initialize the visualization manager.

**Parameters:**
- `name`: `str` — Name of the behavior tree node
- `visualizer_types`: `list[type] | None` = `None` — Visualizer backends to instantiate for every pipeline. Defaults to all of them (CV, Open3D and both ROS visualizers).

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.pipelines`, `self.visualizer_types`, `self.visualizers`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VisualizationManager.create_visualizers_for_pipeline`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py:L59-L77`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py#L59-L77) (19 LOC)

```python
def create_visualizers_for_pipeline(self, *, pipeline: Pipeline) -> None
```

**Explanation:** Create visualizer instances for a pipeline.

> **Note:**
    Creates one instance of each visualizer type and associates them
    with the pipeline. All visualizers share a common visualization state.

**Parameters:**
- `pipeline`: `Pipeline` — Pipeline to create visualizers for

**Returns:** `None`

**Implementation Details:**
- Key calls: `visclass.new_visualizer_instance`, `Visualizer.SharedState`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/visualizer_manager.py:143 (VisualizationManager.update)`

#### `VisualizationManager.visualizer_instances`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py:L80-L86`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py#L80-L86) (7 LOC)

```python
@staticmethod
def visualizer_instances() -> list[Visualizer]
```

**Explanation:** Get all active visualizer instances.

**Returns:** `list[Visualizer]` — List of all active Visualizer instances

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/vis/visualizer_manager.py:176 (VisualizationManager.update)`

#### `VisualizationManager.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py:L88-L102`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py#L88-L102) (15 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Collect the pipelines in the subtree of this node's parent.

> **Note:**
    Place the manager directly below the top node of the tree, so that it finds
    every pipeline.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.pipelines`
- Key calls: `self.parent.iterate`, `isinstance`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.initialise`

#### `VisualizationManager.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/vis/visualizer_manager.py:L104-L183`](../../../../../../robokudo/src/robokudo/vis/visualizer_manager.py#L104-L183) (80 LOC)

```python
def update(self) -> Status
```

**Explanation:** Per-tick visualization coordinator run in parallel with perception pipelines by `grow_tree`. Swaps blackboard double-buffers by deep-copying any `Pipeline` entry in `annotator_output_pipeline_map_buffer` whose `redraw` flag is `True` into `annotator_output_pipeline_map_visualized`, lazily instantiates configured `Visualizer` backends per pipeline, notifies visualizers of new data, runs `pre_tick`, `tick`, `post_tick`, and class-level `static_post_tick` across all backends, and returns `Status.FAILURE` if any visualizer requests termination (else `Status.RUNNING`).

**Contract (Docstring):** Show the latest annotator outputs of every pipeline in its visualizers, creating
the visualizers of a pipeline the first time it has outputs.

**Returns:** `Status` — FAILURE once a visualizer asks to shut down, RUNNING otherwise

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `VisualizationManager.visualizer_instances`, `vis.indicate_termination`, `visualizer_type.static_post_tick`, `self.visualizers.items`, `visualizer.post_tick`, `visualizer.tick`, `visualizer.pre_tick`, `self.create_visualizers_for_pipeline`, `visualizer.new_data_available` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`
