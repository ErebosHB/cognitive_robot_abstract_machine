[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.world_description.graph_of_convex_sets.boxes`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py) (958 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 0 top-level functions, 32 total functions/methods (29 active, 1 test-only, 2 unreferenced)

## Overview

Implements `GraphOfBoundingBoxes` and its 3D (`VolumetricGraphOfBoundingBoxes`) and 2D (`PlanarGraphOfBoundingBoxes`) specializations using incremental disjoint obstacle subtraction, R-tree adjacency indexing, Dijkstra pathfinding with string-pulling shortcutting, and EQL free-space query constraints.

> **Module docstring:** Graphs of convex sets whose nodes are axis-aligned boxes of free space, in three
dimensions or on the floor plane.

## Contents

- **Classes:** [`BoundingBoxAdjacency`](#class-boundingboxadjacency) (0 methods), [`GraphOfBoundingBoxes`](#class-graphofboundingboxes) (22 methods), [`VolumetricGraphOfBoundingBoxes`](#class-volumetricgraphofboundingboxes) (4 methods), [`PlanarGraphOfBoundingBoxes`](#class-planargraphofboundingboxes) (5 methods)

## Classes

### Class `BoundingBoxAdjacency`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L66-L83`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L66-L83) | **Bases:** `Generic[BoxT]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Edge payload connecting two adjacent bounding boxes in a
`GraphOfBoundingBoxes`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `intersection` | `BoxT` | *(required)* | The region where the two adjacent boxes overlap or touch. |
| `distance` | `float` | *(required)* | Euclidean distance between the centers of the two adjacent boxes.  Used as the edge cost for shortest-path search, so that the search minimizes travelled distance instead of the number of boxes crossed. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphOfBoundingBoxes`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L87-L546`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L87-L546) | **Bases:** `Generic[BoxT, PointT]`, `GraphOfConvexSets[PointT, BoundingBoxCollection[BoxT, PointT]]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

Abstract base for graphs of convex sets whose nodes are axis-aligned bounding boxes.

Free space is decomposed into an exact, exhaustive partition of boxes via the
`random_events` product algebra (obstacles subtracted from the search space). Every
node is a box; every edge represents the adjacency between two boxes. Concrete
subclasses differ in how many dimensions that decomposition happens in --
`VolumetricGraphOfBoundingBoxes` partitions all three,
`PlanarGraphOfBoundingBoxes` partitions the floor plane only.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph` | `rx.PyGraph[BoxT, BoundingBoxAdjacency[BoxT]]` | `field(default_factory=lambda: rx.PyGraph(multigraph=False))` | The connectivity graph of the convex sets. |
| `box_to_index_map` | `dict[BoxT, int]` | `field(default_factory=dict)` | A mapping from bounding boxes to their indices in the graph. |

#### `GraphOfBoundingBoxes._default_search_space`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L115-L116`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L115-L116) (2 LOC)

```python
@abstractmethod
def _default_search_space(self) -> BoundingBoxCollection[BoxT]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `BoundingBoxCollection[BoxT]` — A search space spanning the entire three-dimensional space around `self.world.root`.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets._default_search_space) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets._default_search_space`
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.VolumetricGraphOfBoundingBoxes._default_search_space`, `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.PlanarGraphOfBoundingBoxes._default_search_space`

#### `GraphOfBoundingBoxes.box_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L119-L125`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L119-L125) (7 LOC)

```python
@classmethod
def box_type(cls) -> type[BoxT]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[BoxT]` — The concrete box type this subclass decomposes free space into -- `VolumetricBoundingBox` for `VolumetricGraphOfBoundingBoxes`, `PlanarBoundingBox` for `PlanarGraphOfBoundingBoxes`.

**Implementation Details:**
- Key calls: `cls.get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:132 (GraphOfBoundingBoxes.dimensionality)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:673 (VolumetricGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:843 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:867 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`

#### `GraphOfBoundingBoxes.dimensionality`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L128-L132`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L128-L132) (5 LOC)

```python
@property
def dimensionality(self) -> int
```

**Explanation:** Read-only property returning `self.box_type().dimensionality()`.

**Returns:** `int` — The number of spatial axes this graph's boxes are expressed over.

**Implementation Details:**
- Key calls: `self.box_type().dimensionality`, `self.box_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:177 (GraphOfBoundingBoxes.calculate_connectivity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:303 (GraphOfBoundingBoxes.nearest_free_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:417 (GraphOfBoundingBoxes._segment_is_collision_free)`

#### `GraphOfBoundingBoxes.create_subgraph`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L134-L146`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L134-L146) (13 LOC)

```python
def create_subgraph(self, nodes: Sequence[int]) -> Self
```

**Explanation:** Constructs a new `GraphOfBoundingBoxes` of the same concrete subclass containing only the node indices in `nodes`, slicing `self.graph` via `self.graph.subgraph(nodes)` and filtering `self.box_to_index_map` to the retained indices.

**Contract (Docstring):** Create a subgraph of the current graph containing only the given nodes.

**Parameters:**
- `nodes`: `Sequence[int]` — The nodes to include in the subgraph.

**Returns:** `Self` — The subgraph.

