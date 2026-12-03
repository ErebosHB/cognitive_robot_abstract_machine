[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.world_description.graph_of_convex_sets.polygons`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py) (459 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 10 classes, 4 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Implements `GraphOfConvexPolygons` using Drake's IRIS algorithm to grow 3D convex `HPolyhedron` free-space regions around seed points and solve continuous minimum-length paths via `GcsTrajectoryOptimization`.

> **Module docstring:** Graphs of convex sets whose nodes are convex polytopes grown by IRIS around seed points.

## Contents

- **Top-Level Functions:** [`_default_iris_options`](#_default_iris_options), [`_validate_and_convert_domain`](#_validate_and_convert_domain), [`_bloat_convex_hull_points`](#_bloat_convex_hull_points), [`_shape_to_convex_set`](#_shape_to_convex_set)
- **Classes:** [`_MockedConvexSet`](#class-_mockedconvexset) (0 methods), [`_MockedHPolyhedron`](#class-_mockedhpolyhedron) (0 methods), [`_MockedIris`](#class-_mockediris) (0 methods), [`_MockedIrisOptions`](#class-_mockedirisoptions) (0 methods), [`_MockedPoint`](#class-_mockedpoint) (0 methods), [`_MockedVPolytope`](#class-_mockedvpolytope) (0 methods), [`_MockedGcsTrajectoryOptimization`](#class-_mockedgcstrajectoryoptimization) (0 methods), [`_MockedSubgraph`](#class-_mockedsubgraph) (0 methods), [`IrisSeedingSettings`](#class-irisseedingsettings) (1 methods), [`GraphOfConvexPolygons`](#class-graphofconvexpolygons) (4 methods)

## Top-Level Functions

### `_default_iris_options`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L141-L152`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L141-L152) (12 LOC)

```python
def _default_iris_options() -> IrisOptions
```

**Explanation:** Build the default `IrisOptions` used by `GraphOfConvexPolygons`.

**Returns:** `IrisOptions` — IRIS options with a bounded iteration count so a single region-growth call cannot dominate build time on large scenes.

**Implementation Details:**
- Key calls: `IrisOptions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:180 (IrisSeedingSettings)`

### `_validate_and_convert_domain`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L211-L228`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L211-L228) (18 LOC)

```python
def _validate_and_convert_domain(search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3]) -> HPolyhedron
```

**Explanation:** Convert a search space into the single, finite `HPolyhedron` domain IRIS grows
regions within.

**Parameters:**
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The search space to convert.

**Returns:** `HPolyhedron` — Returns `HPolyhedron.MakeBox(bounds.lower, bounds.upper)`.

**Implementation Details:**
- Key calls: `HPolyhedron.MakeBox`, `np.all`, `np.isfinite`, `UnboundedSearchSpaceError`, `boxes[0].to_array_bounds`, `len`
- Raises: `UnboundedSearchSpaceError` (If `search_space` is not exactly one finite bounding box.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:375 (GraphOfConvexPolygons.from_world)`

### `_bloat_convex_hull_points`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L231-L253`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L231-L253) (23 LOC)

```python
def _bloat_convex_hull_points(vertices: np.ndarray, bloat_x: float, bloat_y: float) -> np.ndarray
```

**Explanation:** Expand a convex point set by `(bloat_x, bloat_y, 0)` via a Minkowski sum with an
axis-aligned box.

The sum of two convex sets is the convex hull of the pairwise sums of their
vertices; since a `VPolytope`'s vertices do not have to be minimal, returning the
union of four shifted copies (one per corner of the thin box) is sufficient without
computing the hull explicitly.

**Parameters:**
- `vertices`: `np.ndarray` — The point set to expand.
- `bloat_x`: `float` — Half-extent to add in x.
- `bloat_y`: `float` — Half-extent to add in y.

**Returns:** `np.ndarray` — The expanded point set.

**Implementation Details:**
- Key calls: `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:276 (_shape_to_convex_set)`

### `_shape_to_convex_set`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L256-L283`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L256-L283) (28 LOC)

```python
def _shape_to_convex_set(shape: Shape, target_frame: KinematicStructureEntity, bloat_x: float, bloat_y: float) -> ConvexSet
```

