[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../README.md)

# Module `krrood.rustworkx_utils.graph_visualizer_base`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py) (249 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 4 classes, 2 top-level functions, 11 total functions/methods (10 active, 0 test-only, 1 unreferenced)

## Overview

Defines the backend-agnostic live graph visualization contract for `krrood-rustworkx-utils`: `GraphLayout` (`SPRING`, `LAYERED`, `PHYSICS`, `FIXED`), `GraphVisualizerBackend` (`PLOTLY`, `CYTOSCAPE`, `VIS_NETWORK`, `THREE`), `GraphLayoutOptions`, default payload formatters (`label_by_string`, `describe_by_repr`), and the abstract `GraphVisualizerBase` dataclass providing on-demand node label, color, border color, position, detail accessors, and lazy optional dependency checking.

## Contents

- **Top-Level Functions:** [`label_by_string`](#label_by_string), [`describe_by_repr`](#describe_by_repr)
- **Classes:** [`GraphLayout`](#class-graphlayout) (0 methods), [`GraphVisualizerBackend`](#class-graphvisualizerbackend) (0 methods), [`GraphLayoutOptions`](#class-graphlayoutoptions) (2 methods), [`GraphVisualizerBase`](#class-graphvisualizerbase) (7 methods)

## Top-Level Functions

### `label_by_string`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L73-L77`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L73-L77) (5 LOC)

```python
def label_by_string(payload: Any) -> str
```

**Explanation:** Label a node by the string representation of its payload.

**Parameters:**
- `payload`: `Any`

**Returns:** `str` — Returns `str(payload)`.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:132 (GraphVisualizerBase)`

### `describe_by_repr`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L80-L84`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L80-L84) (5 LOC)

```python
def describe_by_repr(payload: Any) -> list[str]
```

**Explanation:** Describe a node by the repr of its payload as a single detail line.

**Parameters:**
- `payload`: `Any`

**Returns:** `list[str]` — Returns `[repr(payload)]`.

**Implementation Details:**
- Key calls: `repr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:127 (GraphVisualizerBase)`

## Classes

### Class `GraphLayout`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L18-L44`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L18-L44) | **Bases:** `Enum` | **Class references:** 24 prod, 22 test

The algorithm used to place nodes in the drawing.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphVisualizerBackend`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L47-L70`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L47-L70) | **Bases:** `Enum` | **Class references:** 9 prod, 4 test

The rendering technology used to display a live graph.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphLayoutOptions`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L88-L103`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L88-L103) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Additional options that each visualization library needs to realise a specific
layout.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layout_options` | `dict[GraphLayout, dict[str, Any]]` | *(required)* | Additional options for each layout that are needed by the specific graph library. |

#### `GraphLayoutOptions.get_options`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L99-L100`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L99-L100) (2 LOC)

```python
def get_options(self, *, layout: GraphLayout) -> dict[str, Any]
```

**Explanation:** Returns the backend-specific layout configuration dictionary registered for `layout` inside `self.layout_options`, or an empty dictionary `{}` if that `GraphLayout` has no explicit options.

**Parameters:**
- `layout`: `GraphLayout`

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Key calls: `self.layout_options.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 9)
- Polymorphic/dynamic production references: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:132 (CytoscapeGraphVisualizer.build_application.index)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:162 (ThreeGraphVisualizer.build_application.index)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:113 (VisNetworkGraphVisualizer.build_application.index)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:162 (TestLayout.test_layered_layout_maps_to_a_hierarchical_cytoscape_layout)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:171 (TestLayout.test_physics_layout_runs_a_continuous_force_simulation)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:238 (TestLayout.test_layered_layout_uses_the_built_in_dag_mode)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:246 (TestLayout.test_physics_layout_keeps_the_simulation_running_forever)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:254 (TestLayout.test_spring_layout_settles_and_stops)` (+4 more)

#### `GraphLayoutOptions.add_new_options`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L102-L103`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L102-L103) (2 LOC)

```python
def add_new_options(self, *, layout: GraphLayout, options: dict[str, Any]) -> None
```

**Explanation:** Registers or overwrites the backend-specific layout option dictionary for `layout` inside `self.layout_options`. Currently unreferenced in production code (`UNREFERENCED`) because concrete visualizers define static `ClassVar` option tables.

**Parameters:**
- `layout`: `GraphLayout`
- `options`: `dict[str, Any]`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `GraphVisualizerBase`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L107-L249`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L107-L249) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 0 test

Common interface and node access for the live rustworkx graph visualizers.

The graph is read on demand, so in-place mutations of the graph (nodes and edges
added while it is being built) appear on the next refresh without restarting the
application. Each concrete subclass renders the graph with a different backend but
shares the same labelling, colouring and detail behaviour.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_modules` | `ClassVar[tuple[str, ...]]` | `()` | The importable modules the backend needs to run. |
| `graph` | `rx.PyDiGraph \| rx.PyGraph` | *(required)* | The live graph to display; re-read whenever the drawing is refreshed. |
| `information_getter` | `Callable[[Any], list[str]]` | `describe_by_repr` | Maps a node payload to the detail lines shown when the node is clicked. |
| `label_getter` | `Callable[[Any], str]` | `label_by_string` | Maps a node payload to the label drawn on the node. |
| `color_getter` | `Callable[[Any], str] \| None` | `None` | Maps a node payload to its color; a constant color is used when not provided. |
| `default_node_color` | `str` | `'#79a6d2'` | The marker color used when no `color_getter` is provided. |
| `border_color_getter` | `Callable[[Any], str] \| None` | `None` | Maps a node payload to its border color; derived automatically from its fill color when not provided. |
| `default_border_color` | `str` | `'#888888'` | The border color used for nodes and edges when no border color is given. |
| `position_getter` | `Callable[[Any], NodePosition] \| None` | `None` | Maps a node payload to an explicit position; used when `layout` is `GraphLayout.FIXED`, ignored otherwise. |
| `layout` | `GraphLayout` | `GraphLayout.SPRING` | The algorithm used to place the nodes. |
| `title` | `str` | `'Rustworkx Graph'` | The title shown above the graph. |
| `refresh_interval_seconds` | `float` | `1.0` | The delay between refreshes that pick up graph changes. |
| `port` | `int` | `8050` | The port the server listens on. |
| `open_browser` | `bool` | `True` | Whether to open the application in a web browser when started. |

