[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.plotting`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py) (378 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 3 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Provides standalone Plotly visualization wrappers (`SimpleEventPlotter` and `EventPlotter`) for 1D, 2D, and 3D continuous product-algebra events while keeping `plotly` out of the core `product_algebra` algebra module. Raises `EventContainsSymbolicVariableError` if any variable is `Symbolic` and `NotImplementedError` outside 1-3 dimensions, and exposes batched 3D rendering (`corners_3d`, `plot_3d_mesh`, `plot_3d_wireframe`) that merges arbitrary numbers of axis-aligned boxes into a single `go.Mesh3d` or `go.Scatter3d` trace. Used cross-package by `semantic_digital_twin`'s 3D graph-of-convex-sets volume visualization layers (`SearchSpaceVolumeLayer`, `ObstacleVolumeLayer`, `ConvexSetVolumeLayer`).

> **Module docstring:** Plotly rendering for `krrood.random_events.product_algebra.SimpleEvent` and
`krrood.random_events.product_algebra.Event`.

Kept out of `krrood.random_events.product_algebra` so that the set algebra there
does not require plotly to be installed to be used, and kept as plotters that wrap an
event rather than as methods on the events themselves, so that the events stay set
algebra and nothing else.

## Contents

- **Classes:** [`EventContainsSymbolicVariableError`](#class-eventcontainssymbolicvariableerror) (0 methods), [`SimpleEventPlotter`](#class-simpleeventplotter) (6 methods), [`EventPlotter`](#class-eventplotter) (5 methods)

## Classes

### Class `EventContainsSymbolicVariableError`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L24-L28`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L24-L28) | **Bases:** `Exception` | **Class references:** 1 prod, 2 test

Raised when plotting an event that constrains a symbolic variable -- only continuous
variables can be plotted.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SimpleEventPlotter`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L32-L216`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L32-L216) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 5 prod, 4 test

Plots a single `krrood.random_events.product_algebra.SimpleEvent`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `event` | `SimpleEvent` | *(required)* | The simple event to plot. |

#### `SimpleEventPlotter.plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L42-L64`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L42-L64) (23 LOC)

```python
def plot(self) -> list[go.Scatter] | list[go.Mesh3d]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[go.Scatter] | list[go.Mesh3d]` — The event's traces, dispatched on its dimensionality.

