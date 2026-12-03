[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../README.md)

# Module `krrood.rustworkx_utils.graph_visualizer`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py) (1244 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 26 total functions/methods (26 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GraphVisualizer`, a multi-stage static Matplotlib layered DAG renderer for `RWXNode` trees/graphs. It extracts the rooted subgraph, computes longest-path layers, reduces edge crossings via barycentric sweeps, assigns tidy or uniform coordinates, computes obstacle bounding boxes, routes edges orthogonally (with Cohen-Sutherland obstacle avoidance and cubic Bezier spline fallback), draws subtree grouping boxes, node markers, wrapped labels, and legends, and exports a high-DPI PDF.

> **Module docstring:** Drawing a rustworkx graph as a layered diagram with matplotlib.

## Contents

- **Classes:** [`GraphVisualizer`](#class-graphvisualizer) (19 methods)

## Classes

### Class `GraphVisualizer`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L20-L1244`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L20-L1244) | **Class references:** 5 prod, 5 test

Responsible for rendering an RWXNode graph with a layered top-to-bottom layout.

The class encapsulates the visualization pipeline in small reusable steps while
preserving the previous behavior.

#### `GraphVisualizer.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L28-L63`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L28-L63) (36 LOC)

```python
def __init__(self, node: RWXNode, figsize=(80, 80), node_size=7000, font_size=25, spacing_x: float=4, spacing_y: float=4, curve_scale: float=0.5, layout: str='tidy', edge_style: str='orthogonal', label_max_chars_per_line: int | None=13, orthogonal_spline_ratio_threshold: float=3, orthogonal_crossings_threshold: int=4, orthogonal_min_length_threshold: float | None=4, filename: str='pdf_graph.pdf', title: str='Directed Query Graph (Top to Bottom)')
```

**Explanation:** Stores the target `RWXNode` and bundles all layout, typography, spacing, obstacle/edge-routing thresholds (`orthogonal_spline_ratio_threshold`, `orthogonal_crossings_threshold`, `orthogonal_min_length_threshold`), output `filename`, and `title` parameters into `self.params`, initializing an empty pipeline scratchpad dict `self.ctx`. Invoked by `RWXNode.visualize()` or directly by callers producing static PDF DAG diagrams.

**Parameters:**
- `node`: `RWXNode`
- `figsize` = `(80, 80)`
- `node_size` = `7000`
- `font_size` = `25`
- `spacing_x`: `float` = `4`
- `spacing_y`: `float` = `4`
- `curve_scale`: `float` = `0.5`
- `layout`: `str` = `'tidy'`
- `edge_style`: `str` = `'orthogonal'`
- `label_max_chars_per_line`: `int | None` = `13`
- `orthogonal_spline_ratio_threshold`: `float` = `3`
- `orthogonal_crossings_threshold`: `int` = `4`
- `orthogonal_min_length_threshold`: `float | None` = `4`
- `filename`: `str` = `'pdf_graph.pdf'`
- `title`: `str` = `'Directed Query Graph (Top to Bottom)'`

**Implementation Details:**
- Mutates state: `self.ctx`, `self.node`, `self.params`
- Key calls: `dict`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphVisualizer.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L65-L95`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L65-L95) (31 LOC)

```python
def render(self)
```

**Explanation:** Orchestrates the 13-step static Matplotlib rendering pipeline for the DAG rooted at `self.node.root`. Lazily imports `matplotlib` (switching to the headless `Agg` backend if `matplotlib.pyplot` is not yet loaded), builds the subgraph, layers and orders nodes, assigns coordinates (returning early if empty), computes figure size, label wrapping, pixel-space obstacle rectangles, viewport centering, wrap boxes, routed edges, node markers, legend, and saves a 300-DPI PDF, returning `(fig, ax)`.

**Contract (Docstring):** Draw the graph rooted at `node` and save it to the configured file.

**Returns:** The figure and axes the graph is drawn on.

**Implementation Details:**
- Key calls: `self._style_and_save`, `self._draw_legend`, `self._draw_nodes_and_labels`, `self._draw_edges`, `self._draw_wrap_boxes`, `self._adjust_limits_and_center`, `self._compute_pixel_and_obstacles`, `self._wrap_labels_and_sizes`, `self._setup_figure`, `self._auto_figsize` (+7 more)
- Raises: `ModuleNotFoundError` (If matplotlib is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:185 (QueryGraph.visualize)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/rxnode.py:150 (RWXNode.visualize)`
- Test references: `test/krrood_test/test_optional_modules.py:98 (test_rendering_a_graph_without_matplotlib_raises)`

#### `GraphVisualizer._build_rooted_subgraph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L97-L124`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L97-L124) (28 LOC)

```python
def _build_rooted_subgraph(self)
```

**Explanation:** Traverses from `self.node.root` to collect `[root] + root.descendants`, builds an `id_to_node` lookup, filters `self.node.graph.edge_list()` to edges whose endpoints both belong to the rooted subgraph, and populates `preds` and `succs` adjacency lists in `self.ctx`. Ensures disconnected nodes elsewhere in the shared `PyDAG` are excluded from the diagram.

**Implementation Details:**
- Key calls: `self.ctx.update`, `dict`, `preds.setdefault`, `succs.setdefault`, `preds[v].append`, `succs[u].append`, `defaultdict`, `list`, `self.node.graph.edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:78 (GraphVisualizer.render)`

#### `GraphVisualizer._layer_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L126-L152`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L126-L152) (27 LOC)

```python
def _layer_nodes(self)
```

**Explanation:** Assigns each node in the rooted subgraph to a vertical depth layer using a BFS longest-path relaxation starting at `root.id` (layer `0`), pushing each child `v` to `max(layer[v], layer[u] + 1)`. Groups sorted node IDs into `layers[0..max_layer]` and stores `layer`, `layers`, and `max_layer` in `self.ctx`.

**Implementation Details:**
- Key calls: `self.ctx.update`, `dict`, `range`, `len`, `layers[l].sort`, `layer.items`, `layers[l].append`, `max`, `layer.values`, `layer.setdefault` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:79 (GraphVisualizer.render)`

#### `GraphVisualizer._order_layers_barycentric`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L154-L183`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L154-L183) (30 LOC)

