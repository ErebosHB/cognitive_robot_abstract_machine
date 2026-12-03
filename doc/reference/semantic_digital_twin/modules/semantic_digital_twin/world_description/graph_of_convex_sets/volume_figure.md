[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py) (637 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 14 classes, 1 top-level functions, 29 total functions/methods (29 active, 0 test-only, 0 unreferenced)

## Overview

Renders interactive 3D Plotly volume figures (`GraphOfConvexSetsVolumeFigure` and 3D trace layers) showing volumetric GCS obstacles, free-space boxes, adjacency edges, and paths across synchronized subplot cameras.

> **Module docstring:** Renders the three-panel Graph of Convex Sets figure as a volume rather than a floor
plan.

The panels answer the same three questions as the two-dimensional figure -- what the
planner is given, what it builds, what it returns -- but over a
`semantic_digital_twin.world_description.graph_of_convex_sets.plotting.VolumetricDecomposition`,
so free space is partitioned in all three dimensions and a path may change height to
pass over what it cannot pass beside.

Drawn with plotly, which the graph of convex sets already uses for its own
three-dimensional plots. Every run writes an interactive page next to the static image,
since a single camera angle hides whatever it projects behind something else.

## Contents

- **Top-Level Functions:** [`polyline_trace`](#polyline_trace)
- **Classes:** [`VolumeLayer`](#class-volumelayer) (1 methods), [`SearchSpaceVolumeLayer`](#class-searchspacevolumelayer) (1 methods), [`ObstacleEmphasis`](#class-obstacleemphasis) (0 methods), [`ObstacleVolumeLayer`](#class-obstaclevolumelayer) (1 methods), [`ConvexSetVolumeLayer`](#class-convexsetvolumelayer) (1 methods), [`AdjacencyVolumeLayer`](#class-adjacencyvolumelayer) (1 methods), [`PathVolumeLayer`](#class-pathvolumelayer) (1 methods), [`EndpointsVolumeLayer`](#class-endpointsvolumelayer) (2 methods), [`VolumePanel`](#class-volumepanel) (4 methods), [`EnvironmentVolumePanel`](#class-environmentvolumepanel) (3 methods), [`ConvexSetsVolumePanel`](#class-convexsetsvolumepanel) (3 methods), [`OptimalPathVolumePanel`](#class-optimalpathvolumepanel) (3 methods), [`SceneCamera`](#class-scenecamera) (1 methods), [`GraphOfConvexSetsVolumeFigure`](#class-graphofconvexsetsvolumefigure) (6 methods)

## Top-Level Functions

### `polyline_trace`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L43-L66`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L43-L66) (24 LOC)

```python
def polyline_trace(polylines: Sequence[npt.NDArray[np.float64]], color: str, width: float, name: str) -> go.Scatter3d
```

**Explanation:** Join separate polylines into a single trace, separated by gaps.

**Parameters:**
- `polylines`: `Sequence[npt.NDArray[np.float64]]` — The polylines, each an array of x-y-z rows.
- `color`: `str` — The color of the lines.
- `width`: `float` — The width of the lines in pixels.
- `name`: `str` — The name the trace carries into the legend.

**Returns:** `go.Scatter3d` — The trace.

**Implementation Details:**
- Key calls: `go.Scatter3d`, `dict`, `np.vstack`, `np.full`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:201 (AdjacencyVolumeLayer.traces)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:217 (test_separate_polylines_are_not_joined_to_each_other)`

## Classes

### Class `VolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L73-L88`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L73-L88) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 10 prod, 0 test

One kind of geometry a panel draws, so that panels differ in what they compose
rather than in how any one entity is drawn.

#### `VolumeLayer.traces`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L80-L88`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L80-L88) (9 LOC)

```python
@abstractmethod
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.SearchSpaceVolumeLayer.traces`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.ObstacleVolumeLayer.traces`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.ConvexSetVolumeLayer.traces`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.AdjacencyVolumeLayer.traces`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.PathVolumeLayer.traces`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.EndpointsVolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `SearchSpaceVolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L92-L109`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L92-L109) | **Bases:** `VolumeLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the volume the graph of convex sets was built in, as a wireframe so that
everything inside it stays visible.

#### `SearchSpaceVolumeLayer.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L98-L109`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L98-L109) (12 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Key calls: `plotter.plot_3d_wireframe`, `EventPlotter`, `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `ObstacleEmphasis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L112-L123`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L112-L123) | **Bases:** `float`, `enum.Enum` | **Class references:** 2 prod, 3 test

