[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-rustworkx-utils` — `RWXNode` Trees/DAGs & Multi-Backend Graph Visualizers

## 1. Overview & Role in CRAM

`krrood-rustworkx-utils` (`krrood.rustworkx_utils`) provides **ergonomic tree/DAG node wrappers (`RWXNode`) and both static PDF and live interactive web visualizers** built on top of `rustworkx`. With minimal core dependencies (`typing-extensions`, `rustworkx`, `numpy`) and lazy-loaded optional visualization extras (`[visualization]`: `dash`, `plotly`, `flask`, `trimesh`), it lets symbolic query engines (`krrood-eql`) and statechart engines (`cramph`) inspect, traverse, and interactively render live `rustworkx.PyDAG` / `rustworkx.PyDiGraph` structures without duplicating layout algorithms or web-server scaffolding.

Key roles across CRAM:
- **Ergonomic Tree/DAG Wrapper (`RWXNode`)**: Wraps `rustworkx.PyDAG` nodes with object-oriented navigation (`parent`, `parents`, `children`, `descendants`, `root`), mutation helpers, visual metadata (`ColorLegend`, `wrap_subtree`, `enclosed`, `faded`), and one-line static PDF rendering — used in `krrood-eql` (`query_graph.py`, `query/match.py`) to build and render EQL query trees.
- **Static Publication-Grade Layered DAG Rendering (`GraphVisualizer`)**: Multi-stage Matplotlib renderer with longest-path layering, barycentric crossing reduction, tidy/uniform spacing, obstacle-avoiding orthogonal + cubic Bezier edge routing, subtree grouping boxes, and high-DPI PDF export.
- **Pluggable Live Web Visualizers (`GraphVisualizerBase` + 5 backends)**: Uniform live-polling server contract supporting 2D Dash/Plotly (`InteractiveGraphVisualizer`), Cytoscape.js (`CytoscapeGraphVisualizer`), vis-network (`VisNetworkGraphVisualizer`), 3D Three.js force graphs (`ThreeGraphVisualizer`), and WebGL 3D `GLB` mesh node rendering (`MeshThreeGraphVisualizer`) — wired directly into `cramph`'s `Statechart.visualize()` (`cramph/plotters/interactive_graph.py`).

## 2. Architecture & Subsystems

`krrood-rustworkx-utils` comprises **12 Python files** (**2,636 LOC**, **12 classes**, **99 callables**) structured into three subsystems:

1. **Tree/DAG Node Model (`rxnode.py`, `utils.py`)**:
   - `RWXNode` registers itself as the 1:1 node payload inside a `rustworkx.PyDAG` (`graph.add_node(self)`), keeping `id` synchronized and exposing parent/child edge manipulation (`add_parent`, `remove_parent`, `remove_child`, `remove_node`, `remove`), tree queries (`parent`, `parents`, `children`, `ancestors`, `descendants`, `leaves`, `root`), and styling attributes (`color: ColorLegend`, `wrap_subtree`, `enclosed`, `faded`, `border_color`).
   - `ColorLegend(name="Other", color="white")` tags node categories for diagram legends and color-coding.
2. **Static Layered PDF Visualizer (`graph_visualizer.py`)**:
   - `GraphVisualizer` takes an `RWXNode` root and runs a deterministic multi-stage layout pipeline:
     1. Rooted subgraph extraction.
     2. Longest-path layer assignment (`_assign_layers`).
     3. Barycentric horizontal crossing reduction sweeps.
     4. Tidy subtree or uniform coordinate assignment.
     5. Node obstacle bounding-box calculation and Cohen-Sutherland obstacle-avoiding orthogonal edge routing with cubic Bezier spline fallback.
     6. Subtree enclosure boxes, markers, wrapped text labels, legends, and high-DPI Matplotlib PDF export.
3. **Live Interactive Web Visualizer Family (`graph_visualizer_base.py`, `visualization/*.py`)**:
   - `GraphVisualizerBase` defines the backend-agnostic contract: `GraphLayout` (`SPRING`, `LAYERED`, `PHYSICS`, `FIXED`), `GraphVisualizerBackend` (`PLOTLY`, `CYTOSCAPE`, `VIS_NETWORK`, `THREE`), `GraphLayoutOptions`, default payload formatters (`label_by_string`, `describe_by_repr`), on-demand getter callbacks (`label_getter`, `color_getter`, `border_color_getter`, `detail_getter`, `position_getter`), lazy optional dependency verification (`check_dependencies`), and `run()`.
   - **Four Core Live Backends**:
     - `InteractiveGraphVisualizer` — Dash/Plotly 2D server (`rx.spring_layout` / `rx.layers`) polling via `dcc.Interval` with click-to-inspect side detail panel.
     - `CytoscapeGraphVisualizer` — Flask + Cytoscape.js (`/`, `/graph`, `/node/<id>`) supporting `cose`, `breadthfirst`, and continuous `cola` physics, plus `extra_node_styles()` / `extra_script()` extension hooks.
     - `VisNetworkGraphVisualizer` — Flask + `vis-network` supporting stabilized `SPRING`, hierarchical top-down `LAYERED`, and continuous `PHYSICS` layouts on a background daemon thread.
     - `ThreeGraphVisualizer` — Flask + `3d-force-graph` (Three.js + `d3-force-3d`) supporting `SPRING`, `LAYERED` (`dagMode: "td"`), continuous `PHYSICS`, and `FIXED` (`fx`/`fy`/`fz` pinned spatial coordinates), with `node_extra_data()`, `register_additional_routes()`, `extra_head()`, and `extra_script()` extension hooks.
   - **3D Mesh Extension (`mesh_three_graph_visualizer.py`)**:
     - `MeshThreeGraphVisualizer(ThreeGraphVisualizer)` exports caller-supplied `trimesh` objects to glTF-binary (`GLB`) bytes behind a thread-safe per-node cache, serves `/mesh/<node_index>.glb`, normalizes arbitrary real-world extents to `mesh_target_size_units`, forces double-sided non-metallic shading, and smoothly rotates node meshes in WebGL.

```mermaid
flowchart TB
    subgraph Static["Static Tree / DAG Representation & PDF Export"]
        CL["ColorLegend (utils.py)"]
        RN["RWXNode (rxnode.py, 1:1 PyDAG wrapper)"]
        GV["GraphVisualizer (graph_visualizer.py: layering, barycentric sort, orthogonal/Bezier routing, PDF)"]
        RN --> CL
        RN -. "visualize()" .-> GV
    end

    subgraph LiveBase["Live Interactive Visualizer Contract"]
        BASE["GraphVisualizerBase (GraphLayout, GraphVisualizerBackend, GraphLayoutOptions, getters, run)"]
    end

    subgraph Backends["Optional-Dependency Live Web Backends"]
        PLOT["InteractiveGraphVisualizer (Dash / Plotly 2D)"]
        CYTO["CytoscapeGraphVisualizer (Flask + Cytoscape.js)"]
        VIS["VisNetworkGraphVisualizer (Flask + vis-network)"]
        THREE["ThreeGraphVisualizer (Flask + 3d-force-graph / Three.js)"]
        MESH["MeshThreeGraphVisualizer (GLB meshes via trimesh, /mesh/{id}.glb)"]
        BASE --> PLOT
        BASE --> CYTO
        BASE --> VIS
        BASE --> THREE
        THREE --> MESH
    end

    subgraph Consumers["Active Production Consumers"]
        EQL["krrood-eql (query_graph.py, query/match.py)"]
        CRAMPH["cramph (plotters/interactive_graph.py, Statechart.visualize)"]
    end

    EQL --> RN
    EQL --> GV
    EQL --> CL
    CRAMPH --> BASE
    CRAMPH --> PLOT
    CRAMPH --> CYTO
    CRAMPH --> VIS
    CRAMPH --> THREE
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Across **99 callables** in 12 modules (**93 active**, **1 test-only**, **5 unreferenced**):
- **3** `ACTIVE_CROSS_PACKAGE` (`GraphVisualizerBase.run` with 1 exact cross-package call from `cramph/src/cramph/statechart.py:1084`; `RWXNode.parents` and `RWXNode.remove_node` with 15 and 7 inferred production hits)
- **79** `ACTIVE_INTRA_PACKAGE` (**83** same-package production call hits, including `krrood-eql` query graph construction and `GraphVisualizer` layout stages)
- **8** `ACTIVE_POLYMORPHIC_OVERRIDE` (concrete visualizer backend implementations of `GraphVisualizerBase` / `ThreeGraphVisualizer` hooks)
- **3** `ACTIVE_FRAMEWORK_HOOK` (dataclass `__post_init__` and dunder hooks)
- **1** `TEST_ONLY`
- **5** `UNREFERENCED`

### Active Workflows & Consumers

| Consumer | Files | APIs Consumed | Live Workflow |
|---|---|---|---|
| `cramph` | `cramph/src/cramph/plotters/interactive_graph.py`, `cramph/src/cramph/statechart.py` | `GraphVisualizerBase.run`, `GraphVisualizerBackend`, `GraphLayout`, `InteractiveGraphVisualizer`, `CytoscapeGraphVisualizer`, `VisNetworkGraphVisualizer`, `ThreeGraphVisualizer` | `Statechart.visualize()` maps `GraphVisualizerBackend` enum members to all four interactive web backends to inspect live robot statechart execution graphs |
| `krrood-eql` | `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py`, `query/match.py` | `RWXNode`, `GraphVisualizer`, `ColorLegend` | Builds `RWXNode` query graphs for EQL match/rule inspection and exports layered PDF diagrams via `GraphVisualizer` |
| `test/krrood_test/test_rustworkx_utils/` | `test_mesh_three_graph_visualizer.py`, `test_interactive_graph_visualizer.py`, etc. | `MeshThreeGraphVisualizer`, `InteractiveGraphVisualizer`, `RWXNode.visualize` | Verifies GLB mesh export/caching, dependency checks, Dash/Flask endpoints, and PDF rendering |

### Test-Only & Unreferenced Summary

- **Test-Only (1)**: `RWXNode.visualize` (1 test hit) — convenience wrapper instantiating `GraphVisualizer(node=self, ...).visualize()` directly from a node (`krrood-eql`'s `query_graph.py` constructs `GraphVisualizer` directly with custom spacing/layout arguments).
- **Unreferenced (5)**:
  - `GraphLayoutOptions.add_new_options` — helper for extending layout option dictionaries not yet called outside the class definition.
  - `RWXNode.ancestors`, `RWXNode.leaves`, `RWXNode.remove`, and `RWXNode.remove_child` — tree navigation/mutation convenience methods on `RWXNode` currently uncalled in production (consumers primarily use `parents`, `children`, `descendants`, `add_parent`, `remove_parent`, and `remove_node`).

## 4. Key Classes & Abstractions

| Class / Enum | Module | Purpose & Key Details |
|---|---|---|
| `RWXNode` | `krrood.rustworkx_utils.rxnode` | Dataclass node stored 1:1 inside a `rustworkx.PyDAG` with ergonomic parent/child/subtree navigation, visual styling metadata, and `visualize()`. |
| `ColorLegend` | `krrood.rustworkx_utils.utils` | Category/color label pair attached to `RWXNode` instances for diagram color-coding and legends. |
| `GraphVisualizer` | `krrood.rustworkx_utils.graph_visualizer` | Multi-stage Matplotlib layered DAG layout engine (longest-path layers, barycentric crossing reduction, obstacle-aware orthogonal/Bezier edges, subtree boxes, PDF export). |
| `GraphVisualizerBase` / `GraphLayout` / `GraphVisualizerBackend` / `GraphLayoutOptions` | `krrood.rustworkx_utils.graph_visualizer_base` | Backend-agnostic live graph server contract with lazy optional dependency checks and callback getters for labels, colors, borders, details, and 3D positions. |
| `InteractiveGraphVisualizer` | `krrood.rustworkx_utils.visualization.interactive_graph_visualizer` | Dash/Plotly 2D live polling graph viewer with click-to-inspect node detail sidebar. |
| `CytoscapeGraphVisualizer` | `krrood.rustworkx_utils.visualization.cytoscape_graph_visualizer` | Flask + Cytoscape.js viewer (`cose`, `breadthfirst`, `cola` physics) with `extra_node_styles` and `extra_script` hooks. |
| `VisNetworkGraphVisualizer` | `krrood.rustworkx_utils.visualization.visnetwork_graph_visualizer` | Flask + `vis-network` viewer supporting stabilized spring, top-down hierarchical, and continuous physics layouts. |
| `ThreeGraphVisualizer` | `krrood.rustworkx_utils.visualization.three_graph_visualizer` | Flask + `3d-force-graph` (Three.js) 3D viewer supporting `SPRING`, `LAYERED`, `PHYSICS`, and `FIXED` pinned 3D coordinates plus extension hooks. |
| `MeshThreeGraphVisualizer` | `krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer` | Subclass of `ThreeGraphVisualizer` exporting `trimesh` geometry to cached WebGL `GLB` assets served at `/mesh/<node_index>.glb`. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **12 Python files** and **99 functions/methods** (93 active, 1 test-only, 5 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.rustworkx_utils` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.rustworkx_utils._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.rustworkx_utils.graph_visualizer`](modules/krrood/rustworkx_utils/graph_visualizer.md) | [`graph_visualizer.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py) | 1 | 26 | 26 | 0 | 0 | Implements `GraphVisualizer`, a multi-stage static Matplotlib layered DAG renderer for `RWXNode` trees/graphs. It extracts the ... |
| [`krrood.rustworkx_utils.graph_visualizer_base`](modules/krrood/rustworkx_utils/graph_visualizer_base.md) | [`graph_visualizer_base.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer_base.py) | 4 | 11 | 10 | 0 | 1 | Defines the backend-agnostic live graph visualization contract for `krrood-rustworkx-utils`: `GraphLayout` (`SPRING`, `LAYERED`... |
| [`krrood.rustworkx_utils.rxnode`](modules/krrood/rustworkx_utils/rxnode.md) | [`rxnode.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py) | 1 | 16 | 11 | 1 | 4 | Defines `RWXNode`, a dataclass node wrapper over `rustworkx.PyDAG` that stores itself as the 1:1 node payload (`graph.add_node(... |
| [`krrood.rustworkx_utils.utils`](modules/krrood/rustworkx_utils/utils.md) | [`utils.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/utils.py) | 1 | 0 | 0 | 0 | 0 | Minimal utility module defining the `ColorLegend` dataclass (`name: str = "Other"`, `color: str = "white"`) attached to `RWXNod... |
| `krrood.rustworkx_utils.visualization` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.rustworkx_utils.visualization.cytoscape_graph_visualizer`](modules/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.md) | [`cytoscape_graph_visualizer.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/cytoscape_graph_visualizer.py) | 1 | 9 | 9 | 0 | 0 | Implements `CytoscapeGraphVisualizer`, a live Flask web visualizer backed by Cytoscape.js (loaded via CDN) supporting `cose`, `... |
| [`krrood.rustworkx_utils.visualization.interactive_graph_visualizer`](modules/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.md) | [`interactive_graph_visualizer.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/interactive_graph_visualizer.py) | 1 | 12 | 12 | 0 | 0 | Implements `InteractiveGraphVisualizer`, a live Dash/Plotly graph visualization server supporting `SPRING` (`rx.spring_layout`)... |
| [`krrood.rustworkx_utils.visualization.mesh_three_graph_visualizer`](modules/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.md) | [`mesh_three_graph_visualizer.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/mesh_three_graph_visualizer.py) | 1 | 6 | 6 | 0 | 0 | Extends `ThreeGraphVisualizer` with `MeshThreeGraphVisualizer` to render graph nodes using live WebGL 3D glTF-binary (`GLB`) me... |
| [`krrood.rustworkx_utils.visualization.three_graph_visualizer`](modules/krrood/rustworkx_utils/visualization/three_graph_visualizer.md) | [`three_graph_visualizer.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/three_graph_visualizer.py) | 1 | 12 | 12 | 0 | 0 | Implements `ThreeGraphVisualizer`, a live Flask web visualizer backed by `3d-force-graph` (Three.js + `d3-force-3d`) supporting... |
| [`krrood.rustworkx_utils.visualization.visnetwork_graph_visualizer`](modules/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.md) | [`visnetwork_graph_visualizer.py`](../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/visualization/visnetwork_graph_visualizer.py) | 1 | 7 | 7 | 0 | 0 | Implements `VisNetworkGraphVisualizer`, a live Flask web visualizer backed by `vis-network` supporting stabilized `SPRING`, hie... |
<!-- END_MODULE_INDEX -->