**Implementation Details:**
- Key calls: `self.box_to_index_map.items`, `self.graph.subgraph`, `type(self)`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/sage_10k/sage10k_actions.py:66 (Sage10kOpenDoor.create_steps)`

#### `GraphOfBoundingBoxes.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L148-L152`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L148-L152) (5 LOC)

```python
def add_node(self, box: BoxT)
```

**Explanation:** Adds a free-space bounding box `box` as a node in the underlying `rustworkx` graph (`self.graph.add_node(box)`) and records its node index in `self.box_to_index_map`.

**Parameters:**
- `box`: `BoxT` — The box to add as a node.

**Implementation Details:**
- Key calls: `self.graph.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 6)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:414 (GraphOfConvexSetsFreespaceBenchmark.run._compute_connectivity)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:109 (graph_of_convex_sets_unit_box)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:518 (test_path_from_to_prefers_shorter_distance_over_fewer_hops)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:554 (test_path_from_to_shortcuts_redundant_waypoints)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:215 (box_row)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:297 (test_a_graph_with_no_connected_pair_has_nothing_to_plan_between)` (+1 more)

#### `GraphOfBoundingBoxes.calculate_connectivity`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L154-L215`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L154-L215) (62 LOC)

```python
def calculate_connectivity(self, tolerance: float=0.001)
```

**Explanation:** Builds adjacency edges between overlapping/touching free-space boxes using an `rtree` spatial index (expanded by `tolerance`, default `0.001`) over pre-extracted plain-float `CoordinateBounds`. For each unique overlapping pair `(i, j)` verified by `_overlap`, it computes the intersection box and Euclidean center-to-center distance and adds an undirected edge carrying `BoundingBoxAdjacency(box, distance)`.

**Contract (Docstring):** Calculate the connectivity of the graph by checking for intersections between
the bounding boxes of the nodes. This uses an R-tree for efficient spatial
indexing and intersection queries. Each edge is weighted by the Euclidean
distance between the centers of the two boxes it connects, for use by
`path_from_to`.

**Parameters:**
- `tolerance`: `float` = `0.001` — The tolerance for the intersection when calculating the connectivity.

**Implementation Details:**
- Key calls: `enumerate`, `rtree_idx.intersection`, `_overlap`, `np.maximum`, `np.minimum`, `type(node_list[i]).from_array_bounds`, `type`, `HomogeneousTransformationMatrix`, `float`, `np.linalg.norm` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 6)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:415 (GraphOfConvexSetsFreespaceBenchmark.run._compute_connectivity)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:111 (graph_of_convex_sets_unit_box)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:519 (test_path_from_to_prefers_shorter_distance_over_fewer_hops)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:555 (test_path_from_to_shortcuts_redundant_waypoints)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:216 (box_row)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:300 (test_a_graph_with_no_connected_pair_has_nothing_to_plan_between)` (+1 more)

##### `GraphOfBoundingBoxes.calculate_connectivity.<locals>._overlap`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L166-L167`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L166-L167) (2 LOC)

```python
def _overlap(a_min, a_max, b_min, b_max) -> bool
```

**Explanation:** Local predicate inside `calculate_connectivity` that checks whether two axis-aligned boxes `[a_min, a_max]` and `[b_min, b_max]` genuinely intersect or touch along every axis via `np.all(a_min <= b_max) and np.all(b_min <= a_max)`.

**Parameters:**
- `a_min`
- `a_max`
- `b_min`
- `b_max`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `bool`, `np.all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `calculate_connectivity` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphOfBoundingBoxes.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L217-L221`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L217-L221) (5 LOC)

```python
def draw(self)
```

**Explanation:** Renders the underlying `rustworkx` connectivity graph using `rustworkx.visualization.mpl_draw(self.graph)` and displays it with `plt.show()`.

**Implementation Details:**
- Key calls: `plt.show`, `rustworkx.visualization.mpl_draw`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

#### `GraphOfBoundingBoxes.plot_free_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L223-L229`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L223-L229) (7 LOC)

```python
def plot_free_space(self) -> list[go.BaseTraceType]
```

**Explanation:** Plot the free space of the environment in blue.

**Returns:** `list[go.BaseTraceType]` — A list of traces that can be put into a plotly figure.

**Implementation Details:**
- Key calls: `EventPlotter(event=self.free_space_event).plot`, `EventPlotter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:234 (GraphOfBoundingBoxes.plot_and_show_free_space)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:141 (test_plot)`

#### `GraphOfBoundingBoxes.plot_and_show_free_space`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L231-L234`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L231-L234) (4 LOC)

```python
def plot_and_show_free_space(self) -> None
```

**Explanation:** Builds a Plotly `go.Figure` from `self.plot_free_space()` and opens it interactively via `.show()`. Currently unreferenced in production code.

**Returns:** `None`

**Implementation Details:**
- Key calls: `go.Figure(self.plot_free_space()).show`, `go.Figure`, `self.plot_free_space`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphOfBoundingBoxes.plot_occupied_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L236-L246`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L236-L246) (11 LOC)

```python
def plot_occupied_space(self) -> list[go.BaseTraceType]
```

**Explanation:** Plot the occupied space of the environment in red.

**Returns:** `list[go.BaseTraceType]` — A list of traces that can be put into a plotly figure.

**Implementation Details:**
- Key calls: `EventPlotter(event=occupied_space).plot`, `EventPlotter`, `Event.from_simple_sets`, `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:251 (GraphOfBoundingBoxes.plot_and_show_occupied_space)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:145 (test_plot)`

#### `GraphOfBoundingBoxes.plot_and_show_occupied_space`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L248-L251`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L248-L251) (4 LOC)