#### `GraphVisualizerBase.node_label`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L189-L194`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L189-L194) (6 LOC)

```python
def node_label(self, *, node_index: int) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `str` — The label drawn on the node.

**Implementation Details:**
- Key calls: `self.label_getter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:71 (CytoscapeGraphVisualizer._node_element)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:111 (InteractiveGraphVisualizer._node_trace)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:81 (ThreeGraphVisualizer.graph_nodes)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:77 (VisNetworkGraphVisualizer.graph_nodes)`
- Test references: `test/cramph_test/test_statechart/test_statechart_introspection.py:111 (test_a_node_is_drawn_labelled_by_its_unique_name)`

#### `GraphVisualizerBase.node_color`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L196-L203`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L196-L203) (8 LOC)

```python
def node_color(self, *, node_index: int) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `str` — The color of the node.

**Implementation Details:**
- Key calls: `self.color_getter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:72 (CytoscapeGraphVisualizer._node_element)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:123 (InteractiveGraphVisualizer._node_trace)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:82 (ThreeGraphVisualizer.graph_nodes)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:79 (VisNetworkGraphVisualizer.graph_nodes)`
- Test references: `test/cramph_test/test_statechart/test_statechart_introspection.py:132 (test_a_node_is_drawn_in_the_color_of_its_current_state)`

#### `GraphVisualizerBase.node_border_color`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L205-L212`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L205-L212) (8 LOC)

```python
def node_border_color(self, *, node_index: int) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `str | None` — The border color of the node, or `None` to derive one automatically from its fill color.

**Implementation Details:**
- Key calls: `self.border_color_getter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:74 (CytoscapeGraphVisualizer._node_element)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:80 (VisNetworkGraphVisualizer.graph_nodes)`

#### `GraphVisualizerBase.node_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L214-L221`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L214-L221) (8 LOC)

```python
def node_position(self, *, node_index: int) -> NodePosition | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `NodePosition | None` — The node's explicit position, or `None` if no `position_getter` is set.

**Implementation Details:**
- Key calls: `self.position_getter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:99 (ThreeGraphVisualizer._fixed_position_fields)`

#### `GraphVisualizerBase.node_details`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L223-L228`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L223-L228) (6 LOC)

```python
def node_details(self, *, node_index: int) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the clicked node.

**Returns:** `list[str]` — The detail lines describing the node's payload.

**Implementation Details:**
- Key calls: `self.information_getter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:151 (CytoscapeGraphVisualizer.build_application.node)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:203 (InteractiveGraphVisualizer._build_application.show_details)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:175 (ThreeGraphVisualizer.build_application.node)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:130 (VisNetworkGraphVisualizer.build_application.node)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:131 (TestNodeDetails.test_returns_info_getter_output_for_the_clicked_node)`

#### `GraphVisualizerBase.check_dependencies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L231-L243`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L231-L243) (13 LOC)

```python
@classmethod
def check_dependencies(cls) -> None
```

**Explanation:** Ensure the optional libraries the backend needs are installed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `importlib.util.find_spec`, `ModuleNotFoundError`
- Raises: `ModuleNotFoundError` (If a required module is missing.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:163 (CytoscapeGraphVisualizer.run)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:71 (InteractiveGraphVisualizer.run)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:187 (ThreeGraphVisualizer.run)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:141 (VisNetworkGraphVisualizer.run)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:255 (TestCheckDependencies.test_raises_when_flask_is_missing)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:146 (TestCheckDependencies.test_raises_when_a_visualization_library_is_missing)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:264 (TestCheckDependencies.test_raises_when_a_required_module_is_missing)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:337 (TestCheckDependencies.test_raises_when_flask_is_missing)`, `test/krrood_test/test_rustworkx_utils/test_visnetwork_graph_visualizer.py:179 (TestCheckDependencies.test_raises_when_flask_is_missing)`

#### `GraphVisualizerBase.run`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py:L246-L249`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py#L246-L249) (4 LOC)

```python
@abstractmethod
def run(self) -> None
```

**Explanation:** Abstract entry point implemented by every live graph visualizer backend (`InteractiveGraphVisualizer`, `CytoscapeGraphVisualizer`, `VisNetworkGraphVisualizer`, `ThreeGraphVisualizer`) to validate optional dependencies, launch its Dash or Flask HTTP server on a background daemon thread, and optionally open the browser. Called cross-package by `semantic_digital_twin` visualization utilities.

**Contract (Docstring):** Start the visualization and optionally open it in a browser.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.rustworkx_utils.visualization.cytoscape_graph_visualizer.CytoscapeGraphVisualizer.run`, `krrood.rustworkx_utils.visualization.interactive_graph_visualizer.InteractiveGraphVisualizer.run`, `krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.run`, `krrood.rustworkx_utils.visualization.visnetwork_graph_visualizer.VisNetworkGraphVisualizer.run`
- Cross-package callers: `cramph/src/cramph/statechart.py:1084 (Statechart.visualize)`
