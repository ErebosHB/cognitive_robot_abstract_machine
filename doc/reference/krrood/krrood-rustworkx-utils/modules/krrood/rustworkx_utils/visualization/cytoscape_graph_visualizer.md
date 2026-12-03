[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../../README.md)

# Module `krrood.rustworkx_utils.visualization.cytoscape_graph_visualizer`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py) (173 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CytoscapeGraphVisualizer`, a live Flask web visualizer backed by Cytoscape.js (loaded via CDN) supporting `cose`, `breadthfirst`, and continuous `cola` physics layouts. Lazily imports Flask, serves `/`, `/graph`, and `/node/<id>` polling endpoints, and provides `extra_node_styles()` and `extra_script()` extension hooks for subclasses such as `semantic_digital_twin`'s sprite visualizers.

## Contents

- **Classes:** [`CytoscapeGraphVisualizer`](#class-cytoscapegraphvisualizer) (6 methods)

## Classes

### Class `CytoscapeGraphVisualizer`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L23-L173`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L23-L173) | **Bases:** `GraphVisualizerBase` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Render a live rustworkx graph as an interactive Flask application backed by
Cytoscape.js.

The browser lays out and draws the graph; it polls the server for the current nodes and edges
so that additions made while the graph is being built appear without a restart, and requests a
node's details from `info_getter` when the node is clicked. With
`krrood.rustworkx_utils.graph_visualizer_base.GraphLayout.PHYSICS` the layout keeps
simulating, so nodes self-organize and bounce when dragged or when new nodes appear.

> **Note:**
    Flask is imported lazily so that importing this module does not require it; install it with
    `pip install krrood[visualization]`. Cytoscape.js and its layout engines are loaded in the
    browser from a content delivery network, so viewing the page needs internet access.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_modules` | `ClassVar[tuple[str, ...]]` | `('flask',)` | The libraries needed to serve the application. |
| `layout_options` | `ClassVar[GraphLayoutOptions]` | `GraphLayoutOptions(layout_options={GraphLayout.SPRING: {'name': 'cose', 'animate': True}, GraphLayout.LAYERED: {'name': 'breadthfirst', 'directed': True}, GraphLayout.PHYSICS: {'name': 'cola', 'infinite': True, 'fit': False, 'edgeLength': 120, 'nodeSpacing': 10}})` | The Cytoscape.js layout options for each `GraphLayout`. |

#### `CytoscapeGraphVisualizer._node_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L62-L77`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L62-L77) (16 LOC)

```python
def _node_element(self, *, node_index: int) -> CytoscapeElement
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `CytoscapeElement` — The Cytoscape.js element for the node, with its border color included only if `krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.border_color_getter` supplies one.

**Implementation Details:**
- Key calls: `self.node_border_color`, `str`, `self.node_label`, `self.node_color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:84 (CytoscapeGraphVisualizer.graph_elements)`

#### `CytoscapeGraphVisualizer.graph_elements`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L79-L96`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L79-L96) (18 LOC)

```python
def graph_elements(self) -> list[CytoscapeElement]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[CytoscapeElement]` — The Cytoscape.js node and edge elements for the current graph.

**Implementation Details:**
- Key calls: `str`, `self.graph.edge_list`, `self._node_element`, `self.graph.node_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:144 (CytoscapeGraphVisualizer.build_application.graph)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:68 (TestGraphElements.test_one_element_per_node)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:74 (TestGraphElements.test_node_labels_come_from_the_label_getter)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:85 (TestGraphElements.test_node_colors_come_from_the_color_getter)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:99 (TestGraphElements.test_node_border_colors_come_from_the_border_color_getter)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:106 (TestGraphElements.test_node_border_color_is_omitted_without_a_border_color_getter)` (+2 more)

#### `CytoscapeGraphVisualizer.extra_node_styles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L98-L104`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L98-L104) (7 LOC)

```python
def extra_node_styles(self) -> list[dict[str, Any]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[dict[str, Any]]` — Additional Cytoscape.js style selectors spread in after the built-in node styles, letting subclasses layer extra styling (for example an image fill) onto specific nodes without overriding the whole page template.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:134 (CytoscapeGraphVisualizer.build_application.index)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:207 (TestExtensionHooks.test_extra_node_styles_default_to_empty)`

#### `CytoscapeGraphVisualizer.extra_script`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L106-L112`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L106-L112) (7 LOC)