```python
def plot_and_show_occupied_space(self) -> None
```

**Explanation:** Builds a Plotly `go.Figure` from `self.plot_occupied_space()` and opens it interactively via `.show()`. Currently unreferenced in production code.

**Returns:** `None`

**Implementation Details:**
- Key calls: `go.Figure(self.plot_occupied_space()).show`, `go.Figure`, `self.plot_occupied_space`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphOfBoundingBoxes._node_of_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L253-L262`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L253-L262) (10 LOC)

```python
def _node_of_point(self, point: PointT) -> BoxT | None
```

**Explanation:** Find the node that contains a point, without checking the search space.

**Parameters:**
- `point`: `PointT`

**Returns:** `BoxT | None` — The node that contains the point or None if no node contains the point.

**Implementation Details:**
- Key calls: `self.graph.nodes`, `node.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:277 (GraphOfBoundingBoxes.node_of_point)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:289 (GraphOfBoundingBoxes.is_free)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:959 (test_the_unchecked_lookup_answers_with_nothing_for_an_occupied_point)`

#### `GraphOfBoundingBoxes.node_of_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L264-L280`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L264-L280) (17 LOC)

```python
def node_of_point(self, point: PointT) -> BoxT
```

**Explanation:** Locates the free-space bounding-box node containing `point` (accepted in any reference frame). Raises `PointOutsideSearchSpaceError` if `point` lies outside `self.search_space`, or `PointOccupiedError` if `point` is inside the search space but not contained in any free-space node.

**Contract (Docstring):** Find the free-space node that contains a point.

**Parameters:**
- `point`: `PointT` — The point to locate, in any reference frame.

**Returns:** `BoxT` — The node that contains the point.

**Implementation Details:**
- Key calls: `PointOccupiedError`, `self._node_of_point`, `self.search_space.contains`, `PointOutsideSearchSpaceError`, `self.search_space.bounding_box`
- Raises: `PointOccupiedError` (If the point lies within that region but in none of its free-space nodes.); `PointOutsideSearchSpaceError` (If the point lies beyond the region this graph was built over, so whether it is free was never determined.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/sage_10k/sage10k_actions.py:64 (Sage10kOpenDoor.create_steps)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:344 (GraphOfBoundingBoxes.path_from_to)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:345 (GraphOfBoundingBoxes.path_from_to)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:919 (test_node_of_point_answers_with_the_free_box_a_point_falls_into)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:932 (test_node_of_point_rejects_a_point_no_free_box_covers)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:945 (test_node_of_point_rejects_a_point_outside_the_search_space)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1117 (test_free_space_from_world_keeps_the_given_height_clearance_off_obstacles)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1118 (test_free_space_from_world_keeps_the_given_height_clearance_off_obstacles)`

#### `GraphOfBoundingBoxes.is_free`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L282-L290`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L282-L290) (9 LOC)

```python
def is_free(self, *, point: PointT) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `point`: `PointT` — The point to check, in any reference frame.

**Returns:** `bool` — Whether the point lies in one of this graph's free-space nodes; a point beyond the region this graph was built over is not.

**Implementation Details:**
- Key calls: `self.search_space.contains`, `self._node_of_point`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (9 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:226 (test_a_body_left_out_of_the_obstacles_leaves_its_space_free)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:227 (test_a_body_left_out_of_the_obstacles_leaves_its_space_free)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:655 (test_a_robot_navigates_only_where_its_base_keeps_its_margin_from_obstacles)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:658 (test_a_robot_navigates_only_where_its_base_keeps_its_margin_from_obstacles)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:971 (test_a_point_in_a_free_box_is_free)` (+4 more)

#### `GraphOfBoundingBoxes.nearest_free_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L292-L312`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L292-L312) (21 LOC)

```python
def nearest_free_point(self, *, point: PointT) -> PointT
```

**Explanation:** Finds the closest point in the union of free-space boxes to `point`, returning a point of the same type expressed in `self.search_space.reference_frame`. Transforms `point`, clamps its coordinates to every node's `CoordinateBounds` via `np.clip`, selects the clamped point with minimum Euclidean distance, and raises `NoFreeSpaceError` if the graph has no nodes.

**Parameters:**
- `point`: `PointT` — The point to start from, in any reference frame.

**Returns:** `PointT` — The point of this graph's free space nearest `point`, in the search space's reference frame: `point` itself where it is free.

