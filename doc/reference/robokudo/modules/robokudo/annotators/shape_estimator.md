[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.shape_estimator`

- **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py) (1069 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 4 classes, 0 top-level functions, 38 total functions/methods (38 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ShapeEstimatorAnnotator`, a threaded geometric primitive fitting annotator that fits spheres, cylinders, and cuboids to `ObjectHypothesis` point clouds via `shape_fitting` and `shape_estimator_adapters`. Includes cylinder axis stabilization (principal-axis and upright prior refitting), canonical cuboid orientation stabilization for near-square faces, model selection heuristics, and per-object 3D inlier/primitive visualization.

> **Module docstring:** Shape estimation for object hypotheses.

This module provides a minimal, pure-Python annotator that fits primitive
shape models to segmented object point clouds.

## Contents

- **Classes:** [`CylinderAxisCandidate`](#class-cylinderaxiscandidate) (0 methods), [`ShapeEstimatorAnnotator`](#class-shapeestimatorannotator) (37 methods), [`ShapeEstimatorAnnotator.Descriptor`](#class-shapeestimatorannotatordescriptor) (0 methods), [`ShapeEstimatorAnnotator.Descriptor.Parameters`](#class-shapeestimatorannotatordescriptorparameters) (1 methods)

## Classes

### Class `CylinderAxisCandidate`

**Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L46-L51`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L46-L51) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Candidate axis direction together with a refitted cylinder.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `str` | *(required)* |  |
| `axis_direction` | `np.ndarray` | *(required)* |  |
| `fit` | `CylinderFit` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ShapeEstimatorAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L54-L1069`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L54-L1069) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 6 test

Estimate one primitive shape per object hypothesis point cloud.

Overview:
1. Validate input cloud (`minimum_point_count`) and optionally run
   statistical outlier removal.
2. Fit enabled primitives (sphere/cylinder/cuboid) on the same filtered
   points.
3. Apply post-fit stabilization:
   - Cylinder: optional axis stabilization from principal/preferred axes.
   - Cuboid: optional in-plane orientation stabilization for near-square faces.
4. Rank accepted candidates with `select_best_shape(...)`.
5. Convert the winning fit to a RoboKudo annotation (`Sphere`, `Cylinder`,
   or `Cuboid`), keep inlier indices mapped to the original object cloud,
   and publish visualization geometries.

Parameter groups:
- Global data quality: `minimum_point_count`, outlier removal settings.
- Shared fit behavior: `distance_threshold`, `robust_loss`.
- Shape gates:
  sphere/cylinder/cuboid enable flags plus per-shape size and ratio limits.
- Candidate selection: `selection_score_tolerance` and cuboid preference
  settings for close scores.
- Stabilization controls: cylinder axis and cuboid orientation stabilization.

Practical tuning order:
1. Set hard physical limits (max radii/heights/extents) for your scene.
2. Tune inlier thresholds (`distance_threshold`, per-shape min inlier ratio).
3. Tune selection preference parameters.
4. Only then tune stabilization triggers/tolerances.

This annotator intentionally favors robust, bounded fits for household-scale
objects.

#### `ShapeEstimatorAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L228-L234`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L228-L234) (7 LOC)

```python
def __init__(self, name: str='ShapeEstimatorAnnotator', descriptor: ShapeEstimatorAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the shape estimator annotator.

**Parameters:**
- `name`: `str` = `'ShapeEstimatorAnnotator'` — Name of the annotator instance
- `descriptor`: `ShapeEstimatorAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ShapeEstimatorAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L236-L268`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L236-L268) (33 LOC)

```python
def compute(self) -> Status
```

**Explanation:** Iterates over all `ObjectHypothesis` annotations in the CAS, invoking `_estimate_shape_for_object_hypothesis` for each and appending any winning `Shape` annotation back onto the hypothesis while accumulating 3D visualization geometries. Publishes collected geometries if non-empty, summarizes `<updated>/<total>` counts in `feedback_message`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Estimate shapes and publish annotations and 3D visualizations.

**Returns:** `Status`

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `len`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self._estimate_shape_for_object_hypothesis`, `object_hypothesis.annotations.append`, `visual_geometries.extend`, `self.get_cas().filter_annotations_by_type`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_annotation_source.py:184 (test_renamed_shape_estimator_names_its_class)`

#### `ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L270-L316`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L270-L316) (47 LOC)

```python
def _estimate_shape_for_object_hypothesis(self, *, object_hypothesis: ObjectHypothesis) -> tuple[Shape, list[dict[str, Any]]] | None
```

**Explanation:** Validates and optionally outlier-filters an `ObjectHypothesis` point cloud (`_prepare_point_cloud`), aborting if fewer than `minimum_point_count` points remain. Collects fitted sphere/cylinder/cuboid candidates (`_collect_shape_candidates`), selects the best model (`_select_best_shape_candidate`), maps filtered inlier indices back to original object-cloud indices, builds the `Shape` annotation through `adapter_for_fit(best_fit).to_annotation`, and generates 3D visualization geometries.

**Contract (Docstring):** Estimate one shape candidate for a single object hypothesis.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`

**Returns:** `tuple[Shape, list[dict[str, Any]]] | None`

**Implementation Details:**
- Key calls: `self._create_visualization_geometries`, `self.get_class_name`, `best_fit_adapter.to_annotation`, `self._map_to_object_indices`, `self._log_selected_candidate`, `adapter_for_fit`, `self._select_best_shape_candidate`, `self._collect_shape_candidates`, `np.asarray`, `len` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:248 (ShapeEstimatorAnnotator.compute)`

#### `ShapeEstimatorAnnotator._valid_point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L318-L326`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L318-L326) (9 LOC)

```python
def _valid_point_cloud(self, *, point_cloud: o3d.geometry.PointCloud | None) -> bool
```

**Explanation:** Return whether a point cloud has enough points for shape estimation.

**Parameters:**
- `point_cloud`: `o3d.geometry.PointCloud | None`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:277 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeEstimatorAnnotator._collect_shape_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L328-L348`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L328-L348) (21 LOC)

