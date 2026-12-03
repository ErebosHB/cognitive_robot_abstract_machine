[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.tree_components.render_dot`

- **Source:** [`robokudo/src/robokudo/tree_components/render_dot.py`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py) (153 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 1 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `render_now`, `RenderTreeToDot`, and `RenderTreeToDotDecorator` to capture and asynchronously export Graphviz DOT snapshots of a running RoboKudo behavior tree whenever ticked or when a wrapped child hits configured statuses.

> **Module docstring:** Behavior tree visualization using DOT format.

This module provides functionality to render behavior trees in DOT format for visualization.
It supports both one-time rendering and decorator-based automatic rendering on status changes.

The module provides:

* Directory management for output
* Threaded rendering for performance
* Customizable rendering triggers
* Tree traversal utilities

## Contents

- **Top-Level Functions:** [`render_now`](#render_now)
- **Classes:** [`RenderTreeToDot`](#class-rendertreetodot) (2 methods), [`RenderTreeToDotDecorator`](#class-rendertreetodotdecorator) (2 methods)

## Top-Level Functions

### `render_now`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L28-L56`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L28-L56) (29 LOC)

```python
def render_now(behaviour: RenderTreeToDot | RenderTreeToDotDecorator) -> None
```

**Explanation:** Captures and exports a Graphviz DOT snapshot of the enclosing RoboKudo behavior tree on demand. Optionally creates `behaviour.path` with `Path.mkdir(parents=True, exist_ok=True)`, climbs parent pointers to the tree root via `find_root`, invokes `render_dot_tree` asynchronously through `behaviour.executor` with filename `RKTree{suffix}-{counter}`, increments `behaviour.counter`, and records elapsed wall time in `behaviour.feedback_message`.

**Contract (Docstring):** Generate behavior tree snapshot and save to disk.

This method:
* Creates output directory if needed
* Finds root of tree
* Renders tree to DOT format
* Updates rendering statistics

**Parameters:**
- `behaviour`: `RenderTreeToDot | RenderTreeToDotDecorator` — Behavior node requesting the render

**Returns:** `None`

**Implementation Details:**
- Key calls: `default_timer`, `render_dot_tree`, `find_root`, `Path(behaviour.path).mkdir`, `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/tree_components/render_dot.py:94 (RenderTreeToDot.update)`, `robokudo/src/robokudo/tree_components/render_dot.py:151 (RenderTreeToDotDecorator.update)`

## Classes

### Class `RenderTreeToDot`

**Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L59-L95`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L59-L95) | **Bases:** `Behaviour` | **Class references:** 1 prod, 0 test

Behavior that renders tree to DOT format when ticked.

This behavior renders the entire tree to DOT format each time it is ticked,
saving the output to the specified directory.

#### `RenderTreeToDot.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L66-L87`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L66-L87) (22 LOC)

```python
def __init__(self, path: str | None=None, suffix: str='') -> None
```

**Explanation:** Initialize render behavior.

**Parameters:**
- `path`: `str | None` = `None` — Output directory path
- `suffix`: `str` = `''` — Suffix for output filenames

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.counter`, `self.create_dir_for_path`, `self.executor`, `self.path`, `self.suffix`
- Key calls: `ThreadPoolExecutor`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/render_dot.py:119 (RenderTreeToDotDecorator.__init__)`

#### `RenderTreeToDot.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L89-L95`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L89-L95) (7 LOC)

```python
def update(self) -> Status
```

**Explanation:** Render tree on each tick.

**Returns:** `Status` — Always returns SUCCESS

**Implementation Details:**
- Key calls: `render_now`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`

### Class `RenderTreeToDotDecorator`

**Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L98-L153`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L98-L153) | **Bases:** `Decorator` | **Class references:** 1 prod, 0 test

Decorator that renders tree when child returns specific status.

This decorator monitors its child's status and triggers a tree render
when the status matches configured triggers.

#### `RenderTreeToDotDecorator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L105-L143`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L105-L143) (39 LOC)

```python
def __init__(self, child: Behaviour | None=None, path: str | None=None, suffix: str='', trigger_when_status_is: list[Status] | None=None) -> None
```

**Explanation:** Initializes a `py_trees` decorator that triggers `render_now` whenever its wrapped `child` finishes with a status listed in `trigger_when_status_is` (defaulting to `[Status.SUCCESS, Status.FAILURE]`). Configures output directory `path`, filename `suffix`, auto-directory creation (`create_dir_for_path = True`), render `counter = 0`, and a 10-worker `ThreadPoolExecutor` for non-blocking DOT rendering.

**Contract (Docstring):** Initialize render decorator.

**Parameters:**
- `child`: `Behaviour | None` = `None` — Child behavior to monitor
- `path`: `str | None` = `None` — Output directory path
- `suffix`: `str` = `''` — Suffix for output filenames
- `trigger_when_status_is`: `list[Status] | None` = `None` — Status values that trigger rendering

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.counter`, `self.create_dir_for_path`, `self.executor`, `self.path`, `self.suffix`, `self.trigger_when_status_is`
- Key calls: `ThreadPoolExecutor`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/render_dot.py:72 (RenderTreeToDot.__init__)`

#### `RenderTreeToDotDecorator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/tree_components/render_dot.py:L145-L153`](../../../../../../robokudo/src/robokudo/tree_components/render_dot.py#L145-L153) (9 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check child status and render if triggered.

**Returns:** `Status` — Status of decorated child

**Implementation Details:**
- Key calls: `render_now`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