**Implementation Details:**
- Key calls: `type(point)`, `type`, `min`, `np.clip`, `node.to_array_bounds`, `self.graph.nodes`, `np.linalg.norm`, `self.world.transform(point, reference_frame).to_np`, `self.world.transform`, `self.graph.num_nodes` (+1 more)
- Raises: `NoFreeSpaceError` (If this graph holds no free space.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:283 (PathPlanningNavigateAction._waypoints)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1075 (place_robot_inside_an_obstacle_margin)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1021 (test_the_nearest_free_point_of_a_free_point_is_the_point_itself)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1036 (test_the_nearest_free_point_of_an_occupied_point_is_free_and_nearer_than_others)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:1064 (test_a_graph_without_free_space_has_no_nearest_free_point)`

#### `GraphOfBoundingBoxes.path_from_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L314-L372`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L314-L372) (59 LOC)

```python
def path_from_to(self, start: PointT, goal: PointT) -> list[PointT] | None
```

**Explanation:** Computes a collision-free waypoint path from `start` to `goal` (expressed in any frame) by transforming both into `self.search_space.reference_frame`, locating their containing nodes via `node_of_point`, and running single-source `rx.dijkstra_shortest_paths` weighted by center-to-center `adjacency.distance`. Extracts the centers of edge intersection boxes as intermediate waypoints and post-processes them with `_shortcut_waypoints` (returning `None` if disconnected, or `[start, goal]` if both lie in the same box).

**Contract (Docstring):** Calculate a connected path from a start point to a goal point.

> **Note:**
    Uses a single-source Dijkstra search, weighted by the Euclidean distance
    between adjacent boxes' centers, rather than enumerating all shortest paths
    and picking the first one. Free-space decompositions with thousands of
    nodes routinely have an exponential number of equally-short (by hop count)
    paths, which makes enumerating all of them intractable; finding the one
    that minimizes travelled distance is not.

> **Note:**
    The resulting waypoints are shortcut afterwards: any waypoint that a
    straight line can bypass without leaving free space is dropped. See
    `_shortcut_waypoints`.

**Parameters:**
- `start`: `PointT` — The start point, in any reference frame.
- `goal`: `PointT` — The goal point, in any reference frame.

**Returns:** `list[PointT] | None` — The path as a sequence of points to navigate to, in the search space's reference frame, or None if no path exists.

**Implementation Details:**
- Key calls: `self._shortcut_waypoints`, `waypoints.append`, `zip`, `self.graph.get_edge_data`, `rx.dijkstra_shortest_paths`, `self.node_of_point`, `self.world.transform`
- Raises: `PointOccupiedError` (If either point lies within that region but in none of its free-space nodes.); `PointOutsideSearchSpaceError` (If either point lies beyond the region this graph was built over.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 16)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets.path_from_to`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:282 (PathPlanningNavigateAction._waypoints)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:128 (test_reachability)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:180 (test_from_world)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:188 (test_from_world)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:393 (test_navigation_map_path_returns_point2_waypoints)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:467 (test_from_world_with_rotated_box)` (+11 more)

#### `GraphOfBoundingBoxes._shortcut_waypoints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L374-L402`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L374-L402) (29 LOC)

```python
def _shortcut_waypoints(self, waypoints: list[PointT]) -> list[PointT]
```

**Explanation:** Performs linear-time greedy string-pulling on `waypoints`: starting from `anchor_index = 0`, it advances `index` forward until `_segment_is_collision_free` fails, commits `waypoints[index - 1]` as the new anchor, and finally appends `waypoints[-1]`. Drops redundant intermediate waypoints that a straight line through free space can bypass.

**Contract (Docstring):** Drop waypoints that a straight line can bypass without leaving free space.

Greedily extends the current anchor waypoint forward as far as a straight line
to it stays collision-free, then commits the farthest waypoint still visible
from it and continues from there (classic "string pulling"). Each waypoint is
tested against the current anchor at most once, so this is linear in the number
of waypoints rather than quadratic.

**Parameters:**
- `waypoints`: `list[PointT]` — The waypoints of a path, in the search space's reference frame.

**Returns:** `list[PointT]` — The shortcut waypoints.

**Implementation Details:**
- Key calls: `result.append`, `range`, `len`, `self._segment_is_collision_free`, `node.to_array_bounds`, `self.graph.nodes`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:372 (GraphOfBoundingBoxes.path_from_to)`

#### `GraphOfBoundingBoxes._segment_is_collision_free`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L404-L429`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L404-L429) (26 LOC)

```python
def _segment_is_collision_free(self, start: PointT, end: PointT, node_bounds: list[CoordinateBounds]) -> bool
```

**Explanation:** Checks whether the straight-line segment from `start` to `end` remains completely inside the union of free-space boxes in `node_bounds`. Clips the segment against each box with `bounds.clip_segment`, unions the resulting `t`-parameter intervals via `Interval.from_simple_sets(...).make_disjoint()`, and returns `True` iff `closed(0.0, 1.0) - covered` is empty.

**Contract (Docstring):** Check whether a straight-line segment stays entirely within free space.

**Parameters:**
- `start`: `PointT` — The segment's start point, in the search space's reference frame.
- `end`: `PointT` — The segment's end point, in the search space's reference frame.
- `node_bounds`: `list[CoordinateBounds]` — The graph's nodes' bounds, in the same order `_shortcut_waypoints` collected them.

**Returns:** `bool` — True if the segment never leaves the union of the graph's bounding-box nodes.

**Implementation Details:**
- Key calls: `(closed(0.0, 1.0) - covered).is_empty`, `closed`, `Interval.from_simple_sets(*covered_intervals).make_disjoint`, `Interval.from_simple_sets`, `bounds.clip_segment`, `np.asarray`, `end.to_np`, `start.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:396 (GraphOfBoundingBoxes._shortcut_waypoints)`

#### `GraphOfBoundingBoxes.free_space_event`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L432-L435`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L432-L435) (4 LOC)

```python
@property
def free_space_event(self) -> Event
```

**Explanation:** Property that returns the union of all free-space node `simple_event`s as a single `random_events` `Event`.

**Returns:** `Event`

**Implementation Details:**
- Key calls: `Event.from_simple_sets`, `self.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:229 (GraphOfBoundingBoxes.plot_free_space)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:471 (GraphOfBoundingBoxes.constrain_to_free_space)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:449 (NavigationScene.__post_init__)`

#### `GraphOfBoundingBoxes.constrain_to_free_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L437-L491`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L437-L491) (55 LOC)

```python
def constrain_to_free_space(self, variable: MappedVariable) -> ConditionType
```

**Explanation:** Adds an Entity Query Language (EQL) `where` constraint restricting `variable` (such as a `Pose2D` or `Point3` query attribute) to lie within `self.free_space_event`. Reroots `variable` onto its query's `selected_variable` if needed, extracts each spatial coordinate's `number_like_field()`, builds an `OR` over per-box `AND` interval conditions, attaches it to `chain_root.where(condition)`, and returns the constructed condition.

**Contract (Docstring):** Add a where condition to `variable`'s query, restricting it to lie within this
graph's free space.

The free space is a union of boxes, so the condition is an `OR` over one
`AND` per box, each conjoining a lower and an upper bound per coordinate.
Which coordinates that is -- x, y for a planar graph; x, y, z for a
volumetric one -- follows from `free_space_event` alone, so this one
implementation serves every `GraphOfBoundingBoxes` subclass.

`variable` is rerooted onto its query's own `selected_variable` before
its fields are read: a query's own type does not resolve (what it selects
lives on `selected_variable` instead), and a condition built directly
against the selection is exactly what evaluates correctly per query result
without needing the query's own rerooting machinery to intervene.

