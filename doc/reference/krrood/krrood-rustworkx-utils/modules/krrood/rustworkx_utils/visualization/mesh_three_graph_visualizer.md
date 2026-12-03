[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../../README.md)

# Module `krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py) (243 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Extends `ThreeGraphVisualizer` with `MeshThreeGraphVisualizer` to render graph nodes using live WebGL 3D glTF-binary (`GLB`) meshes exported via `trimesh` from a caller-provided `mesh_getter`. Caches GLB bytes per node index behind a thread lock, serves `/mesh/<node_index>.glb`, normalizes arbitrary real-world mesh scales to `mesh_target_size_units`, forces double-sided non-metallic shading for visibility, and continuously rotates node groups in `requestAnimationFrame`.

> **Module docstring:** A live 3d-force-graph view of a rustworkx graph whose nodes are drawn with their meshes.

## Contents

- **Classes:** [`MeshThreeGraphVisualizer`](#class-meshthreegraphvisualizer) (5 methods)

## Classes

### Class `MeshThreeGraphVisualizer`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L22-L243`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L22-L243) | **Bases:** `ThreeGraphVisualizer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

Render a live rustworkx graph of world entities with 3d-force-graph, drawing each
`Body` node using its actual
`semantic_digital_twin.world_description.world_entity.Body.visual` mesh,
loaded once in the browser via glTF and spun continuously in real WebGL 3D — rather
than :class:`~semantic_digital_twin.visualization.mesh_cytoscape_graph_visualizer.Me
shCytoscapeGraphVisualizer`'s server-rendered rotating sprite frames.

Nodes without visual geometry, and nodes whose payload is not a
`semantic_digital_twin.world_description.world_entity.Body`, get a plain sphere instead
of a mesh. Every node keeps the base class's always-visible label.

> **Note:**
    Exporting a mesh to glTF (via `trimesh`) is cheap compared to rendering it, so unlike the
    Cytoscape sprite-frame variant this needs no server-side rendering at all — just a one-time
    export per node, cached and guarded by a lock for the same reason
    `semantic_digital_twin.visualization.mesh_cytoscape_graph_visualizer.MeshCytoscapeGraphVisualizer`
    needs one: overlapping polls must not export the same mesh redundantly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `required_modules` | `ClassVar[tuple[str, ...]]` | `('flask', 'trimesh')` | The libraries needed to serve the application and export meshes to glTF. |
| `_mesh_glb_cache` | `dict[int, bytes \| None]` | `field(default_factory=dict, init=False, repr=False)` | Exported glTF-binary (GLB) bytes for each node index, cached after the first export; `None` when the node has no visual mesh. |
| `_mesh_export_lock` | `threading.Lock` | `field(default_factory=threading.Lock, init=False, repr=False)` | Serializes GLB export across concurrently handled requests; see the class note. |
| `mesh_getter` | `Callable[[Any], trimesh.Trimesh \| None]` | `field(kw_only=True)` | Method to extract the mesh from a node. |
| `three_version` | `str` | `'0.147.0'` | The three.js release used for the separately loaded `GLTFLoader`.  Pinned to the newest release that still ships the classic, non-module `examples/js/loaders/GLTFLoader.js` (three.js moved to ES-modules-only examples at 0.148.0, and dropped the classic `build/three.min.js` UMD bundle entirely at 0.161.0); the page template loads scripts as plain `<script>` tags with no bundler or import map. Needs to be recent enough for Object3D compatibility with whatever three.js 3d-force-graph bundles internally — 0.128.0 (pre r133) caused ``TypeError: e.removeFromParent is not a function`` when 3d-force-graph tried to add a loaded mesh to the scene, since it bundles a newer three.js than that. |
| `mesh_rotation_radians_per_second` | `float` | `0.6` | How fast mesh nodes spin around their vertical axis. |
| `mesh_target_size_units` | `float` | `25.0` | The on-screen size every loaded mesh is normalized to, regardless of its real-world dimensions.  A body's visual mesh is scaled in meters (a screw and a wardrobe differ by orders of magnitude), while 3d-force-graph's layout space uses much larger arbitrary units unrelated to any real-world scale (its default node sphere has a radius on the order of a few units) — without normalizing, most real-world meshes would render far too small to see next to the graph's node spacing. |

#### `MeshThreeGraphVisualizer.node_extra_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L99-L108`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L99-L108) (10 LOC)

```python
def node_extra_data(self, *, node_index: int) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `dict[str, Any]` — A `meshUrl` field when the node's `semantic_digital_twin.world_description.world_entity.Body` has visual geometry, for the browser to load and spin; empty otherwise.

**Implementation Details:**
- Key calls: `self.mesh_getter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.node_extra_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.node_extra_data`
- Test references: `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:83 (TestGraphNodes.test_node_extra_data_defaults_to_empty)`

#### `MeshThreeGraphVisualizer.register_additional_routes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L110-L126`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L110-L126) (17 LOC)

```python
def register_additional_routes(self, *, application: Flask) -> None
```

**Explanation:** Serve each node's exported mesh at `/mesh/<node_index>.glb`.

**Parameters:**
- `application`: `Flask` — The Flask application to add the route to.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.register_additional_routes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.register_additional_routes`

##### `MeshThreeGraphVisualizer.register_additional_routes.<locals>.mesh_glb`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L119-L126`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L119-L126) (8 LOC)

```python
@application.route('/mesh/<int:node_index>.glb')
def mesh_glb(node_index: int)
```

**Explanation:** Called for each node to convert the mesh attached to it to glb.

**Parameters:**
- `node_index`: `int`

**Implementation Details:**
- Key calls: `Response`, `self._mesh_glb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `register_additional_routes` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MeshThreeGraphVisualizer.extra_head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L128-L140`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L128-L140) (13 LOC)