**Explanation:** Converts a collision `Shape` into a Drake `ConvexSet` expressed in `target_frame`: if `shape.mesh_in_frame(target_frame)` is convex, it bloats the vertices in x/y via `_bloat_convex_hull_points` and returns a `VPolytope`; otherwise it transforms and bloats the shape's `local_frame_bounding_box` and returns an axis-aligned `HPolyhedron.MakeBox`.

**Contract (Docstring):** Convert a collision shape into an exact convex set when its mesh is convex, falling
back to its axis-aligned bounding box otherwise.

**Parameters:**
- `shape`: `Shape` — The collision shape to convert.
- `target_frame`: `KinematicStructureEntity` — The frame to express the result in.
- `bloat_x`: `float` — Amount to expand the result in x.
- `bloat_y`: `float` — Amount to expand the result in y.

**Returns:** `ConvexSet` — A `VPolytope` built from the shape's own mesh if it is convex, or an `HPolyhedron` bounding box otherwise.

**Implementation Details:**
- Key calls: `HPolyhedron.MakeBox`, `bounding_box.to_array_bounds`, `shape.local_frame_bounding_box.transform_to_origin(HomogeneousTransformationMatrix(reference_frame=target_frame)).bloat`, `shape.local_frame_bounding_box.transform_to_origin`, `HomogeneousTransformationMatrix`, `_bloat_convex_hull_points`, `VPolytope`, `shape.mesh_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:384 (GraphOfConvexPolygons.from_world)`

## Classes

### Class `_MockedConvexSet`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L54-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L54-L57) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for ConvexSet in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedHPolyhedron`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L61-L64`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L61-L64) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for HPolyhedron in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedIris`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L68-L71`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L68-L71) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for the Iris function in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedIrisOptions`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L75-L78`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L75-L78) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for IrisOptions in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedPoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L82-L85`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L82-L85) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for Point in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedVPolytope`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L89-L92`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L89-L92) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for VPolytope in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedGcsTrajectoryOptimization`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L96-L99`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L96-L99) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for GcsTrajectoryOptimization in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MockedSubgraph`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L103-L106`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L103-L106) | **Bases:** `MockedClass` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Mocked class for GcsTrajectoryOptimization.Subgraph in pydrake.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IrisSeedingSettings`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L156-L208`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L156-L208) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Settings controlling how many IRIS regions `GraphOfConvexPolygons` grows, and
from where.

Drake's IRIS grows one convex region at a time from a single seed point, so
covering a scene requires calling it repeatedly from different seeds. Seeding here
is a simple, deterministic coverage heuristic (a regular grid), not a tuned or
optimal strategy: a production seeding strategy (e.g. clique-cover-based, or seeded
from known robot poses via `extra_seed_points` on
`GraphOfConvexPolygons.from_world`) would likely produce a different, more
efficient region layout.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grid_resolution` | `int` | `5` | Number of candidate seed points per axis in the coverage grid. |
| `max_regions` | `int` | `40` | Upper bound on the number of IRIS regions grown. |
| `iris_options` | `IrisOptions` | `field(default_factory=_default_iris_options)` | Options forwarded to every `pydrake.geometry.optimization.Iris` call. |

#### `IrisSeedingSettings.coverage_grid_seeds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L185-L208`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L185-L208) (24 LOC)

```python
def coverage_grid_seeds(self, lower: Point3, upper: Point3) -> list[Point3]
```

**Explanation:** Build a regular grid of candidate seed points strictly inside the axis-aligned
box spanned by `lower` and `upper`.

**Parameters:**
- `lower`: `Point3` — Lower corner of the region to seed.
- `upper`: `Point3` — Upper corner of the region to seed, in `lower`'s reference frame.

**Returns:** `list[Point3]` — `grid_resolution` candidate seed points per axis.

**Implementation Details:**
- Key calls: `Point3`, `np.stack(grid, axis=-1).reshape`, `np.stack`, `np.meshgrid`, `np.linspace`, `range`, `upper.to_np`, `lower.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:390 (GraphOfConvexPolygons.from_world)`

### Class `GraphOfConvexPolygons`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L287-L459`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L287-L459) | **Bases:** `GraphOfConvexSets[Point3, BoundingBoxCollection[VolumetricBoundingBox, Point3]]` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 15 test

