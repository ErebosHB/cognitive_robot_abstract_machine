[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.world_description.graph_of_convex_sets.plotting`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py) (1193 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 21 classes, 0 top-level functions, 50 total functions/methods (50 active, 0 test-only, 0 unreferenced)

## Overview

Renders multi-panel 2D Matplotlib figures (`GraphOfConvexSetsFigure`, `ScenePanel`, `NavigationScene`, and composable drawing layers) illustrating obstacles, convex sets, adjacency graphs, endpoints, and planned paths.

> **Module docstring:** Renders a three-panel figure explaining what a Graph of Convex Sets (GCS) does with an
environment.

The panels answer three questions in order, all drawn as a top-down view of the same
x-y extent so they can be read against each other:

  * **Environment** -- what the planner is given: the obstacle footprints of a world and
    the search space bounding them.

  * **Graph of convex sets** -- what the planner builds: the exact partition of free
    space into axis-aligned convex sets, and the adjacency graph over them.

  * **Optimal path** -- what the planner returns: the minimum-distance sequence of
    waypoints between the two convex sets the environment forces the longest detour
    between.

The figure only draws an already-built
`semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes`
and an already-solved path over it, wrapped by `NavigationScene`; building either
is not this module's concern. `GraphOfConvexSetsFigure` draws the scene.

## Contents

- **Classes:** [`FigurePalette`](#class-figurepalette) (2 methods), [`Theme`](#class-theme) (0 methods), [`Footprint`](#class-footprint) (4 methods), [`NavigationPath`](#class-navigationpath) (5 methods), [`ConvexSetAdjacency`](#class-convexsetadjacency) (2 methods), [`NavigationScene`](#class-navigationscene) (5 methods), [`LegendEntry`](#class-legendentry) (0 methods), [`SceneLayer`](#class-scenelayer) (1 methods), [`SearchSpaceLayer`](#class-searchspacelayer) (1 methods), [`ObstacleLayer`](#class-obstaclelayer) (1 methods), [`ConvexSetEmphasis`](#class-convexsetemphasis) (2 methods), [`ConvexSetsLayer`](#class-convexsetslayer) (1 methods), [`AdjacencyLayer`](#class-adjacencylayer) (1 methods), [`PathLayer`](#class-pathlayer) (1 methods), [`EndpointsLayer`](#class-endpointslayer) (2 methods), [`ScenePanel`](#class-scenepanel) (5 methods), [`EnvironmentPanel`](#class-environmentpanel) (3 methods), [`ConvexSetsPanel`](#class-convexsetspanel) (3 methods), [`OptimalPathPanel`](#class-optimalpathpanel) (3 methods), [`PanelArrangement`](#class-panelarrangement) (3 methods), [`GraphOfConvexSetsFigure`](#class-graphofconvexsetsfigure) (5 methods)

## Classes

### Class `FigurePalette`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L57-L164`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L57-L164) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 29 prod, 0 test

The colors a figure draws with, one field per role rather than per hue, so the same
entity keeps its color across all panels.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `surface` | `str` | *(required)* | The color the figure and its panels are painted on, and the color separating adjacent fills from each other. |
| `text_primary` | `str` | *(required)* | The color of titles and axis labels. |
| `text_secondary` | `str` | *(required)* | The color of panel subtitles, tick labels and the search-space outline. |
| `obstacle` | `str` | *(required)* | The color of obstacle footprints. |
| `obstacle_edge` | `str` | *(required)* | A darker step of `obstacle`, separating adjacent obstacles from each other. |
| `convex_set` | `str` | *(required)* | The color filling a convex set of free space. |
| `convex_set_edge` | `str` | *(required)* | A darker step of `convex_set`, separating neighbouring sets from each other. |
| `receded_convex_set` | `str` | *(required)* | A lighter step of `convex_set`, used where the sets are context rather than subject. |
| `adjacency` | `str` | *(required)* | The color of the adjacency graph's nodes and edges. |
| `path` | `str` | *(required)* | The color of the optimal path. |
| `start` | `str` | *(required)* | The color of the start marker. |
| `goal` | `str` | *(required)* | The color of the goal marker. |

#### `FigurePalette.light`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L126-L143`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L126-L143) (18 LOC)

```python
@classmethod
def light(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The palette stepped for a light surface.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:181 (Theme)`

#### `FigurePalette.dark`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L146-L164`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L146-L164) (19 LOC)

```python
@classmethod
def dark(cls) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The palette stepped for a dark surface, chosen against that surface rather than inverted from `light`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:182 (Theme)`

### Class `Theme`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L167-L182`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L167-L182) | **Bases:** `enum.Enum` | **Class references:** 3 prod, 5 test

The surface a figure is rendered for.

Its value is the palette stepped for that surface, so that a new theme is added as a member rather than as a branch.

