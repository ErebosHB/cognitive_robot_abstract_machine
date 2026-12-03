[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.shape_fitting`

- **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py) (1251 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 7 classes, 30 top-level functions, 30 total functions/methods (30 active, 0 test-only, 0 unreferenced)

## Overview

Implements robust 3D geometric primitive fitting and model selection for segmented object point clouds: bounded nonlinear least-squares sphere (`fit_sphere`) and multi-start/consensus/polished cylinder (`fit_cylinder`, `refit_cylinder_with_fixed_axis`) fitters, robust OBB cuboid fitting (`fit_cuboid`, `refit_cuboid_with_fixed_orientation`), geometric sanity gates, and volume-aware `select_best_shape` model selection.

> **Module docstring:** Utilities for fitting primitive shapes to 3D points.

This module provides robust least-squares based fitting for sphere and cylinder models,
plus a cuboid approximation based on oriented bounding boxes. The implementation is
intended for segmented object-level point sets.

## Contents

- **Top-Level Functions:** [`sphere_residuals`](#sphere_residuals), [`cylinder_residuals`](#cylinder_residuals), [`fit_sphere`](#fit_sphere), [`fit_cylinder`](#fit_cylinder), [`_fit_cylinder_from_initialization`](#_fit_cylinder_from_initialization), [`_build_cylinder_fit_from_parameters`](#_build_cylinder_fit_from_parameters), [`refit_cylinder_with_fixed_axis`](#refit_cylinder_with_fixed_axis), [`_fit_fixed_axis_cylinder_radius`](#_fit_fixed_axis_cylinder_radius), [`_fixed_axis_cylinder_inliers`](#_fixed_axis_cylinder_inliers), [`_fixed_axis_cylinder_extent`](#_fixed_axis_cylinder_extent), [`_fixed_axis_cylinder_passes_geometry_limits`](#_fixed_axis_cylinder_passes_geometry_limits), [`_fixed_axis_cylinder_fit_from_measurements`](#_fixed_axis_cylinder_fit_from_measurements), [`_generate_cylinder_initial_parameter_sets`](#_generate_cylinder_initial_parameter_sets), [`_consensus_axis_candidates`](#_consensus_axis_candidates), [`_provisional_cylinder_axis_quality`](#_provisional_cylinder_axis_quality), [`_initial_cylinder_radius`](#_initial_cylinder_radius), [`_append_axis_if_distinct`](#_append_axis_if_distinct), [`_is_better_cylinder_fit`](#_is_better_cylinder_fit), [`fit_cuboid`](#fit_cuboid), [`refit_cuboid_with_fixed_orientation`](#refit_cuboid_with_fixed_orientation), [`select_best_shape`](#select_best_shape), [`point_to_oriented_box_surface_distance`](#point_to_oriented_box_surface_distance), [`compute_fit_score`](#compute_fit_score), [`_principal_axes`](#_principal_axes), [`_normalize_vector`](#_normalize_vector), [`_fitted_shape_volume`](#_fitted_shape_volume), [`_cross_section_max_extent`](#_cross_section_max_extent), [`_orthogonal_basis`](#_orthogonal_basis), [`_point_cloud_max_extent`](#_point_cloud_max_extent), [`_is_box_like_extent_profile`](#_is_box_like_extent_profile)
- **Classes:** [`SphereFit`](#class-spherefit) (0 methods), [`CylinderFit`](#class-cylinderfit) (0 methods), [`CuboidFit`](#class-cuboidfit) (0 methods), [`CylinderFitConstraints`](#class-cylinderfitconstraints) (0 methods), [`CylinderInitializationSettings`](#class-cylinderinitializationsettings) (0 methods), [`FixedAxisCylinderRadiusFit`](#class-fixedaxiscylinderradiusfit) (0 methods), [`FixedAxisCylinderExtent`](#class-fixedaxiscylinderextent) (0 methods)

## Top-Level Functions

### `sphere_residuals`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L118-L125`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L118-L125) (8 LOC)

```python
def sphere_residuals(parameters: np.ndarray, points: np.ndarray) -> np.ndarray
```

**Explanation:** Compute sphere residuals for optimization.

**Parameters:**
- `parameters`: `np.ndarray`
- `points`: `np.ndarray`

**Returns:** `np.ndarray` — Returns `point_distances - radius`.

**Implementation Details:**
- Key calls: `np.linalg.norm`, `max`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:191 (fit_sphere)`, `robokudo/src/robokudo/utils/shape_fitting.py:200 (fit_sphere)`

### `cylinder_residuals`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L128-L140`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L128-L140) (13 LOC)

```python
def cylinder_residuals(parameters: np.ndarray, points: np.ndarray) -> np.ndarray
```

**Explanation:** Compute cylinder residuals for optimization.

**Parameters:**
- `parameters`: `np.ndarray`
- `points`: `np.ndarray`

**Returns:** `np.ndarray` — Returns `radial_distances - radius`.

**Implementation Details:**
- Key calls: `np.linalg.norm`, `np.outer`, `max`, `float`, `_normalize_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:368 (_fit_cylinder_from_initialization)`, `robokudo/src/robokudo/utils/shape_fitting.py:385 (_fit_cylinder_from_initialization)`, `robokudo/src/robokudo/utils/shape_fitting.py:379 (_fit_cylinder_from_initialization)`, `robokudo/src/robokudo/utils/shape_fitting.py:410 (_build_cylinder_fit_from_parameters)`

### `fit_sphere`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L143-L246`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L143-L246) (104 LOC)

```python
def fit_sphere(points: np.ndarray, distance_threshold: float, robust_loss: str='soft_l1', max_radius: float=np.inf, max_radius_to_bbox_diagonal_ratio: float=np.inf, max_radius_to_observed_extent_ratio: float=np.inf, max_center_distance_to_bbox_diagonal_ratio: float=np.inf, min_inlier_ratio: float=0.0) -> SphereFit | None
```