**Parameters:**
- `variable`: `MappedVariable` — The eql variable to constrain, e.g. a Pose2D- or Point3-typed attribute of a query, or the query itself.

**Returns:** `ConditionType` — The condition that was added.

**Implementation Details:**
- Key calls: `chain_root.where`, `or_`, `and_`, `self._axis_condition`, `getattr(variable, spatial_variable.name).number_like_field`, `getattr`, `isinstance`, `variable._reroot_on_`, `GraphOfBoundingBoxes._selected_variable_of`
- Raises: `NotNumberLikeFieldError` (If `variable` has no number-like field for one of this graph's spatial coordinates.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/sage_10k/sage10k_actions.py:91 (Sage10kOpenDoor.create_steps)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:258 (test_constrain_to_free_space_requires_floatlike_fields)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:289 (test_constrain_to_free_space_adds_a_where_condition)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:324 (test_constrain_to_free_space_rejects_a_query_selecting_multiple_variables)`

#### `GraphOfBoundingBoxes._axis_condition`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L494-L528`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L494-L528) (35 LOC)

```python
@staticmethod
def _axis_condition(field: MappedVariable, intervals: Sequence[SimpleInterval]) -> ConditionType
```

**Explanation:** Builds an EQL disjunction (`or_`) over `intervals` for a single spatial coordinate `field`, where each interval contributes an `and_` conjunction enforcing its lower (`>=` if `Bound.CLOSED` else `>`) and upper (`<=` if `Bound.CLOSED` else `<`) bounds. Called by `constrain_to_free_space` for each coordinate axis.

**Contract (Docstring):** Build the condition constraining one coordinate to a union of intervals.

Mirrors the event's own OR-of-AND structure for that coordinate directly,
rather than joining it with every other coordinate's intervals first: a
query condition does not need each axis combination spelled out as its own
convex clause the way a `GraphOfBoundingBoxes` node does -- that
flattening exists only to keep the graph's own nodes convex, and belongs on
`semantic_digital_twin.world_description.geometry.AxisAlignedBox.from_simple_event`,
not here.

**Parameters:**
- `field`: `MappedVariable` — The query field this coordinate constrains.
- `intervals`: `Sequence[SimpleInterval]` — The simple intervals the field must lie within one of.

**Returns:** `ConditionType` — An OR of one AND(lower bound, upper bound) condition per interval.

**Implementation Details:**
- Key calls: `or_`, `and_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:482 (GraphOfBoundingBoxes.constrain_to_free_space)`

#### `GraphOfBoundingBoxes._selected_variable_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L531-L546`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L531-L546) (16 LOC)

```python
@staticmethod
def _selected_variable_of(root) -> CanBehaveLikeAVariable | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `root` — The chain root of an eql variable.

**Returns:** `CanBehaveLikeAVariable | None` — The single variable `root` selects, or None if `root` is not a query at all (e.g. a bare `krrood.entity_query_language.core.variable.Variable`).

**Implementation Details:**
- Key calls: `AmbiguousSelectedVariableError`, `len`, `isinstance`
- Raises: `AmbiguousSelectedVariableError` (If `root` is a query selecting more than one variable -- an `Entity` picking the first would silently constrain the wrong one, and a `SetOf` has no single variable to constrain at all.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:463 (GraphOfBoundingBoxes.constrain_to_free_space)`

### Class `VolumetricGraphOfBoundingBoxes`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L550-L724`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L550-L724) | **Bases:** `GraphOfBoundingBoxes[VolumetricBoundingBox, Point3]` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 23 test

A graph of convex sets whose nodes are axis-aligned bounding boxes, partitioning
free space in all three dimensions.

#### `VolumetricGraphOfBoundingBoxes._default_search_space`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L558-L580`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L558-L580) (23 LOC)

```python
def _default_search_space(self) -> BoundingBoxCollection[VolumetricBoundingBox, Point3]
```

**Explanation:** Implementation defined in source.

**Returns:** `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — A search space spanning the entire three-dimensional space around `self.world.root`.

**Implementation Details:**
- Key calls: `BoundingBoxCollection`, `VolumetricBoundingBox`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets._default_search_space) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes._default_search_space`, `semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets._default_search_space`

#### `VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L583-L611`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L583-L611) (29 LOC)

```python
@classmethod
def free_space_from_bounding_boxes(cls, bounding_boxes: BoundingBoxCollection[VolumetricBoundingBox, Point3], search_space_event: Event) -> Event
```

**Explanation:** Computes 3D free space inside `search_space_event` by iteratively intersecting each obstacle box in `bounding_boxes` with `search_space_event` and calling `free_space.subtract_disjoint(other=obstacle_in_search)`, breaking early if `free_space` becomes empty. Maintains disjointness by construction without materializing the full obstacle union or taking an unbounded R^3 complement.

**Contract (Docstring):** Compute the free space by subtracting each obstacle bounding box from the search
space incrementally (subtract_disjoint), avoiding complement in the full ambient
space and the costly union-then-complement pipeline.

This is 40-50× faster than computing the obstacles' union directly and
complementing it, because:
- The subtraction stays bounded inside search_space_event at every step.
- No make_disjoint() calls are needed (disjointness is maintained by construction).
- The intermediate obstacle union is never materialised.

**Parameters:**
- `bounding_boxes`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The obstacle bounding boxes to subtract.
- `search_space_event`: `Event` — The search space; the result is always a subset of this.

**Returns:** `Event` — The free space as a disjoint Event.

**Implementation Details:**
- Key calls: `bounding_box.simple_event.as_composite_set`, `obstacle_in_search.is_empty`, `free_space.subtract_disjoint`, `free_space.is_empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:661 (VolumetricGraphOfBoundingBoxes.free_space_from_semantic_annotation)`

#### `VolumetricGraphOfBoundingBoxes.free_space_from_semantic_annotation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L614-L685`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L614-L685) (72 LOC)

```python
@classmethod
def free_space_from_semantic_annotation(cls, *, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3], semantic_obstacle_annotation: SemanticEnvironmentAnnotation, semantic_wall_annotation: Wall | None=None, tolerance=0.001, bloat_obstacles: float=0.0, bloat_walls: float=0.0, obstacle_height_clearance: float=0.01, excluded_bodies: Iterable[Body]=()) -> Self
```

**Explanation:** Builds a 3D `VolumetricGraphOfBoundingBoxes` over `search_space` from obstacles extracted via `semantic_obstacle_annotation.build_bloated_obstacle_collection` (with optional `semantic_wall_annotation`, obstacle/wall bloating, `obstacle_height_clearance`, and `excluded_bodies`). Subtracts obstacles with `free_space_from_bounding_boxes`, converts the resulting disjoint `Event` into `VolumetricBoundingBox` nodes, and computes adjacency edges via `calculate_connectivity(tolerance)`.

**Contract (Docstring):** Create a connectivity graph from the free space in the belief state of the
robot.

**Parameters:**
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The search space for the connectivity graph.
- `semantic_obstacle_annotation`: `SemanticEnvironmentAnnotation` — The semantic annotation containing the obstacles.
- `semantic_wall_annotation`: `Wall | None` = `None` — An optional wall annotation to be considered as an obstacle.
- `tolerance` = `0.001` — The tolerance for the intersection when calculating the connectivity.
- `bloat_obstacles`: `float` = `0.0` — The amount to bloat the obstacles in x and y.
- `bloat_walls`: `float` = `0.0` — The amount to bloat the walls.
- `obstacle_height_clearance`: `float` = `0.01` — The amount to bloat every obstacle and wall upwards and downwards.
- `excluded_bodies`: `Iterable[Body]` = `()` — Bodies that are no obstacles, such as an object to be reached into.

**Returns:** `Self` — The connectivity graph. If no obstacles are found, an empty graph is returned.

**Implementation Details:**
- Key calls: `logger.info`, `time.time_ns`, `result.calculate_connectivity`, `result.add_node`, `BoundingBoxCollection.from_event`, `cls.box_type`, `cls`, `cls.free_space_from_bounding_boxes`, `semantic_obstacle_annotation.build_bloated_obstacle_collection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:717 (VolumetricGraphOfBoundingBoxes.free_space_from_world)`

#### `VolumetricGraphOfBoundingBoxes.free_space_from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L688-L724`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L688-L724) (37 LOC)

```python
@classmethod
def free_space_from_world(cls, *, world: World, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3], tolerance=0.001, bloat_obstacles: float=0.0, obstacle_height_clearance: float=0.01, excluded_bodies: Iterable[Body]=()) -> Self
```

**Explanation:** Convenience factory classmethod that wraps `world.root` in a `SemanticEnvironmentAnnotation` and delegates to `free_space_from_semantic_annotation` to build a 3D free-space connectivity graph over `search_space`.

**Contract (Docstring):** Create a connectivity graph from the free space in the belief state of the
robot.

**Parameters:**
- `world`: `World` — The belief state.
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The search space for the connectivity graph.
- `tolerance` = `0.001` — The tolerance for the intersection when calculating the connectivity.
- `bloat_obstacles`: `float` = `0.0` — The amount to bloat the obstacles.
- `obstacle_height_clearance`: `float` = `0.01` — The amount to bloat every obstacle upwards and downwards.
- `excluded_bodies`: `Iterable[Body]` = `()` — Bodies that are no obstacles, such as an object to be reached into.

**Returns:** `Self` — The connectivity graph.

**Implementation Details:**
- Key calls: `cls.free_space_from_semantic_annotation`, `SemanticEnvironmentAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 11)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:426 (GraphOfConvexSetsFreespaceBenchmark.run._construct_box_graph_from_loaded_world)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:170 (test_from_world)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:219 (test_a_body_left_out_of_the_obstacles_leaves_its_space_free)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:222 (test_a_body_left_out_of_the_obstacles_leaves_its_space_free)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:251 (test_constrain_to_free_space_requires_floatlike_fields)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:283 (test_constrain_to_free_space_adds_a_where_condition)` (+6 more)

### Class `PlanarGraphOfBoundingBoxes`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L728-L958`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L728-L958) | **Bases:** `GraphOfBoundingBoxes[PlanarBoundingBox, Point2]` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 12 test

A graph of convex sets whose nodes are axis-aligned bounding boxes, partitioning
free space on a single navigable plane.

Built for base navigation: the z-axis never enters the decomposition, so a query
only has to answer whether an x,y footprint is free -- and an obstacle blocks a
footprint at every height, since the robot has to fit through the entire column of
space above it, not just its floor-level silhouette.

#### `PlanarGraphOfBoundingBoxes._default_search_space`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L739-L757`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L739-L757) (19 LOC)

```python
def _default_search_space(self) -> BoundingBoxCollection[PlanarBoundingBox, Point2]
```

**Explanation:** Implementation defined in source.

**Returns:** `BoundingBoxCollection[PlanarBoundingBox, Point2]` — A search space spanning the entire two-dimensional plane around `self.world.root`.

**Implementation Details:**
- Key calls: `BoundingBoxCollection`, `PlanarBoundingBox`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets._default_search_space) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes._default_search_space`, `semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets._default_search_space`

#### `PlanarGraphOfBoundingBoxes.free_space_from_bounding_boxes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L760-L800`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L760-L800) (41 LOC)

```python
@classmethod
def free_space_from_bounding_boxes(cls, bounding_boxes: BoundingBoxCollection[VolumetricBoundingBox, Point3], search_space_event: Event) -> Event
```

**Explanation:** Computes 2D navigable floor-plan free space by first marginalizing `search_space_event` onto `SpatialVariables.xy`, then iterating over 3D obstacle `bounding_boxes`: each obstacle is intersected with the full 3D `search_space_event` (filtering out obstacles outside the robot's height envelope such as the floor or ceiling), marginalized onto `(x, y)`, and incrementally subtracted via `subtract_disjoint`.

**Contract (Docstring):** Compute the floor-plan free space by subtracting each obstacle's floor
footprint from the search space's floor footprint incrementally
(subtract_disjoint), the same way `VolumetricGraphOfBoundingBoxes.free_space_from_bounding_boxes`
does in three dimensions: an obstacle blocks a footprint at every height
within the search space, since the robot has to fit through the entire column
of space above it, not just its floor-level silhouette -- but an obstacle
outside the search space's own height range (e.g. the floor itself, sitting
below where the robot's navigable space begins) does not block anything.

Intersecting each obstacle with the full, three-dimensional search space
before marginalizing onto x,y is what makes the height range matter: doing it
the other way around -- marginalizing the obstacle first -- would drop its
z-extent before ever comparing it to the search space's, so no obstacle could
ever be excluded by height.

**Parameters:**
- `bounding_boxes`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The obstacle bounding boxes to subtract.
- `search_space_event`: `Event` — The three-dimensional search space; the result is always a subset of its floor footprint.

**Returns:** `Event` — The floor-plan free space as a disjoint, two-dimensional Event.

**Implementation Details:**
- Key calls: `bounding_box.simple_event.as_composite_set`, `obstacle_in_search_space.is_empty`, `obstacle_in_search_space.marginal`, `obstacle_in_search.is_empty`, `free_space.subtract_disjoint`, `free_space.is_empty`, `search_space_event.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:860 (PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation)`

#### `PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L803-L872`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L803-L872) (70 LOC)

```python
@classmethod
def free_space_from_semantic_annotation(cls, *, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3], semantic_obstacle_annotation: SemanticEnvironmentAnnotation, semantic_wall_annotation: Wall | None=None, tolerance=0.001, bloat_obstacles: float=0.0, bloat_walls: float=0.0, obstacle_height_clearance: float=0.01, excluded_bodies: Iterable[Body]=()) -> Self
```

**Explanation:** Builds a 2D `PlanarGraphOfBoundingBoxes` over the x-y footprint of a 3D `search_space` using bloated obstacles from `semantic_obstacle_annotation.build_bloated_obstacle_collection`. If no obstacles exist, returns an empty graph over `floor_search_space`; otherwise computes planar free space via `free_space_from_bounding_boxes`, adds each resulting `PlanarBoundingBox` as a node, and links adjacent boxes via `calculate_connectivity(tolerance)`.

**Contract (Docstring):** Create a GCS of the floor plane from the free space in the belief state of the
robot, for navigation: a robot cannot change its height on it, and has to fit
through the whole height of the search space, not only past the obstacles on the
floor.

**Parameters:**
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The three-dimensional search space for the connectivity graph -- its height range bounds which obstacles count as blocking, since the robot has to fit through the entire space, not just the floor-level obstacles. The graph's own `search_space` is this volume's floor footprint.
- `semantic_obstacle_annotation`: `SemanticEnvironmentAnnotation` — The semantic annotation containing the obstacles.
- `semantic_wall_annotation`: `Wall | None` = `None` — An optional wall annotation to be considered as an obstacle.
- `tolerance` = `0.001` — The tolerance for the intersection when calculating the connectivity.
- `bloat_obstacles`: `float` = `0.0` — The amount to bloat the obstacles.
- `bloat_walls`: `float` = `0.0` — The amount to bloat the walls.
- `obstacle_height_clearance`: `float` = `0.01` — The amount every obstacle bounding box gets expanded by in z, regardless of `bloat_obstacles`/`bloat_walls`.
- `excluded_bodies`: `Iterable[Body]` = `()` — Bodies that are no obstacles, such as an object to be reached into.

**Returns:** `Self` — The connectivity graph. If no obstacles are found, an empty graph is returned.

**Implementation Details:**
- Key calls: `result.calculate_connectivity`, `result.add_node`, `BoundingBoxCollection.from_event`, `cls.box_type`, `cls`, `cls.free_space_from_bounding_boxes`, `semantic_obstacle_annotation.build_bloated_obstacle_collection`, `search_space.event.marginal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1175 (HasSupportingSurface.planar_free_space)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:906 (PlanarGraphOfBoundingBoxes.navigation_map_from_world)`

#### `PlanarGraphOfBoundingBoxes.navigation_map_from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L875-L911`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L875-L911) (37 LOC)

```python
@classmethod
def navigation_map_from_world(cls, world: World, tolerance=0.001, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3] | None=None, bloat_obstacles: float=0.0) -> Self
```

**Explanation:** Convenience factory classmethod that wraps `world.root` in a `SemanticEnvironmentAnnotation` and calls `free_space_from_semantic_annotation` to build a 2D planar navigation map over `search_space` with optional `bloat_obstacles` and `tolerance`.

**Contract (Docstring):** Create a GCS from the free space in the belief state of the robot for
navigation. The resulting GCS describes the paths for navigation, meaning that
changing the z-axis position is not possible. Furthermore, it is taken into
account that the robot has to fit through the entire space and not just through
the floor level obstacles.

**Parameters:**
- `world`: `World` — The belief state.
- `tolerance` = `0.001` — The tolerance for the intersection when calculating the connectivity.
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3] | None` = `None` — The three-dimensional search space for the connectivity graph -- three-dimensional, not planar, because its height range bounds which obstacles count as blocking: the robot has to fit through the entire space, not just the floor-level obstacles. The graph's own `GraphOfConvexSets.search_space` is this volume's floor footprint.
- `bloat_obstacles`: `float` = `0.0` — The amount to bloat the obstacles.

