[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-random-events` — C++-Backed Sigma-Algebras, Random Variables & Polytope Approximations

## 1. Overview & Role in CRAM

`krrood-random-events` (`krrood.random_events`) is the **mathematical event and set-algebra foundation** of CRAM's probabilistic, geometric, and spatial reasoning layers. It models measurable events over heterogeneous combinations of continuous real variables, ordered integer variables, and finite unordered symbolic domains, exposing exact Boolean set operations (`|`, `&`, `-`, `~`), disjointification (`make_disjoint`), simplification (`simplify`), incremental bounded subtraction (`subtract_disjoint`), marginalization (`marginal`), measure calculation (`size`), convex-polytope box approximations, and Plotly visualization.

Performance-critical set arithmetic executes in a pybind11 C++ extension (`krrood.random_events.random_events_lib`), while the Python layer (`CPPWrapper`, `AbstractSimpleSet`, `AbstractCompositeSet`, `Variable`) preserves Python-specific metadata (such as arbitrary hashable enum/object universes in `Set` and variable caches in `Event`), integrates with `krrood-serialization` (`SubclassJSONSerializer`), and avoids redundant C++-to-Python round-trips via lazy caching (`_simple_sets_cache` and `Event._variables`).

Across the CRAM monorepo, `krrood-random-events` is one of the **most heavily used cross-package libraries**, with **52 `ACTIVE_CROSS_PACKAGE` callables** actively driving `krrood-probabilistic`, `krrood-probabilistic-models`, `semantic_digital_twin` (bounding boxes, free-space convex-set graphs, handle geometries, supporting-surface sampling, 3D volume plots), `coraplex` (Montessori board geometry), and `experiments` (circuit benchmarks, causal queries, polytope & complement scalability experiments).

Dependencies: `krrood-serialization`, `numpy`, `plotly`, `sortedcontainers`, `pybind11`, `typing_extensions` (plus optional `[polytope]` extra: `polytope`, `ortools`, `scipy`).

## 2. Architecture & Subsystems

`krrood-random-events` comprises **8 substantive modules** (11 Python files total, **2,550 LOC**, **20 classes**, **186 callables**, plus the pybind11 C++ `random_events_lib` extension):

1. **C++ Wrapper & Abstract Sigma-Algebra (`utils.py`, `sigma_algebra.py`, ~420 LOC)**:
   - `CPPWrapper` (`utils.py`) defines the minimal base contract (`cpp_object` handle and `_from_cpp(*, cpp_object)` hook) that lifts C++ values back into Python while preserving instance-specific Python metadata.
   - `AbstractSimpleSet` and `AbstractCompositeSet` (`sigma_algebra.py`) inherit `CPPWrapper` and `SubclassJSONSerializer`, standardizing `|`, `&`, `-`, `~`, `subtract_disjoint`, `make_disjoint`, `simplify`, `contains` (`in`), `size` (additive over disjoint simple sets via `math.fsum`), ordering (`<`), deep copying, and JSON round-tripping.
   - `AbstractCompositeSet.simple_sets` caches materialized Python `AbstractSimpleSet` tuples in `_simple_sets_cache` to eliminate repeated O(N) wrapper allocation.
2. **Real-Line Intervals (`interval.py`, ~329 LOC)**:
   - `Bound` (`CLOSED=0`, `OPEN=1`), atomic `SimpleInterval` (constructed via `SimpleInterval.from_data`, exposing `lower`/`upper`/`left`/`right` properties directly backed by `rl.SimpleInterval`, `size`, `center`, `nearest_contained_value` with `math.nextafter` for open bounds, and `contained_integers`), and composite `Interval` (`Interval.from_simple_sets`).
   - Convenience constructors `open`, `closed`, `open_closed`, `closed_open`, `singleton`, and `reals` wrap `rl.*` factories directly.
3. **Finite Symbolic Sets (`set.py`, ~205 LOC)**:
   - `SetElement` pairs a hashable Python object `element` with its ordered universe tuple `all_elements` and `hash_map`, storing its integer index and universe hash set inside `rl.SetElement`.
   - `Set` represents unions of `SetElement`s (`Set.from_simple_sets`, `Set.from_iterable`), preserving exact Python enum/object identities across C++ set operations and complements.
4. **Random Variables (`variable.py`, ~281 LOC)**:
   - Abstract `Variable(CPPWrapper)` with three concrete types: `Continuous` (domain `reals()`), `Integer` (ordered discrete integers over `reals()`), and `Symbolic` (finite unordered `Set` domain, deep-copied in `__post_init__`).
   - Each variable implements `make_value(value=...)` to coerce native Python scalars, intervals, enums, or iterables into a composite set over its domain.
   - `compatible_types = (int, float, bool, enum.Enum)`, `variable_from_name_and_type`, and `most_appropriate_variable_type` bridge Python type annotations into random variables.
5. **Multivariate Product Algebra (`product_algebra.py`, ~570 LOC)**:
   - `VariableMap` subclasses `sortedcontainers.SortedDict`, supporting lookup and assignment by either `Variable` instance or string name (`get_variable`).
   - `SimpleEvent(AbstractSimpleSet, VariableMap)` models a conjunction of per-variable composite sets (`SimpleEvent.from_data`), supporting dictionary union (`|`), `as_composite_set`, `marginal`, `fill_missing_variables` / `fill_missing_variables_pure`, `update_variables`, and compact assignments-only JSON (`to_json_assignments_only` / `from_json_given_variables`).
   - `Event(AbstractCompositeSet)` models a disjoint union of `SimpleEvent` boxes synchronized over a unified `SortedSet` of variables (`Event.from_simple_sets`). Maintains an O(1) `_variables` cache and `simple_set_example` reuse across C++ operations (`_from_cpp`), and adds `bounding_box`, `is_box`, `is_singleton`, `marginal`, `fill_missing_variables`, `fill_missing_variables_pure`, and `update_variables`.
6. **Convex Polytope Box Approximation (`polytope.py`, ~331 LOC, optional `[polytope]` extra)**:
   - `Polytope(polytope.Polytope)` constructs half-space polytopes (`A x <= b`) from point clouds via `scipy.spatial.ConvexHull` (`from_points`) or existing polytopes (`from_polytope`).
   - Implements Bemporad et al. Algorithms 2, 5, and 6: `maximum_inner_box` (solved via OR-Tools GLOP LP using low-level `Constraint.SetCoefficient` in `_create_maximum_inner_box_constraints`, raising `NoOptimalSolutionError` if not optimal), `inner_box_approximation` (BFS peeling via `polytope.mldivide`), and `outer_box_approximation` (BFS longest-axis bisection via `split_on_axis_value` accelerated by vectorized corner checking in `is_box`), emitting disjoint `Event` unions.
7. **Plotly Visualization (`plotting.py`, ~378 LOC)**:
   - Standalone frozen dataclasses `SimpleEventPlotter` and `EventPlotter` render 1D/2D `go.Scatter` outlines and 3D `go.Mesh3d` boxes while keeping plotting decoupled from set algebra (`EventContainsSymbolicVariableError` on symbolic variables, `NotImplementedError` outside 1-3D).
   - `EventPlotter.corners_3d`, `plot_3d_mesh`, and `plot_3d_wireframe` batch arbitrary numbers of 3D boxes into a single `go.Mesh3d` or NaN-delimited `go.Scatter3d` trace for high-box-count scenes.

```mermaid
flowchart TB
    subgraph CppLayer["C++ Core Extension (pybind11)"]
        RL["random_events_lib (rl.SimpleInterval, rl.Interval, rl.Set, rl.SimpleEvent, rl.Event, rl.Variable)"]
    end

    subgraph BaseAlgebra["Abstract Algebra & Wrappers"]
        CW["CPPWrapper (utils.py)"]
        ASS["AbstractSimpleSet (sigma_algebra.py)"]
        ACS["AbstractCompositeSet (sigma_algebra.py)"]
        CW --> ASS
        CW --> ACS
    end

    subgraph Univariate["Univariate Algebras & Variables"]
        INT["SimpleInterval / Interval / closed / closed_open (interval.py)"]
        SET["SetElement / Set / from_iterable (set.py)"]
        VAR["Variable: Continuous / Integer / Symbolic (variable.py)"]
        ASS --> INT
        ACS --> INT
        ASS --> SET
        ACS --> SET
        CW --> VAR
        INT --> VAR
        SET --> VAR
    end

    subgraph Product["Multivariate Product Algebra (product_algebra.py)"]
        VM["VariableMap (SortedDict)"]
        SE["SimpleEvent (conjunction of variable sets)"]
        EV["Event (disjoint union of SimpleEvents)"]
        VM --> SE
        ASS --> SE
        ACS --> EV
        SE --> EV
    end

    subgraph Extensions["Geometry & Visualization Extensions"]
        POLY["Polytope: inner_box / outer_box / maximum_inner_box (polytope.py)"]
        PLOT["SimpleEventPlotter / EventPlotter: plot_3d_mesh / plot_3d_wireframe (plotting.py)"]
    end

    RL <--> BaseAlgebra
    RL <--> Univariate
    RL <--> Product
    VAR --> SE
    POLY -- "to_simple_event / Event" --> EV
    EV --> PLOT
    SE --> PLOT
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **186 total callables** across 8 substantive modules:
- **52** `ACTIVE_CROSS_PACKAGE` (heavily invoked across `semantic_digital_twin`, `coraplex`, `krrood-probabilistic`, `krrood-probabilistic-models`, and `experiments`)
- **89** `ACTIVE_INTRA_PACKAGE`
- **28** `ACTIVE_FRAMEWORK_HOOK` (operator dunders `|`, `&`, `-`, `~`, `in`, `<`, `==`, `__hash__`, `__iter__`, `__post_init__`)
- **12** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **3** `TEST_ONLY`
- **2** `UNREFERENCED` (`0` `FRAMEWORK_HOOK_INACTIVE_CLASS`)

### Active Cross-Package Workflows & Top Entry Points

1. **Spatial Bounding Boxes, Free Space & 3D Visualization (`semantic_digital_twin`)**:
   - `SimpleInterval.center` (5 cross-package calls) computes centroids for `VolumetricBoundingBox.center` and `PlanarBoundingBox.center` (`world_description/geometry.py`).
   - `closed` (21 cross-package calls) constructs handle dimensions in `Handle._create_handle_geometry` (`semantic_annotations/semantic_annotations.py`).
   - `Event.marginal` (4 cross-package calls), `AbstractCompositeSet.subtract_disjoint` (2 cross-package calls), and `Event.bounding_box` (3 cross-package calls) carve free-space regions and sample placement points in `PlanarGraphOfBoundingBoxes`, `HasSupportingSurface._2d_surface_sample_space_excluding_objects`, `ProcthorDoor`, and `SemanticPositionDescription.sample_point_from_event`.
   - `EventPlotter.plot_3d_wireframe` (3 cross-package calls) and `EventPlotter.plot_3d_mesh` (2 cross-package calls) render search spaces, obstacles, and convex sets in `graph_of_convex_sets/volume_figure.py`.
2. **Probabilistic Models & EQL Parametrization (`krrood-probabilistic` & `krrood-probabilistic-models`)**:
   - `SimpleEvent.from_data` (19 cross-package, 41 same-package, 432 test hits), `SimpleEvent.as_composite_set` (15 cross-package, 284 test hits), `Event.from_simple_sets` (13 cross-package), `Event.fill_missing_variables_pure` (4 cross-package), `Set.from_iterable` (7 cross-package), and `AbstractCompositeSet.complement` / `__deepcopy__` (4 cross-package each) underpin all probabilistic circuit truncation, conditioning, `WhereExpressionToRandomEventTranslator` compilation, and causal do-query evaluation.
3. **Demo Geometry & Research Benchmarks (`coraplex` & `experiments`)**:
   - `SimpleInterval.from_data` (27 cross-package, 172 test hits) defines `BoardGeometry.compartments` in `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py` and builds benchmark regions in `experiments/probabilistic_model_experiments/layered_circuit_speed.py` and `experiments/random_events_experiments/robocasa_set_export.py`.
   - `Polytope.from_points`, `inner_box_approximation`, `outer_box_approximation`, and `AbstractCompositeSet.size` drive `experiments/random_events_experiments/polytope_approximation_benchmark.py` and `curved_region_approximation.py`.

### Test-Only & Unreferenced Callables

- **Test-Only (3)**:
  - `Interval.contained_integers`, `interval.open`, and `interval.open_closed` — valid public univariate interval utilities currently invoked directly only by unit tests (while `closed`, `closed_open`, `singleton`, and `reals` are used in production).
- **Unreferenced (2)**:
  - `Polytope.as_box_polytope` — superseded inside `outer_box_approximation` by the faster vectorized `is_box` check and `_box_polytope_from_bounds`.
  - `Event.update_simple_set_example` — legacy helper for refreshing `simple_set_example` after in-place mutations.

## 4. Key Classes & Abstractions

| Class / Factory | Module | Role & Key Details |
|---|---|---|
| `CPPWrapper` | `utils.py` | Abstract base dataclass holding `cpp_object` and requiring `_from_cpp(*, cpp_object)` to preserve Python-only fields across C++ calls. |
| `AbstractSimpleSet` / `AbstractCompositeSet` | `sigma_algebra.py` | Base sigma-algebra interfaces wrapping C++ set operations (`|`, `&`, `-`, `~`, `subtract_disjoint`, `make_disjoint`, `simplify`, `size`, `contains`, JSON serialization) with lazy `_simple_sets_cache`. |
| `Bound` / `SimpleInterval` / `Interval` | `interval.py` | Real-line interval algebra (`from_data`, `from_simple_sets`, `closed`, `closed_open`, `open`, `open_closed`, `singleton`, `reals`, `center`, `nearest_contained_value`, `contained_integers`). |
| `SetElement` / `Set` | `set.py` | Finite discrete symbolic sigma-algebra mapping arbitrary hashable Python objects/enums into indexed C++ sets (`from_data`, `from_iterable`, `hash_map`). |
| `Variable` / `Continuous` / `Integer` / `Symbolic` | `variable.py` | Typed random variables with `make_value` domain coercion plus `variable_from_name_and_type` and `most_appropriate_variable_type` schema helpers. |
| `VariableMap` / `SimpleEvent` / `Event` | `product_algebra.py` | Multivariate product sigma-algebra (`SortedDict` variable mapping, conjunctions, disjoint box unions) with O(1) `_variables` caching, `marginal`, `bounding_box`, and `fill_missing_variables[_pure]`. |
| `Polytope` / `NoOptimalSolutionError` | `polytope.py` | Half-space convex polytope bridging SciPy `ConvexHull` and OR-Tools GLOP LP to produce inner and outer disjoint `Event` box approximations. |
| `SimpleEventPlotter` / `EventPlotter` | `plotting.py` | Decoupled Plotly 1D/2D/3D renderers including batched single-trace `plot_3d_mesh` and `plot_3d_wireframe` for large spatial box unions. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **11 Python files** and **186 functions/methods** (181 active, 3 test-only, 2 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.krrood-random-events.setup` *(exports/metadata only)* | [`setup.py`](../../../../krrood/krrood-random-events/setup.py) | 0 | 0 | 0 | 0 | 0 | Builds krrood-random-events with its C++ extension, compiled by pybind11. |
| `krrood.random_events` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.random_events._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.random_events.interval`](modules/krrood/random_events/interval.md) | [`interval.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/interval.py) | 3 | 31 | 28 | 3 | 0 | Implements the real-line sigma-algebra backed by the C++ `random_events_lib` extension: `Bound` (`CLOSED=0`, `OPEN=1`), atomic ... |
| [`krrood.random_events.plotting`](modules/krrood/random_events/plotting.md) | [`plotting.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/plotting.py) | 3 | 11 | 11 | 0 | 0 | Provides standalone Plotly visualization wrappers (`SimpleEventPlotter` and `EventPlotter`) for 1D, 2D, and 3D continuous produ... |
| [`krrood.random_events.polytope`](modules/krrood/random_events/polytope.md) | [`polytope.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py) | 2 | 12 | 11 | 0 | 1 | Extends `polytope.Polytope` to bridge half-space convex polytopes (`A x <= b`) with `krrood.random_events` axis-aligned product... |
| [`krrood.random_events.product_algebra`](modules/krrood/random_events/product_algebra.md) | [`product_algebra.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/product_algebra.py) | 3 | 45 | 44 | 0 | 1 | Implements the multivariate product sigma-algebra over typed `Variable` keys: `VariableMap` (a `SortedDict` allowing lookup by ... |
| [`krrood.random_events.set`](modules/krrood/random_events/set.md) | [`set.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/set.py) | 2 | 17 | 17 | 0 | 0 | Implements the discrete finite-set sigma-algebra over hashable Python values: `SetElement` (an atomic element paired with its u... |
| [`krrood.random_events.sigma_algebra`](modules/krrood/random_events/sigma_algebra.md) | [`sigma_algebra.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/sigma_algebra.py) | 2 | 45 | 45 | 0 | 0 | Defines the abstract C++-backed sigma-algebra hierarchy shared by intervals, discrete sets, and product events: `AbstractSimple... |
| [`krrood.random_events.utils`](modules/krrood/random_events/utils.md) | [`utils.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/utils.py) | 1 | 1 | 1 | 0 | 0 | Provides the minimal `CPPWrapper` abstract base dataclass shared across `krrood.random_events` wrappers (`AbstractSimpleSet`, `... |
| [`krrood.random_events.variable`](modules/krrood/random_events/variable.md) | [`variable.py`](../../../../krrood/krrood-random-events/src/krrood/random_events/variable.py) | 4 | 24 | 24 | 0 | 0 | Defines the typed random variable hierarchy wrapping C++ `random_events_lib` variable handles: abstract `Variable`, `Continuous... |
<!-- END_MODULE_INDEX -->