**Explanation:** Fits a 3D sphere `[cx, cy, cz, r]` to `points` using bounded nonlinear least squares (`scipy.optimize.least_squares` on `sphere_residuals`) with robust loss (`soft_l1` by default) and `f_scale=distance_threshold`. Seeds optimization at the point centroid and median radial distance, rejects degenerate or out-of-bounds fits against `max_radius`, `max_radius_to_observed_extent_ratio`, `max_radius_to_bbox_diagonal_ratio`, `max_center_distance_to_bbox_diagonal_ratio`, and `min_inlier_ratio`, and returns a scored `SphereFit` (or `None` if rejected).

**Contract (Docstring):** Fit a sphere model and return model quality and inliers.

**Parameters:**
- `points`: `np.ndarray`
- `distance_threshold`: `float`
- `robust_loss`: `str` = `'soft_l1'`
- `max_radius`: `float` = `np.inf`
- `max_radius_to_bbox_diagonal_ratio`: `float` = `np.inf`
- `max_radius_to_observed_extent_ratio`: `float` = `np.inf`
- `max_center_distance_to_bbox_diagonal_ratio`: `float` = `np.inf`
- `min_inlier_ratio`: `float` = `0.0`

**Returns:** `SphereFit | None`

**Implementation Details:**
- Key calls: `SphereFit`, `optimization_result.x[:3].astype`, `inlier_indices.astype`, `compute_fit_score`, `float`, `len`, `np.sqrt`, `np.mean`, `np.square`, `points.mean` (+12 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:276 (SphereFitAdapter.fit)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:32 (TestShapeFitting.test_fit_sphere_with_noisy_surface_points)`, `test/robokudo_test/test_utils_shape_fitting.py:335 (TestShapeFitting.test_fit_sphere_rejects_radius_over_one_meter)`, `test/robokudo_test/test_utils_shape_fitting.py:351 (TestShapeFitting.test_fit_sphere_rejects_implausible_radius_for_small_patch)`, `test/robokudo_test/test_utils_shape_fitting.py:356 (TestShapeFitting.test_fit_sphere_rejects_implausible_radius_for_small_patch)`, `test/robokudo_test/test_utils_shape_fitting.py:379 (TestShapeFitting.test_fit_sphere_rejects_large_radius_for_small_observed_extent)` (+1 more)

### `fit_cylinder`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L249-L353`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L249-L353) (105 LOC)

```python
def fit_cylinder(points: np.ndarray, distance_threshold: float, robust_loss: str='soft_l1', max_radius: float=np.inf, max_height: float=np.inf, max_radius_to_bbox_diagonal_ratio: float=np.inf, max_radius_to_cross_section_extent_ratio: float=np.inf, max_axis_center_distance_to_bbox_diagonal_ratio: float=np.inf, min_inlier_ratio: float=0.0, max_initializations: int=8, consensus_trials: int=24, inlier_polishing_iterations: int=0) -> CylinderFit | None
```

**Explanation:** Multi-start robust 3D cylinder fitter that packages geometric bounds (`CylinderFitConstraints`) and search settings (`CylinderInitializationSettings`), validates inputs (requiring at least 8 points and valid positive limits), and generates distinct axis/center/radius initializations via `_generate_cylinder_initial_parameter_sets`. Runs `_fit_cylinder_from_initialization` from each start, selects the best candidate using `_is_better_cylinder_fit`, enforces `min_inlier_ratio`, and returns the winning `CylinderFit` or `None`.

**Contract (Docstring):** Fit a cylinder model and return model quality and inliers.

**Parameters:**
- `points`: `np.ndarray`
- `distance_threshold`: `float`
- `robust_loss`: `str` = `'soft_l1'`
- `max_radius`: `float` = `np.inf`
- `max_height`: `float` = `np.inf`
- `max_radius_to_bbox_diagonal_ratio`: `float` = `np.inf`
- `max_radius_to_cross_section_extent_ratio`: `float` = `np.inf`
- `max_axis_center_distance_to_bbox_diagonal_ratio`: `float` = `np.inf`
- `min_inlier_ratio`: `float` = `0.0`
- `max_initializations`: `int` = `8`
- `consensus_trials`: `int` = `24`
- `inlier_polishing_iterations`: `int` = `0`

**Returns:** `CylinderFit | None`

**Implementation Details:**
- Key calls: `_fit_cylinder_from_initialization`, `_is_better_cylinder_fit`, `np.asarray`, `len`, `_generate_cylinder_initial_parameter_sets`, `np.isfinite`, `CylinderInitializationSettings`, `CylinderFitConstraints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:371 (CylinderFitAdapter.fit)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:53 (TestShapeFitting.test_fit_cylinder_with_noisy_surface_points)`, `test/robokudo_test/test_utils_shape_fitting.py:409 (TestShapeFitting.test_fit_cylinder_rejects_radius_over_limit)`, `test/robokudo_test/test_utils_shape_fitting.py:427 (TestShapeFitting.test_fit_cylinder_rejects_large_radius_for_small_cross_section_arc)`, `test/robokudo_test/test_utils_shape_fitting.py:434 (TestShapeFitting.test_fit_cylinder_rejects_large_radius_for_small_cross_section_arc)`

### `_fit_cylinder_from_initialization`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L356-L399`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L356-L399) (44 LOC)

```python
def _fit_cylinder_from_initialization(points: np.ndarray, initial_parameters: np.ndarray, lower_bounds: np.ndarray, upper_bounds: np.ndarray, constraints: CylinderFitConstraints, initialization_settings: CylinderInitializationSettings) -> CylinderFit | None
```

