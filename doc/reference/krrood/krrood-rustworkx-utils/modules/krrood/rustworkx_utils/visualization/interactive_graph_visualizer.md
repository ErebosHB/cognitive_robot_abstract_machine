[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../../README.md)

# Module `krrood.rustworkx_utils.visualization.interactive_graph_visualizer`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py) (218 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements `InteractiveGraphVisualizer`, a live Dash/Plotly graph visualization server supporting `SPRING` (`rx.spring_layout`) and `LAYERED` (`rx.layers`) 2D layouts. Lazily imports Dash and Plotly, refreshes the figure on a `dcc.Interval` timer so live graph mutations appear automatically, and updates a side detail panel upon clicking node markers.

## Contents

- **Classes:** [`InteractiveGraphVisualizer`](#class-interactivegraphvisualizer) (10 methods)

## Classes

### Class `InteractiveGraphVisualizer`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L23-L218`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L23-L218) | **Bases:** `GraphVisualizerBase` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Render a live rustworkx graph as an interactive Dash application backed by Plotly.

Hovering a node shows its label and clicking a node shows the details produced by
`info_getter`. The figure is rebuilt on every refresh tick, so nodes and edges added
while the graph is being built appear without restarting the application.

> **Note:**
    Dash and Plotly are imported lazily so that importing this module does not require them.
    Install them with `pip install krrood[visualization]`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_modules` | `ClassVar[tuple[str, ...]]` | `('dash', 'plotly')` | The libraries needed to render with Dash and Plotly. |
| `_selected_details` | `list[str]` | `field(default_factory=list, init=False, repr=False)` | The details of the most recently clicked node, empty when nothing is selected. |

#### `InteractiveGraphVisualizer.compute_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L41-L47`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L41-L47) (7 LOC)

```python
def compute_positions(self) -> dict[int, NodePosition]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[int, NodePosition]` — A position for every node, keyed by its rustworkx node index.

**Implementation Details:**
- Key calls: `self._spring_positions`, `self._layered_positions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:55 (InteractiveGraphVisualizer.build_figure)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:56 (TestComputePositions.test_every_node_gets_a_two_dimensional_position)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:67 (TestComputePositions.test_non_contiguous_indices_after_removal_are_handled)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:75 (TestComputePositions.test_layered_layout_orders_nodes_top_to_bottom)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:82 (TestComputePositions.test_empty_graph_yields_empty_positions)`

#### `InteractiveGraphVisualizer.build_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L49-L62`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L49-L62) (14 LOC)

```python
def build_figure(self) -> go.Figure
```

**Explanation:** Implementation defined in source.

**Returns:** `go.Figure` — A Plotly figure with one trace for the edges and one for the nodes.

**Implementation Details:**
- Key calls: `go.Figure`, `self._edge_trace`, `self._node_trace`, `self._figure_layout`, `self.compute_positions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:170 (InteractiveGraphVisualizer._build_application)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:192 (InteractiveGraphVisualizer._build_application.refresh_figure)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:87 (TestBuildFigure._node_trace)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:121 (TestBuildFigure.test_edges_are_rendered_as_a_separate_trace)`

#### `InteractiveGraphVisualizer.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L64-L79`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L64-L79) (16 LOC)

```python
def run(self) -> None
```

**Explanation:** Start the Dash application on a daemon thread and optionally open it in a browser.

The server runs on a daemon thread, so the calling process must stay alive for the
visualization to remain reachable.

**Returns:** `None`

**Implementation Details:**
- Key calls: `webbrowser.open`, `threading.Thread(target=lambda: application.run(port=self.port), daemon=True, name='InteractiveGraphVisualizerServer').s`, `threading.Thread`, `application.run`, `self._build_application`, `self.check_dependencies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run`

#### `InteractiveGraphVisualizer._spring_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L81-L86`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L81-L86) (6 LOC)

```python
def _spring_positions(self) -> dict[int, NodePosition]
```

**Explanation:** Force-directed positions for every node.

**Returns:** `dict[int, NodePosition]`

**Implementation Details:**
- Key calls: `tuple`, `self.graph.node_indices`, `rx.spring_layout`, `self.graph.num_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:47 (InteractiveGraphVisualizer.compute_positions)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:96 (InteractiveGraphVisualizer._layered_positions)`

#### `InteractiveGraphVisualizer._layered_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L88-L104`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L88-L104) (17 LOC)

```python
def _layered_positions(self) -> dict[int, NodePosition]
```

**Explanation:** Top-to-bottom positions grouped by distance from the source nodes.

**Returns:** `dict[int, NodePosition]`

**Implementation Details:**
- Key calls: `enumerate`, `rx.layers`, `float`, `self._spring_positions`, `self.graph.node_indices`, `self.graph.in_degree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:46 (InteractiveGraphVisualizer.compute_positions)`

#### `InteractiveGraphVisualizer._node_trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L106-L125`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L106-L125) (20 LOC)

```python
def _node_trace(self, *, positions: dict[int, NodePosition]) -> go.Scatter
```

**Explanation:** The scatter trace holding one clickable marker per node.

**Parameters:**
- `positions`: `dict[int, NodePosition]`

**Returns:** `go.Scatter` — Returns `go.Scatter(name='nodes', x=[positions[index][0] for index in indices], y=[positions[index][1] for index in indices], mode='markers+text', text=labels, textposition='top center', ho`.

**Implementation Details:**
- Key calls: `go.Scatter`, `dict`, `self.node_color`, `self.node_label`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:59 (InteractiveGraphVisualizer.build_figure)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:93 (TestBuildFigure.test_node_trace_has_one_point_per_node)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:98 (TestBuildFigure.test_node_labels_come_from_the_label_getter)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:105 (TestBuildFigure.test_customdata_carries_the_rustworkx_indices)`, `test/krrood_test/test_rustworkx_utils/test_interactive_graph_visualizer.py:113 (TestBuildFigure.test_marker_colors_come_from_the_color_getter)`

#### `InteractiveGraphVisualizer._edge_trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L127-L145`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L127-L145) (19 LOC)

```python
def _edge_trace(self, *, positions: dict[int, NodePosition]) -> go.Scatter
```

**Explanation:** The line trace connecting adjacent nodes.

**Parameters:**
- `positions`: `dict[int, NodePosition]`

**Returns:** `go.Scatter` — Returns `go.Scatter(name='edges', x=x_coordinates, y=y_coordinates, mode='lines', line=dict(color='#888888'), hoverinfo='none')`.

**Implementation Details:**
- Key calls: `go.Scatter`, `dict`, `self.graph.edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:58 (InteractiveGraphVisualizer.build_figure)`

#### `InteractiveGraphVisualizer._figure_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L147-L158`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L147-L158) (12 LOC)

```python
def _figure_layout(self) -> go.Layout
```

**Explanation:** The axis-free layout used for the drawing.

**Returns:** `go.Layout` — Returns `go.Layout(title=self.title, showlegend=False, xaxis=hidden_axis, yaxis=hidden_axis, margin=dict(l=20, r=20, t=40, b=20))`.

**Implementation Details:**
- Key calls: `go.Layout`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:61 (InteractiveGraphVisualizer.build_figure)`

#### `InteractiveGraphVisualizer._build_application`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L160-L208`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L160-L208) (49 LOC)

```python
def _build_application(self)
```

**Explanation:** Lazily imports Dash components and assembles a two-pane `Dash` web app containing a `dcc.Graph` canvas (`self.build_figure()`), a detail sidebar (`self._render_details()`), and a `dcc.Interval` polling timer. Registers two callbacks: `refresh_figure` rebuilds the Plotly figure on each interval tick, and `show_details` extracts the clicked node index from `clickData["points"][0]["customdata"]` to display payload details.

**Contract (Docstring):** Assemble the Dash application, its layout and its callbacks.

**Implementation Details:**
- Key calls: `html.Div`, `dcc.Graph`, `self.build_figure`, `self._render_details`, `dcc.Interval`, `int`, `Dash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:72 (InteractiveGraphVisualizer.run)`

##### `InteractiveGraphVisualizer._build_application.<locals>.refresh_figure`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L188-L192`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L188-L192) (5 LOC)

```python
@application.callback(Output('graph', 'figure'), Input('refresh', 'n_intervals'))
def refresh_figure(_)
```

**Explanation:** Updates the plot if new nodes or edges are added or removed.

**Parameters:**
- `_`

**Returns:** Returns `self.build_figure()`.

**Implementation Details:**
- Key calls: `self.build_figure`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `InteractiveGraphVisualizer._build_application.<locals>.show_details`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L197-L206`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L197-L206) (10 LOC)

```python
@application.callback(Output('details', 'children'), Input('graph', 'clickData'))
def show_details(click_data)
```

**Explanation:** Shows the details panel for the current selection.

**Parameters:**
- `click_data`

**Implementation Details:**
- Mutates state: `self._selected_details`
- Key calls: `self._render_details`, `self.node_details`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InteractiveGraphVisualizer._render_details`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:L210-L218`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py#L210-L218) (9 LOC)

```python
def _render_details(self) -> list[Any]
```

**Explanation:** The children of the details panel for the current selection.

**Returns:** `list[Any]` — The children of the details panel for the current selection.

**Implementation Details:**
- Key calls: `html.P`, `html.I`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:176 (InteractiveGraphVisualizer._build_application)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:202 (InteractiveGraphVisualizer._build_application.show_details)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py:206 (InteractiveGraphVisualizer._build_application.show_details)`