```python
def _collect_shape_candidates(self, *, object_hypothesis: ObjectHypothesis, points: np.ndarray) -> list[FittedShape]
```

**Explanation:** Fit all enabled primitives and return accepted candidates.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `points`: `np.ndarray`

**Returns:** `list[FittedShape]` — Returns `candidates`.

**Implementation Details:**
- Key calls: `self._enabled_shape_fit_requests`, `self._record_shape_candidate`, `self._postprocess_shape_candidate`, `adapter.fit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:287 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeEstimatorAnnotator._enabled_shape_fit_requests`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L350-L419`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L350-L419) (70 LOC)

```python
def _enabled_shape_fit_requests(self) -> list[tuple[ShapeFitAdapter, ShapeFitParameters]]
```

**Explanation:** Translates the flat scalar fields on `self.descriptor.parameters` into a list of `(ShapeFitAdapter, ShapeFitParameters)` pairs for whichever primitive families (`fit_sphere`, `fit_cylinder`, `fit_cuboid`) are enabled, binding `SPHERE_FIT_ADAPTER`, `CYLINDER_FIT_ADAPTER`, and `CUBOID_FIT_ADAPTER` to their respective parameter dataclasses.

**Contract (Docstring):** Return enabled shape fitters with explicit fit parameters.

**Returns:** `list[tuple[ShapeFitAdapter, ShapeFitParameters]]`

**Implementation Details:**
- Key calls: `fit_requests.append`, `CuboidFitParameters`, `CylinderFitParameters`, `SphereFitParameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:337 (ShapeEstimatorAnnotator._collect_shape_candidates)`

#### `ShapeEstimatorAnnotator._record_shape_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L421-L440`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L421-L440) (20 LOC)

```python
def _record_shape_candidate(self, *, candidates: list[FittedShape], object_hypothesis: ObjectHypothesis, shape_name: str, fit_result: FittedShape | None) -> None
```

**Explanation:** Append accepted candidate or log its rejection.

**Parameters:**
- `candidates`: `list[FittedShape]`
- `object_hypothesis`: `ObjectHypothesis`
- `shape_name`: `str`
- `fit_result`: `FittedShape | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._log_candidate_metrics`, `candidates.append`, `self._log_rejected_candidate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:338 (ShapeEstimatorAnnotator._collect_shape_candidates)`

#### `ShapeEstimatorAnnotator._postprocess_shape_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L442-L456`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L442-L456) (15 LOC)

```python
def _postprocess_shape_candidate(self, *, fit_result: FittedShape | None, points: np.ndarray) -> FittedShape | None
```

**Explanation:** Apply annotator-level stabilization policies to fitted shape candidates.

**Parameters:**
- `fit_result`: `FittedShape | None`
- `points`: `np.ndarray`

**Returns:** `FittedShape | None`

**Implementation Details:**
- Key calls: `isinstance`, `self._stabilize_cuboid_orientation_if_ambiguous`, `self._stabilize_cylinder_axis_if_tilted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:342 (ShapeEstimatorAnnotator._collect_shape_candidates)`

#### `ShapeEstimatorAnnotator._cylinder_fit_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L458-L474`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L458-L474) (17 LOC)

```python
def _cylinder_fit_constraints(self) -> CylinderFitConstraints
```

**Explanation:** Return cylinder constraints from descriptor parameters.

**Returns:** `CylinderFitConstraints` — Returns `CylinderFitConstraints(distance_threshold=self.descriptor.parameters.distance_threshold, robust_loss=self.descriptor.parameters.robust_loss, max_radius=self.descriptor.parameters.m`.

**Implementation Details:**
- Key calls: `CylinderFitConstraints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:582 (ShapeEstimatorAnnotator._refit_cylinder_axis_candidates)`

#### `ShapeEstimatorAnnotator._select_best_shape_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L476-L496`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L476-L496) (21 LOC)

```python
def _select_best_shape_candidate(self, *, candidates: list[FittedShape]) -> FittedShape | None
```

**Explanation:** Select the best shape candidate using descriptor preferences.

**Parameters:**
- `candidates`: `list[FittedShape]`

**Returns:** `FittedShape | None` — Returns `select_best_shape(candidates=candidates, score_tolerance=self.descriptor.parameters.selection_score_tolerance, prefer_cuboid_when_close=self.descriptor.parameters.prefer_cuboid_whe`.

**Implementation Details:**
- Key calls: `select_best_shape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:292 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeEstimatorAnnotator._prepare_point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L498-L516`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L498-L516) (19 LOC)

```python
def _prepare_point_cloud(self, *, point_cloud: o3d.geometry.PointCloud) -> tuple[o3d.geometry.PointCloud, np.ndarray]
```

**Explanation:** Return a filtered point cloud and retained index mapping.

**Parameters:**
- `point_cloud`: `o3d.geometry.PointCloud`

**Returns:** `tuple[o3d.geometry.PointCloud, np.ndarray]` — Returns `(filtered_cloud, retained_point_indices)`.

**Implementation Details:**
- Key calls: `filtered_cloud.remove_statistical_outlier`, `np.asarray`, `filtered_cloud.select_by_index`, `inlier_indices_as_array.tolist`, `np.arange`, `len`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:280 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeEstimatorAnnotator._stabilize_cylinder_axis_if_tilted`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L518-L547`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L518-L547) (30 LOC)

```python
def _stabilize_cylinder_axis_if_tilted(self, *, cylinder_fit: CylinderFit, points: np.ndarray) -> CylinderFit
```

**Explanation:** Post-processes a fitted `CylinderFit` when `stabilize_cylinder_axis_with_principal_axis` is enabled and at least 8 points exist by generating and refitting candidate axes (`_refit_cylinder_axis_candidates`) and selecting the preferred candidate (`_select_cylinder_axis_candidate`). Returns the stabilized fit only if it differs from `"original"` and passes `_should_accept_stabilized_cylinder_axis`, otherwise retains the original fit.

**Contract (Docstring):** Stabilize cylinder axis using principal axes and optional upright prior.

**Parameters:**
- `cylinder_fit`: `CylinderFit`
- `points`: `np.ndarray`

**Returns:** `CylinderFit`

**Implementation Details:**
- Key calls: `self._log_stabilized_cylinder_axis`, `self._should_accept_stabilized_cylinder_axis`, `self._select_cylinder_axis_candidate`, `self._refit_cylinder_axis_candidates`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:447 (ShapeEstimatorAnnotator._postprocess_shape_candidate)`

#### `ShapeEstimatorAnnotator._refit_cylinder_axis_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L549-L598`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L549-L598) (50 LOC)

```python
def _refit_cylinder_axis_candidates(self, *, cylinder_fit: CylinderFit, points: np.ndarray) -> list[CylinderAxisCandidate]
```

**Explanation:** Seeds a candidate list with the original `CylinderFit`, then iterates over candidate axis directions from `_collect_cylinder_axis_candidates(points=points)`, sign-aligning each to `cylinder_fit.axis_direction` and skipping axes within 1.0 degree of the original. Refits each remaining fixed axis via `refit_cylinder_with_fixed_axis` under configured cylinder constraints and appends every valid refit as a `CylinderAxisCandidate`.

**Contract (Docstring):** Refit configured cylinder axis candidates and include the original fit.

**Parameters:**
- `cylinder_fit`: `CylinderFit`
- `points`: `np.ndarray`

**Returns:** `list[CylinderAxisCandidate]`

**Implementation Details:**
- Key calls: `self._collect_cylinder_axis_candidates`, `self._align_axis_with_reference`, `self._axis_angle_degrees`, `refit_cylinder_with_fixed_axis`, `self._cylinder_fit_constraints`, `candidate_fits.append`, `CylinderAxisCandidate`, `self._normalized_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:527 (ShapeEstimatorAnnotator._stabilize_cylinder_axis_if_tilted)`

#### `ShapeEstimatorAnnotator._align_axis_with_reference`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L600-L607`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L600-L607) (8 LOC)

```python
def _align_axis_with_reference(self, *, axis_direction: np.ndarray, reference_axis_direction: np.ndarray) -> np.ndarray
```

**Explanation:** Return an axis direction flipped to agree with a reference direction.

**Parameters:**
- `axis_direction`: `np.ndarray`
- `reference_axis_direction`: `np.ndarray`

**Returns:** `np.ndarray` — Returns `aligned_axis_direction`.

**Implementation Details:**
- Key calls: `float`, `np.dot`, `np.asarray(axis_direction, dtype=np.float64).copy`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:566 (ShapeEstimatorAnnotator._refit_cylinder_axis_candidates)`

#### `ShapeEstimatorAnnotator._should_accept_stabilized_cylinder_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L609-L634`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L609-L634) (26 LOC)

```python
def _should_accept_stabilized_cylinder_axis(self, *, original_fit: CylinderFit, selected_candidate: CylinderAxisCandidate) -> bool
```

**Explanation:** Gatekeeper deciding whether a stabilized `CylinderAxisCandidate` replaces `original_fit`. Rejects the stabilized candidate if its angular deviation does not exceed `cylinder_axis_stabilization_trigger_degrees` without strictly improving score, or if its score drops below `original_fit.score - cylinder_axis_stabilization_max_score_drop`.

**Contract (Docstring):** Return whether a stabilized cylinder candidate should replace the original.

**Parameters:**
- `original_fit`: `CylinderFit`
- `selected_candidate`: `CylinderAxisCandidate`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._axis_angle_degrees`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:537 (ShapeEstimatorAnnotator._stabilize_cylinder_axis_if_tilted)`

#### `ShapeEstimatorAnnotator._log_stabilized_cylinder_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L636-L655`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L636-L655) (20 LOC)

```python
def _log_stabilized_cylinder_axis(self, *, original_fit: CylinderFit, selected_candidate: CylinderAxisCandidate) -> None
```

**Explanation:** Log an accepted cylinder-axis stabilization.

**Parameters:**
- `original_fit`: `CylinderFit`
- `selected_candidate`: `CylinderAxisCandidate`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `self._axis_angle_degrees`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:543 (ShapeEstimatorAnnotator._stabilize_cylinder_axis_if_tilted)`

#### `ShapeEstimatorAnnotator._collect_cylinder_axis_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L657-L680`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L657-L680) (24 LOC)

```python
def _collect_cylinder_axis_candidates(self, *, points: np.ndarray) -> list[tuple[str, np.ndarray]]
```

**Explanation:** Return candidate cylinder axis directions for stabilization.

**Parameters:**
- `points`: `np.ndarray`

**Returns:** `list[tuple[str, np.ndarray]]` — Returns `distinct_axes`.

**Implementation Details:**
- Key calls: `self._contains_similar_axis_direction`, `distinct_axes.append`, `candidate_axes.append`, `self._preferred_cylinder_axis_direction`, `enumerate`, `self._point_cloud_principal_axes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:563 (ShapeEstimatorAnnotator._refit_cylinder_axis_candidates)`

#### `ShapeEstimatorAnnotator._contains_similar_axis_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L682-L696`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L682-L696) (15 LOC)

```python
def _contains_similar_axis_direction(self, *, existing_axis_candidates: list[tuple[str, np.ndarray]], candidate_axis_direction: np.ndarray, similarity_threshold_degrees: float=8.0) -> bool
```

**Explanation:** Return whether candidate axis is similar to one axis already in the list.

**Parameters:**
- `existing_axis_candidates`: `list[tuple[str, np.ndarray]]`
- `candidate_axis_direction`: `np.ndarray`
- `similarity_threshold_degrees`: `float` = `8.0`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._axis_angle_degrees`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:674 (ShapeEstimatorAnnotator._collect_cylinder_axis_candidates)`

#### `ShapeEstimatorAnnotator._preferred_cylinder_axis_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L698-L709`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L698-L709) (12 LOC)

```python
def _preferred_cylinder_axis_direction(self) -> np.ndarray | None
```

**Explanation:** Return configured preferred cylinder axis direction if valid.

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `self._normalized_vector`, `np.linalg.norm`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:668 (ShapeEstimatorAnnotator._collect_cylinder_axis_candidates)`, `robokudo/src/robokudo/annotators/shape_estimator.py:721 (ShapeEstimatorAnnotator._select_cylinder_axis_candidate)`

#### `ShapeEstimatorAnnotator._select_cylinder_axis_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L711-L746`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L711-L746) (36 LOC)

```python
def _select_cylinder_axis_candidate(self, *, candidate_fits: list[CylinderAxisCandidate]) -> CylinderAxisCandidate
```

**Explanation:** Selects the winning `CylinderAxisCandidate` by maximum fit score when no preferred upright axis is configured. When `_preferred_cylinder_axis_direction()` is available, retains all candidates within `upright_cylinder_axis_score_tolerance` of the highest score and picks the one with the smallest angle to the preferred upright direction (breaking ties by highest score).

**Contract (Docstring):** Select one cylinder axis candidate by score and optional upright preference.

**Parameters:**
- `candidate_fits`: `list[CylinderAxisCandidate]`

**Returns:** `CylinderAxisCandidate`

**Implementation Details:**
- Key calls: `min`, `self._axis_angle_degrees`, `len`, `self._preferred_cylinder_axis_direction`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:531 (ShapeEstimatorAnnotator._stabilize_cylinder_axis_if_tilted)`

#### `ShapeEstimatorAnnotator._point_cloud_principal_axes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L748-L757`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L748-L757) (10 LOC)

```python
def _point_cloud_principal_axes(self, *, points: np.ndarray) -> list[np.ndarray]
```

**Explanation:** Return principal point-cloud axes sorted by descending variance.

**Parameters:**
- `points`: `np.ndarray`

**Returns:** `list[np.ndarray]` — Returns `[self._normalized_vector(vector=eigenvectors[:, axis_index]) for axis_index in sorted_indices]`.

**Implementation Details:**
- Key calls: `self._normalized_vector`, `np.argsort`, `np.linalg.eigh`, `np.cov`, `points.mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:662 (ShapeEstimatorAnnotator._collect_cylinder_axis_candidates)`

#### `ShapeEstimatorAnnotator._axis_angle_degrees`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L759-L772`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L759-L772) (14 LOC)

```python
def _axis_angle_degrees(self, *, first_axis: np.ndarray, second_axis: np.ndarray) -> float
```

**Explanation:** Return unsigned angle in degrees between two axis directions.

**Parameters:**
- `first_axis`: `np.ndarray`
- `second_axis`: `np.ndarray`

**Returns:** `float` — Returns `float(np.degrees(np.arccos(cosine)))`.

**Implementation Details:**
- Key calls: `float`, `np.degrees`, `np.arccos`, `np.clip`, `np.abs`, `np.dot`, `self._normalized_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:571 (ShapeEstimatorAnnotator._refit_cylinder_axis_candidates)`, `robokudo/src/robokudo/annotators/shape_estimator.py:616 (ShapeEstimatorAnnotator._should_accept_stabilized_cylinder_axis)`, `robokudo/src/robokudo/annotators/shape_estimator.py:645 (ShapeEstimatorAnnotator._log_stabilized_cylinder_axis)`, `robokudo/src/robokudo/annotators/shape_estimator.py:691 (ShapeEstimatorAnnotator._contains_similar_axis_direction)`, `robokudo/src/robokudo/annotators/shape_estimator.py:740 (ShapeEstimatorAnnotator._select_cylinder_axis_candidate)`

#### `ShapeEstimatorAnnotator._normalized_vector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L774-L779`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L774-L779) (6 LOC)

```python
def _normalized_vector(self, *, vector: np.ndarray) -> np.ndarray
```

**Explanation:** Return normalized vector with safe fallback for near-zero norm.

**Parameters:**
- `vector`: `np.ndarray`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.asarray`, `float`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:556 (ShapeEstimatorAnnotator._refit_cylinder_axis_candidates)`, `robokudo/src/robokudo/annotators/shape_estimator.py:709 (ShapeEstimatorAnnotator._preferred_cylinder_axis_direction)`, `robokudo/src/robokudo/annotators/shape_estimator.py:755 (ShapeEstimatorAnnotator._point_cloud_principal_axes)`, `robokudo/src/robokudo/annotators/shape_estimator.py:763 (ShapeEstimatorAnnotator._axis_angle_degrees)`, `robokudo/src/robokudo/annotators/shape_estimator.py:764 (ShapeEstimatorAnnotator._axis_angle_degrees)`

#### `ShapeEstimatorAnnotator._stabilize_cuboid_orientation_if_ambiguous`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L781-L816`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L781-L816) (36 LOC)

```python
def _stabilize_cuboid_orientation_if_ambiguous(self, *, cuboid_fit: CuboidFit, points: np.ndarray) -> CuboidFit
```

**Explanation:** Checks whether a fitted `CuboidFit` has near-square visible in-plane extents (using `_cuboid_orientation_axis_indices` and `_cuboid_in_plane_orientation_is_ambiguous`) when `stabilize_ambiguous_cuboid_orientation` is enabled. If orientation is ambiguous, constructs a canonical right-handed rotation matrix (`_stabilized_cuboid_rotation_matrix`) and refits or preserves the cuboid via `_refit_cuboid_or_keep_original`.

**Contract (Docstring):** Stabilize in-plane cuboid orientation for near-square visible faces.

**Parameters:**
- `cuboid_fit`: `CuboidFit`
- `points`: `np.ndarray`

**Returns:** `CuboidFit`

**Implementation Details:**
- Key calls: `self._refit_cuboid_or_keep_original`, `self._stabilized_cuboid_rotation_matrix`, `np.asarray`, `self._cuboid_in_plane_orientation_is_ambiguous`, `self._cuboid_orientation_axis_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:452 (ShapeEstimatorAnnotator._postprocess_shape_candidate)`

#### `ShapeEstimatorAnnotator._cuboid_orientation_axis_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L818-L830`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L818-L830) (13 LOC)

```python
def _cuboid_orientation_axis_indices(self, *, extents: np.ndarray) -> tuple[int, int, int]
```

**Explanation:** Return normal-axis index followed by the two in-plane axis indices.

**Parameters:**
- `extents`: `np.ndarray`

**Returns:** `tuple[int, int, int]` — Returns `(smallest_axis_index, in_plane_axis_indices[0], in_plane_axis_indices[1])`.

**Implementation Details:**
- Key calls: `range`, `int`, `np.argmin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:793 (ShapeEstimatorAnnotator._stabilize_cuboid_orientation_if_ambiguous)`

#### `ShapeEstimatorAnnotator._cuboid_in_plane_orientation_is_ambiguous`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L832-L848`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L832-L848) (17 LOC)

```python
def _cuboid_in_plane_orientation_is_ambiguous(self, *, extents: np.ndarray, first_in_plane_axis_index: int, second_in_plane_axis_index: int) -> bool
```

**Explanation:** Return whether in-plane extents are close enough to stabilize.

**Parameters:**
- `extents`: `np.ndarray`
- `first_in_plane_axis_index`: `int`
- `second_in_plane_axis_index`: `int`

**Returns:** `bool` — Returns `in_plane_extent_relative_difference <= self.descriptor.parameters.cuboid_ambiguous_in_plane_extent_relative_difference`.

**Implementation Details:**
- Key calls: `abs`, `max`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:795 (ShapeEstimatorAnnotator._stabilize_cuboid_orientation_if_ambiguous)`

#### `ShapeEstimatorAnnotator._stabilized_cuboid_rotation_matrix`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L850-L886`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L850-L886) (37 LOC)

```python
def _stabilized_cuboid_rotation_matrix(self, *, rotation_matrix: np.ndarray, smallest_axis_index: int, first_in_plane_axis_index: int, second_in_plane_axis_index: int) -> np.ndarray | None
```

**Explanation:** Builds a canonical 3x3 cuboid rotation matrix preserving the unit `normal_axis` along `smallest_axis_index` while projecting a fixed reference axis onto the face plane (`_first_projected_reference_axis`) to form deterministic in-plane axes via `_canonical_cuboid_plane_axes`. Flips the second in-plane axis sign if needed to guarantee a proper right-handed rotation (`det > 0`).

**Contract (Docstring):** Return a cuboid rotation matrix with canonical in-plane axes.

**Parameters:**
- `rotation_matrix`: `np.ndarray`
- `smallest_axis_index`: `int`
- `first_in_plane_axis_index`: `int`
- `second_in_plane_axis_index`: `int`

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `np.linalg.det`, `np.asarray(rotation_matrix, dtype=np.float64).copy`, `np.asarray`, `self._canonical_cuboid_plane_axes`, `self._first_projected_reference_axis`, `max`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:803 (ShapeEstimatorAnnotator._stabilize_cuboid_orientation_if_ambiguous)`

#### `ShapeEstimatorAnnotator._first_projected_reference_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L888-L903`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L888-L903) (16 LOC)

```python
def _first_projected_reference_axis(self, *, normal_axis: np.ndarray) -> np.ndarray | None
```

**Explanation:** Return the first global reference axis that projects onto the cuboid plane.

**Parameters:**
- `normal_axis`: `np.ndarray`

**Returns:** `np.ndarray | None`

**Implementation Details:**
- Key calls: `self._project_axis_onto_plane`, `np.linalg.norm`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:861 (ShapeEstimatorAnnotator._stabilized_cuboid_rotation_matrix)`

#### `ShapeEstimatorAnnotator._canonical_cuboid_plane_axes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L905-L929`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L905-L929) (25 LOC)

```python
def _canonical_cuboid_plane_axes(self, *, projected_reference_axis: np.ndarray, normal_axis: np.ndarray, original_first_axis: np.ndarray, original_second_axis: np.ndarray) -> tuple[np.ndarray, np.ndarray]
```

**Explanation:** Normalizes `projected_reference_axis` as `canonical_first_axis` (flipping its sign if anti-aligned with `original_first_axis`), derives an orthogonal `canonical_second_axis = cross(normal_axis, canonical_first_axis)`, and jointly negates both axes if `canonical_second_axis` opposes `original_second_axis` so the canonical frame stays closest to the original orientation.

**Contract (Docstring):** Return canonical in-plane axes aligned with the original axis signs.

**Parameters:**
- `projected_reference_axis`: `np.ndarray`
- `normal_axis`: `np.ndarray`
- `original_first_axis`: `np.ndarray`
- `original_second_axis`: `np.ndarray`

**Returns:** `tuple[np.ndarray, np.ndarray]`

**Implementation Details:**
- Key calls: `float`, `np.dot`, `max`, `np.linalg.norm`, `np.cross`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:867 (ShapeEstimatorAnnotator._stabilized_cuboid_rotation_matrix)`

#### `ShapeEstimatorAnnotator._refit_cuboid_or_keep_original`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L931-L951`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L931-L951) (21 LOC)