**Explanation:** Executes a single bounded `scipy.optimize.least_squares` cylinder fit (`max_nfev=500`, configured `robust_loss`) from one 7-element `[px, py, pz, ax, ay, az, r]` initialization vector. Optionally performs `inlier_polishing_iterations` rounds of linear least-squares refinement restricted strictly to inliers within `constraints.distance_threshold` (stopping early if fewer than 8 inliers remain), then validates and constructs a `CylinderFit` via `_build_cylinder_fit_from_parameters`.

**Contract (Docstring):** Run one cylinder optimization from one initialization and validate the result.

**Parameters:**
- `points`: `np.ndarray`
- `initial_parameters`: `np.ndarray`
- `lower_bounds`: `np.ndarray`
- `upper_bounds`: `np.ndarray`
- `constraints`: `CylinderFitConstraints`
- `initialization_settings`: `CylinderInitializationSettings`

**Returns:** `CylinderFit | None`

**Implementation Details:**
- Key calls: `_build_cylinder_fit_from_parameters`, `range`, `np.abs`, `cylinder_residuals`, `np.where`, `len`, `least_squares`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:332 (fit_cylinder)`

### `_build_cylinder_fit_from_parameters`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L402-L476`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L402-L476) (75 LOC)

```python
def _build_cylinder_fit_from_parameters(parameters: np.ndarray, points: np.ndarray, constraints: CylinderFitConstraints) -> CylinderFit | None
```

**Explanation:** Validates an optimized 7D cylinder parameter vector against `points` and `constraints` and builds a scored `CylinderFit`. Computes inliers within `distance_threshold`, projects points onto the normalized axis to recover finite `height` and midpoint `axis_center`, checks `max_radius`, `max_height`, radius-to-bbox-diagonal, center-offset-to-bbox-diagonal, and radius-to-cross-section-extent ratios, scores with `complexity_penalty=0.02`, and rejects candidates scoring at or below `MIN_ACCEPTABLE_CYLINDER_SCORE`.

**Contract (Docstring):** Validate one optimized cylinder parameter vector and construct a fit object.

**Parameters:**
- `parameters`: `np.ndarray`
- `points`: `np.ndarray`
- `constraints`: `CylinderFitConstraints`

**Returns:** `CylinderFit | None`

**Implementation Details:**
- Key calls: `CylinderFit`, `axis_center.astype`, `axis_direction.astype`, `float`, `inlier_indices.astype`, `compute_fit_score`, `len`, `np.sqrt`, `np.mean`, `np.square` (+13 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:395 (_fit_cylinder_from_initialization)`

### `refit_cylinder_with_fixed_axis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L479-L533`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L479-L533) (55 LOC)

```python
def refit_cylinder_with_fixed_axis(points: np.ndarray, fixed_axis_direction: np.ndarray, constraints: CylinderFitConstraints, min_inlier_ratio: float) -> CylinderFit | None
```

**Explanation:** Refits a cylinder's radius, finite height, and center while locking its axis to `fixed_axis_direction` (used by `ShapeEstimatorAnnotator` for principal-axis and upright-prior stabilization). Normalizes the axis anchored at the point centroid, solves and polishes radial distance via `_fit_fixed_axis_cylinder_radius`, bounds axial extent via `_fixed_axis_cylinder_extent`, verifies geometric gates (`_fixed_axis_cylinder_passes_geometry_limits`) and `min_inlier_ratio`, and assembles the resulting `CylinderFit`.

**Contract (Docstring):** Refit cylinder radius and finite height while keeping axis direction fixed.

**Parameters:**
- `points`: `np.ndarray`
- `fixed_axis_direction`: `np.ndarray`
- `constraints`: `CylinderFitConstraints`
- `min_inlier_ratio`: `float`

**Returns:** `CylinderFit | None`

**Implementation Details:**
- Key calls: `_fixed_axis_cylinder_fit_from_measurements`, `len`, `float`, `_fixed_axis_cylinder_passes_geometry_limits`, `_fixed_axis_cylinder_extent`, `_fit_fixed_axis_cylinder_radius`, `points.mean`, `_normalize_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:579 (ShapeEstimatorAnnotator._refit_cylinder_axis_candidates)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:75 (TestShapeFitting.test_refit_cylinder_with_fixed_axis)`

### `_fit_fixed_axis_cylinder_radius`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L536-L580`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L536-L580) (45 LOC)

```python
def _fit_fixed_axis_cylinder_radius(points: np.ndarray, axis_point: np.ndarray, axis_direction: np.ndarray, constraints: CylinderFitConstraints) -> FixedAxisCylinderRadiusFit | None
```

**Explanation:** Estimates and performs one median-polishing iteration of a cylinder's radius around a fixed line `(axis_point, axis_direction)`. Computes orthogonal radial distances of all points from the axis, sets the initial radius to their median (rejecting degenerate `<= 1e-9` or `> max_radius` values), identifies inliers within `distance_threshold` (requiring at least 8), recomputes the median radius over those inliers, re-evaluates inliers, and returns a `FixedAxisCylinderRadiusFit`.

**Contract (Docstring):** Fit and polish cylinder radius for a fixed axis.

**Parameters:**
- `points`: `np.ndarray`
- `axis_point`: `np.ndarray`
- `axis_direction`: `np.ndarray`
- `constraints`: `CylinderFitConstraints`

**Returns:** `FixedAxisCylinderRadiusFit | None`

**Implementation Details:**
- Key calls: `FixedAxisCylinderRadiusFit`, `len`, `_fixed_axis_cylinder_inliers`, `float`, `np.median`, `np.linalg.norm`, `np.outer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:494 (refit_cylinder_with_fixed_axis)`