Whether the obstacles are the subject of a panel or the context something else is
read against. Its value is how opaque the obstacles are at that emphasis.

Neither is opaque: a room is seen from outside, so solid walls would hide every
thing the figure is about. Both steps let what is behind them show through, and the
wireframe edges are what keep the geometry readable.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObstacleVolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L127-L149`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L127-L149) | **Bases:** `VolumeLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 2 test

Draws the environment's collision geometry as boxes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `emphasis` | `ObstacleEmphasis` | `ObstacleEmphasis.SUBJECT` | Whether the obstacles are the panel's subject or the context its subject sits in. |

#### `ObstacleVolumeLayer.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L137-L149`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L137-L149) (13 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Key calls: `plotter.plot_3d_mesh`, `plotter.plot_3d_wireframe`, `EventPlotter`, `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `ConvexSetVolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L153-L177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L153-L177) | **Bases:** `VolumeLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the convex sets partitioning free space, translucent enough to see the sets
behind them and wireframed so the partition itself is legible.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fill_opacity` | `float` | `0.08` | How opaque a convex set's fill is; low enough that a stack of them does not turn into a solid block. |

#### `ConvexSetVolumeLayer.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L165-L177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L165-L177) (13 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Key calls: `plotter.plot_3d_mesh`, `plotter.plot_3d_wireframe`, `EventPlotter`, `Event.from_simple_sets`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `AdjacencyVolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L181-L217`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L181-L217) | **Bases:** `VolumeLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the graph over the convex sets: a node at every set's center and an edge
through the portal every pair of adjacent sets shares.

#### `AdjacencyVolumeLayer.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L187-L217`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L187-L217) (31 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Builds 3D Plotly traces for the volumetric GCS adjacency graph: a `polyline_trace` connecting adjacent box centers across `scene.adjacencies` and a `go.Scatter3d` marker trace at each convex set's 3D center.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Key calls: `polyline_trace`, `go.Scatter3d`, `dict`, `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `PathVolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L221-L242`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L221-L242) | **Bases:** `VolumeLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the optimal path and the waypoints it turns at.

#### `PathVolumeLayer.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L226-L242`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L226-L242) (17 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Key calls: `go.Scatter3d`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `EndpointsVolumeLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L246-L283`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L246-L283) | **Bases:** `VolumeLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the start and the goal of the path, each labelled beside its marker so that
neither is identified by color alone.

#### `EndpointsVolumeLayer.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L252-L259`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L252-L259) (8 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> Sequence[go.BaseTraceType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[go.BaseTraceType]` — The traces to add to the panel.

**Implementation Details:**
- Key calls: `self._endpoint_trace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumeLayer.traces`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

#### `EndpointsVolumeLayer._endpoint_trace`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L262-L283`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L262-L283) (22 LOC)

```python
@staticmethod
def _endpoint_trace(endpoint: Point3, label: str, symbol: str, color: str) -> go.Scatter3d
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `endpoint`: `Point3` — The point to mark.
- `label`: `str` — The name written beside the marker.
- `symbol`: `str` — The plotly marker symbol to draw.
- `color`: `str` — The color of the marker.

**Returns:** `go.Scatter3d` — The trace marking the endpoint.

**Implementation Details:**
- Key calls: `go.Scatter3d`, `float`, `dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:258 (EndpointsVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:257 (EndpointsVolumeLayer.traces)`

### Class `VolumePanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L290-L329`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L290-L329) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 4 prod, 0 test

One sub-plot of the figure, defined by the layers it composes and the statistic it
reports about the scene.

#### `VolumePanel.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L298-L302`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L298-L302) (5 LOC)

```python
@property
@abstractmethod
def name(self) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `str` — The panel's title.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.EnvironmentVolumePanel.name`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.ConvexSetsVolumePanel.name`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.OptimalPathVolumePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:513 (GraphOfConvexSetsVolumeFigure.save)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:602 (GraphOfConvexSetsVolumeFigure._panel_titles)`

#### `VolumePanel.subtitle`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L305-L310`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L305-L310) (6 LOC)

```python
@abstractmethod
def subtitle(self, scene: NavigationScene) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `scene`: `NavigationScene` — The scene the panel draws.

**Returns:** `str` — The line under the title, quantifying what the panel shows.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.EnvironmentVolumePanel.subtitle`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.ConvexSetsVolumePanel.subtitle`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.OptimalPathVolumePanel.subtitle`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:604 (GraphOfConvexSetsVolumeFigure._panel_titles)`

#### `VolumePanel.layers`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L313-L317`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L313-L317) (5 LOC)