Kept distinct from `FigurePalette` rather than exposing the palette itself as
the picker: a theme is a closed choice between exactly two designed variants, where
a `FigurePalette` is an open dataclass of a dozen individual colors that was
never meant to be picked from directly. Its filename-safe identity is
`enum.Enum.name` (`"LIGHT"`/`"DARK"`), lowercased, since `value` is
now the palette rather than a string.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Footprint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L189-L261`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L189-L261) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 8 prod, 10 test

The x-y projection of a bounding box, which is the shape a top-down panel draws for
it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `min_x` | `float` | *(required)* | The lower x bound, in the search space's reference frame. |
| `min_y` | `float` | *(required)* | The lower y bound, in the search space's reference frame. |
| `max_x` | `float` | *(required)* | The upper x bound, in the search space's reference frame. |
| `max_y` | `float` | *(required)* | The upper y bound, in the search space's reference frame. |

#### `Footprint.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L216-L227`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L216-L227) (12 LOC)

```python
@classmethod
def of(cls, bounding_box: AxisAlignedBox) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bounding_box`: `AxisAlignedBox` — The bounding box to project.

**Returns:** `Self` — The projection of that box onto the x-y plane.

**Implementation Details:**
- Key calls: `cls`, `float`, `bounding_box.to_array_bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:471 (NavigationScene.extent)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:549 (SearchSpaceLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:574 (ObstacleLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:635 (ConvexSetsLayer.draw)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:229 (test_footprint_projects_a_bounding_box_including_its_origin)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:384 (test_convex_sets_keep_the_clearance_away_from_every_obstacle)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:390 (test_convex_sets_keep_the_clearance_away_from_every_obstacle)`

#### `Footprint.width`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L230-L234`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L230-L234) (5 LOC)

```python
@property
def width(self) -> float
```

**Explanation:** Read-only property returning `self.max_x - self.min_x`.

**Returns:** `float` — The extent along x.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:255 (Footprint.as_rectangle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:884 (ScenePanel._frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:913 (EnvironmentPanel.subtitle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1021 (PanelArrangement.for_extent)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1033 (PanelArrangement.figure_size)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1035 (PanelArrangement.figure_size)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:235 (test_footprint_projects_a_bounding_box_including_its_origin)`

#### `Footprint.height`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L237-L241`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L237-L241) (5 LOC)

```python
@property
def height(self) -> float
```

**Explanation:** Read-only property returning `self.max_y - self.min_y`.

**Returns:** `float` — The extent along y.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:256 (Footprint.as_rectangle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:884 (ScenePanel._frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:913 (EnvironmentPanel.subtitle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1021 (PanelArrangement.for_extent)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1037 (PanelArrangement.figure_size)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:235 (test_footprint_projects_a_bounding_box_including_its_origin)`

#### `Footprint.as_rectangle`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L243-L261`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L243-L261) (19 LOC)

```python
def as_rectangle(self, facecolor: str, edgecolor: str, linewidth: float, zorder: float) -> Rectangle
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `facecolor`: `str` — The color filling the rectangle.
- `edgecolor`: `str` — The color of its outline.
- `linewidth`: `float` — The width of its outline in points.
- `zorder`: `float` — The drawing order of the rectangle.

**Returns:** `Rectangle` — A matplotlib rectangle covering this footprint.

**Implementation Details:**
- Key calls: `Rectangle`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:549 (SearchSpaceLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:574 (ObstacleLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:635 (ConvexSetsLayer.draw)`

### Class `NavigationPath`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L265-L347`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L265-L347) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 8 test

A solved path through a graph of convex sets.

Kept as a class rather than a plain `List[Point]`: `length`,
`vertical_travel`, `coordinates` and `spatial_coordinates` are each
read from panels in both this module and
`semantic_digital_twin.world_description.graph_of_convex_sets.volume_figure`,
so wrapping the waypoints once means every reader shares the same computation
instead of recomputing it from a bare list.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `waypoints` | `list[Point]` | *(required)* | The points to navigate to, starting at the query's start and ending at its goal. |

#### `NavigationPath._is_volumetric`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L283-L289`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L283-L289) (7 LOC)

```python
@property
def _is_volumetric(self) -> bool
```

**Explanation:** Read-only property returning `isinstance(self.waypoints[0], Point3)`.

**Returns:** `bool` — Whether these waypoints carry a real z-coordinate (`Point3`, a 3D path) rather than lying flat on a floor plan (`Point2`, which has no `z` at all).

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:296 (NavigationPath.length)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:321 (NavigationPath.vertical_travel)`

#### `NavigationPath.length`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L292-L313`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L292-L313) (22 LOC)

```python
@property
def length(self) -> float
```

**Explanation:** Computes and returns the `length` value via `sum, float, zip`.

**Returns:** `float` — The distance travelled along the path.

**Implementation Details:**
- Key calls: `sum`, `float`, `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 7, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:953 (OptimalPathPanel.subtitle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:392 (OptimalPathVolumePanel.subtitle)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:255 (test_navigation_path_length_sums_its_segments)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:424 (test_path_detours_around_the_pillar)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:299 (test_the_path_panel_reports_how_much_of_the_path_is_vertical)`

#### `NavigationPath.vertical_travel`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L316-L326`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L316-L326) (11 LOC)

```python
@property
def vertical_travel(self) -> float
```

**Explanation:** Computes and returns the `vertical_travel` value via `sum, abs, float, zip`.

**Returns:** `float` — The height gained and lost along the path, which is zero for a path planned on a floor plan.

**Implementation Details:**
- Key calls: `sum`, `abs`, `float`, `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:393 (OptimalPathVolumePanel.subtitle)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:281 (test_navigation_path_reports_how_much_of_it_is_vertical)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:282 (test_navigation_path_reports_how_much_of_it_is_vertical)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:301 (test_the_path_panel_reports_how_much_of_the_path_is_vertical)`

#### `NavigationPath.coordinates`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L329-L335`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L329-L335) (7 LOC)

```python
@property
def coordinates(self) -> np.ndarray
```

**Explanation:** Read-only property returning `np.array([[float(waypoint.x), float(waypoint.y)] for waypoint in self.waypoints])`.

**Returns:** `np.ndarray` — The waypoints as an array of x-y rows, in the order they are visited.

**Implementation Details:**
- Key calls: `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:708 (PathLayer.draw)`

#### `NavigationPath.spatial_coordinates`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L338-L347`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L338-L347) (10 LOC)

```python
@property
def spatial_coordinates(self) -> np.ndarray
```

**Explanation:** Read-only property returning `np.array([[float(waypoint.x), float(waypoint.y), float(waypoint.z)] for waypoint in self.waypoints])`.

**Returns:** `np.ndarray` — The waypoints as an array of x-y-z rows, in the order they are visited.

**Implementation Details:**
- Key calls: `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:229 (PathVolumeLayer.traces)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:285 (test_a_volumetric_path_crosses_the_barrier_above_it)`

### Class `ConvexSetAdjacency`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L351-L403`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L351-L403) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 2 test

One edge of the graph, drawn the way the planner crosses it: from the center of one
convex set, through the portal the two sets share, to the center of the other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_center` | `Point` | *(required)* | The center of the convex set the edge starts at. |
| `portal_center` | `Point` | *(required)* | The center of the region where the two convex sets overlap. |
| `target_center` | `Point` | *(required)* | The center of the convex set the edge ends at. |

#### `ConvexSetAdjacency.spatial_coordinates`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L373-L387`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L373-L387) (15 LOC)

```python
@property
def spatial_coordinates(self) -> np.ndarray
```

**Explanation:** Read-only property returning `np.array([[float(point.x), float(point.y), float(point.z)] for point in (self.source_center, self.portal_center, self.target_center)])`.

**Returns:** `np.ndarray` — The edge as an array of x-y-z rows, from source through portal to target.

**Implementation Details:**
- Key calls: `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:202 (AdjacencyVolumeLayer.traces)`

#### `ConvexSetAdjacency.coordinates`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L390-L403`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L390-L403) (14 LOC)

```python
@property
def coordinates(self) -> np.ndarray
```

**Explanation:** Read-only property returning `np.array([[float(point.x), float(point.y)] for point in (self.source_center, self.portal_center, self.target_center)])`.

**Returns:** `np.ndarray` — The edge as an array of x-y rows, from source through portal to target.

**Implementation Details:**
- Key calls: `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:661 (AdjacencyLayer.draw)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:322 (test_adjacency_is_drawn_through_the_portal_the_sets_share)`

### Class `NavigationScene`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L407-L493`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L407-L493) | **Decorators:** `@dataclass` | **Class references:** 28 prod, 22 test

An already-built graph of convex sets and the path drawn over it, presented to the
panels that draw them.

Building the graph (from a world or otherwise) and solving the path are both the
caller's job: see
`semantic_digital_twin.world_description.graph_of_convex_sets.boxes.GraphOfBoundingBoxes`'s
`navigation_map_from_world`/`free_space_from_world` and `path_from_to`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graph_of_convex_sets` | `GraphOfBoundingBoxes` | *(required)* | The decomposition of free space into convex sets, and their adjacency graph. |
| `environment_name` | `str` | *(required)* | The label the figure is titled with. |
| `path` | `NavigationPath` | *(required)* | The path to draw, from its start to its goal. |
| `obstacles` | `BoundingBoxCollection \| None` | `None` | The environment's true collision geometry, unbloated.  Pass `None` to derive it as whatever the search space is not free space; `__post_init__` resolves that default, so this attribute is never `None` once the object exists. The graph was built from *bloated* obstacles, though, so the derived region already includes the clearance margin and is larger than the true geometry. Pass the real geometry explicitly (already at hand while building the graph) wherever the difference matters, such as showing how far a convex set actually stays from an obstacle. |

#### `NavigationScene.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L446-L456`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L446-L456) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that computes `self.obstacles` when omitted by complementing `self.graph_of_convex_sets.free_space_event` within `self.search_space.event` and converting the occupied event into a `BoundingBoxCollection` matching the search space's box type.

**Implementation Details:**
- Mutates state: `self.obstacles`
- Key calls: `type`, `BoundingBoxCollection.from_event`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `NavigationScene.search_space`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L459-L464`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L459-L464) (6 LOC)

```python
@property
def search_space(self) -> BoundingBoxCollection
```

**Explanation:** Read-only property returning `self.graph_of_convex_sets.search_space`.

**Returns:** `BoundingBoxCollection` — The volume the graph of convex sets was built in, and the extent every panel is framed to.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 14, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:454 (NavigationScene.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:451 (NavigationScene.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:449 (NavigationScene.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:471 (NavigationScene.extent)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:555 (SearchSpaceLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:102 (SearchSpaceVolumeLayer.traces)` (+2 more)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:362 (test_navigation_map_from_world)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:697 (test_planar_free_space_uses_the_supporting_surface_as_search_space)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:718 (test_planar_free_space_computes_a_missing_supporting_surface)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:810 (test_path_from_to_answers_every_waypoint_in_the_search_spaces_frame)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:862 (test_path_from_to_rejects_a_point_outside_the_search_space)` (+5 more)

#### `NavigationScene.extent`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L467-L471`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L467-L471) (5 LOC)

```python
@property
def extent(self) -> Footprint
```

**Explanation:** Read-only property returning `Footprint.of(self.search_space.bounding_box())`.

**Returns:** `Footprint` — The x-y extent every panel is framed to.

**Implementation Details:**
- Key calls: `Footprint.of`, `self.search_space.bounding_box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 5, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:883 (ScenePanel._frame)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:910 (EnvironmentPanel.subtitle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1098 (GraphOfConvexSetsFigure.render)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1119 (GraphOfConvexSetsFigure.render)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1103 (GraphOfConvexSetsFigure.render)`
- Test references: `test/robokudo_test/test_foundation_pose.py:929 (test_mesh_frame_bounding_box_spans_the_mesh)`, `test/robokudo_test/test_foundation_pose.py:949 (test_smallest_bounding_box_frame_uses_the_oriented_box)`, `test/robokudo_test/test_utils_o3d_helper.py:152 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_rotation)`, `test/robokudo_test/test_utils_o3d_helper.py:170 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_identity_transform)`, `test/robokudo_test/test_utils_o3d_helper.py:192 (TestUtilsO3DHelper.test_position_bounding_box_relative_to_target_non_identity_target_rotation)` (+5 more)

#### `NavigationScene.convex_sets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L474-L478`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L474-L478) (5 LOC)

```python
@property
def convex_sets(self) -> list[AxisAlignedBox]
```

**Explanation:** Read-only property returning `list(self.graph_of_convex_sets.graph.nodes())`.

**Returns:** `list[AxisAlignedBox]` — The convex sets partitioning free space.

**Implementation Details:**
- Key calls: `list`, `self.graph_of_convex_sets.graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:641 (ConvexSetsLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:674 (AdjacencyLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:933 (ConvexSetsPanel.subtitle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:168 (ConvexSetVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:197 (AdjacencyVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:368 (ConvexSetsVolumePanel.subtitle)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:390 (test_convex_sets_keep_the_clearance_away_from_every_obstacle)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:543 (test_figure_draws_one_titled_panel_per_stage)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:312 (test_the_convex_sets_panel_counts_what_it_draws)`

#### `NavigationScene.adjacencies`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L481-L493`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L481-L493) (13 LOC)

```python
@property
def adjacencies(self) -> list[ConvexSetAdjacency]
```

**Explanation:** Read-only property returning `[ConvexSetAdjacency(source_center=graph[source].center, portal_center=adjacency.intersection.center, target_center=graph[target].center) for source, target, adjacency in graph.weig`.

**Returns:** `list[ConvexSetAdjacency]` — One adjacency per edge of the graph.

**Implementation Details:**
- Key calls: `ConvexSetAdjacency`, `graph.weighted_edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:660 (AdjacencyLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:934 (ConvexSetsPanel.subtitle)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:202 (AdjacencyVolumeLayer.traces)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/volume_figure.py:369 (ConvexSetsVolumePanel.subtitle)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:544 (test_figure_draws_one_titled_panel_per_stage)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_volume_figure.py:313 (test_the_convex_sets_panel_counts_what_it_draws)`

### Class `LegendEntry`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L500-L513`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L500-L513) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 17 prod, 0 test

One row of the figure's shared legend.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `handle` | `Artist` | *(required)* | The sample mark drawn beside the label. |
| `label` | `str` | *(required)* | The name of the entity the mark stands for. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SceneLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L517-L535`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L517-L535) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 10 prod, 0 test

One kind of mark a panel draws, so that panels differ in what they compose rather
than in how any one entity is drawn.

#### `SceneLayer.draw`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L524-L535`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L524-L535) (12 LOC)

```python
@abstractmethod
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation:** Draw this layer's marks.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SearchSpaceLayer.draw`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ObstacleLayer.draw`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ConvexSetsLayer.draw`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.AdjacencyLayer.draw`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.PathLayer.draw`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.EndpointsLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

### Class `SearchSpaceLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L539-L560`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L539-L560) | **Bases:** `SceneLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the outline of every part of the volume the graph of convex sets was built in,
which in a world with floor geometry is one outline per floor.

#### `SearchSpaceLayer.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L545-L560`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L545-L560) (16 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation (Inherited from `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`):** Draw this layer's marks.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Key calls: `LegendEntry`, `outline.set_linestyle`, `axes.add_patch`, `Footprint.of(part).as_rectangle`, `Footprint.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

### Class `ObstacleLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L564-L584`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L564-L584) | **Bases:** `SceneLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 3 prod, 0 test

Draws the environment's obstacle footprints, outlined in a darker tint of their own
fill so that abutting obstacles stay countable.

#### `ObstacleLayer.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L570-L584`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L570-L584) (15 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation (Inherited from `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`):** Draw this layer's marks.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Key calls: `LegendEntry`, `axes.add_patch`, `Footprint.of(obstacle).as_rectangle`, `Footprint.of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

### Class `ConvexSetEmphasis`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L587-L615`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L587-L615) | **Bases:** `enum.Enum` | **Class references:** 3 prod, 0 test

Whether the convex sets are the subject of a panel or its context.

#### `ConvexSetEmphasis.fill`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L595-L604`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L595-L604) (10 LOC)

```python
def fill(self, palette: FigurePalette) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `palette`: `FigurePalette` — The colors of the figure.

**Returns:** `str` — The fill the sets take at this emphasis.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:636 (ConvexSetsLayer.draw)`

#### `ConvexSetEmphasis.edge`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L606-L615`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L606-L615) (10 LOC)

```python
def edge(self, palette: FigurePalette) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `palette`: `FigurePalette` — The colors of the figure.

**Returns:** `str` — The color separating neighbouring sets at this emphasis.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:637 (ConvexSetsLayer.draw)`

### Class `ConvexSetsLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L619-L647`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L619-L647) | **Bases:** `SceneLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 2 prod, 0 test

Draws the convex sets partitioning free space, outlined in a darker tint of their
own fill so that the partition is visible without slicing free space into stripes
where the sets are narrow.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `emphasis` | `ConvexSetEmphasis` | `ConvexSetEmphasis.SUBJECT` | Whether the sets are the panel's subject or the background its subject sits on. |

#### `ConvexSetsLayer.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L631-L647`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L631-L647) (17 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation (Inherited from `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`):** Draw this layer's marks.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Key calls: `LegendEntry`, `axes.add_patch`, `Footprint.of(convex_set).as_rectangle`, `Footprint.of`, `self.emphasis.fill`, `self.emphasis.edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

### Class `AdjacencyLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L651-L696`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L651-L696) | **Bases:** `SceneLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the graph over the convex sets: a node at every set's center and an edge
between every pair of adjacent sets.

#### `AdjacencyLayer.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L657-L696`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L657-L696) (40 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation:** Draws the 2D GCS adjacency graph onto Matplotlib `axes` by plotting each edge's coordinates in `scene.adjacencies` and scattering node center markers from `scene.convex_sets` using `palette`. Returns a single `LegendEntry` labeled `'adjacency graph'`.

**Inherited Contract (`semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`):** Draw this layer's marks.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Key calls: `LegendEntry`, `Line2D`, `axes.plot`, `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

### Class `PathLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L700-L729`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L700-L729) | **Bases:** `SceneLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the optimal path and the waypoints it turns at.

#### `PathLayer.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L705-L729`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L705-L729) (25 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation:** Draws the planned path from `scene.path.coordinates` onto Matplotlib `axes` as a continuous polyline plus circular markers on interior waypoints (`coordinates[1:-1]`). Returns a `LegendEntry` labeled `'optimal path'`.

**Inherited Contract (`semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`):** Draw this layer's marks.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Key calls: `LegendEntry`, `axes.plot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

### Class `EndpointsLayer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L733-L796`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L733-L796) | **Bases:** `SceneLayer` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

Draws the start and the goal of the path, each labelled beside its marker so that
neither is identified by color alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `label_offset` | `float` | `0.18` | Distance in meters between an endpoint's marker and its label. |

#### `EndpointsLayer.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L744-L755`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L744-L755) (12 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> Sequence[LegendEntry]
```

**Explanation (Inherited from `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`):** Draw this layer's marks.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `Sequence[LegendEntry]` — The legend entries this layer contributes.

**Implementation Details:**
- Key calls: `self._draw_endpoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.SceneLayer.draw`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:852 (ScenePanel.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

#### `EndpointsLayer._draw_endpoint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L757-L796`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L757-L796) (40 LOC)

```python
def _draw_endpoint(self, axes: Axes, endpoint: Point, label: str, marker: str, color: str, palette: FigurePalette) -> LegendEntry
```

**Explanation:** Plots a single start or goal `endpoint` marker at `(endpoint.x, endpoint.y)` on Matplotlib `axes` and attaches an offset text annotation with `label`, returning its `LegendEntry`.

**Parameters:**
- `axes`: `Axes` — The panel to draw into.
- `endpoint`: `Point` — The point to mark.
- `label`: `str` — The name written beside the marker.
- `marker`: `str` — The matplotlib marker to draw.
- `color`: `str` — The color of the marker.
- `palette`: `FigurePalette` — The colors of the figure.

**Returns:** `LegendEntry` — The legend entry of this endpoint.

**Implementation Details:**
- Key calls: `LegendEntry`, `axes.annotate`, `axes.plot`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:752 (EndpointsLayer.draw)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:749 (EndpointsLayer.draw)`

### Class `ScenePanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L803-L895`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L803-L895) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 4 prod, 0 test

One sub-plot of the figure, defined by the layers it composes and the statistic it
reports about the scene.

#### `ScenePanel.name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L811-L815`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L811-L815) (5 LOC)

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
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.EnvironmentPanel.name`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ConvexSetsPanel.name`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.OptimalPathPanel.name`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:855 (ScenePanel.draw)`

#### `ScenePanel.subtitle`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L818-L823`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L818-L823) (6 LOC)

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
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.EnvironmentPanel.subtitle`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ConvexSetsPanel.subtitle`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.OptimalPathPanel.subtitle`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:865 (ScenePanel.draw)`

#### `ScenePanel.layers`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L826-L830`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L826-L830) (5 LOC)

```python
@abstractmethod
def layers(self) -> Sequence[SceneLayer]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Sequence[SceneLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.EnvironmentPanel.layers`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ConvexSetsPanel.layers`, `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.OptimalPathPanel.layers`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:851 (ScenePanel.draw)`

#### `ScenePanel.draw`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L832-L870`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L832-L870) (39 LOC)

```python
def draw(self, axes: Axes, scene: NavigationScene, palette: FigurePalette, panel_label: str) -> Sequence[LegendEntry]
```

**Explanation:** Renders a single GCS figure panel by calling `self._frame(axes, scene, palette)`, invoking `layer.draw(axes, scene, palette)` for every layer returned by `self.layers()`, and adding the panel title (`panel_label` + `self.name`) and `self.subtitle(scene)`. Returns the aggregated list of `LegendEntry` items.

**Contract (Docstring):** Draw the whole panel.

**Parameters:**
- `axes`: `Axes` — The sub-plot to draw into.
- `scene`: `NavigationScene` — The scene to draw.
- `palette`: `FigurePalette` — The colors to draw with.
- `panel_label`: `str` — The enumerating label the title is prefixed with.

**Returns:** `Sequence[LegendEntry]` — The legend entries the panel's layers contribute.

**Implementation Details:**
- Key calls: `axes.text`, `self.subtitle`, `axes.set_title`, `self.layers`, `layer.draw`, `self._frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1160 (GraphOfConvexSetsFigure._draw_panels)`

#### `ScenePanel._frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L872-L895`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L872-L895) (24 LOC)

```python
def _frame(self, axes: Axes, scene: NavigationScene, palette: FigurePalette) -> None
```

**Explanation:** Give the panel the metric frame every panel shares, so the three read against
each other.

**Parameters:**
- `axes`: `Axes` — The sub-plot to frame.
- `scene`: `NavigationScene` — The scene whose extent the panel is framed to.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `None`

**Implementation Details:**
- Key calls: `axes.spines.values`, `spine.set_visible`, `axes.tick_params`, `axes.set_ylabel`, `axes.set_xlabel`, `axes.set_facecolor`, `axes.set_aspect`, `axes.set_ylim`, `axes.set_xlim`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:848 (ScenePanel.draw)`

### Class `EnvironmentPanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L899-L917`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L899-L917) | **Bases:** `ScenePanel` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 2 test

Shows what the planner is given: the obstacles of the environment and the search
space bounding them.

#### `EnvironmentPanel.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L906-L907`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L906-L907) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'Environment'`.

**Returns:** `str` — The panel's title.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1136 (GraphOfConvexSetsFigure.save)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:538 (test_figure_draws_one_titled_panel_per_stage)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:564 (test_figure_is_saved_as_vector_and_raster)`

#### `EnvironmentPanel.subtitle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L909-L914`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L909-L914) (6 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.subtitle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.subtitle`

#### `EnvironmentPanel.layers`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L916-L917`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L916-L917) (2 LOC)

```python
def layers(self) -> Sequence[SceneLayer]
```

**Explanation:** Implementation defined in source.

**Returns:** `Sequence[SceneLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Key calls: `SearchSpaceLayer`, `ObstacleLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.layers) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.layers`

### Class `ConvexSetsPanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L921-L938`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L921-L938) | **Bases:** `ScenePanel` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 3 test

Shows what the planner builds: free space partitioned into convex sets, and the
graph connecting the sets that touch.

#### `ConvexSetsPanel.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L928-L929`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L928-L929) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'Graph of convex sets'`.

**Returns:** `str` — The panel's title.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1136 (GraphOfConvexSetsFigure.save)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:539 (test_figure_draws_one_titled_panel_per_stage)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:564 (test_figure_is_saved_as_vector_and_raster)`

#### `ConvexSetsPanel.subtitle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L931-L935`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L931-L935) (5 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.subtitle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.subtitle`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:542 (test_figure_draws_one_titled_panel_per_stage)`

#### `ConvexSetsPanel.layers`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L937-L938`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L937-L938) (2 LOC)

```python
def layers(self) -> Sequence[SceneLayer]
```

**Explanation:** Implementation defined in source.

**Returns:** `Sequence[SceneLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Key calls: `ObstacleLayer`, `ConvexSetsLayer`, `AdjacencyLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.layers) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.layers`

### Class `OptimalPathPanel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L942-L961`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L942-L961) | **Bases:** `ScenePanel` | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 2 test

Shows what the planner returns: the minimum-distance path between the queried start
and goal, threading through the convex sets.

#### `OptimalPathPanel.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L949-L950`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L949-L950) (2 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `'Optimal path'`.

**Returns:** `str` — The panel's title.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.name`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1136 (GraphOfConvexSetsFigure.save)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:540 (test_figure_draws_one_titled_panel_per_stage)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:564 (test_figure_is_saved_as_vector_and_raster)`

#### `OptimalPathPanel.subtitle`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L952-L953`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L952-L953) (2 LOC)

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
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.subtitle) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.subtitle`

#### `OptimalPathPanel.layers`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L955-L961`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L955-L961) (7 LOC)