### `_fixed_axis_cylinder_inliers`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L583-L591`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L583-L591) (9 LOC)

```python
def _fixed_axis_cylinder_inliers(radial_distances: np.ndarray, radius: float, distance_threshold: float) -> tuple[np.ndarray, np.ndarray]
```

**Explanation:** Return absolute residuals and inliers for a fixed cylinder radius.

**Parameters:**
- `radial_distances`: `np.ndarray`
- `radius`: `float`
- `distance_threshold`: `float`

**Returns:** `tuple[np.ndarray, np.ndarray]` — Returns `(absolute_residuals, inlier_indices)`.

**Implementation Details:**
- Key calls: `np.where`, `np.abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:556 (_fit_fixed_axis_cylinder_radius)`, `robokudo/src/robokudo/utils/shape_fitting.py:568 (_fit_fixed_axis_cylinder_radius)`

### `_fixed_axis_cylinder_extent`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L594-L616`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L594-L616) (23 LOC)

```python
def _fixed_axis_cylinder_extent(points: np.ndarray, axis_point: np.ndarray, axis_direction: np.ndarray, max_height: float) -> FixedAxisCylinderExtent | None
```

**Explanation:** Return finite height and center along a fixed cylinder axis.

**Parameters:**
- `points`: `np.ndarray`
- `axis_point`: `np.ndarray`
- `axis_direction`: `np.ndarray`
- `max_height`: `float`

**Returns:** `FixedAxisCylinderExtent | None`

**Implementation Details:**
- Key calls: `FixedAxisCylinderExtent`, `float`, `max`, `axis_coordinates.max`, `axis_coordinates.min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:503 (refit_cylinder_with_fixed_axis)`

### `_fixed_axis_cylinder_passes_geometry_limits`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L619-L655`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L619-L655) (37 LOC)

```python
def _fixed_axis_cylinder_passes_geometry_limits(points: np.ndarray, inlier_indices: np.ndarray, radius: float, axis_center: np.ndarray, axis_direction: np.ndarray, constraints: CylinderFitConstraints) -> bool
```

**Explanation:** Applies three sanity gates to a fixed-axis cylinder fit so flat or distant point clusters are not misclassified as giant cylinders: checks that `radius / bbox_diagonal <= max_radius_to_bbox_diagonal_ratio`, `||axis_center - centroid|| / bbox_diagonal <= max_axis_center_distance_to_bbox_diagonal_ratio`, and `radius / _cross_section_max_extent <= max_radius_to_cross_section_extent_ratio`, returning `False` on any violation.

**Contract (Docstring):** Return whether a fixed-axis cylinder passes configured geometry gates.

**Parameters:**
- `points`: `np.ndarray`
- `inlier_indices`: `np.ndarray`
- `radius`: `float`
- `axis_center`: `np.ndarray`
- `axis_direction`: `np.ndarray`
- `constraints`: `CylinderFitConstraints`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `_cross_section_max_extent`, `points.mean`, `float`, `np.linalg.norm`, `points.max`, `points.min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:512 (refit_cylinder_with_fixed_axis)`

### `_fixed_axis_cylinder_fit_from_measurements`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L658-L691`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L658-L691) (34 LOC)

```python
def _fixed_axis_cylinder_fit_from_measurements(axis_center: np.ndarray, axis_direction: np.ndarray, radius_fit: FixedAxisCylinderRadiusFit, height: float, point_count: int, distance_threshold: float) -> CylinderFit
```

**Explanation:** Finalizes an accepted fixed-axis cylinder into a `CylinderFit` dataclass by computing `inlier_ratio`, inlier `root_mean_square_error`, and quality `score` via `compute_fit_score(..., complexity_penalty=0.02)` from the measured `axis_center`, `axis_direction`, `radius_fit`, and `height`.

**Contract (Docstring):** Build a fixed-axis cylinder fit from accepted measurements.

**Parameters:**
- `axis_center`: `np.ndarray`
- `axis_direction`: `np.ndarray`
- `radius_fit`: `FixedAxisCylinderRadiusFit`
- `height`: `float`
- `point_count`: `int`
- `distance_threshold`: `float`

**Returns:** `CylinderFit`

**Implementation Details:**
- Key calls: `CylinderFit`, `axis_center.astype`, `axis_direction.astype`, `float`, `radius_fit.inlier_indices.astype`, `compute_fit_score`, `np.sqrt`, `np.mean`, `np.square`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:526 (refit_cylinder_with_fixed_axis)`

### `_generate_cylinder_initial_parameter_sets`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L694-L754`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L694-L754) (61 LOC)

```python
def _generate_cylinder_initial_parameter_sets(points: np.ndarray, constraints: CylinderFitConstraints, initialization_settings: CylinderInitializationSettings) -> list[np.ndarray]
```

**Explanation:** Builds up to `max_initializations` diverse 7D `[axis_point, axis_direction, radius]` starting vectors for multi-start cylinder optimization. Collects deduplicated candidate axes from PCA principal axes (`_principal_axes`), canonical coordinate axes `(X, Y, Z)`, and randomly sampled consensus pair directions (`_consensus_axis_candidates`), then pairs each axis with both the mean `centroid` and componentwise `median_point` alongside `_initial_cylinder_radius`.

**Contract (Docstring):** Generate distinct initialization vectors for cylinder multi-start optimization.

**Parameters:**
- `points`: `np.ndarray`
- `constraints`: `CylinderFitConstraints`
- `initialization_settings`: `CylinderInitializationSettings`

**Returns:** `list[np.ndarray]`

**Implementation Details:**
- Key calls: `_initial_cylinder_radius`, `initial_parameter_sets.append`, `np.asarray`, `len`, `_append_axis_if_distinct`, `_consensus_axis_candidates`, `_principal_axes`, `np.median`, `points.mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:306 (fit_cylinder)`