```python
def _order_layers_barycentric(self)
```

**Explanation:** Minimizes edge crossings within horizontal layers by running three alternating top-down and bottom-up Sugiyama-style barycentric sweeps across `self.ctx["layers"]`. Top-down passes reorder each layer by the mean index of predecessor nodes in the layer above; bottom-up passes reorder by the mean index of successor nodes in the layer below.

**Implementation Details:**
- Key calls: `range`, `len`, `sort_by_barycenter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:80 (GraphVisualizer.render)`

##### `GraphVisualizer._order_layers_barycentric.<locals>.compute_order_index`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L159-L160`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L159-L160) (2 LOC)

```python
def compute_order_index(layer_nodes: list[int]) -> dict[int, int]
```

**Explanation:** Builds a mapping from each node ID in `layer_nodes` to its 0-based horizontal position index within that layer. Used by `sort_by_barycenter` as the reference coordinate table when computing neighbor averages.

**Parameters:**
- `layer_nodes`: `list[int]`

**Returns:** `dict[int, int]`

**Implementation Details:**
- Key calls: `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_order_layers_barycentric` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphVisualizer._order_layers_barycentric.<locals>.sort_by_barycenter`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L162-L174`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L162-L174) (13 LOC)

```python
def sort_by_barycenter(current_layer: list[int], reference_layer: list[int], use_preds: bool) -> list[int]
```

**Explanation:** Reorders `current_layer` according to the average position (`bary(nid)`) of each node's connected neighbors in `reference_layer` (predecessors when `use_preds=True`, successors otherwise), breaking ties deterministically by node ID.

**Parameters:**
- `current_layer`: `list[int]`
- `reference_layer`: `list[int]`
- `use_preds`: `bool`

**Returns:** `list[int]`

**Implementation Details:**
- Key calls: `sorted`, `bary`, `compute_order_index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_order_layers_barycentric` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphVisualizer._order_layers_barycentric.sort_by_barycenter.<locals>.bary`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L167-L172`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L167-L172) (6 LOC)

```python
def bary(nid: int) -> float
```

**Explanation:** Computes the floating-point barycenter coordinate for node `nid` as `np.mean` of the reference-layer positions of its neighbors present in `ref_pos`, falling back to `float(ref_pos.get(nid, 0))` when the node has no neighbors in the adjacent reference layer.

**Parameters:**
- `nid`: `int`

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `np.mean`, `ref_pos.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_order_layers_barycentric.sort_by_barycenter` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphVisualizer._assign_coordinates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L185-L285`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L185-L285) (101 LOC)

```python
def _assign_coordinates(self)
```

**Explanation:** Computes 2D normalized coordinates for every node in the subgraph under either `"tidy"` layout (recursively assigning monotonically increasing leaf x-coordinates over the `_primary_parent_id` spanning tree, centering parents over their primary children, normalizing into `[margin_x, 1-margin_x]`, and scaling by `spacing_x`/`spacing_y`) or uniform per-layer spacing. Handles empty graphs by creating a fallback Matplotlib figure and setting `self.ctx["empty"] = True`, otherwise populates `ordered_nodes`, `norm_pos`, `x_extent`, `y_extent`, `max_width`, and `depth`.

**Implementation Details:**
- Key calls: `self.ctx.update`, `dict`, `max`, `len`, `float`, `np.array`, `plt.subplots`, `defaultdict`, `primary_children[pid].append`, `primary_children.items` (+12 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:81 (GraphVisualizer.render)`