```python
def layers(self) -> Sequence[SceneLayer]
```

**Explanation:** Implementation defined in source.

**Returns:** `Sequence[SceneLayer]` — The layers to draw, in the order they are stacked.

**Implementation Details:**
- Key calls: `ObstacleLayer`, `ConvexSetsLayer`, `PathLayer`, `EndpointsLayer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.layers) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.plotting.ScenePanel.layers`

### Class `PanelArrangement`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L968-L1055`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L968-L1055) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 6 test

How the panels are tiled, chosen so that a wide environment is stacked and a compact
one is placed side by side.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rows` | `int` | *(required)* | Number of panel rows. |
| `columns` | `int` | *(required)* | Number of panel columns. |
| `wide_aspect_ratio` | `float` | `1.4` | Width-to-height ratio above which an environment is considered wide. |
| `maximum_width_inches` | `float` | `10.0` | Largest figure width the arrangement will produce. |
| `preferred_inches_per_meter` | `float` | `0.5` | Scale used unless it would exceed `maximum_width_inches`. |
| `title_inches_per_row` | `float` | `0.75` | Vertical space reserved per row for its panel's title and axis labels. |
| `legend_inches` | `float` | `1.0` | Vertical space reserved for the figure title and the shared legend. |
| `legend_entry_inches` | `float` | `1.6` | Width one legend entry takes, used to decide how many fit on a row. |

#### `PanelArrangement.for_extent`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1015-L1023`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1015-L1023) (9 LOC)

