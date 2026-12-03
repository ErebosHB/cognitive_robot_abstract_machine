[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../../README.md)

# Module `krrood.rustworkx_utils.visualization.visnetwork_graph_visualizer`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py) (151 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `VisNetworkGraphVisualizer`, a live Flask web visualizer backed by `vis-network` supporting stabilized `SPRING`, hierarchical top-down `LAYERED`, and continuous `PHYSICS` layouts. Serves `/`, `/graph` (returning `nodes` with background/border colors and `edges`), and `/node/<node_index>` detail endpoints on a background daemon thread.

## Contents

- **Classes:** [`VisNetworkGraphVisualizer`](#class-visnetworkgraphvisualizer) (4 methods)

## Classes

### Class `VisNetworkGraphVisualizer`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L27-L151`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L27-L151) | **Bases:** `GraphVisualizerBase` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 7 test

Render a live rustworkx graph as an interactive Flask application backed by vis-network.

The browser lays out and draws the graph; it polls the server for the current nodes and edges
so that additions made while the graph is being built appear without a restart, and requests a
node's details from `info_getter` when the node is clicked. With
`krrood.rustworkx_utils.graph_visualizer_base.GraphLayout.PHYSICS` the layout keeps
simulating, so nodes self-organize and bounce when dragged or when new nodes appear.

> **Note:**
    Flask is imported lazily so that importing this module does not require it; install it with
    `pip install krrood[visualization]`. vis-network is loaded in the browser from a content
    delivery network, so viewing the page needs internet access.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_modules` | `ClassVar[tuple[str, ...]]` | `('flask',)` | The libraries needed to serve the application. |
| `layout_options` | `ClassVar[GraphLayoutOptions]` | `GraphLayoutOptions(layout_options={GraphLayout.SPRING: {'physics': {'enabled': True, 'stabilization': {'enabled': True, 'iterations': 200}}}, GraphLayout.LAYERED: {'layout': {'hierarchical': {'direction': 'UD', 'sortMethod': 'directed', 'nodeSpacing': 150}}, 'physics': {'enabled': False}}, GraphLayout.PHYSICS: {'physics': {'enabled': True, 'stabilization': {'enabled': False}}}})` | The vis-network layout options for each `GraphLayout`. |

#### `VisNetworkGraphVisualizer.graph_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L70-L85`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L70-L85) (16 LOC)

```python
def graph_nodes(self) -> list[VisNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[VisNode]` — The vis-network nodes for the current graph.

**Implementation Details:**
- Key calls: `str`, `self.node_label`, `self.node_color`, `self.node_border_color`, `self.graph.node_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 20)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:123 (VisNetworkGraphVisualizer.build_application.graph)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:82 (TestGraphNodes.test_node_with_visual_shapes_gets_a_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:88 (TestGraphNodes.test_node_without_visual_shapes_has_no_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:95 (TestGraphNodes.test_still_falls_back_to_the_base_circle_color)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:100 (TestGraphNodes.test_building_nodes_does_not_export_any_mesh)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:55 (TestGraphNodes.test_one_node_per_graph_node)` (+15 more)

#### `VisNetworkGraphVisualizer.graph_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L87-L94`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L87-L94) (8 LOC)

```python
def graph_edges(self) -> list[VisEdge]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[VisEdge]` — The vis-network edges for the current graph.

**Implementation Details:**
- Key calls: `str`, `self.graph.edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:123 (VisNetworkGraphVisualizer.build_application.graph)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_visnetwork_graph_visualizer.py:100 (TestGraphEdges.test_edges_connect_node_ids)`, `test/krrood_test/test_rustworkx_utils/test_visnetwork_graph_visualizer.py:106 (TestGraphEdges.test_one_edge_per_graph_edge)`

#### `VisNetworkGraphVisualizer.build_application`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L96-L132`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L96-L132) (37 LOC)

```python
def build_application(self) -> Flask
```

**Explanation:** Lazily imports Flask and builds a `Flask` web app with three routes: `/` renders `visnetwork_graph_visualizer.jinja` with title, JSON-serialized vis-network layout options, and refresh interval; `/graph` returns live `{nodes, edges}` JSON from `graph_nodes()` and `graph_edges()`; and `/node/<int:node_index>` returns detail strings for clicked nodes.

**Returns:** `Flask` — The Flask application serving the page and the graph and node endpoints.

**Implementation Details:**
- Key calls: `Flask`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 26)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:142 (VisNetworkGraphVisualizer.run)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:130 (TestFlaskEndpoints.test_index_page_serves_cytoscape)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:139 (TestFlaskEndpoints.test_graph_endpoint_returns_nodes_and_edges)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:149 (TestFlaskEndpoints.test_node_endpoint_returns_details)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:179 (TestLayout.test_physics_libraries_are_loaded_in_the_page)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:189 (TestAppearance.test_graph_canvas_uses_a_black_background_with_white_labels)` (+21 more)

##### `VisNetworkGraphVisualizer.build_application.<locals>.index`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L105-L116`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L105-L116) (12 LOC)

```python
@application.route('/')
def index() -> str
```

**Explanation:** Index page of the flask app that renders the jinja template and presents it

**Returns:** `str` — Returns `render_template('visnetwork_graph_visualizer.jinja', title=self.title, layout_options_json=json.dumps(self.layout_options.get_options(layout=self.layout)), interval_ms=int(self.ref`.

**Implementation Details:**
- Key calls: `render_template`, `json.dumps`, `self.layout_options.get_options`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `VisNetworkGraphVisualizer.build_application.<locals>.graph`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L119-L123`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L119-L123) (5 LOC)

```python
@application.route('/graph')
def graph()
```

**Explanation:** Entry function of the flask app serving the graph and node endpoints.

**Returns:** Returns `jsonify(nodes=self.graph_nodes(), edges=self.graph_edges())`.

**Implementation Details:**
- Key calls: `jsonify`, `self.graph_nodes`, `self.graph_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `VisNetworkGraphVisualizer.build_application.<locals>.node`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L126-L130`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L126-L130) (5 LOC)

```python
@application.route('/node/<int:node_index>')
def node(node_index: int)
```

**Explanation:** Called for each node to parse the node details to json

**Parameters:**
- `node_index`: `int`

**Returns:** Returns `jsonify(details=self.node_details(node_index=node_index))`.

**Implementation Details:**
- Key calls: `jsonify`, `self.node_details`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VisNetworkGraphVisualizer.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py:L134-L151`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py#L134-L151) (18 LOC)

```python
def run(self) -> None
```

**Explanation:** Start the Flask application on a daemon thread and optionally open it in a browser.

The server runs on a daemon thread, so the calling process must stay alive for the
visualization to remain reachable.

**Returns:** `None`

**Implementation Details:**
- Key calls: `webbrowser.open`, `threading.Thread(target=lambda: application.run(port=self.port, threaded=True, use_reloader=False), daemon=True, name='V`, `threading.Thread`, `application.run`, `self.build_application`, `self.check_dependencies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run`