#### `GraphVisualizer._finalize_positions_and_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L287-L294`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L287-L294) (8 LOC)

```python
def _finalize_positions_and_edges(self)
```

**Explanation:** Maps rustworkx node IDs in `self.ctx["ordered_nodes"]` to dense 0-based positional array indices (`id_map`) and translates `self.ctx["rx_edges"]` into index pairs `(u_idx, v_idx)` aligned with `norm_pos`.

**Implementation Details:**
- Key calls: `self.ctx.update`, `dict`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:84 (GraphVisualizer.render)`

#### `GraphVisualizer._auto_figsize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L296-L345`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L296-L345) (50 LOC)

```python
def _auto_figsize(self)
```

**Explanation:** Computes an automatic figure size in inches when `self.params["figsize"]` is `None` (otherwise preserves the explicit size). Scales a `(12, 9)` base canvas using maximum layer width, average label length (`label_factor_w`), graph depth, `spacing_x`/`spacing_y`, and a congestion multiplier (`cong_factor`) derived from counting non-endpoint nodes within `0.06` normalized units of edge segments.

**Implementation Details:**
- Key calls: `max`, `float`, `min`, `len`, `enumerate`, `_dist_pt_seg_l`, `np.mean`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:85 (GraphVisualizer.render)`

##### `GraphVisualizer._auto_figsize.<locals>._dist_pt_seg_l`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L310-L318`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L310-L318) (9 LOC)

```python
def _dist_pt_seg_l(px, py, ax_, ay_, bx_, by_)
```

**Explanation:** Computes the Euclidean distance from point `(px, py)` to the line segment `(ax_, ay_) -> (bx_, by_)` by clamping the orthogonal projection parameter `t` to `[0, 1]` (returning direct endpoint distance for degenerate near-zero segments). Used inside `_auto_figsize` to count edge-node near-misses for congestion scaling.

**Parameters:**
- `px`
- `py`
- `ax_`
- `ay_`
- `bx_`
- `by_`

**Implementation Details:**
- Key calls: `float`, `np.hypot`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_auto_figsize` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphVisualizer._setup_figure`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L347-L356`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L347-L356) (10 LOC)

```python
def _setup_figure(self)
```

**Explanation:** Lazily imports `matplotlib.pyplot`, creates the `(fig, ax)` canvas with the computed or configured `figsize`, and applies initial `x_extent`/`y_extent` axis limits before pixel-to-data conversions run.

**Implementation Details:**
- Key calls: `ax.set_ylim`, `ax.set_xlim`, `self.ctx.get`, `plt.subplots`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:86 (GraphVisualizer.render)`

#### `GraphVisualizer._wrap_labels_and_sizes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L358-L390`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L358-L390) (33 LOC)

```python
def _wrap_labels_and_sizes(self)
```

**Explanation:** Wraps each node's `name` via `textwrap.fill` using either `label_max_chars_per_line` or a figure-width-proportional dynamic width, then calculates per-node scatter marker areas (`size_per_node`). Scales down the base area smoothly (`sqrt(18 / n_total)`, floored at `0.72x`) for graphs exceeding 18 nodes and expands multi-line nodes by `+70%` per additional wrapped line.

**Implementation Details:**
- Key calls: `self.ctx.update`, `dict`, `np.array`, `size_per_node.append`, `max`, `min`, `float`, `np.sqrt`, `len`, `wl.count` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:87 (GraphVisualizer.render)`

#### `GraphVisualizer._compute_pixel_and_obstacles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L392-L443`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L392-L443) (52 LOC)

```python
def _compute_pixel_and_obstacles(self, *, fig, ax)
```

**Explanation:** Converts each node's scatter marker area (`size_per_node`, in `pt^2`) into data-space x/y radii using figure DPI and axis pixel dimensions (`dx_per_px`, `dy_per_px`). Constructs inflated axis-aligned obstacle rectangles (`obstacles_rects`, padded by `3 px` per side) plus routing grid steps (`step_x`, `step_y`) and initializes `prev_ortho_segments` and `bump_registry` in `self.ctx`.

**Parameters:**
- `fig`
- `ax`

**Implementation Details:**
- Key calls: `self.ctx.update`, `dict`, `set`, `max`, `len`, `float`, `np.mean`, `abs`, `enumerate`, `obstacles_rects.append` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:88 (GraphVisualizer.render)`