```python
@abstractmethod
def layers(self) -> Sequence[VolumeLayer]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Sequence[VolumeLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.EnvironmentVolumePanel.layers`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.ConvexSetsVolumePanel.layers`, `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.OptimalPathVolumePanel.layers`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:328 (VolumePanel.traces)`

#### `VolumePanel.traces`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L319-L329`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L319-L329) (11 LOC)

```python
def traces(self, scene: NavigationScene, palette: FigurePalette) -> list[go.BaseTraceType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `list[go.BaseTraceType]` — Every trace the panel's layers contribute.

**Implementation Details:**
- Key calls: `self.layers`, `layer.traces`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:539 (GraphOfConvexSetsVolumeFigure._add_panels)`

### Class `EnvironmentVolumePanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L333-L352`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L333-L352) | **Bases:** `VolumePanel` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 4 test

Shows what the planner is given: the collision geometry of a world and the volume
bounding it.

#### `EnvironmentVolumePanel.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L340-L341`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L340-L341) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'Environment'`.

**Returns:** `str` — The panel's title.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:513 (GraphOfConvexSetsVolumeFigure.save)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:602 (GraphOfConvexSetsVolumeFigure._panel_titles)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:408 (test_a_panel_title_is_generated_for_every_panel_not_just_the_first_three)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:421 (test_the_figure_is_saved_as_an_interactive_page)`

#### `EnvironmentVolumePanel.subtitle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L343-L349`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L343-L349) (7 LOC)

```python
def subtitle(self, scene: NavigationScene) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene the panel draws.

**Returns:** `str` — The line under the title, quantifying what the panel shows.

**Implementation Details:**
- Key calls: `len`, `scene.search_space.bounding_box().to_array_bounds`, `scene.search_space.bounding_box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.subtitle`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:604 (GraphOfConvexSetsVolumeFigure._panel_titles)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:323 (test_the_environment_panel_reports_the_volume_it_frames)`

#### `EnvironmentVolumePanel.layers`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L351-L352`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L351-L352) (2 LOC)

```python
def layers(self) -> Sequence[VolumeLayer]
```

**Explanation:** Implementation defined in source.

**Returns:** `Sequence[VolumeLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Key calls: `SearchSpaceVolumeLayer`, `ObstacleVolumeLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.layers) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.layers`

### Class `ConvexSetsVolumePanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L356-L373`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L356-L373) | **Bases:** `VolumePanel` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 3 test

Shows what the planner builds: free space partitioned into convex sets in all three
dimensions, and the graph connecting the sets that touch.

#### `ConvexSetsVolumePanel.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L363-L364`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L363-L364) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'Graph of convex sets'`.

**Returns:** `str` — The panel's title.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:513 (GraphOfConvexSetsVolumeFigure.save)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:602 (GraphOfConvexSetsVolumeFigure._panel_titles)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:408 (test_a_panel_title_is_generated_for_every_panel_not_just_the_first_three)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:421 (test_the_figure_is_saved_as_an_interactive_page)`

#### `ConvexSetsVolumePanel.subtitle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L366-L370`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L366-L370) (5 LOC)

```python
def subtitle(self, scene: NavigationScene) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene the panel draws.

**Returns:** `str` — The line under the title, quantifying what the panel shows.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.subtitle`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:604 (GraphOfConvexSetsVolumeFigure._panel_titles)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:309 (test_the_convex_sets_panel_counts_what_it_draws)`

#### `ConvexSetsVolumePanel.layers`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L372-L373`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L372-L373) (2 LOC)

```python
def layers(self) -> Sequence[VolumeLayer]
```

**Explanation:** Implementation defined in source.