### `_consensus_axis_candidates`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L757-L807`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L757-L807) (51 LOC)

```python
def _consensus_axis_candidates(points: np.ndarray, axis_point: np.ndarray, distance_threshold: float, max_radius: float, trial_count: int) -> list[tuple[np.ndarray, float, float]]
```

**Explanation:** Generates data-driven candidate cylinder axes using a deterministic RNG (`default_rng(0)`) over `trial_count` randomly sampled distinct point pairs. For each non-degenerate pair direction, estimates `_initial_cylinder_radius` around `axis_point`, scores provisional inlier ratio and inlier RMSE via `_provisional_cylinder_axis_quality`, drops zero-inlier directions, and returns candidates sorted by descending inlier ratio then ascending RMSE.

**Contract (Docstring):** Return axis candidates ranked by provisional inlier ratio and residual error.

**Parameters:**
- `points`: `np.ndarray`
- `axis_point`: `np.ndarray`
- `distance_threshold`: `float`
- `max_radius`: `float`
- `trial_count`: `int`

**Returns:** `list[tuple[np.ndarray, float, float]]`

**Implementation Details:**
- Key calls: `provisional_candidates.sort`, `range`, `int`, `random_generator.integers`, `float`, `np.linalg.norm`, `_initial_cylinder_radius`, `_provisional_cylinder_axis_quality`, `provisional_candidates.append`, `len` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:713 (_generate_cylinder_initial_parameter_sets)`

### `_provisional_cylinder_axis_quality`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L810-L833`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L810-L833) (24 LOC)

```python
def _provisional_cylinder_axis_quality(points: np.ndarray, axis_point: np.ndarray, axis_direction: np.ndarray, radius: float, distance_threshold: float) -> tuple[float, float]
```

**Explanation:** Return provisional inlier ratio and error for one axis and radius hypothesis.

**Parameters:**
- `points`: `np.ndarray`
- `axis_point`: `np.ndarray`
- `axis_direction`: `np.ndarray`
- `radius`: `float`
- `distance_threshold`: `float`

**Returns:** `tuple[float, float]`

**Implementation Details:**
- Key calls: `float`, `np.sqrt`, `np.mean`, `np.square`, `len`, `np.where`, `np.abs`, `np.linalg.norm`, `np.outer`, `_normalize_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:794 (_consensus_axis_candidates)`

### `_initial_cylinder_radius`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L836-L854`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L836-L854) (19 LOC)

```python
def _initial_cylinder_radius(points: np.ndarray, axis_point: np.ndarray, axis_direction: np.ndarray, max_radius: float) -> float | None
```

**Explanation:** Estimate a robust initial cylinder radius for one axis hypothesis.

**Parameters:**
- `points`: `np.ndarray`
- `axis_point`: `np.ndarray`
- `axis_direction`: `np.ndarray`
- `max_radius`: `float`

**Returns:** `float | None`

**Implementation Details:**
- Key calls: `np.isfinite`, `min`, `float`, `np.median`, `np.linalg.norm`, `np.outer`, `_normalize_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:727 (_generate_cylinder_initial_parameter_sets)`, `robokudo/src/robokudo/utils/shape_fitting.py:785 (_consensus_axis_candidates)`

### `_append_axis_if_distinct`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L857-L870`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L857-L870) (14 LOC)

```python
def _append_axis_if_distinct(axis_candidates: list[np.ndarray], axis_direction: np.ndarray, min_angle_degrees: float=8.0) -> None
```

**Explanation:** Append a normalized axis direction unless it duplicates an existing direction.

**Parameters:**
- `axis_candidates`: `list[np.ndarray]`
- `axis_direction`: `np.ndarray`
- `min_angle_degrees`: `float` = `8.0`

**Returns:** `None`

**Implementation Details:**
- Key calls: `axis_candidates.append`, `abs`, `float`, `np.dot`, `np.cos`, `np.deg2rad`, `_normalize_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:707 (_generate_cylinder_initial_parameter_sets)`, `robokudo/src/robokudo/utils/shape_fitting.py:709 (_generate_cylinder_initial_parameter_sets)`, `robokudo/src/robokudo/utils/shape_fitting.py:710 (_generate_cylinder_initial_parameter_sets)`, `robokudo/src/robokudo/utils/shape_fitting.py:711 (_generate_cylinder_initial_parameter_sets)`, `robokudo/src/robokudo/utils/shape_fitting.py:721 (_generate_cylinder_initial_parameter_sets)`

### `_is_better_cylinder_fit`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L873-L918`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L873-L918) (46 LOC)

```python
def _is_better_cylinder_fit(candidate_fit: CylinderFit, best_fit: CylinderFit, minimum_target_inlier_ratio: float) -> bool
```

**Explanation:** Compares a `candidate_fit` against `best_fit` during multi-start cylinder optimization using an inlier-target-aware ranking policy. Strictly prefers whichever candidate satisfies `minimum_target_inlier_ratio`; when both qualify, compares `score` (with a `1e-4` deadband) and breaks ties by lower `root_mean_square_error`. When neither meets the target, ranks by `inlier_ratio` while rejecting candidates that inflate radius beyond `MAX_ACCEPTABLE_RADIUS_GROWTH_WITHOUT_STRONG_INLIER_GAIN` without gaining at least `MIN_INLIER_GAIN_TO_ACCEPT_LARGER_RADIUS`, falling back to RMSE and score.

**Contract (Docstring):** Return whether one cylinder fit is better under inlier-target-aware ranking.

**Parameters:**
- `candidate_fit`: `CylinderFit`
- `best_fit`: `CylinderFit`
- `minimum_target_inlier_ratio`: `float`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:343 (fit_cylinder)`

### `fit_cuboid`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L921-L979`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L921-L979) (59 LOC)

