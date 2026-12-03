[Master Index](../../../README.md) / [Package Guide (`experiments`)](../../README.md)

# Module `experiments.free_space_volume_estimation`

- **Source:** [`experiments/src/experiments/free_space_volume_estimation.py`](../../../../../experiments/src/experiments/free_space_volume_estimation.py) (291 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 1 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements mesh-accurate Monte Carlo free-space volume estimation (`MonteCarloFreeSpaceSampler`, `ObstacleContainmentChecker`) consumed by `graph_of_convex_sets_experiments`. Uses watertight obstacle meshes directly or VHACD convex decompositions (`VHACDMeshDecomposer`) for non-watertight meshes, reuses identical deterministic 3D sample points to bound both true free volume and Drake `HPolyhedron` IRIS region union coverage, and returns Wilson-score confidence intervals as `VolumeBound` objects.

> **Module docstring:** Monte Carlo estimation of free-space volume.

Used by `experiments.graph_of_convex_sets_experiments` as a mesh-accurate ground
truth for how much free space an environment actually has, and to score how much of
that free space a set of convex regions (e.g. IRIS regions grown by
`semantic_digital_twin.world_description.graph_of_convex_sets.polygons.GraphOfConvexPolygons`)
covers.

Sampling is used only where no closed form exists: the volume of a union of possibly
overlapping obstacle meshes, and the volume of a union of possibly overlapping convex
regions. Both are reported as confidence-interval bounds rather than point estimates.

## Contents

- **Top-Level Functions:** [`_default_mesh_decomposer`](#_default_mesh_decomposer)
- **Classes:** [`ObstacleContainmentChecker`](#class-obstaclecontainmentchecker) (2 methods), [`MonteCarloFreeSpaceSampler`](#class-montecarlofreespacesampler) (8 methods)

## Top-Level Functions

### `_default_mesh_decomposer`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L43-L49`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L43-L49) (7 LOC)

```python
def _default_mesh_decomposer() -> VHACDMeshDecomposer
```

**Explanation:** Implementation defined in source.

**Returns:** `VHACDMeshDecomposer` — A VHACD decomposer tuned for fast approximate containment testing rather than artifact-quality decomposition, since it runs once per non-watertight obstacle at benchmark time.

**Implementation Details:**
- Key calls: `VHACDMeshDecomposer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:106 (ObstacleContainmentChecker.for_shape)`

## Classes

### Class `ObstacleContainmentChecker`

**Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L56-L126`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L56-L126) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Checks whether world-frame points fall inside a single obstacle shape.

Uses the shape's own mesh directly when it is watertight (exact). Otherwise, since
`trimesh.Trimesh.contains` is only reliable on a closed manifold, the shape is
convex-decomposed (the same VHACD decomposition already used elsewhere in this
codebase, e.g. as `semantic_digital_twin.world.World`'s default mesh
decomposer) into watertight convex pieces, and a point counts as contained if it
falls in any of them. This is tighter than falling back to the shape's full bounding
box, since a decomposed piece cannot extend past the shape's own extent the way an
axis-aligned box around a hollow or L-shaped obstacle would.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_meshes` | `list[trimesh.Trimesh]` | *(required)* | One or more watertight meshes covering the obstacle, expressed in the target frame (the original mesh if it was already watertight, or its convex-decomposed pieces otherwise). |
| `world_bounding_box` | `VolumetricBoundingBox` | *(required)* | The obstacle's bounding box, expressed in the target frame; used only if decomposition itself yields no pieces. |

#### `ObstacleContainmentChecker.for_shape`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L84-L111`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L84-L111) (28 LOC)

```python
@classmethod
def for_shape(cls, shape: Shape, target_frame: KinematicStructureEntity, mesh_decomposer: MeshDecomposer | None=None) -> ObstacleContainmentChecker
```

**Explanation:** Factory that constructs an `ObstacleContainmentChecker` for a `Shape` expressed in `target_frame`. Transforms the shape's local bounding box to `target_frame` and retrieves `shape.mesh_in_frame(target_frame)`; if the mesh is already watertight it is used directly for exact containment tests, otherwise the shape is decomposed into watertight convex pieces using `mesh_decomposer` (defaulting to a fast VHACD decomposer with 8 hulls and 20,000 voxel resolution).

**Contract (Docstring):** Build a containment checker for *shape*, expressed relative to *target_frame*.

**Parameters:**
- `shape`: `Shape` — The obstacle shape to test points against.
- `target_frame`: `KinematicStructureEntity` — The frame the checker's `contains` points are expressed in.
- `mesh_decomposer`: `MeshDecomposer | None` = `None` — Decomposer used when the shape's own mesh is not watertight; defaults to a VHACD decomposer tuned for speed.

**Returns:** `ObstacleContainmentChecker`

**Implementation Details:**
- Key calls: `cls`, `piece.mesh_in_frame`, `decomposer.apply_to_shape`, `_default_mesh_decomposer`, `shape.mesh_in_frame`, `shape.local_frame_bounding_box.transform_to_origin`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:201 (MonteCarloFreeSpaceSampler.for_obstacle_shapes)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:54 (test_watertight_mesh_containment_matches_the_real_geometry)`, `test/experiments_test/test_free_space_volume_estimation.py:92 (test_non_watertight_mesh_is_convex_decomposed_instead_of_using_its_bounding_box)`, `test/experiments_test/test_free_space_volume_estimation.py:126 (test_decomposition_yielding_no_pieces_falls_back_to_the_bounding_box)`, `test/experiments_test/test_free_space_volume_estimation.py:192 (test_free_volume_bound_of_a_fully_occupied_scene_is_zero_at_the_lower_end)`

#### `ObstacleContainmentChecker.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L113-L126`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L113-L126) (14 LOC)

```python
def contains(self, points: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `points`: `np.ndarray` — An `(N, 3)` array of points expressed in the target frame.

**Returns:** `np.ndarray` — A boolean `(N,)` array, `True` where the obstacle contains the point.

**Implementation Details:**
- Key calls: `mesh.contains`, `np.zeros`, `len`, `self.world_bounding_box.to_array_bounds`, `np.all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `experiments/src/experiments/free_space_volume_estimation.py:237 (MonteCarloFreeSpaceSampler.occupied_mask)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:58 (test_watertight_mesh_containment_matches_the_real_geometry)`, `test/experiments_test/test_free_space_volume_estimation.py:99 (test_non_watertight_mesh_is_convex_decomposed_instead_of_using_its_bounding_box)`, `test/experiments_test/test_free_space_volume_estimation.py:104 (test_non_watertight_mesh_is_convex_decomposed_instead_of_using_its_bounding_box)`, `test/experiments_test/test_free_space_volume_estimation.py:133 (test_decomposition_yielding_no_pieces_falls_back_to_the_bounding_box)`

### Class `MonteCarloFreeSpaceSampler`

**Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L133-L291`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L133-L291) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 8 test

Estimates free-space volume by uniformly sampling points inside a search-space
bounding box and classifying them against real obstacle geometry.

The same sample points are reused to score how much of that free space a set of
convex regions covers (`region_coverage_bound`), so the two quantities are
directly comparable. Both are reported as Wilson-score confidence-interval bounds,
since neither has a closed-form volume when the underlying obstacles or regions
overlap.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `search_space_bounding_box` | `VolumetricBoundingBox` | *(required)* | The volume to sample points within. |
| `obstacle_containment_checkers` | `list[ObstacleContainmentChecker]` | `field(default_factory=list)` | Containment checkers for every obstacle in the scene. |
| `sample_count` | `int` | `2000` | Number of points to sample.  `region_coverage_bound` costs `O(sample_count * region_count)` Drake point- in-set queries, so this is a tradeoff between confidence-interval width and runtime. |
| `confidence_level` | `float` | `0.95` | Confidence level used for every Wilson-score interval this sampler produces. |
| `random_seed` | `int` | `0` | Seed for the sample points, so repeated runs over the same scene are comparable. |

#### `MonteCarloFreeSpaceSampler.for_obstacle_shapes`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L176-L207`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L176-L207) (32 LOC)

```python
@classmethod
def for_obstacle_shapes(cls, search_space_bounding_box: VolumetricBoundingBox, obstacle_shapes: Sequence[Shape], target_frame: KinematicStructureEntity, sample_count: int=2000, confidence_level: float=0.95, random_seed: int=0) -> MonteCarloFreeSpaceSampler
```

**Explanation:** Convenience constructor that builds an `ObstacleContainmentChecker.for_shape(shape, target_frame)` for every collision shape in `obstacle_shapes` and binds them with `search_space_bounding_box`, `sample_count`, `confidence_level`, and `random_seed` into a `MonteCarloFreeSpaceSampler`.

**Contract (Docstring):** Build a sampler from raw obstacle shapes, expressed relative to *target_frame*.

**Parameters:**
- `search_space_bounding_box`: `VolumetricBoundingBox` — The volume to sample points within.
- `obstacle_shapes`: `Sequence[Shape]` — The obstacle shapes to build containment checkers for.
- `target_frame`: `KinematicStructureEntity` — The frame *obstacle_shapes* and the sample points are expressed in.
- `sample_count`: `int` = `2000` — Number of points to sample.
- `confidence_level`: `float` = `0.95` — Confidence level used for every Wilson-score interval this sampler produces.
- `random_seed`: `int` = `0` — Seed for the sample points, so repeated runs over the same scene are comparable.

**Returns:** `MonteCarloFreeSpaceSampler`

**Implementation Details:**
- Key calls: `cls`, `ObstacleContainmentChecker.for_shape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:444 (GraphOfConvexSetsFreespaceBenchmark.run)`

#### `MonteCarloFreeSpaceSampler.search_space_volume`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L210-L215`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L210-L215) (6 LOC)

```python
@cached_property
def search_space_volume(self) -> float
```

**Explanation:** Cached property returning `float(np.prod(bounds.upper - bounds.lower))`.

**Returns:** `float` — The volume of `search_space_bounding_box`.

**Implementation Details:**
- Key calls: `float`, `np.prod`, `self.search_space_bounding_box.to_array_bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:267 (MonteCarloFreeSpaceSampler._volume_bound_for_count)`, `experiments/src/experiments/free_space_volume_estimation.py:266 (MonteCarloFreeSpaceSampler._volume_bound_for_count)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:183 (test_free_volume_bound_of_an_empty_scene_brackets_the_full_search_space)`, `test/experiments_test/test_free_space_volume_estimation.py:184 (test_free_volume_bound_of_an_empty_scene_brackets_the_full_search_space)`, `test/experiments_test/test_free_space_volume_estimation.py:201 (test_free_volume_bound_of_a_fully_occupied_scene_is_zero_at_the_lower_end)`

#### `MonteCarloFreeSpaceSampler.sample_points`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L218-L226`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L218-L226) (9 LOC)

```python
@cached_property
def sample_points(self) -> np.ndarray
```

**Explanation:** Cached property returning `rng.uniform(bounds.lower, bounds.upper, size=(self.sample_count, 3))`.

**Returns:** `np.ndarray` — `sample_count` points drawn uniformly from `search_space_bounding_box`, deterministic for a fixed `random_seed`.

**Implementation Details:**
- Key calls: `rng.uniform`, `np.random.default_rng`, `self.search_space_bounding_box.to_array_bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:234 (MonteCarloFreeSpaceSampler.occupied_mask)`, `experiments/src/experiments/free_space_volume_estimation.py:256 (MonteCarloFreeSpaceSampler.region_coverage_bound)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:223 (test_sample_points_are_deterministic_for_a_fixed_seed)`

#### `MonteCarloFreeSpaceSampler.occupied_mask`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L229-L238`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L229-L238) (10 LOC)

```python
@cached_property
def occupied_mask(self) -> np.ndarray
```

**Explanation:** Cached property returning `occupied`.

**Returns:** `np.ndarray` — A boolean `(sample_count,)` array, `True` where the sample point falls inside any obstacle.

**Implementation Details:**
- Key calls: `containment_checker.contains`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:245 (MonteCarloFreeSpaceSampler.free_volume_bound)`

#### `MonteCarloFreeSpaceSampler.free_volume_bound`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L240-L246`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L240-L246) (7 LOC)

```python
def free_volume_bound(self) -> VolumeBound
```

**Explanation:** Implementation defined in source.

**Returns:** `VolumeBound` — A confidence-interval bound on the true free-space volume, from the fraction of sample points that fell outside every obstacle.

**Implementation Details:**
- Key calls: `self._volume_bound_for_count`, `int`, `np.count_nonzero`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:449 (GraphOfConvexSetsFreespaceBenchmark.run)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:180 (test_free_volume_bound_of_an_empty_scene_brackets_the_full_search_space)`, `test/experiments_test/test_free_space_volume_estimation.py:198 (test_free_volume_bound_of_a_fully_occupied_scene_is_zero_at_the_lower_end)`

#### `MonteCarloFreeSpaceSampler.region_coverage_bound`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L248-L259`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L248-L259) (12 LOC)

```python
def region_coverage_bound(self, regions: Sequence[HPolyhedron]) -> VolumeBound
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `regions`: `Sequence[HPolyhedron]` — Convex regions to test sample points against.

**Returns:** `VolumeBound` — A confidence-interval bound on the volume covered by the union of *regions*, from the same sample points used by `free_volume_bound`.

**Implementation Details:**
- Key calls: `self._volume_bound_for_count`, `sum`, `any`, `region.PointInSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:470 (GraphOfConvexSetsFreespaceBenchmark.run)`

#### `MonteCarloFreeSpaceSampler._volume_bound_for_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L261-L268`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L261-L268) (8 LOC)

```python
def _volume_bound_for_count(self, success_count: int) -> VolumeBound
```

**Explanation:** Converts an observed Monte Carlo Bernoulli `success_count` out of `self.sample_count` into a `VolumeBound` by computing the two-sided `wilson_score_interval` at `self.confidence_level` and scaling both proportion endpoints by `self.search_space_volume`.

**Parameters:**
- `success_count`: `int`

**Returns:** `VolumeBound`

**Implementation Details:**
- Key calls: `VolumeBound`, `self.wilson_score_interval`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:246 (MonteCarloFreeSpaceSampler.free_volume_bound)`, `experiments/src/experiments/free_space_volume_estimation.py:259 (MonteCarloFreeSpaceSampler.region_coverage_bound)`

#### `MonteCarloFreeSpaceSampler.wilson_score_interval`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/free_space_volume_estimation.py:L271-L291`](../../../../../experiments/src/experiments/free_space_volume_estimation.py#L271-L291) (21 LOC)

```python
@staticmethod
def wilson_score_interval(success_count: int, total: int, confidence_level: float) -> tuple[float, float]
```

**Explanation:** Wilson score confidence interval for the true proportion of successes among
*total* Bernoulli trials, following :cite:t:`wilson1927probable`.

**Parameters:**
- `success_count`: `int` — Number of observed successes.
- `total`: `int` — Number of trials.
- `confidence_level`: `float` — Two-sided confidence level, e.g. `0.95`.

**Returns:** `tuple[float, float]` — The `(lower, upper)` bounds on the true proportion, each clipped to `[0, 1]`.

**Implementation Details:**
- Key calls: `min`, `max`, `math.sqrt`, `statistics.NormalDist().inv_cdf`, `statistics.NormalDist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `experiments/src/experiments/free_space_volume_estimation.py:262 (MonteCarloFreeSpaceSampler._volume_bound_for_count)`
- Test references: `test/experiments_test/test_free_space_volume_estimation.py:141 (test_wilson_score_interval_matches_known_reference_values)`, `test/experiments_test/test_free_space_volume_estimation.py:150 (test_wilson_score_interval_clips_zero_successes_at_zero)`, `test/experiments_test/test_free_space_volume_estimation.py:158 (test_wilson_score_interval_clips_all_successes_at_one)`