**Returns:** `Sequence[VolumeLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Key calls: `ConvexSetVolumeLayer`, `AdjacencyVolumeLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.layers) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.layers`

### Class `OptimalPathVolumePanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L377-L401`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L377-L401) | **Bases:** `VolumePanel` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 4 test

Shows what the planner returns: the minimum-distance path between the queried start
and goal, including the height it changes on the way.

The convex sets are left out here; translucent boxes filling the whole volume would
hide the one line the panel is about.

#### `OptimalPathVolumePanel.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L387-L388`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L387-L388) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'Optimal path'`.

**Returns:** `str` — The panel's title.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:513 (GraphOfConvexSetsVolumeFigure.save)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:602 (GraphOfConvexSetsVolumeFigure._panel_titles)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:408 (test_a_panel_title_is_generated_for_every_panel_not_just_the_first_three)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:421 (test_the_figure_is_saved_as_an_interactive_page)`

#### `OptimalPathVolumePanel.subtitle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L390-L394`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L390-L394) (5 LOC)

```python
def subtitle(self, scene: NavigationScene) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene`: `NavigationScene` — The scene the panel draws.

**Returns:** `str` — The line under the title, quantifying what the panel shows.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.subtitle`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:604 (GraphOfConvexSetsVolumeFigure._panel_titles)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:298 (test_the_path_panel_reports_how_much_of_the_path_is_vertical)`

#### `OptimalPathVolumePanel.layers`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L396-L401`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L396-L401) (6 LOC)

```python
def layers(self) -> Sequence[VolumeLayer]
```

**Explanation:** Implementation defined in source.

**Returns:** `Sequence[VolumeLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Key calls: `ObstacleVolumeLayer`, `PathVolumeLayer`, `EndpointsVolumeLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.layers) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure.VolumePanel.layers`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:233 (test_the_path_panel_draws_obstacles_it_can_be_seen_through)`

### Class `SceneCamera`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L408-L426`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L408-L426) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Where every panel is looked at from, shared by all of them so the three read against
each other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `eye` | `Point3` | `field(default_factory=lambda: Point3(1.25, -1.25, 1.15))` | The viewpoint, in units of the scene's own size. |

#### `SceneCamera.as_plotly`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L419-L426`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L419-L426) (8 LOC)

```python
def as_plotly(self) -> dict[str, object]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, object]` — The camera as plotly expects it, with z up.

**Implementation Details:**
- Key calls: `dict`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:580 (GraphOfConvexSetsVolumeFigure._style)`

### Class `GraphOfConvexSetsVolumeFigure`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L430-L637`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L430-L637) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 6 test

The three-panel volume figure of a scene: its environment, its graph of convex sets,
and the optimal path over that graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene` | `NavigationScene` | *(required)* | The scene every panel draws. |
| `theme` | `Theme` | `Theme.LIGHT` | The surface the figure is rendered for. |
| `camera` | `SceneCamera` | `field(default_factory=SceneCamera)` | Where the panels are looked at from. |
| `panels` | `tuple[VolumePanel, ...]` | `field(default_factory=lambda: (EnvironmentVolumePanel(), ConvexSetsVolumePanel(), OptimalPathVolumePanel()))` | The panels to draw, left to right. |
| `image_formats` | `tuple[str, ...]` | `('.pdf', '.png')` | The static formats written beside the interactive page.  Rendering these drives a headless browser, so pass an empty sequence where only the page is wanted. |
| `panel_width_pixels` | `int` | `620` | Width one panel is rendered at. |
| `height_pixels` | `int` | `520` | Height the figure is rendered at. |
| `image_scale` | `int` | `2` | Factor the raster image is rendered at above the nominal size. |

#### `GraphOfConvexSetsVolumeFigure.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L485-L500`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L485-L500) (16 LOC)

```python
def render(self) -> go.Figure
```

**Explanation:** Draw the figure.

**Returns:** `go.Figure` — The rendered figure.

**Implementation Details:**
- Key calls: `self._style`, `self._add_panels`, `make_subplots`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:515 (GraphOfConvexSetsVolumeFigure.save)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:339 (test_every_panel_is_framed_to_the_same_volume)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:358 (test_every_panel_is_looked_at_from_the_same_place)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:372 (test_each_legend_entry_is_shown_once_across_the_whole_figure)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:401 (test_a_panel_title_is_generated_for_every_panel_not_just_the_first_three)`

#### `GraphOfConvexSetsVolumeFigure.save`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L502-L528`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L502-L528) (27 LOC)

```python
def save(self, output_directory: Path) -> list[Path]
```