```python
def _refit_cuboid_or_keep_original(self, *, cuboid_fit: CuboidFit, points: np.ndarray, stabilized_rotation_matrix: np.ndarray) -> CuboidFit
```

**Explanation:** Refit a stabilized cuboid and keep the original fit on failure.

**Parameters:**
- `cuboid_fit`: `CuboidFit`
- `points`: `np.ndarray`
- `stabilized_rotation_matrix`: `np.ndarray`

**Returns:** `CuboidFit`

**Implementation Details:**
- Key calls: `refit_cuboid_with_fixed_orientation`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:812 (ShapeEstimatorAnnotator._stabilize_cuboid_orientation_if_ambiguous)`

#### `ShapeEstimatorAnnotator._project_axis_onto_plane`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L953-L959`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L953-L959) (7 LOC)

```python
def _project_axis_onto_plane(self, *, axis: np.ndarray, plane_normal: np.ndarray) -> np.ndarray
```

**Explanation:** Project axis onto the plane orthogonal to the given plane normal.

**Parameters:**
- `axis`: `np.ndarray`
- `plane_normal`: `np.ndarray`

**Returns:** `np.ndarray` — Returns `np.asarray(axis, dtype=np.float64) - float(np.dot(axis, plane_normal)) * np.asarray(plane_normal, dtype=np.float64)`.