```python
@classmethod
def for_extent(cls, extent: Footprint, panel_count: int) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `extent`: `Footprint` — The x-y extent one panel spans.
- `panel_count`: `int` — Number of panels to tile.

**Returns:** `Self` — The arrangement to tile them with.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1098 (GraphOfConvexSetsFigure.render)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:479 (test_wide_environments_are_stacked_and_compact_ones_are_placed_side_by_side)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:480 (test_wide_environments_are_stacked_and_compact_ones_are_placed_side_by_side)`

#### `PanelArrangement.figure_size`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1025-L1040`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1025-L1040) (16 LOC)

```python
def figure_size(self, extent: Footprint) -> tuple[float, float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `extent`: `Footprint` — The x-y extent one panel spans.

**Returns:** `tuple[float, float]` — The figure's width and height in inches, scaled so that a meter is the same length in every panel.

**Implementation Details:**
- Key calls: `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1052 (PanelArrangement.legend_columns)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1103 (GraphOfConvexSetsFigure.render)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:493 (test_a_meter_is_the_same_length_in_every_panel)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:506 (test_a_legend_too_wide_for_the_figure_wraps_into_even_rows)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:521 (test_a_legend_that_fits_stays_on_one_row)`

#### `PanelArrangement.legend_columns`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1042-L1055`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1042-L1055) (14 LOC)

