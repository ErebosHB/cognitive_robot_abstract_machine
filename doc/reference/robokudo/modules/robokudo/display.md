[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.display`

- **Source:** [`robokudo/src/robokudo/display.py`](../../../../../robokudo/src/robokudo/display.py) (370 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 4 top-level functions, 7 total functions/methods (6 active, 0 test-only, 1 unreferenced)

## Overview

Provides Graphviz/pydot rendering utilities (`generate_pydot_graph`, `render_dot_tree`, `stringify_dot_tree`, CSV timing export) for visualizing RoboKudo `py_trees` behavior trees with RoboKudo-specific node shapes, status colors, blackbox collapsing, and per-annotator timing metrics.

> **Module docstring:** Visualization utilities for behavior trees in RoboKudo.

This module provides functionality to visualize behavior trees using dot graphs.
It is adapted from py_trees and enhanced with RoboKudo-specific features like
timing information for annotators.

The module supports:

* Generating dot graphs from behavior trees
* Rendering trees to various output formats (dot, png)
* Adding timing information for annotators
* Customizing node appearance based on node type and status

## Contents

- **Top-Level Functions:** [`generate_pydot_graph`](#generate_pydot_graph), [`stringify_dot_tree`](#stringify_dot_tree), [`render_dot_tree`](#render_dot_tree), [`write_timing_info_to_csv`](#write_timing_info_to_csv)

## Top-Level Functions

### `generate_pydot_graph`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/display.py:L52-L273`](../../../../../robokudo/src/robokudo/display.py#L52-L273) (222 LOC)

```python
def generate_pydot_graph(root: Behaviour, visibility_level: VisibilityLevel, collapse_decorators: bool=False) -> tuple[Dot, dict]
```

**Explanation:** Constructs a `pydot.Dot` graph and timing dictionary for a behavior tree rooted at `root`. Uses local helpers (`get_node_attributes`, `add_edges`) to assign RoboKudo-specific shapes (`box3d` for `Pipeline`, `octagon` for `Selector`, `box` for `Sequence`, `parallelogram` for `Parallel`) and status fill colors, respect `visibility_level` and `collapse_decorators`, deduplicate duplicate node names with `*` suffixes, and extract `BaseAnnotator._times` execution durations.

**Contract (Docstring):** Generate a pydot graph representation of a behavior tree.

Creates a visual representation of a behavior tree using pydot. The graph includes:

* Nodes for each behavior tree component
* Edges showing parent-child relationships
* Visual attributes (shape, color) based on node type and status
* Timing information for annotator nodes

The graph can be customized by:

* Collapsing subtrees based on visibility level
* Collapsing decorator nodes
* Using different visual attributes for different node types
* Including timing information for annotators

**Parameters:**
- `root`: `Behaviour` — The root node of the tree or subtree to visualize
- `visibility_level`: `VisibilityLevel` — Level at which to collapse subtrees
- `collapse_decorators`: `bool` = `False` — Whether to collapse decorator nodes, defaults to False

**Returns:** `tuple[Dot, dict]` — Tuple of (pydot graph object, timing information dictionary)

**Implementation Details:**
- Key calls: `add_edges`, `graph.add_node`, `Node`, `get_node_attributes`, `graph.set_edge_defaults`, `graph.set_node_defaults`, `graph.set_graph_defaults`, `graph.set_name`, `root.name.lower().replace`, `root.name.lower` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/display.py:283 (stringify_dot_tree)`, `robokudo/src/robokudo/display.py:328 (render_dot_tree)`

#### `generate_pydot_graph.<locals>.get_node_attributes_legacy`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/display.py:L80-L118`](../../../../../robokudo/src/robokudo/display.py#L80-L118) (39 LOC)

```python
def get_node_attributes_legacy(node: Behaviour, visibility_level: VisibilityLevel) -> tuple[str, str, str]
```

**Explanation:** Legacy nested helper inside `generate_pydot_graph` that maps `py_trees` node types (`Selector`, `Sequence`, `Parallel`, `Decorator`, leaf) and `blackbox_level` to `(shape, fill_color, font_color)` tuples without status-based coloring.

**Contract (Docstring):** Get visual attributes for a node in legacy mode.

Determines the shape, color and font color for a node based on its type and
blackbox level. This is the legacy version maintained for backwards
compatibility.

**Parameters:**
- `node`: `Behaviour` — The behavior tree node to get attributes for
- `visibility_level`: `VisibilityLevel` — The visibility level to use for collapsing subtrees

**Returns:** `tuple[str, str, str]` — Tuple of (shape, fill_color, font_color)

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `generate_pydot_graph` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `generate_pydot_graph.<locals>.get_node_attributes`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/display.py:L120-L173`](../../../../../robokudo/src/robokudo/display.py#L120-L173) (54 LOC)

```python
def get_node_attributes(node: Behaviour, visibility_level: VisibilityLevel) -> tuple[str, str, str]
```

**Explanation:** Nested helper inside `generate_pydot_graph` that assigns Graphviz node shapes (including `box3d` for `Pipeline`), maps runtime `Status` (`SUCCESS`->lightgreen, `FAILURE`->red, `RUNNING`->lightblue, `INVALID`->yellow) to fill colors, and overrides colors for collapsed blackbox nodes.

**Contract (Docstring):** Get visual attributes for a node.

Determines the shape, color and font color for a node based on its type, status
and blackbox level. This is the current version that includes RoboKudo-specific
node types and status colors.

**Parameters:**
- `node`: `Behaviour` — The behavior tree node to get attributes for
- `visibility_level`: `VisibilityLevel` — The visibility level to use for collapsing subtrees

**Returns:** `tuple[str, str, str]` — Tuple of (shape, fill_color, font_color)

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `generate_pydot_graph` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `generate_pydot_graph.<locals>.add_edges`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/display.py:L197-L265`](../../../../../robokudo/src/robokudo/display.py#L197-L265) (69 LOC)

```python
def add_edges(root: Behaviour, root_dot_name: str, visibility_level: VisibilityLevel, collapse_decorators: bool, timing_info_dict: dict | None) -> None
```

**Explanation:** Recursive DFS traversal nested inside `generate_pydot_graph` that expands child behaviors when `visibility_level < root.blackbox_level` (respecting `collapse_decorators`), disambiguates duplicate dot names with `*`, harvests `compute`/`update` timings from `BaseAnnotator._times` into `timing_info_dict`, and adds styled `Node` and `Edge` objects to the graph.

**Contract (Docstring):** Add edges to the dot graph recursively.

Traverses the behavior tree starting from the root node and adds edges between
nodes to the dot graph. Also collects timing information for annotators.

**Parameters:**
- `root`: `Behaviour` — The root node to start traversing from
- `root_dot_name`: `str` — The dot graph node name for the root
- `visibility_level`: `VisibilityLevel` — The visibility level to use for collapsing subtrees
- `collapse_decorators`: `bool` — Whether to collapse decorator nodes
- `timing_info_dict`: `dict | None` — Dictionary to store timing information for annotators

**Returns:** `None` — Dictionary with timing information for annotators

**Implementation Details:**
- Recursive implementation.
- Key calls: `get_node_attributes`, `isinstance`, `hasattr`, `names.append`, `Node`, `graph.add_node`, `Edge`, `graph.add_edge`, `add_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `generate_pydot_graph` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `stringify_dot_tree`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/display.py:L276-L284`](../../../../../robokudo/src/robokudo/display.py#L276-L284) (9 LOC)

```python
def stringify_dot_tree(root: Behaviour) -> str
```

**Explanation:** Generate dot tree graphs and return a string representation of the dot graph.

**Parameters:**
- `root`: `Behaviour` — The root of a tree, or subtree

**Returns:** `str` — Dot graph as a string

**Implementation Details:**
- Key calls: `graph.to_string`, `generate_pydot_graph`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `render_dot_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/display.py:L287-L347`](../../../../../robokudo/src/robokudo/display.py#L287-L347) (61 LOC)

```python
def render_dot_tree(root: Behaviour, visibility_level: VisibilityLevel=VisibilityLevel.DETAIL, collapse_decorators: bool=False, name: str | None=None, threadpool_executor: ThreadPoolExecutor | None=None, path_prefix: str | None=None) -> None
```

**Explanation:** Calls `generate_pydot_graph` on `root`, derives an output filename stem (applying optional `path_prefix`), and writes `<stem>.png`, `<stem>.dot`, and a timing CSV (`write_timing_info_to_csv`). When a `ThreadPoolExecutor` is supplied, dispatches all three file-writing tasks asynchronously.

**Contract (Docstring):** Render the dot tree to .dot, .svg, .png files in the current
working directory. These will be named with the root behaviour name.

Example:

    Render a simple tree to dot/svg/png file:

    .. graphviz:: dot/sequence.dot

    .. code-block:: python

        root = py_trees.composites.Sequence("Sequence")
        for job in ["Action 1", "Action 2", "Action 3"]:
            success_after_two = py_trees.behaviours.Count(name=job,
                                                          fail_until=0,
                                                          running_until=1,
                                                          success_until=10)
            root.add_child(success_after_two)
        py_trees.display.render_dot_tree(root)

> **Tip:**

    A good practice is to provide a command line argument for optional rendering
    of a program so users can quickly visualise what tree the program will execute.

**Parameters:**
- `root`: `Behaviour` — The root of a tree, or subtree
- `visibility_level`: `VisibilityLevel` = `VisibilityLevel.DETAIL` — Collapse subtrees at or under this level
- `collapse_decorators`: `bool` = `False` — Only show the decorator (not the child)
- `name`: `str | None` = `None` — Name to use for the created files (defaults to the root behaviour name)
- `threadpool_executor`: `ThreadPoolExecutor | None` = `None` — ThreadPoolExecutor for file writing
- `path_prefix`: `str | None` = `None` — String to be put before the filename

**Returns:** `None`

**Implementation Details:**
- Key calls: `threadpool_executor.submit`, `graph.write_png`, `graph.write`, `write_timing_info_to_csv`, `print`, `root.name.lower().replace`, `root.name.lower`, `generate_pydot_graph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/tree_components/render_dot.py:47 (render_now)`

### `write_timing_info_to_csv`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/display.py:L351-L370`](../../../../../robokudo/src/robokudo/display.py#L351-L370) (20 LOC)

```python
def write_timing_info_to_csv(filename_wo_extension: str, timing_info_dict: dict[str, float]) -> None
```

**Explanation:** Write timing information for annotators to a CSV file.

Creates a CSV file containing the runtime information for each annotator in the
behavior tree. The CSV has two columns: AnnotatorName and Runtime.

**Parameters:**
- `filename_wo_extension`: `str` — Base filename without extension to write the CSV to
- `timing_info_dict`: `dict[str, float]` — Dictionary mapping annotator names to their runtime in seconds

**Returns:** `None`

**Implementation Details:**
- Key calls: `open`, `csv.writer`, `writer.writerow`, `timing_info_dict.items`, `str(key).replace('\n', '').replace`, `str(key).replace`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/display.py:347 (render_dot_tree)`, `robokudo/src/robokudo/display.py:342 (render_dot_tree)`