#### `GraphVisualizer._adjust_limits_and_center`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L445-L495`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L445-L495) (51 LOC)

```python
def _adjust_limits_and_center(self, *, ax)
```

**Explanation:** Tightens the axes viewport around the padded bounding box of all `obstacles_rects` (with `8 px` padding) and attempts to center the horizontal window symmetrically around `root`'s x-coordinate without exceeding `[0, x_extent]`, shifting or clamping to full extent if content overflows. Persists `xlim` and `ylim` into `self.ctx` and updates `ax`.

**Parameters:**
- `ax`

**Implementation Details:**
- Key calls: `ax.set_ylim`, `ax.set_xlim`, `min`, `max`, `float`, `id_map.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:89 (GraphVisualizer.render)`

#### `GraphVisualizer._draw_wrap_boxes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L497-L560`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L497-L560) (64 LOC)

```python
def _draw_wrap_boxes(self, *, ax)
```

**Explanation:** Draws translucent rounded `FancyBboxPatch` grouping rectangles behind every non-root node that sets `wrap_subtree=True`. Recursively gathers descendant nodes (stopping at nested `wrap_subtree` boundaries), computes their padded obstacle bounding box clamped to `[0, x_extent] x [0, y_extent]`, and styles the patch using `wrap_facecolor`, `wrap_edgecolor`, and `wrap_alpha`.

**Parameters:**
- `ax`

**Implementation Details:**
- Key calls: `collect`, `min`, `max`, `float`, `getattr`, `FancyBboxPatch`, `ax.add_patch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:90 (GraphVisualizer.render)`

#### `GraphVisualizer._dist_pt_seg`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L563-L571`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L563-L571) (9 LOC)

```python
@staticmethod
def _dist_pt_seg(*, px, py, ax_, ay_, bx_, by_)
```

**Explanation:** Static geometric utility computing the shortest Euclidean distance from point `(px, py)` to the line segment `(ax_, ay_) -> (bx_, by_)` via clamped projection `t in [0, 1]`. Used during `_draw_edges` to measure local obstacle congestion near straight and spline edges.

**Parameters:**
- `px`
- `py`
- `ax_`
- `ay_`
- `bx_`
- `by_`

**Implementation Details:**
- Key calls: `float`, `np.hypot`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:687 (GraphVisualizer._draw_edges)`

#### `GraphVisualizer._seg_blocked`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L573-L637`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L573-L637) (65 LOC)

```python
def _seg_blocked(self, *, p_start: tuple[float, float], p_end: tuple[float, float], ignore: tuple[int, int])
```

**Explanation:** Tests whether the line segment `p_start -> p_end` intersects any node obstacle rectangle in `self.ctx["obstacles_rects"]` (excluding indices in `ignore`, typically the edge's own source and target nodes). Implements iterative Cohen-Sutherland region-code clipping against each rectangle to detect full or partial intersections accurately.

**Contract (Docstring):** Return True if the segment p_start->p_end intersects any obstacle rectangle.

Uses a robust Cohen–Sutherland style clipping check to detect any intersection,
not only corner proximity or endpoint containment.

**Parameters:**
- `p_start`: `tuple[float, float]`
- `p_end`: `tuple[float, float]`
- `ignore`: `tuple[int, int]`

**Implementation Details:**
- Key calls: `enumerate`, `outcode`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:801 (GraphVisualizer._draw_edges.try_vhv)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:800 (GraphVisualizer._draw_edges.try_vhv)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:799 (GraphVisualizer._draw_edges.try_vhv)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:786 (GraphVisualizer._draw_edges.try_vh)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:785 (GraphVisualizer._draw_edges.try_vh)`, `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:773 (GraphVisualizer._draw_edges.try_hv)` (+1 more)

##### `GraphVisualizer._seg_blocked.<locals>.outcode`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L593-L603`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L593-L603) (11 LOC)

```python
def outcode(x, y, xmin, xmax, ymin, ymax)
```

**Explanation:** Computes the 4-bit Cohen-Sutherland region outcode (`LEFT=1`, `RIGHT=2`, `BOTTOM=4`, `TOP=8`, `INSIDE=0`) classifying point `(x, y)` relative to obstacle rectangle `[xmin, xmax] x [ymin, ymax]`.

