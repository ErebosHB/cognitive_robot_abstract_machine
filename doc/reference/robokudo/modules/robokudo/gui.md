[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.gui`

- **Source:** [`robokudo/src/robokudo/gui.py`](../../../../../robokudo/src/robokudo/gui.py) (66 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides GUI control behaviors for `py_trees` pipelines, including `SetPipelineRedraw` which flags the enclosing `Pipeline`'s blackboard visualization buffer to force a redraw mid-pipeline.

> **Module docstring:** GUI-related behavior tree components for RoboKudo.

This module provides behaviors that control GUI rendering and visualization in RoboKudo
pipelines. The behaviors can be used to trigger redrawing of annotator outputs and
manage pipeline visualization state.

## Contents

- **Classes:** [`SetPipelineRedraw`](#class-setpipelineredraw) (2 methods)

## Classes

### Class `SetPipelineRedraw`

**Source:** [`robokudo/src/robokudo/gui.py:L20-L66`](../../../../../robokudo/src/robokudo/gui.py#L20-L66) | **Bases:** `Behaviour` | **Class references:** 2 prod, 0 test

A behavior that triggers GUI redraw of pipeline outputs.

This behavior indicates that the GUI output of the owning Pipeline
should render its AnnotatorOutputs in the next tick(). Useful when
you want to render current AnnotatorOutputs while the Pipeline is
still running.

> **Note:**
    This behavior must be added directly as a child to a
    `robokudo.pipeline.Pipeline` node.

#### `SetPipelineRedraw.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/gui.py:L34-L40`](../../../../../robokudo/src/robokudo/gui.py#L34-L40) (7 LOC)

```python
def __init__(self, name: str='SetPipelineRedraw') -> None
```

**Explanation:** Initialize the behavior.

**Parameters:**
- `name`: `str` = `'SetPipelineRedraw'` — Name of the behavior

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SetPipelineRedraw.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/gui.py:L42-L66`](../../../../../robokudo/src/robokudo/gui.py#L42-L66) (25 LOC)

```python
def update(self) -> Status
```

**Explanation:** Verifies that `self.parent` is a `Pipeline` (returning `Status.INVALID` with a warning otherwise), retrieves `annotator_output_pipeline_map_buffer` from the `Blackboard`, sets `redraw = True` for `parent_pipeline.name`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Execute the behavior's update step.

Checks if the parent is a Pipeline and sets its redraw flag. Returns SUCCESS if
redraw was set, FAILURE if parent is not a Pipeline.

**Returns:** `Status` — Behavior execution status

**Implementation Details:**
- Key calls: `blackboard.get`, `Blackboard`, `isinstance`, `logger.warning`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`