**Implementation Details:**
- Key calls: `np.asarray`, `float`, `np.dot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:898 (ShapeEstimatorAnnotator._first_projected_reference_axis)`

#### `ShapeEstimatorAnnotator._map_to_object_indices`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L961-L984`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L961-L984) (24 LOC)

```python
def _map_to_object_indices(self, *, object_hypothesis: ObjectHypothesis, local_indices: np.ndarray) -> list[int]
```

**Explanation:** Map local point indices back to object hypothesis index space.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `local_indices`: `np.ndarray`

**Returns:** `list[int]`

**Implementation Details:**
- Key calls: `local_indices.astype(np.int64).tolist`, `local_indices.astype`, `len`, `np.asarray(object_hypothesis.point_indices[0], dtype=np.int64).reshape`, `np.asarray`, `nested_indices[local_indices].astype(np.int64).tolist`, `nested_indices[local_indices].astype`, `isinstance`, `object_indices[local_indices].astype(np.int64).tolist`, `object_indices[local_indices].astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:303 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeEstimatorAnnotator._create_visualization_geometries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L986-L1018`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L986-L1018) (33 LOC)

```python
def _create_visualization_geometries(self, *, object_hypothesis: ObjectHypothesis, filtered_cloud: o3d.geometry.PointCloud, best_fit: FittedShape) -> list[dict[str, Any]]
```