**Parameters:**
- `x`
- `y`
- `xmin`
- `xmax`
- `ymin`
- `ymax`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_seg_blocked` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphVisualizer._draw_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L639-L1080`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L639-L1080) (442 LOC)

```python
def _draw_edges(self, *, ax)
```

**Explanation:** Renders all directed graph edges onto `ax` as `FancyArrowPatch` arrows with faded gray coloring when the target node has `faded=True`. Supports three routing modes: `"straight"` (cropped to node borders, automatically curving into cubic Bezier splines when length exceeds `0.18`), `"orthogonal"` (evaluating unblocked HV, VH, and VHV Manhattan paths scored by crossings against `prev_ortho_segments` and vertex count, falling back to congestion-repelled cubic Bezier splines if length ratio, crossings, or straight length exceed configured thresholds), and curved arc/spline mode.

**Parameters:**
- `ax`

**Implementation Details:**
- Key calls: `enumerate`, `len`, `getattr`, `float`, `np.hypot`, `min`, `max`, `self._dist_pt_seg`, `np.array`, `np.dot` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:91 (GraphVisualizer.render)`

##### `GraphVisualizer._draw_edges.<locals>.within_x`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L657-L658`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L657-L658) (2 LOC)

```python
def within_x(xp: float) -> bool
```

**Explanation:** Boundary predicate returning whether horizontal coordinate `xp` lies within the canvas span `[0.0, x_extent]`, used to discard orthogonal routing candidates that bend outside the diagram bounds.

**Parameters:**
- `xp`: `float`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_draw_edges` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphVisualizer._draw_edges.<locals>.within_y`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L660-L661`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L660-L661) (2 LOC)

```python
def within_y(yp: float) -> bool
```

**Explanation:** Boundary predicate returning whether vertical coordinate `yp` lies within the canvas span `[0.0, y_extent]`, used to validate orthogonal routing elbows.

**Parameters:**
- `yp`: `float`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_draw_edges` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphVisualizer._draw_nodes_and_labels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L1082-L1146`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L1082-L1146) (65 LOC)

```python
def _draw_nodes_and_labels(self, *, ax)
```

**Explanation:** Draws all graph nodes as colored scatter circles with border styling honoring `border_color` (thicker `3.5` linewidth) and `faded` (`#cccccc` outline), overlays concentric hollow emphasis rings (`1.5x` area) on nodes with `enclosed=True`, and places centered wrapped text labels inside semi-transparent white rounded boxes (skipping empty labels). Records `colors` and `any_enclosed` in `self.ctx` for `_draw_legend`.

**Parameters:**
- `ax`

**Implementation Details:**
- Key calls: `zip`, `text.strip`, `ax.text`, `dict`, `ax.scatter`, `bool`, `enclosed_mask.any`, `np.array`, `int`, `getattr` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:92 (GraphVisualizer.render)`

#### `GraphVisualizer._draw_legend`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L1148-L1209`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L1148-L1209) (62 LOC)

```python
def _draw_legend(self, *, fig, ax)
```

**Explanation:** Builds an upper-left Matplotlib legend deduplicating node `ColorLegend` categories in encounter order via `OrderedDict`, and conditionally appends legend markers for `enclosed` rings (labeled by `self.node.enclosed_name`) and red-bordered unsatisfied nodes (`border_color is not None`). Scales legend and title font sizes proportionally to the figure dimensions.

**Parameters:**
- `fig`
- `ax`

**Implementation Details:**
- Key calls: `legend.get_title().set_color`, `legend.get_title`, `ax.legend`, `float`, `np.clip`, `max`, `fig.get_size_inches`, `Line2D`, `handles.append`, `any` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:93 (GraphVisualizer.render)`

#### `GraphVisualizer._style_and_save`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:L1211-L1244`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py#L1211-L1244) (34 LOC)

```python
def _style_and_save(self, *, fig, ax)
```

**Explanation:** Applies final presentation styling to `(fig, ax)`—white backgrounds, subtle grid, title, hidden axis ticks/spines/frame, and `plt.tight_layout()`—then exports the diagram as a 300-DPI tightly cropped PDF to `self.params["filename"]`.

**Parameters:**
- `fig`
- `ax`

**Implementation Details:**
- Key calls: `plt.savefig`, `fig.get_facecolor`, `plt.tight_layout`, `ax.set_frame_on`, `ax.spines.values`, `spine.set_visible`, `ax.set_yticks`, `ax.set_xticks`, `ax.set_ylim`, `ax.set_xlim` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/graph_visualizer.py:94 (GraphVisualizer.render)`