```python
def legend_columns(self, extent: Footprint, entry_count: int) -> int
```

**Explanation:** Wrap the legend so that a narrow figure does not run it off the page, and spread
the entries evenly over however many rows that takes rather than leaving a last
row with one entry in it.

**Parameters:**
- `extent`: `Footprint` — The x-y extent one panel spans.
- `entry_count`: `int` — Number of legend entries to lay out.

**Returns:** `int` — How many entries to put on one legend row.

**Implementation Details:**
- Key calls: `math.ceil`, `max`, `int`, `self.figure_size`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1119 (GraphOfConvexSetsFigure.render)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:510 (test_a_legend_too_wide_for_the_figure_wraps_into_even_rows)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:511 (test_a_legend_too_wide_for_the_figure_wraps_into_even_rows)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:524 (test_a_legend_that_fits_stays_on_one_row)`

### Class `GraphOfConvexSetsFigure`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1059-L1193`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1059-L1193) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

The three-panel figure of a scene: its environment, its graph of convex sets, and
the optimal path over that graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene` | `NavigationScene` | *(required)* | The scene every panel draws. |
| `theme` | `Theme` | `Theme.LIGHT` | The surface the figure is rendered for. |
| `panels` | `tuple[ScenePanel, ...]` | `field(default_factory=lambda: (EnvironmentPanel(), ConvexSetsPanel(), OptimalPathPanel()))` | The panels to draw, left to right or top to bottom. |
| `dots_per_inch` | `int` | `300` | Resolution of the rendered raster image. |

#### `GraphOfConvexSetsFigure.render`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1091-L1124`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1091-L1124) (34 LOC)

