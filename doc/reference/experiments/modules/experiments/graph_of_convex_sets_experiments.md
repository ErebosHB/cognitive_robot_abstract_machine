[Master Index](../../../README.md) / [Package Guide (`experiments`)](../../README.md)

# Module `experiments.graph_of_convex_sets_experiments`

- **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py) (774 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 2 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

End-to-end benchmark (`python -m experiments.graph_of_convex_sets_experiments`) comparing `VolumetricGraphOfBoundingBoxes` (exact disjoint box subtraction + R-tree connectivity) against `GraphOfConvexPolygons` (Drake IRIS convex regions) across ROS URDF environments (`BenchmarkedUrdfEnvironment`), PartNet-Mobility articulated models, and optional Hugging Face `nvidia/SAGE-10k` scenes. Times world loading, disjoint subtraction, materialization, connectivity, end-to-end box construction, and IRIS region growth, and evaluates volume coverage bounds via `MonteCarloFreeSpaceSampler`.

> **Module docstring:** End-to-end performance benchmark for the Graph of Convex Sets (GCS) free- space
pipeline, covering three families of environments:

  * **URDF environments** — the descriptions of `BenchmarkedUrdfEnvironment`,
    loaded from their ROS packages via `URDFParser`.

  * **PartNet-Mobility scenes** — articulated objects loaded from
    `~/partnet-mobility-dataset` via `PartNetMobilityDatasetLoader`.

  * **Sage10k scenes** — real, multi-room scenes (walls, doors, furniture from PLY
    meshes) downloaded from the `nvidia/SAGE-10k` dataset on Hugging Face via
    `Sage10kDatasetLoader`. Optional and off by default, since loading a scene's
    meshes typically takes minutes: `--sage10k-count` benchmarks scenes from the
    curated `Sage10kActionableScenes`, and `--sage10k-random-count` benchmarks
    additional scenes sampled at random from the full, uncurated dataset.

For all three, the navigable search space is the minimal box covering every obstacle in
the scene, widened by 1 m in x and y (see
`GraphOfConvexSetsFreespaceBenchmark._compute_minimal_search_space`).

For every environment, both GCS implementations are benchmarked and compared against
a mesh-accurate free-space ground truth:

  * `VolumetricGraphOfBoundingBoxes` exhaustively partitions free space into disjoint
    axis-aligned boxes; its own volume is an exact, always-valid lower bound on the
    true free volume (obstacle bounding boxes only ever over-approximate the real
    geometry).

  * `GraphOfConvexPolygons` grows a handful of possibly-overlapping IRIS
    regions; since their union has no closed-form volume, it is scored via
    `experiments.free_space_volume_estimation.MonteCarloFreeSpaceSampler`
    against the same sample points used for the ground truth.

Results are collected into `GraphOfConvexSetsFreespaceExperimentResult`
rows and printed as a Typst `#table` block.  All timing columns report
wall-clock milliseconds; repeated phases show mean ± standard deviation over
three runs.

Run with::

    python -m experiments.graph_of_convex_sets_experiments

## Contents

- **Top-Level Functions:** [`_parse_arguments`](#_parse_arguments), [`main`](#main)
- **Classes:** [`BenchmarkedUrdfEnvironment`](#class-benchmarkedurdfenvironment) (0 methods), [`GraphOfConvexSetsFreespaceExperimentResult`](#class-graphofconvexsetsfreespaceexperimentresult) (0 methods), [`GraphOfConvexSetsFreespaceBenchmark`](#class-graphofconvexsetsfreespacebenchmark) (11 methods)

## Top-Level Functions

### `_parse_arguments`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L668-L701`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L668-L701) (34 LOC)

```python
def _parse_arguments() -> argparse.Namespace
```

**Explanation:** Parses CLI options for the GCS free-space benchmark: `--sage10k-count` (curated actionable Sage10k scenes, default 0), `--sage10k-random-count` (randomly sampled uncurated Hugging Face scenes, default 0), and `--sage10k-random-seed` (default 42).

**Contract (Docstring):** Parse command-line arguments selecting how many Sage10k scenes to benchmark.

**Returns:** `argparse.Namespace` — The parsed arguments.

**Implementation Details:**
- Key calls: `parser.parse_args`, `parser.add_argument`, `range`, `len`, `argparse.ArgumentParser`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:714 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L704-L770`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L704-L770) (67 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.graph_of_convex_sets_experiments`) that benchmarks all 4 `BenchmarkedUrdfEnvironment` files, the first 10 `PartNetMobilityDatasetLoader` models, and any requested curated or randomly sampled Sage10k scenes (catching and warning on malformed uncurated scenes), then prints the combined `ExperimentsTable` as a Typst table.

**Contract (Docstring):** Benchmark all URDF environments, the first 10 PartNet-Mobility models, and
optionally some Sage10k scenes (see `--sage10k-count` and ``--sage10k-random-
count``).

Results are collected into a single `ExperimentsTable` and printed as a Typst
`#table` block ready for inclusion in a scientific article. Progress is tracked
via tqdm progress bars.

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(table).render_table`, `TypstRenderer`, `ExperimentsTable`, `Sage10kDatasetLoader.available_scenes`, `random.Random(arguments.sage10k_random_seed).sample`, `random.Random`, `tqdm.tqdm`, `GraphOfConvexSetsFreespaceBenchmark.environment_name_for_sage10k_url`, `pbar.set_description` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:774 (<module>)`

## Classes

### Class `BenchmarkedUrdfEnvironment`

**Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L103-L111`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L103-L111) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The URDF descriptions the free-space benchmark runs on, as `package://` URIs.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphOfConvexSetsFreespaceExperimentResult`

**Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L115-L255`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L115-L255) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Performance measurements for the Graph of Convex Sets free-space pipeline.

All duration fields are in milliseconds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_loading_duration_milliseconds` | `float` | *(required)* | Wall-clock time to parse the URDF and set up collision geometry.  Reported for context only, not as part of the GCS comparison: every other timing field in this row is measured against an already-loaded world, since a real system only starts building a GCS once it already has a belief state and a 3D goal to reach. |
| `obstacle_count` | `int` | *(required)* | Number of obstacle bounding boxes found in the world. |
| `free_space_computation_duration` | `MeanAndStandardDeviation` | *(required)* | Time to compute the free-space event via `subtract_disjoint` (mean ± standard deviation). |
| `free_space_simple_set_count` | `int` | *(required)* | Number of simple sets (axis-aligned boxes) in the resulting free-space event. |
| `materialise_duration` | `MeanAndStandardDeviation` | *(required)* | Time to convert the free-space event into a `BoundingBoxCollection` (mean ± standard deviation). |
| `free_space_bounding_box_count` | `int` | *(required)* | Number of bounding boxes in the materialised free-space collection. |
| `connectivity_duration` | `MeanAndStandardDeviation` | *(required)* | Time to build the R-tree intersection graph (mean ± standard deviation). |
| `graph_node_count` | `int` | *(required)* | Number of nodes (free-space bounding boxes) in the connectivity graph. |
| `graph_edge_count` | `int` | *(required)* | Number of edges (adjacencies) in the connectivity graph. |
| `box_construction_duration` | `MeanAndStandardDeviation` | *(required)* | Time to build a complete, query-ready `VolumetricGraphOfBoundingBoxes` from an already- loaded world via `VolumetricGraphOfBoundingBoxes.free_space_from_world` (mean ± standard deviation).  World loading is excluded: by the time a navigation goal arrives, the world is already loaded, so this is the number directly comparable to `graph_of_convex_polygons_construction_duration` for deciding which GCS implementation is faster to construct. |
| `mesh_obstacle_volume_total` | `float` | *(required)* | Sum of every obstacle's own mesh volume, ignoring overlaps between obstacles. |
| `naive_free_volume_lower_bound` | `float` | *(required)* | Search-space volume minus `mesh_obstacle_volume_total`.  Always a valid lower bound on the true free volume regardless of overlaps between obstacles, since the sum of individual obstacle volumes is never smaller than the volume of their union. |
| `box_free_space_volume` | `float` | *(required)* | Volume of `VolumetricGraphOfBoundingBoxes`'s own free-space partition (the sum of its disjoint box volumes).  Also a valid, exact lower bound on the true free volume, since obstacle bounding boxes only ever over-approximate the real obstacle geometry. |
| `true_free_volume_bound` | `VolumeBound` | *(required)* | Bound on the true, mesh-accurate free volume: the tighter of `naive_free_volume_lower_bound` and `box_free_space_volume` for the lower end, and a Monte Carlo confidence-interval estimate against the real obstacle meshes for the upper end. |
| `graph_of_convex_polygons_construction_duration` | `MeanAndStandardDeviation` | *(required)* | Time to grow the IRIS regions via `GraphOfConvexPolygons.from_world` on the already-loaded world (mean ± standard deviation).  Directly comparable to `box_construction_duration`, since both measure construction from the same loaded world with world loading excluded. |
| `graph_of_convex_polygons_region_count` | `int` | *(required)* | Number of IRIS regions grown. |
| `graph_of_convex_polygons_region_volume_sum` | `float` | *(required)* | Sum of every IRIS region's own volume, ignoring overlaps between regions. |
| `graph_of_convex_polygons_coverage_bound` | `VolumeBound` | *(required)* | Bound on the free volume covered by the union of IRIS regions: a Monte Carlo confidence-interval estimate, capped above by `graph_of_convex_polygons_region_volume_sum` (an exact upper bound, since overlap only ever inflates the sum past the union's true volume). |
| `graph_of_convex_polygons_coverage_percentage` | `PercentageBound` | *(required)* | `graph_of_convex_polygons_coverage_bound` as a percentage of `true_free_volume_bound`. |
| `environment_name` | `str` | *(required)* | Human-readable label identifying the environment (e.g. `"apartment"` or `"partnet_179"`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraphOfConvexSetsFreespaceBenchmark`

**Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L259-L665`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L259-L665) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

Runs all GCS free-space benchmark phases for a single environment and produces a
single `GraphOfConvexSetsFreespaceExperimentResult` row.

Use `for_urdf`, `for_partnet_model`, or `for_sage10k_scene` to
construct one for a given environment family, then call `run`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_loader` | `Callable[[], World]` | *(required)* | Zero-argument callable that loads and returns a `World`.  Called once by `run`, to build the world every other phase operates on. World loading is timed separately (`GraphOfConvexSetsFreespaceExperimentResult.world_loading_duration_milliseconds`) but excluded from every construction-time comparison, since the world is already loaded by the time a navigation goal arrives in the scenario this benchmark models: GCS construction only starts once there is a 3D goal to reach. |
| `search_space_factory` | `Callable[[World], BoundingBoxCollection]` | *(required)* | Callable that receives a loaded `World` and returns the `BoundingBoxCollection` to use as the navigable search volume. |
| `environment_name` | `str` | *(required)* | Human-readable label stored in the result row (e.g. `"apartment"` or `"partnet_179"`). |

#### `GraphOfConvexSetsFreespaceBenchmark.for_urdf`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L292-L311`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L292-L311) (20 LOC)

```python
@classmethod
def for_urdf(cls, urdf_path: Path) -> GraphOfConvexSetsFreespaceBenchmark
```

**Explanation:** Build a benchmark for a single URDF environment file.

The search space is the minimal box covering every obstacle in the scene,
widened by 1 m in x and y.

**Parameters:**
- `urdf_path`: `Path` — Path to the `.urdf` file to benchmark.

**Returns:** `GraphOfConvexSetsFreespaceBenchmark` — Returns `cls(world_loader=lambda: URDFParser.from_file(str(urdf_path)).create_world(), search_space_factory=_search_space_factory, environment_name=Path(urdf_path).stem)`.

**Implementation Details:**
- Key calls: `cls`, `URDFParser.from_file(str(urdf_path)).create_world`, `URDFParser.from_file`, `str`, `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:724 (main)`

##### `GraphOfConvexSetsFreespaceBenchmark.for_urdf.<locals>._search_space_factory`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L302-L305`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L302-L305) (4 LOC)

```python
def _search_space_factory(world)
```

**Explanation:** Closure bound in `for_urdf` that collects all obstacle bounding boxes from a loaded URDF `world` and computes the minimal search-space `BoundingBoxCollection` widened by 1 m in x and y via `_compute_minimal_search_space`.

**Parameters:**
- `world`

**Implementation Details:**
- Key calls: `cls._compute_minimal_search_space`, `cls._collect_obstacles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `for_urdf` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphOfConvexSetsFreespaceBenchmark.for_partnet_model`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L314-L333`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L314-L333) (20 LOC)

```python
@classmethod
def for_partnet_model(cls, loader: PartNetMobilityDatasetLoader, model_id: int) -> GraphOfConvexSetsFreespaceBenchmark
```

**Explanation:** Build a benchmark for a single PartNet-Mobility model.

The search space is the minimal box covering every obstacle in the scene,
widened by 1 m in x and y.

**Parameters:**
- `loader`: `PartNetMobilityDatasetLoader` — A configured `PartNetMobilityDatasetLoader` (already points at the local dataset directory).
- `model_id`: `int` — PartNet-Mobility model identifier (e.g. `179`).

**Returns:** `GraphOfConvexSetsFreespaceBenchmark` — Returns `cls(world_loader=lambda: loader.load(model_id), search_space_factory=lambda world: cls._compute_minimal_search_space(cls._collect_obstacles(world), world), environment_name=f'partn`.

**Implementation Details:**
- Key calls: `cls`, `loader.load`, `cls._compute_minimal_search_space`, `cls._collect_obstacles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:730 (main)`

#### `GraphOfConvexSetsFreespaceBenchmark.for_sage10k_scene`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L336-L360`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L336-L360) (25 LOC)

```python
@classmethod
def for_sage10k_scene(cls, loader: Sage10kDatasetLoader, scene_url: str, environment_name: str) -> GraphOfConvexSetsFreespaceBenchmark
```

**Explanation:** Builds a `GraphOfConvexSetsFreespaceBenchmark` for a single `nvidia/SAGE-10k` scene URL using a `Sage10kDatasetLoader`. Configures `world_loader` to download/cache and construct the PLY-mesh world on demand, binds the minimal widened search-space factory, and assigns `environment_name`.

**Contract (Docstring):** Build a benchmark for a single Sage10k scene.

The search space is the minimal box covering every obstacle in the scene,
widened by 1 m in x and y.

**Parameters:**
- `loader`: `Sage10kDatasetLoader` — A configured `Sage10kDatasetLoader`.
- `scene_url`: `str` — URL of the Sage10k scene to benchmark; downloaded (and cached) from Hugging Face on first use. Loading a scene's meshes typically takes minutes, not seconds, so this is far more expensive per environment than the URDF or PartNet-Mobility families.
- `environment_name`: `str` — Human-readable label stored in the result row.

**Returns:** `GraphOfConvexSetsFreespaceBenchmark`

**Implementation Details:**
- Key calls: `cls`, `loader.create_scene(scene_url=scene_url).create_world`, `loader.create_scene`, `cls._compute_minimal_search_space`, `cls._collect_obstacles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:740 (main)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:759 (main)`

#### `GraphOfConvexSetsFreespaceBenchmark.environment_name_for_sage10k_url`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L363-L370`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L363-L370) (8 LOC)

```python
@staticmethod
def environment_name_for_sage10k_url(scene_url: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `scene_url`: `str` — A Sage10k scene URL (e.g. one from `Sage10kDatasetLoader.available_scenes`).

**Returns:** `str` — A human-readable label derived from the URL's filename, e.g. `sage10k_random_20251213_171403_layout_26384448`.

**Implementation Details:**
- Key calls: `Path`, `urlparse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:752 (main)`

#### `GraphOfConvexSetsFreespaceBenchmark.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L372-L520`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L372-L520) (149 LOC)

```python
def run(self) -> GraphOfConvexSetsFreespaceExperimentResult
```

**Explanation:** Executes the full GCS free-space comparison pipeline for one environment and returns a `GraphOfConvexSetsFreespaceExperimentResult`. Loads the world once, benchmarks disjoint box subtraction, `BoundingBoxCollection.from_event` materialization, R-tree connectivity graph construction, end-to-end `VolumetricGraphOfBoundingBoxes.free_space_from_world`, and `GraphOfConvexPolygons.from_world` (each averaged over 3 repetitions), and computes exact vs. Monte Carlo (`MonteCarloFreeSpaceSampler`) free-space and IRIS coverage volume/percentage bounds.

**Contract (Docstring):** Run all GCS free-space benchmark phases and return a single result row.

**Returns:** `GraphOfConvexSetsFreespaceExperimentResult`

**Implementation Details:**
- Key calls: `GraphOfConvexSetsFreespaceExperimentResult`, `round`, `len`, `MeanAndStandardDeviation.from_measurements(free_space_elapsed, unit=Unit.SECONDS).to`, `MeanAndStandardDeviation.from_measurements`, `MeanAndStandardDeviation.from_measurements(materialise_elapsed, unit=Unit.SECONDS).to`, `MeanAndStandardDeviation.from_measurements(connectivity_elapsed, unit=Unit.SECONDS).to`, `connectivity_graph.graph.nodes`, `connectivity_graph.graph.edges`, `MeanAndStandardDeviation.from_measurements(box_construction_elapsed, unit=Unit.SECONDS).to` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:724 (main)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:730 (main)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:740 (main)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:759 (main)`

##### `GraphOfConvexSetsFreespaceBenchmark.run.<locals>._compute_free_space`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L385-L393`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L385-L393) (9 LOC)

```python
def _compute_free_space()
```

**Explanation:** Inner benchmark step inside `run` that iteratively clips each obstacle bounding box to `search_event` and subtracts non-empty intersections from `free_space_accumulator` via `subtract_disjoint`, returning the exact axis-aligned free-space `Event`.

**Implementation Details:**
- Key calls: `bounding_box.simple_event.as_composite_set`, `obstacle.is_empty`, `free_space_accumulator.subtract_disjoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `run` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphOfConvexSetsFreespaceBenchmark.run.<locals>._materialise_free_space`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L400-L403`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L400-L403) (4 LOC)

```python
def _materialise_free_space()
```

**Explanation:** Inner benchmark step inside `run` that converts the symbolic `free_space` `Event` into concrete `VolumetricBoundingBox` instances via `BoundingBoxCollection.from_event` referenced to `world.root`.

**Implementation Details:**
- Key calls: `BoundingBoxCollection.from_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `run` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphOfConvexSetsFreespaceBenchmark.run.<locals>._compute_connectivity`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L409-L416`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L409-L416) (8 LOC)

```python
def _compute_connectivity()
```

**Explanation:** Inner benchmark step inside `run` that inserts all materialised free-space bounding boxes as nodes into a `VolumetricGraphOfBoundingBoxes` and computes R-tree adjacency edges via `calculate_connectivity(tolerance=0.001)`.

**Implementation Details:**
- Key calls: `graph_of_convex_sets.calculate_connectivity`, `graph_of_convex_sets.add_node`, `VolumetricGraphOfBoundingBoxes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `run` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphOfConvexSetsFreespaceBenchmark.run.<locals>._construct_box_graph_from_loaded_world`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L422-L428`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L422-L428) (7 LOC)

```python
def _construct_box_graph_from_loaded_world() -> VolumetricGraphOfBoundingBoxes
```

**Explanation:** Implementation defined in source.

**Returns:** `VolumetricGraphOfBoundingBoxes` — The volumetric graph of the loaded world's free space.

**Implementation Details:**
- Key calls: `VolumetricGraphOfBoundingBoxes.free_space_from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `run` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `GraphOfConvexSetsFreespaceBenchmark.run.<locals>._grow_convex_polygons`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L461-L462`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L461-L462) (2 LOC)

```python
def _grow_convex_polygons()
```

**Explanation:** Inner benchmark step inside `run` that constructs the Drake IRIS convex-region graph for the loaded `world` and `search_space` via `GraphOfConvexPolygons.from_world(world, search_space)`.

**Implementation Details:**
- Key calls: `GraphOfConvexPolygons.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `run` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GraphOfConvexSetsFreespaceBenchmark._measure`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L523-L546`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L523-L546) (24 LOC)

```python
@staticmethod
def _measure(function_to_time, repetitions: int=1)
```

**Explanation:** Call *function_to_time* *repetitions* times and return the last result together
with all elapsed times.

The last result is returned rather than the first so callers can directly unpack
the value they want to inspect.

**Parameters:**
- `function_to_time` — Zero-argument callable to benchmark.
- `repetitions`: `int` = `1` — Number of times to invoke *function_to_time*.

**Returns:** A 2-tuple `(last_result, elapsed_seconds_list)` where *last_result* is the return value of the final invocation and *elapsed_seconds_list* is a list of wall-clock durations in seconds, one per repetition.

**Implementation Details:**
- Key calls: `range`, `time.perf_counter`, `function_to_time`, `elapsed_times.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:376 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:379 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:395 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:405 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:418 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:430 (GraphOfConvexSetsFreespaceBenchmark.run)` (+1 more)

#### `GraphOfConvexSetsFreespaceBenchmark._collect_obstacles`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L549-L558`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L549-L558) (10 LOC)

```python
@staticmethod
def _collect_obstacles(world: World) -> list[VolumetricBoundingBox]
```

**Explanation:** Return all obstacle bounding boxes from world expressed at the world root frame.

**Parameters:**
- `world`: `World` — The world to query.

**Returns:** `list[VolumetricBoundingBox]` — List of bounding boxes.

**Implementation Details:**
- Key calls: `list`, `annotation.as_bounding_box_collection_at_origin`, `HomogeneousTransformationMatrix`, `SemanticEnvironmentAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:304 (GraphOfConvexSetsFreespaceBenchmark.for_urdf._search_space_factory)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:330 (GraphOfConvexSetsFreespaceBenchmark.for_partnet_model)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:357 (GraphOfConvexSetsFreespaceBenchmark.for_sage10k_scene)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:380 (GraphOfConvexSetsFreespaceBenchmark.run)`

#### `GraphOfConvexSetsFreespaceBenchmark._collect_obstacle_shapes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L561-L579`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L561-L579) (19 LOC)

```python
@staticmethod
def _collect_obstacle_shapes(world: World) -> list[Shape]
```

**Explanation:** Return every collision shape of every obstacle body in world.

Mirrors the obstacle selection of `_collect_obstacles` (same bodies, one
entry per collision shape instead of one bounding box per body), so the mesh-
accurate ground truth in `run` stays comparable to that method's bounding-
box-based numbers.

**Parameters:**
- `world`: `World` — The world to query.

**Returns:** `list[Shape]` — List of collision shapes.

**Implementation Details:**
- Key calls: `isinstance`, `entity.has_collision`, `SemanticEnvironmentAnnotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:435 (GraphOfConvexSetsFreespaceBenchmark.run)`

#### `GraphOfConvexSetsFreespaceBenchmark._box_volume`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L582-L587`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L582-L587) (6 LOC)

```python
@staticmethod
def _box_volume(box: VolumetricBoundingBox) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `box`: `VolumetricBoundingBox` — The bounding box to measure.

**Returns:** `float` — The volume enclosed by box.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:438 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:441 (GraphOfConvexSetsFreespaceBenchmark.run)`

#### `GraphOfConvexSetsFreespaceBenchmark._region_volume`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L590-L608`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L590-L608) (19 LOC)

```python
@staticmethod
def _region_volume(region) -> float
```

**Explanation:** Falls back to Drake's own suggested Monte Carlo alternative for the regions
`HPolyhedron.CalcVolume` cannot compute exactly (this is Drake's documented
escape hatch, raised as a plain `RuntimeError` with no more specific type to
catch).

**Parameters:**
- `region` — An IRIS region.

**Returns:** `float` — The region's volume.

**Implementation Details:**
- Key calls: `region.CalcVolume`, `region.CalcVolumeViaSampling`, `RandomGenerator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:468 (GraphOfConvexSetsFreespaceBenchmark.run)`

#### `GraphOfConvexSetsFreespaceBenchmark._compute_minimal_search_space`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/graph_of_convex_sets_experiments.py:L611-L665`](../../../../../experiments/src/experiments/graph_of_convex_sets_experiments.py#L611-L665) (55 LOC)

```python
@staticmethod
def _compute_minimal_search_space(obstacle_bounding_boxes: list[VolumetricBoundingBox], world, xy_widen: float=1.0) -> BoundingBoxCollection
```

**Explanation:** Computes a single `VolumetricBoundingBox` inside a `BoundingBoxCollection` spanning the exact min/max extents of `obstacle_bounding_boxes` in z while widening both x and y symmetrically by `xy_widen / 2` on each side (falling back to a `[-2, 2]^3` m box when no obstacles exist).

**Contract (Docstring):** Derive a search-space bounding box as the minimal box covering every obstacle,
widened in x and y only.

z is left tight to the scene's own extent (unwidened), since the navigable
volume should not grow taller than the scene that defines it.

**Parameters:**
- `obstacle_bounding_boxes`: `list[VolumetricBoundingBox]` — List of bounding boxes to include in the search space.
- `world` — The world to which the bounding boxes belong.
- `xy_widen`: `float` = `1.0` — Total amount to widen the minimal covering box by, split evenly between both sides, in x and y.

**Returns:** `BoundingBoxCollection`

**Implementation Details:**
- Key calls: `BoundingBoxCollection`, `VolumetricBoundingBox`, `max`, `min`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:303 (GraphOfConvexSetsFreespaceBenchmark.for_urdf._search_space_factory)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:329 (GraphOfConvexSetsFreespaceBenchmark.for_partnet_model)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:356 (GraphOfConvexSetsFreespaceBenchmark.for_sage10k_scene)`