**Explanation:** Renders the 3D Plotly volume figure via `self.render()`, writes a standalone `.html` file (`include_plotlyjs=True`) plus static images for each suffix in `self.image_formats` via `figure.write_image`, and returns the list of written paths.

**Contract (Docstring):** Render the figure and write it as an interactive page, a vector file and a
raster file.

**Parameters:**
- `output_directory`: `Path` — Directory the files are written to; created if missing.

**Returns:** `list[Path]` — The written paths.

**Implementation Details:**
- Key calls: `figure.write_image`, `str`, `len`, `written.append`, `figure.write_html`, `self.render`, `self.theme.name.lower`, `output_directory.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 12)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:301 (NumpyCodec.encode)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:217 (RerunAdapter.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:420 (test_primitive_box_geom_resolves_its_material_texture)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:35 (test_resolves_texture_from_material_name_when_it_is_a_real_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:47 (test_resolves_texture_from_image_filename_when_material_name_is_not_a_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:57 (test_resolves_texture_from_image_info_file_path)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:87 (test_resolves_texture_named_relative_to_its_mesh)` (+7 more)

#### `GraphOfConvexSetsVolumeFigure._add_panels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L530-L542`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L530-L542) (13 LOC)

```python
def _add_panels(self, figure: go.Figure, palette: FigurePalette) -> None
```

**Explanation:** Add every panel's traces, showing each legend entry once across the figure.

**Parameters:**
- `figure`: `go.Figure` — The figure to add to.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `None`

**Implementation Details:**
- Key calls: `enumerate`, `panel.traces`, `shown_groups.add`, `figure.add_trace`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:498 (GraphOfConvexSetsVolumeFigure.render)`

#### `GraphOfConvexSetsVolumeFigure._style`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L544-L586`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L544-L586) (43 LOC)

```python
def _style(self, figure: go.Figure, palette: FigurePalette) -> None
```

**Explanation:** Applies layout styling to the 3D Plotly volume `figure` using `palette`: sets title, paper background, horizontal legend, margins, and panel title annotations (`_panel_titles`), and pins every 3D subplot scene (`scene1..N`) to the exact same `search_space` coordinate bounds and shared camera with `aspectmode='data'`.

**Contract (Docstring):** Give the figure its titles, its shared camera and its theme.

**Parameters:**
- `figure`: `go.Figure` — The figure to style.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `len`, `figure.update_layout`, `dict`, `self.camera.as_plotly`, `self._axis`, `self.scene.search_space.bounding_box().to_array_bounds`, `self.scene.search_space.bounding_box`, `self._panel_titles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:499 (GraphOfConvexSetsVolumeFigure.render)`

#### `GraphOfConvexSetsVolumeFigure._panel_titles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L588-L617`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L588-L617) (30 LOC)

```python
def _panel_titles(self, palette: FigurePalette) -> list[dict[str, object]]
```

**Explanation:** Constructs paper-referenced Plotly annotation dictionaries for each panel (`(a)`, `(b)`, `(c)`, ...) displaying bold panel names and secondary-colored subtitles from `panel.subtitle(self.scene)` evenly spaced across the figure width.

**Parameters:**
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `list[dict[str, object]]` — One annotation per panel, holding its label, its name and the statistic it reports.

**Implementation Details:**
- Key calls: `dict`, `panel.subtitle`, `enumerate`, `zip`, `itertools.islice`, `chr`, `range`, `ord`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:569 (GraphOfConvexSetsVolumeFigure._style)`

#### `GraphOfConvexSetsVolumeFigure._axis`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:L620-L637`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py#L620-L637) (18 LOC)

```python
@staticmethod
def _axis(title: str, palette: FigurePalette, bounds: CoordinateBounds, axis: int) -> dict[str, object]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `title`: `str` — The axis label.
- `palette`: `FigurePalette` — The colors to draw with.
- `bounds`: `CoordinateBounds` — The corners of the box every panel is framed to.
- `axis`: `int` — Which of the three axes this is.

**Returns:** `dict[str, object]` — The styling and range shared by this axis across every panel.

**Implementation Details:**
- Key calls: `dict`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:583 (GraphOfConvexSetsVolumeFigure._style)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:582 (GraphOfConvexSetsVolumeFigure._style)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:581 (GraphOfConvexSetsVolumeFigure._style)`