```python
def render(self) -> Figure
```

**Explanation:** Creates and returns a multi-panel Matplotlib `Figure` illustrating the 2D GCS navigation scene: computes subplot layout via `PanelArrangement.for_extent`, applies themed `rc_context` parameters, draws all panels via `_draw_panels`, and attaches a figure-level title and bottom legend.

**Contract (Docstring):** Draw the figure.

**Returns:** `Figure` — The rendered figure, which the caller owns and has to close.

**Implementation Details:**
- Key calls: `plt.rc_context`, `self._rc_parameters`, `plt.subplots`, `arrangement.figure_size`, `self._draw_panels`, `np.atleast_1d(axes_grid).ravel`, `np.atleast_1d`, `figure.suptitle`, `figure.legend`, `arrangement.legend_columns` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1138 (GraphOfConvexSetsFigure.save)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:534 (test_figure_draws_one_titled_panel_per_stage)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_figure.py:552 (test_figure_is_painted_on_its_theme_surface)`

#### `GraphOfConvexSetsFigure.save`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1126-L1145`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1126-L1145) (20 LOC)

```python
def save(self, output_directory: Path) -> list[Path]
```

**Explanation:** Renders the 2D GCS figure via `self.render()`, writes both `.pdf` (vector) and `.png` (raster at `self.dots_per_inch`) into `output_directory` (creating it if needed), closes the Matplotlib figure, and returns the list of written paths.

