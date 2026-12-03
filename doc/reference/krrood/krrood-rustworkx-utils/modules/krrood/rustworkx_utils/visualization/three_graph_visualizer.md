[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../../README.md)

# Module `krrood.rustworkx_utils.visualization.three_graph_visualizer`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py) (197 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ThreeGraphVisualizer`, a live Flask web visualizer backed by `3d-force-graph` (Three.js + `d3-force-3d`) supporting `SPRING`, `LAYERED` (`dagMode: "td"`), continuous `PHYSICS`, and `FIXED` (`fx`/`fy`/`fz` pinned spatial coordinates). Exposes `node_extra_data()`, `register_additional_routes()`, `extra_head()`, and `extra_script()` hooks for 3D extensions like `MeshThreeGraphVisualizer`.

## Contents

- **Classes:** [`ThreeGraphVisualizer`](#class-threegraphvisualizer) (9 methods)

## Classes

### Class `ThreeGraphVisualizer`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L27-L197`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L27-L197) | **Bases:** `GraphVisualizerBase` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 8 test

Render a live rustworkx graph as an interactive Flask application backed by 3d-force-graph
(Three.js + d3-force-3d), with a real orbitable WebGL 3D camera over the whole graph.

The browser lays out and draws the graph; it polls the server for the current nodes and links
so that additions made while the graph is being built appear without a restart. Every node
shows its label as a permanent, screen-projected text overlay; hovering a node shows
`info_getter`'s details in a popup next to the cursor, and clicking a node shows the same
details in the side panel. With
`krrood.rustworkx_utils.graph_visualizer_base.GraphLayout.PHYSICS` the layout keeps
simulating, so nodes self-organize and drift when new nodes appear. With
`krrood.rustworkx_utils.graph_visualizer_base.GraphLayout.FIXED`, nodes are pinned at
`krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.position_getter`'s
result instead of being simulated — for example, placing each node at its payload's real
spatial position rather than an arbitrary force-directed layout.

> **Note:**
    Flask is imported lazily so that importing this module does not require it; install it with
    `pip install krrood[visualization]`. 3d-force-graph is loaded in the browser from a
    content delivery network, so viewing the page needs internet access.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_modules` | `ClassVar[tuple[str, ...]]` | `('flask',)` | The libraries needed to serve the application. |
| `layout_options` | `ClassVar[GraphLayoutOptions]` | `GraphLayoutOptions(layout_options={GraphLayout.SPRING: {'cooldownTicks': 100}, GraphLayout.LAYERED: {'dagMode': 'td', 'cooldownTicks': 100}, GraphLayout.PHYSICS: {'cooldownTicks': float('inf')}, GraphLayout.FIXED: {'cooldownTicks': 10}})` | The 3d-force-graph layout options for each `GraphLayout`. |

#### `ThreeGraphVisualizer.node_extra_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L65-L71`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L65-L71) (7 LOC)

```python
def node_extra_data(self, *, node_index: int) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `dict[str, Any]` — Extra fields merged into the node's JSON payload, letting subclasses attach data (for example a mesh URL) without overriding node construction entirely.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer.MeshThreeGraphVisualizer.node_extra_data`
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:84 (ThreeGraphVisualizer.graph_nodes)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:83 (TestGraphNodes.test_node_extra_data_defaults_to_empty)`

#### `ThreeGraphVisualizer.graph_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L73-L87`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L73-L87) (15 LOC)

```python
def graph_nodes(self) -> list[ThreeNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ThreeNode]` — The 3d-force-graph nodes for the current graph.

**Implementation Details:**
- Key calls: `self.graph.node_indices`, `str`, `self.node_label`, `self.node_color`, `node.update`, `self.node_extra_data`, `self._fixed_position_fields`, `nodes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 20)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:171 (ThreeGraphVisualizer.build_application.graph)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:82 (TestGraphNodes.test_node_with_visual_shapes_gets_a_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:88 (TestGraphNodes.test_node_without_visual_shapes_has_no_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:95 (TestGraphNodes.test_still_falls_back_to_the_base_circle_color)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:100 (TestGraphNodes.test_building_nodes_does_not_export_any_mesh)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:55 (TestGraphNodes.test_one_node_per_graph_node)` (+15 more)

#### `ThreeGraphVisualizer._fixed_position_fields`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L89-L105`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L89-L105) (17 LOC)

```python
def _fixed_position_fields(self, *, node_index: int) -> dict[str, float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `dict[str, float]` — `fx`/`fy`/(`fz`) fields pinning the node at `node_position`'s result, the d3-force convention for a fixed (non-simulated) position; empty outside `krrood.rustworkx_utils.graph_visualizer_base.GraphLayout.FIXED` or for nodes `node_position` doesn't cover.

**Implementation Details:**
- Key calls: `len`, `float`, `self.node_position`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:85 (ThreeGraphVisualizer.graph_nodes)`

#### `ThreeGraphVisualizer.graph_links`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L107-L114`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L107-L114) (8 LOC)

```python
def graph_links(self) -> list[ThreeLink]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ThreeLink]` — The 3d-force-graph links for the current graph.

**Implementation Details:**
- Key calls: `str`, `self.graph.edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:171 (ThreeGraphVisualizer.build_application.graph)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:156 (TestGraphLinks.test_links_connect_node_ids)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:162 (TestGraphLinks.test_one_link_per_graph_edge)`

#### `ThreeGraphVisualizer.register_additional_routes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L116-L124`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L116-L124) (9 LOC)

```python
def register_additional_routes(self, *, application: Flask) -> None
```

**Explanation:** Register extra Flask routes on `application`, called once from `build_application`.

The default implementation does nothing; subclasses override this to serve extra per-node
resources (for example meshes referenced by `node_extra_data`).

**Parameters:**
- `application`: `Flask` — The Flask application to add routes to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer.MeshThreeGraphVisualizer.register_additional_routes`
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:177 (ThreeGraphVisualizer.build_application)`

#### `ThreeGraphVisualizer.extra_script`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L126-L132`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L126-L132) (7 LOC)

```python
def extra_script(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — Extra JavaScript appended to the page after the built-in refresh/interaction wiring, letting subclasses add their own behaviour (for example custom node visuals) without overriding the whole page template. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Overridden by: `krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer.MeshThreeGraphVisualizer.extra_script`
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:166 (ThreeGraphVisualizer.build_application.index)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:226 (TestExtensionHooks.test_extra_script_defaults_to_empty)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:202 (TestExtraScript.test_animation_loop_references_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:219 (TestExtraScript.test_no_mesh_nodes_get_a_plain_sphere_matching_their_color)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:226 (TestExtraScript.test_does_not_redefine_label_handling_left_to_the_base_classs_dom_overlay)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:233 (TestExtraScript.test_loaded_meshes_render_from_both_sides)` (+2 more)

#### `ThreeGraphVisualizer.extra_head`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L134-L146`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L134-L146) (13 LOC)

```python
def extra_head(self) -> str
```

**Explanation:** Use this rather than loading a library asynchronously from `extra_script` when
    the loaded library must be available to callbacks that run on the very first graph
    update, since libraries like 3d-force-graph only ever resolve a given node's rendered
    object once — a callback that isn't ready yet on that first resolution won't get a
    second chance later.

**Returns:** `str` — Extra HTML appended to the page's `<head>`, letting subclasses load additional libraries (for example loaders needed by `extra_script`) as blocking `<script>` tags that finish loading before the main script runs. Empty by default.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer.MeshThreeGraphVisualizer.extra_head`
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:165 (ThreeGraphVisualizer.build_application.index)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:183 (TestExtraHead.test_loads_three_and_gltf_loader_as_blocking_scripts)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:309 (TestExtensionHooks.test_extra_head_defaults_to_empty)`

#### `ThreeGraphVisualizer.build_application`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L148-L178`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L148-L178) (31 LOC)

