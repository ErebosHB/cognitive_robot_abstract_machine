[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.random_events_experiments.polytope_approximation_benchmark`

- **Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py) (230 lines)
- **Package / Subpackage:** `experiments`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 2 classes, 4 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Benchmarks `krrood.random_events.polytope.Polytope.inner_box_approximation` and `outer_box_approximation` (`run_benchmark`, `PolytopeApproximationBenchmarkSweep`, `main`) on convex hulls of random point clouds sampled inside 2D and 3D spherical shells (`random_hull_points`). Compares covered box volumes against exact deterministic `scipy.spatial.ConvexHull` volumes (`exact_volume`) to report inner under-coverage, outer over-coverage, box counts, and wall-clock runtimes in a Typst figure.

> **Module docstring:** Benchmark of `krrood.random_events.polytope.Polytope.inner_box_approximation` and
`krrood.random_events.polytope.Polytope.outer_box_approximation` on 2D and 3D
polytopes, the convex hulls of random point clouds in a sphere shell.

## Contents

- **Top-Level Functions:** [`random_hull_points`](#random_hull_points), [`exact_volume`](#exact_volume), [`run_benchmark`](#run_benchmark), [`main`](#main)
- **Classes:** [`PolytopeApproximationBenchmarkResult`](#class-polytopeapproximationbenchmarkresult) (0 methods), [`PolytopeApproximationBenchmarkSweep`](#class-polytopeapproximationbenchmarksweep) (0 methods)

## Top-Level Functions

### `random_hull_points`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L25-L42`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py#L25-L42) (18 LOC)

```python
def random_hull_points(number_of_points: int, number_of_dimensions: int, seed: int) -> npt.NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_points`: `int` — Number of points to sample.
- `number_of_dimensions`: `int` — Dimensionality of each point.
- `seed`: `int` — Seed for the random number generator.

**Returns:** `npt.NDArray[np.float64]` — `number_of_points` points sampled on/within a sphere shell in `number_of_dimensions` dimensions, whose convex hull is a well-conditioned full-dimensional polytope.

**Implementation Details:**
- Key calls: `random_number_generator.uniform`, `np.linalg.norm`, `random_number_generator.normal`, `np.random.default_rng`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:139 (run_benchmark)`

### `exact_volume`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L45-L57`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py#L45-L57) (13 LOC)

```python
def exact_volume(points: npt.NDArray[np.float64]) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `points`: `npt.NDArray[np.float64]` — The points a polytope's convex hull was built from.

**Returns:** `float` — The exact volume of the convex hull of `points`, computed by scipy's `ConvexHull` (a deterministic simplicial decomposition) rather than `Polytope.volume`, which is a randomized Monte-Carlo estimate. This is the ground truth `PolytopeApproximationBenchmarkResult.inner_volume_diff` and `PolytopeApproximationBenchmarkResult.outer_volume_diff` are measured against, so it needs to be exact rather than approximate: any noise in it would otherwise leak into both diffs and make them unreliable as a measure of the box approximations' own error.

**Implementation Details:**
- Key calls: `ConvexHull`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:141 (run_benchmark)`

### `run_benchmark`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L122-L162`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py#L122-L162) (41 LOC)

```python
def run_benchmark(number_of_dimensions: int, number_of_points: int, min_volume_fraction: float, seed: int=42) -> PolytopeApproximationBenchmarkResult
```

**Explanation:** Generates a random `number_of_dimensions`-D convex hull polytope from `number_of_points` shell samples via `random_hull_points`, computes its exact ground-truth volume with `exact_volume` (SciPy `ConvexHull`), sets `min_volume = volume * min_volume_fraction`, and times both `polytope.inner_box_approximation` and `polytope.outer_box_approximation`. Returns a `PolytopeApproximationBenchmarkResult` recording facet count, box counts, signed volume gaps, and runtimes.

**Contract (Docstring):** Measure a single randomly generated polytope.

**Parameters:**
- `number_of_dimensions`: `int` — Dimensionality of the polytope to generate.
- `number_of_points`: `int` — Number of points the polytope's convex hull is built from.
- `min_volume_fraction`: `float` — The minimum-volume threshold passed to `inner_box_approximation`/`outer_box_approximation`, as a fraction of the polytope's volume.
- `seed`: `int` = `42` — Seed for the random number generator the polytope is sampled with.

**Returns:** `PolytopeApproximationBenchmarkResult` — Timing and approximation-quality measurements for this polytope.

**Implementation Details:**
- Key calls: `PolytopeApproximationBenchmarkResult`, `len`, `time.perf_counter`, `polytope.outer_box_approximation`, `polytope.inner_box_approximation`, `exact_volume`, `Polytope.from_points`, `random_hull_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within experiments (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:207 (main)`

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L188-L226`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py#L188-L226) (39 LOC)

```python
def main()
```

**Explanation:** CLI entry point (`python -m experiments.random_events_experiments.polytope_approximation_benchmark`) that runs two `PolytopeApproximationBenchmarkSweep` sweeps—2D polytopes (10 to 800 points, `min_volume_fraction=0.1`) and 3D polytopes (10 to 200 points, `min_volume_fraction=0.2`)—and prints the consolidated table at 4-decimal precision via `TypstRenderer`.

**Implementation Details:**
- Key calls: `print`, `TypstRenderer(table, reported_decimals=4).render_figure`, `TypstRenderer`, `ExperimentsTable`, `tqdm.tqdm`, `results.append`, `run_benchmark`, `PolytopeApproximationBenchmarkSweep`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:230 (<module>)`

## Classes

### Class `PolytopeApproximationBenchmarkResult`

**Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L61-L119`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py#L61-L119) | **Bases:** `ExperimentResult` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One measurement of
`krrood.random_events.polytope.Polytope.inner_box_approximation` and
`krrood.random_events.polytope.Polytope.outer_box_approximation` on a single
randomly generated polytope.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_facets` | `int` | *(required)* | Number of facets (inequalities) of the measured polytope. |
| `volume` | `float` | *(required)* | Exact volume of the measured polytope, see `exact_volume`. |
| `min_volume` | `float` | *(required)* | The minimum-volume threshold passed to both `inner_box_approximation` and `outer_box_approximation`. |
| `inner_box_count` | `int` | *(required)* | Number of boxes in the inner box approximation. |
| `inner_volume_diff` | `float` | *(required)* | `volume` minus the exact volume covered by the inner box approximation: the volume the approximation misses.  Always >= 0, since the inner box approximation is a subset of the polytope. |
| `inner_box_approximation_duration` | `float` | *(required)* | Time spent computing the inner box approximation, in seconds. |
| `outer_box_count` | `int` | *(required)* | Number of boxes in the outer box approximation. |
| `outer_volume_diff` | `float` | *(required)* | The exact volume covered by the outer box approximation minus `volume`: the excess volume the approximation covers.  Always >= 0, since the outer box approximation is a superset of the polytope. |
| `outer_box_approximation_duration` | `float` | *(required)* | Time spent computing the outer box approximation, in seconds. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PolytopeApproximationBenchmarkSweep`

**Source:** [`experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:L166-L185`](../../../../../../experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py#L166-L185) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One sweep of `run_benchmark` over a range of point counts, at a fixed
dimensionality and minimum-volume fraction.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_dimensions` | `int` | *(required)* | Dimensionality of every polytope generated in this sweep. |
| `point_counts` | `list[int]` | *(required)* | Point counts to run `run_benchmark` with, one measurement each. |
| `min_volume_fraction` | `float` | *(required)* | `min_volume_fraction` passed to every measurement in this sweep. |

*No methods defined directly on this class (pure data/enum/marker class).*