```python
def extra_script(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — Extra JavaScript appended to the page after the built-in refresh/interaction wiring, letting subclasses add their own behaviour (for example animation loops) without overriding the whole page template. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:136 (CytoscapeGraphVisualizer.build_application.index)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:226 (TestExtensionHooks.test_extra_script_defaults_to_empty)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:202 (TestExtraScript.test_animation_loop_references_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:219 (TestExtraScript.test_no_mesh_nodes_get_a_plain_sphere_matching_their_color)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:226 (TestExtraScript.test_does_not_redefine_label_handling_left_to_the_base_classs_dom_overlay)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:233 (TestExtraScript.test_loaded_meshes_render_from_both_sides)` (+2 more)

#### `CytoscapeGraphVisualizer.build_application`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L114-L153`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L114-L153) (40 LOC)

```python
def build_application(self) -> Flask
```

**Explanation:** Lazily imports Flask and constructs a `Flask` application with three routes: `/` renders `cytoscape_graph_visualizer.jinja` with title, JSON-encoded layout options, extra node styles, refresh interval, and custom scripts; `/graph` returns live `graph_elements()` as JSON; and `/node/<int:node_index>` returns `node_details()` as JSON.

**Returns:** `Flask` — The Flask application serving the page and the graph and node endpoints.

**Implementation Details:**
- Key calls: `Flask`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 26)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:164 (CytoscapeGraphVisualizer.run)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:130 (TestFlaskEndpoints.test_index_page_serves_cytoscape)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:139 (TestFlaskEndpoints.test_graph_endpoint_returns_nodes_and_edges)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:149 (TestFlaskEndpoints.test_node_endpoint_returns_details)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:179 (TestLayout.test_physics_libraries_are_loaded_in_the_page)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:189 (TestAppearance.test_graph_canvas_uses_a_black_background_with_white_labels)` (+21 more)

##### `CytoscapeGraphVisualizer.build_application.<locals>.index`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L123-L137`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L123-L137) (15 LOC)

```python
@application.route('/')
def index() -> str
```

**Explanation:** Entry function for the flask app, renders the jinja template and presents it
in the browser window.

**Returns:** `str` — Returns `render_template('cytoscape_graph_visualizer.jinja', title=self.title, layout_options_json=json.dumps(self.layout_options.get_options(layout=self.layout)), extra_node_styles_json=js`.

**Implementation Details:**
- Key calls: `render_template`, `json.dumps`, `self.layout_options.get_options`, `self.extra_node_styles`, `int`, `self.extra_script`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `CytoscapeGraphVisualizer.build_application.<locals>.graph`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L140-L144`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L140-L144) (5 LOC)

```python
@application.route('/graph')
def graph()
```

**Explanation:** Graph function that parses the graph to json.

**Returns:** Returns `jsonify(elements=self.graph_elements())`.

**Implementation Details:**
- Key calls: `jsonify`, `self.graph_elements`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `CytoscapeGraphVisualizer.build_application.<locals>.node`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L147-L151`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L147-L151) (5 LOC)

```python
@application.route('/node/<int:node_index>')
def node(node_index: int)
```

**Explanation:** Is called for each node to parse the node details to json.

**Parameters:**
- `node_index`: `int`

**Returns:** Returns `jsonify(details=self.node_details(node_index=node_index))`.

**Implementation Details:**
- Key calls: `jsonify`, `self.node_details`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CytoscapeGraphVisualizer.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py:L155-L173`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py#L155-L173) (19 LOC)

```python
def run(self) -> None
```

**Explanation:** Start the Flask application on a daemon thread and optionally open it in a
browser.

The server runs on a daemon thread, so the calling process must stay alive for
the visualization to remain reachable.

**Returns:** `None`

**Implementation Details:**
- Key calls: `webbrowser.open`, `threading.Thread(target=lambda: application.run(port=self.port, threaded=True, use_reloader=False), daemon=True, name='C`, `threading.Thread`, `application.run`, `self.build_application`, `self.check_dependencies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run`