```python
def build_application(self) -> Flask
```

**Explanation:** Lazily imports Flask, creates the `Flask` server, registers the `/`, `/graph`, and `/node/<int:node_index>` routes, and invokes `self.register_additional_routes(application=application)` so subclasses like `MeshThreeGraphVisualizer` can attach binary asset routes (e.g., `/mesh/<id>.glb`).

**Returns:** `Flask` — The Flask application serving the page and the graph and node endpoints.

**Implementation Details:**
- Key calls: `self.register_additional_routes`, `Flask`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 26)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:188 (ThreeGraphVisualizer.run)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:130 (TestFlaskEndpoints.test_index_page_serves_cytoscape)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:139 (TestFlaskEndpoints.test_graph_endpoint_returns_nodes_and_edges)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:149 (TestFlaskEndpoints.test_node_endpoint_returns_details)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:179 (TestLayout.test_physics_libraries_are_loaded_in_the_page)`, `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:189 (TestAppearance.test_graph_canvas_uses_a_black_background_with_white_labels)` (+21 more)

##### `ThreeGraphVisualizer.build_application.<locals>.index`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L157-L167`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L157-L167) (11 LOC)

```python
@application.route('/')
def index() -> str
```

**Explanation:** Flask route handler for `/` rendering `three_graph_visualizer.jinja` with `title`, serialized `layout_options` for `self.layout`, polling `interval_ms`, blocking `<head>` tags from `self.extra_head()`, and trailing JavaScript from `self.extra_script()`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `render_template`, `json.dumps`, `self.layout_options.get_options`, `int`, `self.extra_head`, `self.extra_script`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `ThreeGraphVisualizer.build_application.<locals>.graph`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L170-L171`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L170-L171) (2 LOC)

```python
@application.route('/graph')
def graph()
```

**Explanation:** Flask route handler for `/graph` returning a JSON payload `{nodes, links}` freshly computed from `self.graph_nodes()` and `self.graph_links()` on every browser poll.

**Implementation Details:**
- Key calls: `jsonify`, `self.graph_nodes`, `self.graph_links`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `ThreeGraphVisualizer.build_application.<locals>.node`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L174-L175`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L174-L175) (2 LOC)

```python
@application.route('/node/<int:node_index>')
def node(node_index: int)
```

**Explanation:** Flask route handler for `/node/<int:node_index>` returning `{details: self.node_details(node_index=node_index)}` as JSON when the user hovers or clicks a 3D graph node.

**Parameters:**
- `node_index`: `int`

**Implementation Details:**
- Key calls: `jsonify`, `self.node_details`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_application` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ThreeGraphVisualizer.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py:L180-L197`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py#L180-L197) (18 LOC)

```python
def run(self) -> None
```

**Explanation:** Start the Flask application on a daemon thread and optionally open it in a browser.

The server runs on a daemon thread, so the calling process must stay alive for the
visualization to remain reachable.

**Returns:** `None`

**Implementation Details:**
- Key calls: `webbrowser.open`, `threading.Thread(target=lambda: application.run(port=self.port, threaded=True, use_reloader=False), daemon=True, name='T`, `threading.Thread`, `application.run`, `self.build_application`, `self.check_dependencies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.rustworkx_utils.graph_visualizer_base.GraphVisualizerBase.run`