**Explanation:** Builds three named Open3D visualization entries for a fitted object hypothesis via `adapter_for_fit(best_fit)`: an inlier/outlier colored point cloud (`<name>_<shape>_points`), the fitted primitive mesh/wireframe (`<name>_<shape>_fit`), and its local coordinate frame (`<name>_<shape>_frame`).

**Contract (Docstring):** Create visualization geometries for one fitted object.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `filtered_cloud`: `o3d.geometry.PointCloud`
- `best_fit`: `FittedShape`

**Returns:** `list[dict[str, Any]]`

**Implementation Details:**
- Key calls: `fit_adapter.to_coordinate_frame`, `fit_adapter.to_o3d_geometry`, `self._create_inlier_colored_cloud`, `adapter_for_fit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:311 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeEstimatorAnnotator._create_inlier_colored_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L1020-L1031`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L1020-L1031) (12 LOC)

```python
def _create_inlier_colored_cloud(self, *, cloud: o3d.geometry.PointCloud, inlier_indices: np.ndarray) -> o3d.geometry.PointCloud
```

**Explanation:** Return a copy of the cloud with inliers and outliers color coded.

**Parameters:**
- `cloud`: `o3d.geometry.PointCloud`
- `inlier_indices`: `np.ndarray`

**Returns:** `o3d.geometry.PointCloud` — Returns `colored_cloud`.

