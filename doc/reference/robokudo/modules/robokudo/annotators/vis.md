[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.vis`

- **Source:** [`robokudo/src/robokudo/annotators/vis.py`](../../../../../../robokudo/src/robokudo/annotators/vis.py) (60 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `Redraw`, a lightweight `BaseAnnotator` that sets `redraw = True` on the enclosing pipeline's `AnnotatorOutputs` buffer during `update()`. Allows intermediate visualization refreshes mid-pipeline before `Pipeline.terminate` runs.

> **Module docstring:** Visualization control for RoboKudo annotators.

This module provides annotators for controlling visualization updates.
It supports:

* Manual visualization redraw triggering
* Pipeline-specific visualization control
* Output buffer management
* Visualization state management
* Display synchronization

The module is used for:

* Visualization control
* Display updates
* GUI synchronization
* Output buffer management

## Contents

- **Classes:** [`Redraw`](#class-redraw) (2 methods)

## Classes

### Class `Redraw`

**Source:** [`robokudo/src/robokudo/annotators/vis.py:L27-L60`](../../../../../../robokudo/src/robokudo/annotators/vis.py#L27-L60) | **Bases:** `BaseAnnotator` | **Class references:** 2 prod, 0 test

Annotator for triggering visualization updates.

This annotator sets the redraw flag on the pipeline to make visualizers show the
latest visualization output.

#### `Redraw.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/vis.py:L35-L41`](../../../../../../robokudo/src/robokudo/annotators/vis.py#L35-L41) (7 LOC)

```python
def __init__(self, name: str='Redraw') -> None
```

**Explanation:** Initialize the redraw annotator.

**Parameters:**
- `name`: `str` = `'Redraw'` — Annotator name

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `Redraw.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/vis.py:L43-L60`](../../../../../../robokudo/src/robokudo/annotators/vis.py#L43-L60) (18 LOC)

```python
def update(self) -> Status
```

**Explanation:** Set redraw flag to trigger visualization update.

Gets the annotator output pipeline map and sets the redraw flag for the current
pipeline.

**Returns:** `Status` — SUCCESS status

**Implementation Details:**
- Key calls: `self.get_parent_pipeline`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