```python
def extra_head(self) -> str
```

**Explanation:** These load *before* the main script runs (see the base class note on why this matters:
3d-force-graph only resolves a node's rendered object once, so `THREE`/`GLTFLoader`
must already be available the first time `extra_script`'s `nodeThreeObject`
callback runs, not merely "eventually" after an async load).

**Returns:** `str` — Blocking `<script>` tags for three.js and `GLTFLoader`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.extra_head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.extra_head`
- Test references: `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:183 (TestExtraHead.test_loads_three_and_gltf_loader_as_blocking_scripts)`, `test/krrood_test/test_rustworkx_utils/test_three_graph_visualizer.py:309 (TestExtensionHooks.test_extra_head_defaults_to_empty)`

#### `MeshThreeGraphVisualizer.extra_script`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L142-L227`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L142-L227) (86 LOC)

```python
def extra_script(self) -> str
```

**Explanation:** Overrides `ThreeGraphVisualizer.extra_script` to return an inline JavaScript IIFE that installs a `THREE.GLTFLoader` and overrides `graph.nodeThreeObject` with `nodeThreeObjectExtend(false)`. Caches a `THREE.Group` per node ID in `nodeGroupsById` to prevent redundant mesh fetches across poll refreshes, falls back to a Lambert sphere when `node.meshUrl` is absent, normalizes loaded glTF scenes by bounding-box max extent to `mesh_target_size_units`, forces `THREE.DoubleSide` and `metalness = 0` on all mesh materials, and spins all node groups continuously via `requestAnimationFrame`.

**Contract (Docstring):** This fully replaces the base class's `nodeThreeObject`/`nodeThreeObjectExtend` setup
(calling `graph.nodeThreeObject(...)` again overrides the previous registration outright,
it doesn't compose with it), since a loaded mesh must fully replace the default sphere
rather than sit alongside it.

**Returns:** `str` — JavaScript that gives every node with a `meshUrl` its loaded mesh (or a plain sphere otherwise) as a continuously spinning custom node object. The base class's always-visible labels are unaffected — they're plain DOM overlays positioned from each node's `x`/`y`/`z`, independent of whatever object represents the node visually.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.extra_script) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Overrides: `krrood.rustworkx_utils.visualization.three_graph_visualizer.ThreeGraphVisualizer.extra_script`
- Test references: `test/krrood_test/test_rustworkx_utils/test_cytoscape_graph_visualizer.py:226 (TestExtensionHooks.test_extra_script_defaults_to_empty)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:202 (TestExtraScript.test_animation_loop_references_mesh_url)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:219 (TestExtraScript.test_no_mesh_nodes_get_a_plain_sphere_matching_their_color)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:226 (TestExtraScript.test_does_not_redefine_label_handling_left_to_the_base_classs_dom_overlay)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:233 (TestExtraScript.test_loaded_meshes_render_from_both_sides)` (+2 more)

#### `MeshThreeGraphVisualizer._mesh_glb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:L229-L243`](../../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py#L229-L243) (15 LOC)

```python
def _mesh_glb(self, *, node_index: int) -> bytes | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The rustworkx index of the node.

**Returns:** `bytes | None` — The node's mesh exported as glTF-binary (GLB) bytes, cached after the first export, or `None` if it has no visual geometry.

**Implementation Details:**
- Key calls: `self.mesh_getter`, `mesh.export`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py:123 (MeshThreeGraphVisualizer.register_additional_routes.mesh_glb)`
- Test references: `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:109 (TestMeshGlbCaching.test_mesh_is_only_exported_once)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:110 (TestMeshGlbCaching.test_mesh_is_only_exported_once)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:117 (TestMeshGlbCaching.test_exported_bytes_are_a_valid_glb_header)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:124 (TestMeshGlbCaching.test_missing_mesh_is_cached_as_none)`