```python
def fit_cuboid(points: np.ndarray, distance_threshold: float, max_extent: float=np.inf, min_inlier_ratio: float=0.0) -> CuboidFit | None
```

**Explanation:** Fits a 3D oriented cuboid to `points` (requiring at least 8 points and valid positive limits) by computing an Open3D robust oriented bounding box (`PointCloud.get_oriented_bounding_box(robust=True)`). Rejects boxes exceeding `max_extent`, evaluates per-point surface distances via `point_to_oriented_box_surface_distance`, selects inliers within `distance_threshold`, enforces `min_inlier_ratio`, scores with `complexity_penalty=0.02`, and returns a `CuboidFit` or `None`.

**Contract (Docstring):** Fit a cuboid model and return model quality and inliers.

**Parameters:**
- `points`: `np.ndarray`
- `distance_threshold`: `float`
- `max_extent`: `float` = `np.inf`
- `min_inlier_ratio`: `float` = `0.0`

**Returns:** `CuboidFit | None`

**Implementation Details:**
- Key calls: `CuboidFit`, `inlier_indices.astype`, `compute_fit_score`, `float`, `len`, `np.sqrt`, `np.mean`, `np.square`, `np.where`, `point_to_oriented_box_surface_distance` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:479 (CuboidFitAdapter.fit)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:127 (TestShapeFitting.test_fit_cuboid_with_surface_points)`, `test/robokudo_test/test_utils_shape_fitting.py:459 (TestShapeFitting.test_fit_cuboid_rejects_extent_over_limit)`

### `refit_cuboid_with_fixed_orientation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L982-L1043`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L982-L1043) (62 LOC)

```python
def refit_cuboid_with_fixed_orientation(points: np.ndarray, fixed_rotation_matrix: np.ndarray, extent_support_indices: np.ndarray, distance_threshold: float, max_extent: float=np.inf, min_inlier_ratio: float=0.0) -> CuboidFit | None
```

**Explanation:** Refits a cuboid's center and extents while holding its orientation fixed to `fixed_rotation_matrix` (used by `ShapeEstimatorAnnotator` to stabilize canonical box axes). Projects `extent_support_indices` (falling back to all `points` if fewer than 8 support indices exist) into the fixed frame (`support @ fixed_rotation_matrix`), derives tight min/max extents (clamped to `>= 1e-6` and rejected above `max_extent`) and world center, evaluates surface distances across all points, checks `min_inlier_ratio`, and returns a scored `CuboidFit`.

**Contract (Docstring):** Refit cuboid center and extents while keeping rotation fixed.

**Parameters:**
- `points`: `np.ndarray`
- `fixed_rotation_matrix`: `np.ndarray`
- `extent_support_indices`: `np.ndarray`
- `distance_threshold`: `float`
- `max_extent`: `float` = `np.inf`
- `min_inlier_ratio`: `float` = `0.0`

**Returns:** `CuboidFit | None`

**Implementation Details:**
- Key calls: `CuboidFit`, `center.astype`, `fixed_rotation_matrix.astype`, `extents.astype`, `inlier_indices.astype`, `compute_fit_score`, `float`, `np.sqrt`, `np.mean`, `np.square` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:939 (ShapeEstimatorAnnotator._refit_cuboid_or_keep_original)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:169 (TestShapeFitting.test_refit_cuboid_with_fixed_orientation)`

### `select_best_shape`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1046-L1103`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1046-L1103) (58 LOC)

```python
def select_best_shape(candidates: list[FittedShape], score_tolerance: float=0.05, prefer_cuboid_when_close: bool=False, cuboid_preference_score_margin: float=0.06, cuboid_preference_inlier_ratio_tolerance: float=0.05, cuboid_box_like_cross_section_asymmetry_threshold: float=0.12, cuboid_box_like_cube_axis_similarity_tolerance: float=0.12) -> FittedShape | None
```

**Explanation:** Selects the winning primitive among fitted shape candidates (`SphereFit`, `CylinderFit`, `CuboidFit`) using score tolerance, box-like preference, and minimum-volume tie-breaking. Optionally prefers `best_cuboid` when `prefer_cuboid_when_close` is enabled, its score and inlier-ratio gaps stay within configured margins, and `_is_box_like_extent_profile` confirms non-axisymmetric or cube-like extents. Otherwise filters candidates within `score_tolerance` of `best_score` and chooses the candidate with smallest `_fitted_shape_volume` (breaking volume ties by highest score).

**Contract (Docstring):** Return the best shape candidate with volume-aware tie-breaking.

**Parameters:**
- `candidates`: `list[FittedShape]`
- `score_tolerance`: `float` = `0.05`
- `prefer_cuboid_when_close`: `bool` = `False`
- `cuboid_preference_score_margin`: `float` = `0.06`
- `cuboid_preference_inlier_ratio_tolerance`: `float` = `0.05`
- `cuboid_box_like_cross_section_asymmetry_threshold`: `float` = `0.12`
- `cuboid_box_like_cube_axis_similarity_tolerance`: `float` = `0.12`

**Returns:** `FittedShape | None`

**Implementation Details:**
- Key calls: `min`, `_fitted_shape_volume`, `len`, `isinstance`, `max`, `_is_box_like_extent_profile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:480 (ShapeEstimatorAnnotator._select_best_shape_candidate)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:200 (TestShapeFitting.test_select_best_shape_returns_highest_score)`, `test/robokudo_test/test_utils_shape_fitting.py:219 (TestShapeFitting.test_select_best_shape_with_empty_input)`, `test/robokudo_test/test_utils_shape_fitting.py:240 (TestShapeFitting.test_select_best_shape_prefers_smaller_volume_when_scores_are_close)`, `test/robokudo_test/test_utils_shape_fitting.py:262 (TestShapeFitting.test_select_best_shape_keeps_best_score_when_gap_is_large)`, `test/robokudo_test/test_utils_shape_fitting.py:286 (TestShapeFitting.test_select_best_shape_prefers_box_like_cuboid_when_scores_are_close)` (+1 more)