**Implementation Details:**
- Key calls: `o3d.utility.Vector3dVector`, `np.asarray`, `np.tile`, `len`, `copy.deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:998 (ShapeEstimatorAnnotator._create_visualization_geometries)`

#### `ShapeEstimatorAnnotator._log_rejected_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L1033-L1045`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L1033-L1045) (13 LOC)

```python
def _log_rejected_candidate(self, *, object_hypothesis: ObjectHypothesis, shape_name: str) -> None
```

**Explanation:** Log one rejected shape candidate.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `shape_name`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:431 (ShapeEstimatorAnnotator._record_shape_candidate)`

#### `ShapeEstimatorAnnotator._log_candidate_metrics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L1047-L1057`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L1047-L1057) (11 LOC)

```python
def _log_candidate_metrics(self, *, object_hypothesis: ObjectHypothesis, fit_result: FittedShape) -> None
```

**Explanation:** Log shape candidate metrics for debugging.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `fit_result`: `FittedShape`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `adapter_for_fit(fit_result).summary`, `adapter_for_fit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:438 (ShapeEstimatorAnnotator._record_shape_candidate)`

#### `ShapeEstimatorAnnotator._log_selected_candidate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L1059-L1069`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L1059-L1069) (11 LOC)

```python
def _log_selected_candidate(self, *, object_hypothesis: ObjectHypothesis, fit_result: FittedShape) -> None
```

**Explanation:** Log selected candidate metrics for debugging.

**Parameters:**
- `object_hypothesis`: `ObjectHypothesis`
- `fit_result`: `FittedShape`

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.info`, `adapter_for_fit(fit_result).summary`, `adapter_for_fit`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:296 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