**Returns:** `Self` — The connectivity graph.

**Implementation Details:**
- Key calls: `cls.free_space_from_semantic_annotation`, `SemanticEnvironmentAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:954 (PlanarGraphOfBoundingBoxes.navigation_map_at_target)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:347 (test_navigation_map_from_world)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:387 (test_navigation_map_path_returns_point2_waypoints)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:843 (_navigation_map_around_the_table)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:164 (room_scene_of)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:450 (test_navigation_scene_derives_a_planar_obstacle_collection_for_a_planar_graph)`

#### `PlanarGraphOfBoundingBoxes.navigation_map_at_target`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:L914-L958`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py#L914-L958) (45 LOC)

```python
@classmethod
def navigation_map_at_target(cls, target: Body, search_range_x: float=2.0, search_range_y: float=2.0, max_height: float=2.0, bloat_obstacles: float=0.02) -> Self
```

**Explanation:** Builds a local 2D navigation map centered on `target` (`Body`) by constructing a 3D `VolumetricBoundingBox` search space spanning `[-search_range_x/2, search_range_x/2] x [-search_range_y/2, search_range_y/2]` horizontally and from the floor (`-target.global_pose.z`) up to `max_height - target.global_pose.z` vertically, then delegating to `navigation_map_from_world`.

**Contract (Docstring):** Create a navigation map around a target.

The navigation map is a graph of convex sets representing the navigable space
around the target. The search space is constructed as a box around the target
with the specified search ranges in the x and y directions.

**Parameters:**
- `target`: `Body` — The target around which the navigation map is created.
- `search_range_x`: `float` = `2.0` — The search range in the x-direction.
- `search_range_y`: `float` = `2.0` — The search range in the y-direction.
- `max_height`: `float` = `2.0` — The maximum height of the navigation map from the floor.
- `bloat_obstacles`: `float` = `0.02` — The amount to bloat obstacles in the navigation map.

**Returns:** `Self` — The navigation map.

**Implementation Details:**
- Key calls: `cls.navigation_map_from_world`, `BoundingBoxCollection.from_simple_event`, `SimpleEvent.from_data`, `closed`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/sage_10k/sage10k_actions.py:45 (Sage10kOpenDoor.create_steps)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_spawn_region.py:60 (test_spawn_as_region)`