A graph of convex sets whose regions are grown by Drake's IRIS algorithm and solved
with Drake's `GcsTrajectoryOptimization` (:cite:t:`marcucci2022shortest`).

Unlike `semantic_digital_twin.world_description.graph_of_convex_sets.boxes.VolumetricGraphOfBoundingBoxes`,
which exhaustively partitions free space into many small axis-aligned boxes, IRIS
covers free space with a handful of large, non-axis-aligned convex regions -- a
sufficient cover for solving path queries, not a complete map of free space (some
free points may not be covered by any region, in which case `path_from_to`
returns None for them rather than raising, since they are not necessarily
occupied).

Region growth (in `from_world`) is the expensive part of building this
class; once built, `path_from_to` can be called repeatedly and cheaply for
different start/goal pairs, since only the per-query endpoint subgraphs are added
and removed rather than rebuilding the whole graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `obstacles` | `list[ConvexSet]` | `field(default_factory=list)` | The obstacle convex sets every region was grown to avoid, expressed relative to `world.root`.  Each collision shape with a convex mesh is used exactly (as a `VPolytope`); shapes with a non-convex mesh fall back to an axis-aligned bounding box (`HPolyhedron`). |
| `regions` | `list[HPolyhedron]` | `field(default_factory=list)` | The IRIS regions covering the search space. |
| `_trajectory_optimization` | `GcsTrajectoryOptimization` | `field(default_factory=lambda: GcsTrajectoryOptimization(3))` | The persistent trajectory-optimization instance holding the region subgraph and, while a query is in flight, its source/target point subgraphs. |
| `_region_subgraph` | `Subgraph \| None` | `None` | The subgraph spanning `regions`, built once in `from_world` and reused by every `path_from_to` query. |
| `_query_subgraphs` | `tuple[Subgraph, Subgraph] \| None` | `None` | The current query's `(source, target)` point subgraphs, or None between queries. |

#### `GraphOfConvexPolygons.region_count`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L342-L346`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L342-L346) (5 LOC)

```python
@property
def region_count(self) -> int
```

**Explanation:** Property returning the number of IRIS convex polytope regions (`len(self.regions)`) currently stored in this graph.

**Returns:** `int` — The number of IRIS regions in this graph.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `experiments/src/experiments/graph_of_convex_sets_experiments.py:515 (GraphOfConvexSetsFreespaceBenchmark.run)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:132 (TestGraphOfConvexPolygons.test_from_world_grows_at_least_one_region)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:135 (TestGraphOfConvexPolygons.test_from_world_grows_at_least_one_region)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:227 (TestGraphOfConvexPolygons.test_extra_seed_points_are_seeded_before_the_coverage_grid)`

#### `GraphOfConvexPolygons.from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L349-L410`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L349-L410) (62 LOC)

```python
@classmethod
def from_world(cls, world: World, search_space: BoundingBoxCollection[VolumetricBoundingBox, Point3], bloat_obstacles: float=0.0, seeding_settings: IrisSeedingSettings | None=None, extra_seed_points: Sequence[Point3]=()) -> GraphOfConvexPolygons
```

**Explanation:** Builds a 3D `GraphOfConvexPolygons` over a finite single-box `search_space` using Drake's IRIS algorithm: extracts obstacle collision shapes as convex sets (`_shape_to_convex_set`), iterates over `extra_seed_points` plus a regular coverage grid (`settings.coverage_grid_seeds`), skips seeds inside obstacles or already-grown regions, and grows up to `settings.max_regions` `HPolyhedron` regions via `Iris(...)`. Registers the regions in `self._trajectory_optimization` with order-1 Bezier curves and path-length cost.

**Contract (Docstring):** Grow IRIS regions covering the free space of *world* within *search_space*.