### Class `ShapeEstimatorAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L89-L226`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L89-L226) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for shape estimation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ShapeEstimatorAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L92-L224`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L92-L224) | **Class references:** 1 prod, 0 test

Parameter container for shape estimation.

#### `ShapeEstimatorAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/shape_estimator.py:L95-L224`](../../../../../../robokudo/src/robokudo/annotators/shape_estimator.py#L95-L224) (130 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes the comprehensive suite of primitive-fitting, outlier-filtering, cylinder-axis stabilization, cuboid-orientation stabilization, model-selection, and diagnostic logging thresholds for `ShapeEstimatorAnnotator`. Enables cylinder and cuboid fitting by default (`fit_sphere = False`, `fit_cylinder = True`, `fit_cuboid = True`) with `minimum_point_count = 80`, `distance_threshold = 0.01` m, `robust_loss = "soft_l1"`, upright cylinder prior `(0, 0, 1)`, and cuboid preference margins.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cuboid_ambiguous_in_plane_extent_relative_difference`, `self.cuboid_box_like_cross_section_asymmetry_threshold`, `self.cuboid_box_like_cube_axis_similarity_tolerance`, `self.cuboid_distance_threshold`, `self.cuboid_minimum_inlier_ratio`, `self.cuboid_preference_inlier_ratio_tolerance`, `self.cuboid_preference_score_margin`, `self.cylinder_axis_stabilization_max_score_drop`, `self.cylinder_axis_stabilization_trigger_degrees`, `self.cylinder_consensus_trials` ...

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
