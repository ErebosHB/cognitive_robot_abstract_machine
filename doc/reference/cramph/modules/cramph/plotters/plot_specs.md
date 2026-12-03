[Master Index](../../../../README.md) / [Package Guide (`cramph`)](../../../README.md)

# Module `cramph.plotters.plot_specs`

- **Source:** [`cramph/src/cramph/plotters/plot_specs.py`](../../../../../../cramph/src/cramph/plotters/plot_specs.py) (98 lines)
- **Package / Subpackage:** `cramph`
- **Definitions:** 1 classes, 1 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines `NodePlotSpec` and the `plot_specification_field` dataclass field helper controlling how each `StatechartNode` appears in Graphviz drawings and the statechart inspector. Provides preset factory methods for monitors, tasks, composite nodes, collapsed composites (`collapse_children=True`), `EndStatechart` (rounded extra border), and `CancelStatechart` (dashed rounded extra border), with explicit `JSONMetadata(serialize=True)` so visual styling survives cross-process JSON round-trips.

## Contents

- **Top-Level Functions:** [`plot_specification_field`](#plot_specification_field)
- **Classes:** [`NodePlotSpec`](#class-nodeplotspec) (6 methods)

## Top-Level Functions

### `plot_specification_field`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L86-L98`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L86-L98) (13 LOC)

```python
def plot_specification_field(default_factory: Callable[[], NodePlotSpec]) -> Any
```

**Explanation:** Dataclass field factory (`init=False`, `kw_only=True`, `default_factory=default_factory`) annotated with `JSONMetadata(serialize=True)` so per-node `NodePlotSpec` styling is excluded from constructor signatures yet preserved across JSON serialization when statecharts are reported to remote inspectors or frameworks.

**Contract (Docstring):** Declares the plot spec field of a node, styled by `default_factory`.

Plot specs are not constructor arguments, so they need to be marked as serializable
explicitly to survive a JSON round trip.

**Parameters:**
- `default_factory`: `Callable[[], NodePlotSpec]`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `field`, `JSONMetadata(serialize=True).as_dict`, `JSONMetadata`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 4, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:322 (Task)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:207 (CollisionAvoidance)`
- Intra-package callers: `cramph/src/cramph/node.py:1048 (StatechartNode)`, `cramph/src/cramph/node.py:2637 (CompositeNode)`, `cramph/src/cramph/node.py:3134 (EndStatechart)`, `cramph/src/cramph/node.py:3244 (CancelStatechart)`

## Classes

### Class `NodePlotSpec`

**Source:** [`cramph/src/cramph/plotters/plot_specs.py:L15-L83`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L15-L83) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `visible` | `bool` | `True` |  |
| `collapse_children` | `bool` | `False` | Whether the descendants of this node are omitted from the drawing.  Only has an effect on nodes that own children, i.e. composite nodes. |
| `style` | `str` | `NodeDrawingStyle.MONITOR.style` |  |
| `shape` | `str` | `NodeDrawingStyle.MONITOR.shape` |  |
| `extra_border_styles` | `list[str]` | `field(default_factory=list)` |  |

#### `NodePlotSpec.create_monitor_style`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L29-L35`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L29-L35) (7 LOC)

```python
@classmethod
def create_monitor_style(cls) -> Self
```

**Explanation:** Factory classmethod returning a visible `NodePlotSpec` styled with `NodeDrawingStyle.MONITOR` (`filled, rounded` rectangle) and no extra borders. Used as the default `plot_specifications` on `StatechartNode`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:1049 (StatechartNode)`

#### `NodePlotSpec.create_task_style`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L38-L44`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L38-L44) (7 LOC)

```python
@classmethod
def create_task_style(cls) -> Self
```

**Explanation:** Factory classmethod returning a visible `NodePlotSpec` styled with `NodeDrawingStyle.TASK` (`filled, diagonals` rectangle) and no extra borders. Used cross-package by `giskardpy` motion tasks to visually distinguish actuation tasks from monitors.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:323 (Task)`

#### `NodePlotSpec.create_composite_node_style`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L47-L56`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L47-L56) (10 LOC)

```python
@classmethod
def create_composite_node_style(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The style of a composite node.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:2638 (CompositeNode)`, `cramph/src/cramph/plotters/plot_specs.py:63 (NodePlotSpec.create_collapsed_composite_node_style)`

#### `NodePlotSpec.create_collapsed_composite_node_style`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L59-L65`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L59-L65) (7 LOC)

```python
@classmethod
def create_collapsed_composite_node_style(cls) -> Self
```

**Explanation:** Factory classmethod starting from `create_composite_node_style()` and setting `collapse_children = True`, causing `StatechartGraphviz` to omit descendant nodes and display a `[+] N nodes hidden` summary row instead. Used cross-package on high-level composite actions to keep large plan graphs readable.

**Returns:** `Self` — A composite node style whose descendants are left out of the drawing.

**Implementation Details:**
- Key calls: `cls.create_composite_node_style`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:208 (CollisionAvoidance)`

#### `NodePlotSpec.create_end_style`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L68-L74`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L68-L74) (7 LOC)

```python
@classmethod
def create_end_style(cls)
```

**Explanation:** Factory classmethod returning a `NodePlotSpec` styled like a monitor node wrapped in an extra `BorderStyle.ROUNDED` outer border cluster, visually marking `EndStatechart` terminal nodes.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:3135 (EndStatechart)`

#### `NodePlotSpec.create_cancel_style`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`cramph/src/cramph/plotters/plot_specs.py:L77-L83`](../../../../../../cramph/src/cramph/plotters/plot_specs.py#L77-L83) (7 LOC)

```python
@classmethod
def create_cancel_style(cls)
```

**Explanation:** Factory classmethod returning a `NodePlotSpec` styled like a monitor node wrapped in an extra `BorderStyle.DASHED_ROUNDED` outer border cluster, visually marking `CancelStatechart` error-termination nodes.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within cramph (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `cramph/src/cramph/node.py:3245 (CancelStatechart)`