### `point_to_oriented_box_surface_distance`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1106-L1129`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1106-L1129) (24 LOC)

```python
def point_to_oriented_box_surface_distance(points: np.ndarray, center: np.ndarray, rotation_matrix: np.ndarray, extents: np.ndarray) -> np.ndarray
```

**Explanation:** Compute absolute distance from points to cuboid surface.

**Parameters:**
- `points`: `np.ndarray`
- `center`: `np.ndarray`
- `rotation_matrix`: `np.ndarray`
- `extents`: `np.ndarray`

**Returns:** `np.ndarray` — Returns `np.abs(signed_distance)`.

**Implementation Details:**
- Key calls: `np.abs`, `np.where`, `np.any`, `np.min`, `np.linalg.norm`, `np.maximum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:947 (fit_cuboid)`, `robokudo/src/robokudo/utils/shape_fitting.py:1011 (refit_cuboid_with_fixed_orientation)`

### `compute_fit_score`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1132-L1143`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1132-L1143) (12 LOC)

```python
def compute_fit_score(inlier_ratio: float, root_mean_square_error: float, distance_threshold: float, complexity_penalty: float) -> float
```

**Explanation:** Compute a scalar quality score for model comparison.

**Parameters:**
- `inlier_ratio`: `float`
- `root_mean_square_error`: `float`
- `distance_threshold`: `float`
- `complexity_penalty`: `float`

**Returns:** `float` — Returns `inlier_ratio - 0.35 * normalized_error - complexity_penalty`.

**Implementation Details:**
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:232 (fit_sphere)`, `robokudo/src/robokudo/utils/shape_fitting.py:458 (_build_cylinder_fit_from_parameters)`, `robokudo/src/robokudo/utils/shape_fitting.py:675 (_fixed_axis_cylinder_fit_from_measurements)`, `robokudo/src/robokudo/utils/shape_fitting.py:964 (fit_cuboid)`, `robokudo/src/robokudo/utils/shape_fitting.py:1028 (refit_cuboid_with_fixed_orientation)`
- Test references: `test/robokudo_test/test_utils_shape_fitting.py:204 (TestShapeFitting.test_compute_fit_score_prefers_higher_inlier_ratio)`, `test/robokudo_test/test_utils_shape_fitting.py:210 (TestShapeFitting.test_compute_fit_score_prefers_higher_inlier_ratio)`

### `_principal_axes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1146-L1153`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1146-L1153) (8 LOC)

```python
def _principal_axes(points: np.ndarray) -> list[np.ndarray]
```

**Explanation:** Computes the three orthogonal principal axes of a 3D point cloud sorted from largest to smallest variance. Centers `points` around their mean, performs symmetric eigendecomposition (`np.linalg.eigh`) on the 3x3 covariance matrix `np.cov(centered_points.T)`, and returns the eigenvectors normalized via `_normalize_vector` in descending eigenvalue order.

**Parameters:**
- `points`: `np.ndarray`

**Returns:** `list[np.ndarray]`

**Implementation Details:**
- Key calls: `_normalize_vector`, `np.argsort`, `np.linalg.eigh`, `np.cov`, `points.mean`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:706 (_generate_cylinder_initial_parameter_sets)`

### `_normalize_vector`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1156-L1160`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1156-L1160) (5 LOC)

```python
def _normalize_vector(vector: np.ndarray) -> np.ndarray
```

**Explanation:** Safely normalizes a 3D vector to unit `float64` length, returning the default unit Z-axis `[0.0, 0.0, 1.0]` whenever the Euclidean norm is smaller than `1e-9` to guard against division by zero.

**Parameters:**
- `vector`: `np.ndarray`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.asarray`, `float`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:133 (cylinder_residuals)`, `robokudo/src/robokudo/utils/shape_fitting.py:415 (_build_cylinder_fit_from_parameters)`, `robokudo/src/robokudo/utils/shape_fitting.py:491 (refit_cylinder_with_fixed_axis)`, `robokudo/src/robokudo/utils/shape_fitting.py:820 (_provisional_cylinder_axis_quality)`, `robokudo/src/robokudo/utils/shape_fitting.py:845 (_initial_cylinder_radius)`, `robokudo/src/robokudo/utils/shape_fitting.py:865 (_append_axis_if_distinct)` (+2 more)

### `_fitted_shape_volume`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1163-L1171`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1163-L1171) (9 LOC)

```python
def _fitted_shape_volume(candidate: FittedShape) -> float
```

**Explanation:** Return primitive volume for volume-aware candidate comparison.

**Parameters:**
- `candidate`: `FittedShape`

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `np.prod`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:1100 (select_best_shape)`

### `_cross_section_max_extent`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1174-L1188`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1174-L1188) (15 LOC)

```python
def _cross_section_max_extent(points: np.ndarray, axis_center: np.ndarray, axis_direction: np.ndarray) -> float
```

**Explanation:** Return largest observed cross-section extent orthogonal to the cylinder axis.

**Parameters:**
- `points`: `np.ndarray`
- `axis_center`: `np.ndarray`
- `axis_direction`: `np.ndarray`

**Returns:** `float` — Returns `max(extent_a, extent_b)`.