**Implementation Details:**
- Key calls: `NotImplementedError`, `self.plot_3d`, `self.plot_2d`, `self.plot_1d`, `len`, `self.event.keys`, `any`, `isinstance`, `EventContainsSymbolicVariableError`
- Raises: `EventContainsSymbolicVariableError` (If the event constrains a symbolic variable.); `NotImplementedError` (If the event constrains a variable other than one, two or three continuous variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:618 (ProbabilisticModel.univariate_complement_of_support_trace)`, `krrood/krrood-random-events/src/krrood/random_events/plotting.py:277 (EventPlotter.plot)`
- Test references: `test/krrood_test/test_random_events/test_plotting.py:30 (PlotTestCase.test_plot_rejects_a_symbolic_variable)`, `test/krrood_test/test_random_events/test_plotting.py:159 (IntegerVariablePlotTestCase.test_plot_1d_with_integer_variable)`

#### `SimpleEventPlotter.plot_1d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L66-L78`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L66-L78) (13 LOC)

```python
def plot_1d(self) -> list[go.Scatter]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[go.Scatter]` — The event's trace, drawn along a single axis.

**Implementation Details:**
- Key calls: `go.Scatter`, `xs.extend`, `ys.extend`, `list`, `self.event.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/plotting.py:57 (SimpleEventPlotter.plot)`

#### `SimpleEventPlotter.plot_2d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L80-L103`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L80-L103) (24 LOC)

```python
def plot_2d(self) -> list[go.Scatter]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[go.Scatter]` — The event's trace, drawn as one filled outline per rectangle it decomposes into.

**Implementation Details:**
- Key calls: `go.Scatter`, `np.asarray`, `list`, `itertools.product`, `len`, `xs.extend`, `points[:, 0].tolist`, `ys.extend`, `y_points.tolist`, `self.event.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/plotting.py:59 (SimpleEventPlotter.plot)`

#### `SimpleEventPlotter.plot_3d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L105-L154`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L105-L154) (50 LOC)

```python
def plot_3d(self) -> list[go.Mesh3d]
```

**Explanation:** Renders a 3D continuous `SimpleEvent` as a list of Plotly `go.Mesh3d` cube traces, one per axis-aligned box in the Cartesian product of each variable's `simple_sets` (sorted by variable). For each box, explicitly emits all 8 corner `(x, y, z)` coordinates together with the fixed 12-triangle index lists `(i, j, k)` and `flatshading=True`. Called by `SimpleEventPlotter.plot` when `dimensionality == 3`.

**Returns:** `list[go.Mesh3d]` — One mesh trace per axis-aligned box the event decomposes into.

**Implementation Details:**
- Key calls: `traces.append`, `go.Mesh3d`, `list`, `itertools.product`, `sorted`, `self.event.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/plotting.py:61 (SimpleEventPlotter.plot)`

#### `SimpleEventPlotter.plotly_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L156-L180`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L156-L180) (25 LOC)

```python
def plotly_layout(self) -> dict
```

**Explanation:** Builds a Plotly figure layout dictionary labelling the axes with the sorted names of `self.event.variables`. Returns `xaxis_title` for 1D, `xaxis_title`/`yaxis_title` for 2D, and a nested `scene` dict with `xaxis_title`/`yaxis_title`/`zaxis_title` for 3D, raising `NotImplementedError` for any other dimensionality.

**Returns:** `dict` — The layout of the event's plot.

**Implementation Details:**
- Key calls: `NotImplementedError`, `len`, `dict`
- Raises: `NotImplementedError` (If the event constrains a variable other than one, two or three variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/plotting.py:300 (EventPlotter.plotly_layout)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:496 (test_surface_plot_of_a_two_dimensional_circuit_has_traces)`, `test/krrood_test/test_random_events/test_plotting.py:161 (IntegerVariablePlotTestCase.test_plot_1d_with_integer_variable)`

#### `SimpleEventPlotter.corners_3d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L182-L216`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L182-L216) (35 LOC)

```python
def corners_3d(self) -> np.ndarray
```

**Explanation:** Decomposes a 3D `SimpleEvent` into all axis-aligned boxes formed by the Cartesian product of its sorted variables' `simple_sets` and returns their vertex coordinates as a NumPy array of shape `(box_count, 8, 3)`. Raises `NotImplementedError` if `len(self.event.keys()) != 3`, ensuring consistent vertex indexing (bottom 4 corners then top 4 corners) required by `EventPlotter.BOX_FACES` and `EventPlotter.BOX_EDGES`.

**Contract (Docstring):** Express the event as the eight corners of every axis-aligned box it decomposes
into. A simple event decomposes into more than one box only when one of its
three variables is assigned a disjoint (non-simple) interval.

**Returns:** `np.ndarray` — The boxes' corners, shaped `(box count, 8, 3)`, sorted by variable.

**Implementation Details:**
- Key calls: `np.array([[[box[x].lower, box[y].lower, box[z].lower], [box[x].upper, box[y].lower, box[z].lower], [box[x].upper, box[y]`, `np.array`, `list`, `itertools.product`, `sorted`, `self.event.items`, `len`, `self.event.keys`, `NotImplementedError`
- Raises: `NotImplementedError` (If the event does not constrain exactly three variables.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/plotting.py:311 (EventPlotter.corners_3d)`
- Test references: `test/krrood_test/test_random_events/test_plotting.py:88 (PlotTestCase.test_corners_3d_holds_the_eight_corners_of_a_box)`

### Class `EventPlotter`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L220-L378`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L220-L378) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 9 prod, 7 test

Plots a composite `krrood.random_events.product_algebra.Event`, delegating
to a `SimpleEventPlotter` per simple set it is the union of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `event` | `Event` | *(required)* | The event to plot. |
| `BOX_FACES` | `ClassVar[tuple[tuple[int, int, int], ...]]` | `((0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7))` | The two triangles of each of a box's six faces, as indices into `corners_3d`'s eight vertices per box. |
| `BOX_EDGES` | `ClassVar[tuple[tuple[int, int], ...]]` | `((0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7))` | The twelve edges of a box, as index pairs into `corners_3d`'s eight vertices per box. |

#### `EventPlotter.plot`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L269-L294`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L269-L294) (26 LOC)

```python
def plot(self, *, color: str='#636EFA') -> list[go.Scatter] | list[go.Mesh3d]
```

**Explanation:** Renders a composite `Event` by delegating each constituent `simple_event` in `self.event.simple_sets` to `SimpleEventPlotter.plot()` and applying uniform styling (`color`, shared `legendgroup=id(self.event)`, and `showlegend=True` on only the first trace). Applies `line=dict(color=color)` for 2D scatter outlines and `color=color` for 3D meshes; called cross-package for quick event plotting.

**Parameters:**
- `color`: `str` = `'#636EFA'` — The color to use for the event.

**Returns:** `list[go.Scatter] | list[go.Mesh3d]` — The traces of every simple set the event is the union of.

**Implementation Details:**
- Key calls: `SimpleEventPlotter(event=simple_event).plot`, `SimpleEventPlotter`, `len`, `simple_event.keys`, `trace.update`, `id`, `dict`, `traces.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:229 (GraphOfBoundingBoxes.plot_free_space)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:246 (GraphOfBoundingBoxes.plot_occupied_space)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_model.py:846 (ProbabilisticModel.multivariate_mode_traces)`
- Test references: `test/krrood_test/test_random_events/test_plotting.py:54 (PlotTestCase.test_plot_2d)`, `test/krrood_test/test_random_events/test_plotting.py:73 (PlotTestCase.test_plot_3d)`

#### `EventPlotter.plotly_layout`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L296-L300`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L296-L300) (5 LOC)

```python
def plotly_layout(self) -> dict
```

**Explanation:** Implementation defined in source.

**Returns:** `dict` — The layout of the event's plot.

**Implementation Details:**
- Key calls: `SimpleEventPlotter(event=self.event.simple_sets[0]).plotly_layout`, `SimpleEventPlotter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/scripts/mlflow_example.py:73 (<module>)`
- Test references: `test/krrood_probabilistic_models_test/test_jpts/test_jpt.py:496 (test_surface_plot_of_a_two_dimensional_circuit_has_traces)`, `test/krrood_test/test_random_events/test_plotting.py:54 (PlotTestCase.test_plot_2d)`, `test/krrood_test/test_random_events/test_plotting.py:73 (PlotTestCase.test_plot_3d)`

#### `EventPlotter.corners_3d`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L302-L315`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L302-L315) (14 LOC)

```python
def corners_3d(self) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Returns:** `np.ndarray` — Every axis-aligned box the event decomposes into, as arrays of eight x-y-z corners each.

**Implementation Details:**
- Key calls: `np.concatenate`, `SimpleEventPlotter(event=simple_set).corners_3d`, `SimpleEventPlotter`, `np.empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/plotting.py:329 (EventPlotter.plot_3d_mesh)`, `krrood/krrood-random-events/src/krrood/random_events/plotting.py:361 (EventPlotter.plot_3d_wireframe)`

#### `EventPlotter.plot_3d_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L317-L347`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L317-L347) (31 LOC)

```python
def plot_3d_mesh(self, *, color: str, opacity: float=1.0, name: str='Event') -> go.Mesh3d
```

**Explanation:** Batches every axis-aligned box of a 3D `Event` into a single Plotly `go.Mesh3d` trace to avoid per-box trace overhead on complex events. Fetches all `(box_count, 8, 3)` vertices via `self.corners_3d()`, flattens them, tiles `self.BOX_FACES` (12 triangles per box) shifted by `8 * box_index` offsets, and configures `color`, `opacity`, `flatshading=True`, `hoverinfo='skip'`, and shared `name`/`legendgroup`. Actively used cross-package in `semantic_digital_twin`'s 3D convex-set volume visualizer.

**Contract (Docstring):** Draw every box the event decomposes into as one solid mesh, so that any number
of boxes costs one trace rather than one trace each.

**Parameters:**
- `color`: `str` — The color the boxes are filled with.
- `opacity`: `float` = `1.0` — How opaque the fill is.
- `name`: `str` = `'Event'` — The name the trace carries into the legend.

**Returns:** `go.Mesh3d` — The batched mesh trace.

**Implementation Details:**
- Key calls: `go.Mesh3d`, `np.tile`, `np.array`, `np.arange(box_count).repeat`, `np.arange`, `len`, `corners.reshape`, `self.corners_3d`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:143 (ObstacleVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:171 (ConvexSetVolumeLayer.traces)`
- Test references: `test/krrood_test/test_random_events/test_plotting.py:116 (PlotTestCase.test_every_box_of_a_batched_mesh_indexes_its_own_corners)`

#### `EventPlotter.plot_3d_wireframe`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/plotting.py:L349-L378`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py#L349-L378) (30 LOC)

```python
def plot_3d_wireframe(self, *, color: str, width: float=1.0, name: str='Event') -> go.Scatter3d
```

**Explanation:** Batches the 12 edges of every axis-aligned box in a 3D `Event` into a single `go.Scatter3d(mode='lines')` trace so overlapping translucent boxes remain legible. Uses `self.corners_3d()` and `self.BOX_EDGES` to assemble `(box_count * 12, 3, 3)` segments filled with `[start, end, NaN]` rows (breaking line continuity between edges without splitting traces) and applies `color`, `width`, `hoverinfo='skip'`, and `name`/`legendgroup`. Actively used cross-package by `SearchSpaceVolumeLayer`, `ObstacleVolumeLayer`, and `ConvexSetVolumeLayer` in `semantic_digital_twin`.

**Contract (Docstring):** Draw the edges of every box the event decomposes into as one line trace, which
is what makes boxes behind other boxes readable at all.

**Parameters:**
- `color`: `str` — The color of the edges.
- `width`: `float` = `1.0` — The width of the edges in pixels.
- `name`: `str` = `'Event'` — The name the trace carries into the legend.

**Returns:** `go.Scatter3d` — The batched wireframe trace.

**Implementation Details:**
- Key calls: `go.Scatter3d`, `dict`, `segments.reshape`, `ends.reshape`, `starts.reshape`, `np.full`, `len`, `self.corners_3d`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:106 (SearchSpaceVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:146 (ObstacleVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:174 (ConvexSetVolumeLayer.traces)`
- Test references: `test/krrood_test/test_random_events/test_plotting.py:141 (PlotTestCase.test_a_batched_wireframe_draws_every_edge_as_its_own_segment)`