**Parameters:**
- `world`: `World` — The belief state to plan in.
- `search_space`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The navigable search volume; must consist of exactly one finite bounding box (see `UnboundedSearchSpaceError`).
- `bloat_obstacles`: `float` = `0.0` — Amount to expand each obstacle in x/y, closing gaps between the individual panel shapes that make up a single piece of furniture (mirrors `GraphOfBoundingBoxes`'s bloat parameter).
- `seeding_settings`: `IrisSeedingSettings | None` = `None` — IRIS seeding strategy and options; defaults to `IrisSeedingSettings`'s defaults.
- `extra_seed_points`: `Sequence[Point3]` = `()` — Points to seed a region from first, before the regular coverage grid -- e.g. known robot poses that should be covered by a region even if the grid would otherwise miss them.

**Returns:** `GraphOfConvexPolygons` — A graph ready to answer repeated `path_from_to` queries.

**Implementation Details:**
- Key calls: `result._trajectory_optimization.AddPathLengthCost`, `result._trajectory_optimization.AddRegions`, `len`, `world.transform(seed_point, world.root).to_np`, `world.transform`, `any`, `obstacle.PointInSet`, `region.PointInSet`, `regions.append`, `Iris` (+8 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 13)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:462 (GraphOfConvexSetsFreespaceBenchmark.run._grow_convex_polygons)`
- Test references: `test/conftest.py:310 (cylinder_bot_world)`, `test/conftest.py:499 (cylinder_bot_diff_world)`, `test/conftest.py:549 (world_with_urdf_factory)`, `test/semantic_digital_twin_test/test_robots/test_drive_connection_type.py:40 (test_a_mobile_base_of_a_robot_attached_without_a_drive_has_no_drive)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:60 (_worlds_of_supported_robots_setup)` (+8 more)

#### `GraphOfConvexPolygons.path_from_to`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L412-L452`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L412-L452) (41 LOC)

```python
def path_from_to(self, start: Point3, goal: Point3) -> list[Point3] | None
```

**Explanation:** Plans a continuous collision-free path from `start` to `goal` using Drake's `GcsTrajectoryOptimization`: transforms endpoints into `self.world.root`, raises `PointOccupiedError` if either lies in an obstacle, clears prior query subgraphs (`_clear_previous_query`), attaches zero-order source/target subgraphs connected to `self._region_subgraph`, and solves with `SolvePath`. Returns `[start] + interior_waypoints + [goal]` sampled at trajectory segment breakpoints, or `None` if optimization fails. Currently only exercised in tests.

**Contract (Docstring):** Calculate a connected path from a start pose to a goal pose.

**Parameters:**
- `start`: `Point3` — The start pose.
- `goal`: `Point3` — The goal pose.

**Returns:** `list[Point3] | None` — The path as a sequence of points to navigate to, or None if no region covers a path between them.

**Implementation Details:**
- Mutates state: `self._query_subgraphs`
- Key calls: `Point3`, `trajectory.value(t).flatten`, `trajectory.value`, `trajectory.get_segment_times`, `result.is_success`, `self._trajectory_optimization.SolvePath`, `self._trajectory_optimization.AddEdges`, `self._trajectory_optimization.AddRegions`, `Point`, `self._clear_previous_query` (+6 more)
- Raises: `PointOccupiedError` (If `start` or `goal` lies inside an obstacle.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (11 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `semantic_digital_twin.world_description.graph_of_convex_sets.base.GraphOfConvexSets.path_from_to`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:128 (test_reachability)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:740 (test_planar_free_space_lays_its_path_on_the_surface_top)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:803 (test_path_from_to_answers_every_waypoint_in_the_search_spaces_frame)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:859 (test_path_from_to_rejects_a_point_outside_the_search_space)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:875 (test_path_from_to_rejects_a_point_inside_an_obstacle)` (+6 more)

#### `GraphOfConvexPolygons._clear_previous_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:L454-L459`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py#L454-L459) (6 LOC)

```python
def _clear_previous_query(self) -> None
```

**Explanation:** Removes the previously added source and target query subgraphs from `self._trajectory_optimization` via `RemoveSubgraph` and resets `self._query_subgraphs` to `None` so repeated `path_from_to` calls do not leak stale nodes.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._query_subgraphs`
- Key calls: `self._trajectory_optimization.RemoveSubgraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:430 (GraphOfConvexPolygons.path_from_to)`