**Contract (Docstring):** Render the figure and write it as both a vector and a raster file.

**Parameters:**
- `output_directory`: `Path` — Directory the files are written to; created if missing.

**Returns:** `list[Path]` — The written paths.

**Implementation Details:**
- Key calls: `plt.close`, `figure.savefig`, `written.append`, `self.render`, `self.theme.name.lower`, `output_directory.mkdir`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 12)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/cas_view_codecs.py:301 (NumpyCodec.encode)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:217 (RerunAdapter.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_mjcf.py:420 (test_primitive_box_geom_resolves_its_material_texture)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:35 (test_resolves_texture_from_material_name_when_it_is_a_real_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:47 (test_resolves_texture_from_image_filename_when_material_name_is_not_a_file)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:57 (test_resolves_texture_from_image_info_file_path)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_mesh_texture_resolution.py:87 (test_resolves_texture_named_relative_to_its_mesh)` (+7 more)

#### `GraphOfConvexSetsFigure._draw_panels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1147-L1165`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1147-L1165) (19 LOC)

```python
def _draw_panels(self, all_axes: Iterable[Axes], palette: FigurePalette) -> list[LegendEntry]
```

**Explanation:** Draw every panel and collect one legend entry per distinct label.

**Parameters:**
- `all_axes`: `Iterable[Axes]` — The sub-plots, in the order the panels are drawn into them.
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `list[LegendEntry]` — The legend entries of the whole figure.

**Implementation Details:**
- Key calls: `zip`, `self._panel_labels`, `panel.draw`, `seen_labels.add`, `entries.append`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1106 (GraphOfConvexSetsFigure.render)`

#### `GraphOfConvexSetsFigure._panel_labels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1167-L1177`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1167-L1177) (11 LOC)

```python
def _panel_labels(self) -> list[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[str]` — The enumerating labels the panel titles are prefixed with.

**Implementation Details:**
- Key calls: `itertools.islice`, `chr`, `range`, `ord`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1159 (GraphOfConvexSetsFigure._draw_panels)`

#### `GraphOfConvexSetsFigure._rc_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:L1179-L1193`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py#L1179-L1193) (15 LOC)

```python
def _rc_parameters(self, palette: FigurePalette) -> dict[str, object]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `palette`: `FigurePalette` — The colors to draw with.

**Returns:** `dict[str, object]` — The matplotlib settings the figure is rendered under, applied in a context so that no global state is changed.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/plotting.py:1099 (GraphOfConvexSetsFigure.render)`