**Implementation Details:**
- Key calls: `max`, `float`, `coordinate_b.max`, `coordinate_b.min`, `coordinate_a.max`, `coordinate_a.min`, `_orthogonal_basis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:442 (_build_cylinder_fit_from_parameters)`, `robokudo/src/robokudo/utils/shape_fitting.py:643 (_fixed_axis_cylinder_passes_geometry_limits)`

### `_orthogonal_basis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1191-L1204`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1191-L1204) (14 LOC)

```python
def _orthogonal_basis(axis_direction: np.ndarray) -> tuple[np.ndarray, np.ndarray]
```

**Explanation:** Create two unit vectors orthogonal to the provided axis direction.

**Parameters:**
- `axis_direction`: `np.ndarray`

**Returns:** `tuple[np.ndarray, np.ndarray]` — Returns `(basis_a.astype(np.float64), basis_b.astype(np.float64))`.

**Implementation Details:**
- Key calls: `basis_a.astype`, `basis_b.astype`, `max`, `np.linalg.norm`, `np.cross`, `abs`, `float`, `np.dot`, `np.asarray`, `_normalize_vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:1182 (_cross_section_max_extent)`

### `_point_cloud_max_extent`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1207-L1224`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1207-L1224) (18 LOC)

```python
def _point_cloud_max_extent(points: np.ndarray) -> float
```

**Explanation:** Return largest principal-axis extent of a point cloud.

**Parameters:**
- `points`: `np.ndarray`

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `np.max`, `principal_coordinates.max`, `principal_coordinates.min`, `np.linalg.eigh`, `np.cov`, `points.mean`, `len`, `points.max`, `points.min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:209 (fit_sphere)`

### `_is_box_like_extent_profile`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L1227-L1251`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L1227-L1251) (25 LOC)

```python
def _is_box_like_extent_profile(extents: np.ndarray, cross_section_asymmetry_threshold: float, cube_axis_similarity_tolerance: float) -> bool
```

**Explanation:** Heuristic predicate deciding whether a cuboid's 3D `extents` look box-like rather than axisymmetric (cylinder-like). Sorts extents into `(smallest, middle, largest)`, computes relative cross-section asymmetry `|middle - smallest| / middle` and cube uniformity `(largest - smallest) / largest`, and returns `True` if the object is nearly cubic (`<= cube_axis_similarity_tolerance`) or has a rectangular cross-section (`>= cross_section_asymmetry_threshold`).

**Contract (Docstring):** Return whether extents represent a box-like profile rather than axisymmetry.

**Parameters:**
- `extents`: `np.ndarray`
- `cross_section_asymmetry_threshold`: `float`
- `cube_axis_similarity_tolerance`: `float`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `bool`, `abs`, `max`, `float`, `np.sort`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_fitting.py:1077 (select_best_shape)`

## Classes

### Class `SphereFit`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L24-L34`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L24-L34) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 7 test

Fitted sphere model with inlier and quality information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `center` | `np.ndarray` | *(required)* |  |
| `radius` | `float` | *(required)* |  |
| `inlier_indices` | `np.ndarray` | *(required)* |  |
| `inlier_ratio` | `float` | *(required)* |  |
| `root_mean_square_error` | `float` | *(required)* |  |
| `score` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CylinderFit`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L38-L50`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L38-L50) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 25 prod, 5 test

Fitted cylinder model with inlier and quality information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis_center` | `np.ndarray` | *(required)* |  |
| `axis_direction` | `np.ndarray` | *(required)* |  |
| `radius` | `float` | *(required)* |  |
| `height` | `float` | *(required)* |  |
| `inlier_indices` | `np.ndarray` | *(required)* |  |
| `inlier_ratio` | `float` | *(required)* |  |
| `root_mean_square_error` | `float` | *(required)* |  |
| `score` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CuboidFit`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L54-L65`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L54-L65) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 17 prod, 7 test

Fitted cuboid model with inlier and quality information.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `center` | `np.ndarray` | *(required)* |  |
| `rotation_matrix` | `np.ndarray` | *(required)* |  |
| `extents` | `np.ndarray` | *(required)* |  |
| `inlier_indices` | `np.ndarray` | *(required)* |  |
| `inlier_ratio` | `float` | *(required)* |  |
| `root_mean_square_error` | `float` | *(required)* |  |
| `score` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CylinderFitConstraints`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L72-L83`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L72-L83) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 10 prod, 2 test

Numerical constraints used during cylinder fitting and validation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distance_threshold` | `float` | *(required)* |  |
| `robust_loss` | `str` | *(required)* |  |
| `max_radius` | `float` | *(required)* |  |
| `max_height` | `float` | *(required)* |  |
| `max_radius_to_bbox_diagonal_ratio` | `float` | *(required)* |  |
| `max_radius_to_cross_section_extent_ratio` | `float` | *(required)* |  |
| `max_axis_center_distance_to_bbox_diagonal_ratio` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CylinderInitializationSettings`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L87-L94`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L87-L94) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

Search settings controlling cylinder multi-start initialization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `max_initializations` | `int` | *(required)* |  |
| `consensus_trials` | `int` | *(required)* |  |
| `inlier_polishing_iterations` | `int` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FixedAxisCylinderRadiusFit`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L98-L105`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L98-L105) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

Radius, residuals, and inliers for a fixed-axis cylinder refit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radius` | `float` | *(required)* |  |
| `absolute_residuals` | `np.ndarray` | *(required)* |  |
| `inlier_indices` | `np.ndarray` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FixedAxisCylinderExtent`

**Source:** [`robokudo/src/robokudo/utils/shape_fitting.py:L109-L115`](../../../../../../robokudo/src/robokudo/utils/shape_fitting.py#L109-L115) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Finite cylinder extent for a fixed-axis cylinder refit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `axis_center` | `np.ndarray` | *(required)* |  |
| `height` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*
