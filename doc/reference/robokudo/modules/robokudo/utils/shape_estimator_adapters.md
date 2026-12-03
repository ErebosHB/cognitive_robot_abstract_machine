[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.shape_estimator_adapters`

- **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py) (665 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 11 classes, 10 top-level functions, 43 total functions/methods (43 active, 0 test-only, 0 unreferenced)

## Overview

Defines per-primitive parameter containers (`SphereFitParameters`, `CylinderFitParameters`, `CuboidFitParameters`), log summaries (`ShapeFitSummary` subclasses), and `ShapeFitAdapter` implementations (`SphereFitAdapter`, `CylinderFitAdapter`, `CuboidFitAdapter`) that dispatch fitting, create `semantic_digital_twin`-backed `Shape` annotations, and build Open3D meshes and coordinate frames.

> **Module docstring:** Shape-specific adapters for fitted primitive results.

## Contents

- **Top-Level Functions:** [`adapter_for_fit`](#adapter_for_fit), [`rotation_matrix_from_axis`](#rotation_matrix_from_axis), [`_format_summary_value`](#_format_summary_value), [`_coordinate_frame`](#_coordinate_frame), [`_as_sphere_fit`](#_as_sphere_fit), [`_as_cylinder_fit`](#_as_cylinder_fit), [`_as_cuboid_fit`](#_as_cuboid_fit), [`_as_sphere_fit_parameters`](#_as_sphere_fit_parameters), [`_as_cylinder_fit_parameters`](#_as_cylinder_fit_parameters), [`_as_cuboid_fit_parameters`](#_as_cuboid_fit_parameters)
- **Classes:** [`SphereFitParameters`](#class-spherefitparameters) (0 methods), [`CylinderFitParameters`](#class-cylinderfitparameters) (0 methods), [`CuboidFitParameters`](#class-cuboidfitparameters) (0 methods), [`ShapeFitSummary`](#class-shapefitsummary) (3 methods), [`SphereFitSummary`](#class-spherefitsummary) (2 methods), [`CylinderFitSummary`](#class-cylinderfitsummary) (2 methods), [`CuboidFitSummary`](#class-cuboidfitsummary) (2 methods), [`ShapeFitAdapter`](#class-shapefitadapter) (6 methods), [`SphereFitAdapter`](#class-spherefitadapter) (6 methods), [`CylinderFitAdapter`](#class-cylinderfitadapter) (6 methods), [`CuboidFitAdapter`](#class-cuboidfitadapter) (6 methods)

## Top-Level Functions

### `adapter_for_fit`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L564-L571`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L564-L571) (8 LOC)

```python
def adapter_for_fit(fit_result: FittedShape) -> ShapeFitAdapter
```

**Explanation:** Return the adapter for a fitted primitive.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `ShapeFitAdapter` — Returns `adapter`.

**Implementation Details:**
- Key calls: `TypeError`, `type`, `adapter.matches`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:295 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`, `robokudo/src/robokudo/annotators/shape_estimator.py:995 (ShapeEstimatorAnnotator._create_visualization_geometries)`, `robokudo/src/robokudo/annotators/shape_estimator.py:1056 (ShapeEstimatorAnnotator._log_candidate_metrics)`, `robokudo/src/robokudo/annotators/shape_estimator.py:1068 (ShapeEstimatorAnnotator._log_selected_candidate)`

### `rotation_matrix_from_axis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L574-L598`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L574-L598) (25 LOC)

```python
def rotation_matrix_from_axis(axis_direction: np.ndarray) -> np.ndarray
```

**Explanation:** Builds a right-handed 3x3 orthonormal rotation matrix whose Z-axis column aligns with `axis_direction` (defaulting to `[0, 0, 1]` if the input norm is below `1e-9`). Picks a non-collinear helper axis (`[1, 0, 0]` unless `|dot| > 0.9`, in which case `[0, 1, 0]`), derives orthonormal X and Y basis vectors via normalized cross products, and packs `[x_axis, y_axis, normalized_axis]` into the columns.

**Contract (Docstring):** Create an orthonormal rotation matrix with z aligned to the axis.

**Parameters:**
- `axis_direction`: `np.ndarray`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.zeros`, `max`, `np.linalg.norm`, `np.cross`, `abs`, `float`, `np.dot`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:397 (CylinderFitAdapter.to_annotation)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:425 (CylinderFitAdapter.to_o3d_geometry)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:441 (CylinderFitAdapter.to_coordinate_frame)`

### `_format_summary_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L601-L607`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L601-L607) (7 LOC)

```python
def _format_summary_value(value: object, format_spec: str | None) -> str
```

**Explanation:** Format one summary value for compact log output.

**Parameters:**
- `value`: `object`
- `format_spec`: `str | None`

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:137 (ShapeFitSummary.__str__)`

### `_coordinate_frame`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L610-L623`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L610-L623) (14 LOC)

```python
def _coordinate_frame(center: np.ndarray, rotation_matrix: np.ndarray, frame_size: float) -> o3d.geometry.TriangleMesh
```

**Explanation:** Create a transformed Open3D coordinate frame.

**Parameters:**
- `center`: `np.ndarray`
- `rotation_matrix`: `np.ndarray`
- `frame_size`: `float`

**Returns:** `o3d.geometry.TriangleMesh` — Returns `frame`.

**Implementation Details:**
- Key calls: `frame.transform`, `np.eye`, `o3d.geometry.TriangleMesh.create_coordinate_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:332 (SphereFitAdapter.to_coordinate_frame)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:439 (CylinderFitAdapter.to_coordinate_frame)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:534 (CuboidFitAdapter.to_coordinate_frame)`

### `_as_sphere_fit`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L626-L629`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L626-L629) (4 LOC)

```python
def _as_sphere_fit(fit_result: FittedShape) -> SphereFit
```

**Explanation:** Runtime type-narrowing helper that asserts `isinstance(fit_result, SphereFit)` and returns it typed as `SphereFit`, raising `TypeError` with the unexpected type name if violated.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `SphereFit`

**Implementation Details:**
- Key calls: `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:297 (SphereFitAdapter.to_annotation)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:318 (SphereFitAdapter.to_o3d_geometry)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:330 (SphereFitAdapter.to_coordinate_frame)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:342 (SphereFitAdapter.summary)`

### `_as_cylinder_fit`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L632-L635`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L632-L635) (4 LOC)

```python
def _as_cylinder_fit(fit_result: FittedShape) -> CylinderFit
```

**Explanation:** Runtime type-narrowing helper that asserts `isinstance(fit_result, CylinderFit)` and returns it typed as `CylinderFit`, raising `TypeError` with the unexpected type name if violated.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `CylinderFit`

**Implementation Details:**
- Key calls: `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:396 (CylinderFitAdapter.to_annotation)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:420 (CylinderFitAdapter.to_o3d_geometry)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:437 (CylinderFitAdapter.to_coordinate_frame)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:449 (CylinderFitAdapter.summary)`

### `_as_cuboid_fit`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L638-L641`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L638-L641) (4 LOC)

```python
def _as_cuboid_fit(fit_result: FittedShape) -> CuboidFit
```

**Explanation:** Runtime type-narrowing helper that asserts `isinstance(fit_result, CuboidFit)` and returns it typed as `CuboidFit`, raising `TypeError` with the unexpected type name if violated.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `CuboidFit`

**Implementation Details:**
- Key calls: `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:490 (CuboidFitAdapter.to_annotation)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:516 (CuboidFitAdapter.to_o3d_geometry)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:532 (CuboidFitAdapter.to_coordinate_frame)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:544 (CuboidFitAdapter.summary)`

### `_as_sphere_fit_parameters`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L644-L649`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L644-L649) (6 LOC)

```python
def _as_sphere_fit_parameters(parameters: ShapeFitParameters) -> SphereFitParameters
```

**Explanation:** Runtime type-narrowing helper used by `SphereFitAdapter` to verify `isinstance(parameters, SphereFitParameters)`, raising `TypeError` otherwise.

**Parameters:**
- `parameters`: `ShapeFitParameters`

**Returns:** `SphereFitParameters`

**Implementation Details:**
- Key calls: `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:275 (SphereFitAdapter.fit)`

### `_as_cylinder_fit_parameters`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L652-L657`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L652-L657) (6 LOC)

```python
def _as_cylinder_fit_parameters(parameters: ShapeFitParameters) -> CylinderFitParameters
```

**Explanation:** Runtime type-narrowing helper used by `CylinderFitAdapter` to verify `isinstance(parameters, CylinderFitParameters)`, raising `TypeError` otherwise.

**Parameters:**
- `parameters`: `ShapeFitParameters`

**Returns:** `CylinderFitParameters`

**Implementation Details:**
- Key calls: `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:370 (CylinderFitAdapter.fit)`

### `_as_cuboid_fit_parameters`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L660-L665`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L660-L665) (6 LOC)

```python
def _as_cuboid_fit_parameters(parameters: ShapeFitParameters) -> CuboidFitParameters
```

**Explanation:** Runtime type-narrowing helper used by `CuboidFitAdapter` to verify `isinstance(parameters, CuboidFitParameters)`, raising `TypeError` otherwise.

**Parameters:**
- `parameters`: `ShapeFitParameters`

**Returns:** `CuboidFitParameters`

**Implementation Details:**
- Key calls: `isinstance`, `TypeError`, `type`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:478 (CuboidFitAdapter.fit)`

## Classes

### Class `SphereFitParameters`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L41-L52`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L41-L52) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 5 prod, 0 test

Parameters for fitting one sphere candidate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distance_threshold` | `float` | *(required)* |  |
| `robust_loss` | `str` | *(required)* |  |
| `max_radius` | `float` | *(required)* |  |
| `max_radius_to_bbox_diagonal_ratio` | `float` | *(required)* |  |
| `max_radius_to_observed_extent_ratio` | `float` | *(required)* |  |
| `max_center_distance_to_bbox_diagonal_ratio` | `float` | *(required)* |  |
| `min_inlier_ratio` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CylinderFitParameters`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L56-L71`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L56-L71) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 5 prod, 0 test

Parameters for fitting one cylinder candidate.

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
| `min_inlier_ratio` | `float` | *(required)* |  |
| `max_initializations` | `int` | *(required)* |  |
| `consensus_trials` | `int` | *(required)* |  |
| `inlier_polishing_iterations` | `int` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CuboidFitParameters`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L75-L82`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L75-L82) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 5 prod, 0 test

Parameters for fitting one cuboid candidate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distance_threshold` | `float` | *(required)* |  |
| `max_extent` | `float` | *(required)* |  |
| `min_inlier_ratio` | `float` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ShapeFitSummary`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L93-L140`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L93-L140) | **Bases:** `ABC` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 4 prod, 0 test

Shared compact metrics for one fitted shape candidate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `score` | `float` | *(required)* | Fit quality score. |
| `inlier_ratio` | `float` | *(required)* | Ratio of input points explained by the fitted shape. |
| `root_mean_square_error` | `float` | *(required)* | Root mean square distance error of inlier points. |

#### `ShapeFitSummary.shape_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L115-L118`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L115-L118) (4 LOC)

```python
@property
@abstractmethod
def shape_name(self) -> str
```

**Explanation:** Name of the fitted shape.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitSummary.shape_name`, `robokudo.utils.shape_estimator_adapters.CylinderFitSummary.shape_name`, `robokudo.utils.shape_estimator_adapters.CuboidFitSummary.shape_name`
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:140 (ShapeFitSummary.__str__)`

#### `ShapeFitSummary.shape_specific_fields`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L121-L124`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L121-L124) (4 LOC)

```python
@abstractmethod
def shape_specific_fields(self) -> tuple[tuple[str, object, str | None], ...]
```

**Explanation:** Return fields that only apply to this fitted shape.

**Returns:** `tuple[tuple[str, object, str | None], ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitSummary.shape_specific_fields`, `robokudo.utils.shape_estimator_adapters.CylinderFitSummary.shape_specific_fields`, `robokudo.utils.shape_estimator_adapters.CuboidFitSummary.shape_specific_fields`
- Intra-package callers: `robokudo/src/robokudo/utils/shape_estimator_adapters.py:135 (ShapeFitSummary.__str__)`

#### `ShapeFitSummary.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L126-L140`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L126-L140) (15 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Return the compact log representation.

**Returns:** `str` — Returns `f"{self.shape_name}({', '.join(formatted_fields)})"`.

**Implementation Details:**
- Key calls: `', '.join`, `_format_summary_value`, `self.shape_specific_fields`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SphereFitSummary`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L144-L159`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L144-L159) | **Bases:** `ShapeFitSummary` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 2 test

Compact metrics for one fitted sphere candidate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radius` | `float` | *(required)* | Fitted sphere radius. |

#### `SphereFitSummary.shape_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L155-L156`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L155-L156) (2 LOC)

```python
@property
def shape_name(self) -> str
```

**Explanation (Inherited from `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name`):** Name of the fitted shape.

Read-only property returning `'Sphere'`.

**Returns:** `str` — Returns `'Sphere'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name`

#### `SphereFitSummary.shape_specific_fields`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L158-L159`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L158-L159) (2 LOC)

```python
def shape_specific_fields(self) -> tuple[tuple[str, object, str | None], ...]
```

**Explanation (Inherited from `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields`):** Return fields that only apply to this fitted shape.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[tuple[str, object, str | None], ...]` — Returns `(('radius', self.radius, '.3f'),)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields`

### Class `CylinderFitSummary`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L163-L186`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L163-L186) | **Bases:** `ShapeFitSummary` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 2 test

Compact metrics for one fitted cylinder candidate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `radius` | `float` | *(required)* | Fitted cylinder radius. |
| `height` | `float` | *(required)* | Fitted cylinder height. |

#### `CylinderFitSummary.shape_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L179-L180`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L179-L180) (2 LOC)

```python
@property
def shape_name(self) -> str
```

**Explanation (Inherited from `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name`):** Name of the fitted shape.

Read-only property returning `'Cylinder'`.

**Returns:** `str` — Returns `'Cylinder'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name`

#### `CylinderFitSummary.shape_specific_fields`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L182-L186`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L182-L186) (5 LOC)

```python
def shape_specific_fields(self) -> tuple[tuple[str, object, str | None], ...]
```

**Explanation (Inherited from `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields`):** Return fields that only apply to this fitted shape.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[tuple[str, object, str | None], ...]` — Returns `(('radius', self.radius, '.3f'), ('height', self.height, '.3f'))`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields`

### Class `CuboidFitSummary`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L190-L205`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L190-L205) | **Bases:** `ShapeFitSummary` | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 2 test

Compact metrics for one fitted cuboid candidate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `extents` | `list[float]` | *(required)* | Fitted cuboid side lengths. |

#### `CuboidFitSummary.shape_name`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L201-L202`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L201-L202) (2 LOC)

```python
@property
def shape_name(self) -> str
```

**Explanation (Inherited from `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name`):** Name of the fitted shape.

Read-only property returning `'Cuboid'`.

**Returns:** `str` — Returns `'Cuboid'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_name`

#### `CuboidFitSummary.shape_specific_fields`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L204-L205`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L204-L205) (2 LOC)

```python
def shape_specific_fields(self) -> tuple[tuple[str, object, str | None], ...]
```

**Explanation (Inherited from `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields`):** Return fields that only apply to this fitted shape.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `tuple[tuple[str, object, str | None], ...]` — Returns `(('extents', self.extents, None),)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitSummary.shape_specific_fields`

### Class `ShapeFitAdapter`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L208-L253`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L208-L253) | **Bases:** `ABC` | **Class references:** 7 prod, 0 test

Shape-specific behavior for one fitted primitive type.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shape_name` | `str` | *(required)* |  |

#### `ShapeFitAdapter.matches`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L216-L219`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L216-L219) (4 LOC)

```python
@abstractmethod
def matches(self, *, fit_result: FittedShape) -> bool
```

**Explanation:** Return whether this adapter handles the fit result.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitAdapter.matches`, `robokudo.utils.shape_estimator_adapters.CylinderFitAdapter.matches`, `robokudo.utils.shape_estimator_adapters.CuboidFitAdapter.matches`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:389 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/query.py:172 (ObjectHypothesisQueryMatcher.matches)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:569 (adapter_for_fit)`

#### `ShapeFitAdapter.fit`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L222-L227`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L222-L227) (6 LOC)

```python
@abstractmethod
def fit(self, *, points: np.ndarray, parameters: ShapeFitParameters) -> FittedShape | None
```

**Explanation:** Fit this primitive using shape-specific fit parameters.

**Parameters:**
- `points`: `np.ndarray`
- `parameters`: `ShapeFitParameters`

**Returns:** `FittedShape | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitAdapter.fit`, `robokudo.utils.shape_estimator_adapters.CylinderFitAdapter.fit`, `robokudo.utils.shape_estimator_adapters.CuboidFitAdapter.fit`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/shape_estimator.py:343 (ShapeEstimatorAnnotator._collect_shape_candidates)`

#### `ShapeFitAdapter.to_annotation`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L230-L233`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L230-L233) (4 LOC)

```python
@abstractmethod
def to_annotation(self, *, fit_result: FittedShape) -> Shape
```

**Explanation:** Convert a fit result into a RoboKudo shape annotation.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `Shape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitAdapter.to_annotation`, `robokudo.utils.shape_estimator_adapters.CylinderFitAdapter.to_annotation`, `robokudo.utils.shape_estimator_adapters.CuboidFitAdapter.to_annotation`
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:308 (ShapeEstimatorAnnotator._estimate_shape_for_object_hypothesis)`

#### `ShapeFitAdapter.to_o3d_geometry`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L236-L239`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L236-L239) (4 LOC)

```python
@abstractmethod
def to_o3d_geometry(self, *, fit_result: FittedShape) -> o3d.geometry.Geometry
```

**Explanation:** Convert a fitted primitive into an Open3D geometry.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.Geometry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitAdapter.to_o3d_geometry`, `robokudo.utils.shape_estimator_adapters.CylinderFitAdapter.to_o3d_geometry`, `robokudo.utils.shape_estimator_adapters.CuboidFitAdapter.to_o3d_geometry`
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:1002 (ShapeEstimatorAnnotator._create_visualization_geometries)`

#### `ShapeFitAdapter.to_coordinate_frame`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L242-L247`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L242-L247) (6 LOC)

```python
@abstractmethod
def to_coordinate_frame(self, *, fit_result: FittedShape) -> o3d.geometry.TriangleMesh
```

**Explanation:** Create a coordinate frame located at the fitted primitive center.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.TriangleMesh`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitAdapter.to_coordinate_frame`, `robokudo.utils.shape_estimator_adapters.CylinderFitAdapter.to_coordinate_frame`, `robokudo.utils.shape_estimator_adapters.CuboidFitAdapter.to_coordinate_frame`
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:1003 (ShapeEstimatorAnnotator._create_visualization_geometries)`

#### `ShapeFitAdapter.summary`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L250-L253`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L250-L253) (4 LOC)

```python
@abstractmethod
def summary(self, *, fit_result: FittedShape) -> ShapeFitSummary
```

**Explanation:** Return compact metrics for one fitted candidate.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `ShapeFitSummary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Overridden by: `robokudo.utils.shape_estimator_adapters.SphereFitAdapter.summary`, `robokudo.utils.shape_estimator_adapters.CylinderFitAdapter.summary`, `robokudo.utils.shape_estimator_adapters.CuboidFitAdapter.summary`
- Intra-package callers: `robokudo/src/robokudo/annotators/shape_estimator.py:1056 (ShapeEstimatorAnnotator._log_candidate_metrics)`, `robokudo/src/robokudo/annotators/shape_estimator.py:1068 (ShapeEstimatorAnnotator._log_selected_candidate)`
- Test references: `test/robokudo_test/test_utils_shape_estimator_adapters.py:35 (TestUtilsShapeEstimatorAdapters.test_sphere_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:56 (TestUtilsShapeEstimatorAdapters.test_cylinder_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:76 (TestUtilsShapeEstimatorAdapters.test_cuboid_summary_returns_dataclass_with_compact_text)`

### Class `SphereFitAdapter`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L256-L348`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L256-L348) | **Bases:** `ShapeFitAdapter` | **Class references:** 1 prod, 0 test

Adapter for sphere fit results.

#### `SphereFitAdapter.matches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L263-L267`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L263-L267) (5 LOC)

```python
def matches(self, *, fit_result: FittedShape) -> bool
```

**Explanation:** Return whether this adapter handles the fit result.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `bool` — Returns `isinstance(fit_result, SphereFit)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.matches`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:389 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/query.py:172 (ObjectHypothesisQueryMatcher.matches)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:569 (adapter_for_fit)`

#### `SphereFitAdapter.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L269-L291`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L269-L291) (23 LOC)

```python
def fit(self, *, points: np.ndarray, parameters: ShapeFitParameters) -> SphereFit | None
```

**Explanation:** Fit one sphere candidate.

**Parameters:**
- `points`: `np.ndarray`
- `parameters`: `ShapeFitParameters`

**Returns:** `SphereFit | None` — Returns `fit_sphere(points=points, distance_threshold=fit_parameters.distance_threshold, robust_loss=fit_parameters.robust_loss, max_radius=fit_parameters.max_radius, max_radius_to_bbox_dia`.

**Implementation Details:**
- Key calls: `fit_sphere`, `_as_sphere_fit_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.fit`

#### `SphereFitAdapter.to_annotation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L293-L312`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L293-L312) (20 LOC)

```python
def to_annotation(self, *, fit_result: FittedShape) -> Sphere
```

**Explanation:** Create a sphere annotation from a sphere fit.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `Sphere` — Returns `Sphere(geometry=SemDTSphere(origin=origin, radius=float(sphere_fit.radius)))`.

**Implementation Details:**
- Key calls: `Sphere`, `SemDTSphere`, `float`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `_as_sphere_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_annotation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_annotation`

#### `SphereFitAdapter.to_o3d_geometry`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L314-L322`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L314-L322) (9 LOC)

```python
def to_o3d_geometry(self, *, fit_result: FittedShape) -> o3d.geometry.Geometry
```

**Explanation:** Convert a fitted sphere into an Open3D geometry.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.Geometry` — Returns `sphere`.

**Implementation Details:**
- Key calls: `sphere.paint_uniform_color`, `sphere.translate`, `o3d.geometry.TriangleMesh.create_sphere`, `_as_sphere_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_o3d_geometry) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_o3d_geometry`

#### `SphereFitAdapter.to_coordinate_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L324-L336`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L324-L336) (13 LOC)

```python
def to_coordinate_frame(self, *, fit_result: FittedShape) -> o3d.geometry.TriangleMesh
```

**Explanation:** Create a coordinate frame at the fitted sphere center.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.TriangleMesh` — Returns `_coordinate_frame(center=sphere_fit.center, rotation_matrix=np.eye(3, dtype=np.float64), frame_size=frame_size)`.

**Implementation Details:**
- Key calls: `_coordinate_frame`, `np.eye`, `max`, `float`, `_as_sphere_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_coordinate_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_coordinate_frame`

#### `SphereFitAdapter.summary`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L338-L348`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L338-L348) (11 LOC)

```python
def summary(self, *, fit_result: FittedShape) -> SphereFitSummary
```

**Explanation:** Return compact metrics for one sphere fit.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `SphereFitSummary` — Returns `SphereFitSummary(score=float(sphere_fit.score), inlier_ratio=float(sphere_fit.inlier_ratio), root_mean_square_error=float(sphere_fit.root_mean_square_error), radius=float(sphere_fi`.

**Implementation Details:**
- Key calls: `SphereFitSummary`, `float`, `_as_sphere_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.summary) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.summary`
- Test references: `test/robokudo_test/test_utils_shape_estimator_adapters.py:35 (TestUtilsShapeEstimatorAdapters.test_sphere_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:56 (TestUtilsShapeEstimatorAdapters.test_cylinder_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:76 (TestUtilsShapeEstimatorAdapters.test_cuboid_summary_returns_dataclass_with_compact_text)`

### Class `CylinderFitAdapter`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L351-L456`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L351-L456) | **Bases:** `ShapeFitAdapter` | **Class references:** 1 prod, 0 test

Adapter for cylinder fit results.

#### `CylinderFitAdapter.matches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L358-L362`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L358-L362) (5 LOC)

```python
def matches(self, *, fit_result: FittedShape) -> bool
```

**Explanation:** Return whether this adapter handles the fit result.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `bool` — Returns `isinstance(fit_result, CylinderFit)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.matches`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:389 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/query.py:172 (ObjectHypothesisQueryMatcher.matches)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:569 (adapter_for_fit)`

#### `CylinderFitAdapter.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L364-L390`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L364-L390) (27 LOC)

```python
def fit(self, *, points: np.ndarray, parameters: ShapeFitParameters) -> CylinderFit | None
```

**Explanation:** Implements `ShapeFitAdapter.fit` for cylinders by narrowing `parameters` to `CylinderFitParameters` via `_as_cylinder_fit_parameters` and forwarding all distance, robust-loss, radius/height/ratio limits, and multi-start/consensus/polishing settings into `shape_fitting.fit_cylinder`.

**Contract (Docstring):** Fit one cylinder candidate.

**Parameters:**
- `points`: `np.ndarray`
- `parameters`: `ShapeFitParameters`

**Returns:** `CylinderFit | None`

**Implementation Details:**
- Key calls: `fit_cylinder`, `_as_cylinder_fit_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.fit`

#### `CylinderFitAdapter.to_annotation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L392-L414`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L392-L414) (23 LOC)

```python
def to_annotation(self, *, fit_result: FittedShape) -> Cylinder
```

**Explanation:** Create a cylinder annotation from a cylinder fit.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `Cylinder` — Returns `Cylinder(geometry=SemDTCylinder(origin=origin, width=float(2.0 * cylinder_fit.radius), height=float(cylinder_fit.height)))`.

**Implementation Details:**
- Key calls: `Cylinder`, `SemDTCylinder`, `float`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `get_quaternion_from_rotation_matrix`, `rotation_matrix_from_axis`, `_as_cylinder_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_annotation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_annotation`

#### `CylinderFitAdapter.to_o3d_geometry`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L416-L429`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L416-L429) (14 LOC)

```python
def to_o3d_geometry(self, *, fit_result: FittedShape) -> o3d.geometry.Geometry
```

**Explanation:** Convert a fitted cylinder into an Open3D geometry.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.Geometry` — Returns `cylinder`.

**Implementation Details:**
- Key calls: `cylinder.paint_uniform_color`, `cylinder.transform`, `rotation_matrix_from_axis`, `np.eye`, `o3d.geometry.TriangleMesh.create_cylinder`, `_as_cylinder_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_o3d_geometry) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_o3d_geometry`

#### `CylinderFitAdapter.to_coordinate_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L431-L443`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L431-L443) (13 LOC)

```python
def to_coordinate_frame(self, *, fit_result: FittedShape) -> o3d.geometry.TriangleMesh
```

**Explanation:** Create a coordinate frame at the fitted cylinder center.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.TriangleMesh` — Returns `_coordinate_frame(center=cylinder_fit.axis_center, rotation_matrix=rotation_matrix_from_axis(cylinder_fit.axis_direction), frame_size=frame_size)`.

**Implementation Details:**
- Key calls: `_coordinate_frame`, `rotation_matrix_from_axis`, `max`, `float`, `_as_cylinder_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_coordinate_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_coordinate_frame`

#### `CylinderFitAdapter.summary`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L445-L456`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L445-L456) (12 LOC)

```python
def summary(self, *, fit_result: FittedShape) -> CylinderFitSummary
```

**Explanation:** Return compact metrics for one cylinder fit.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `CylinderFitSummary` — Returns `CylinderFitSummary(score=float(cylinder_fit.score), inlier_ratio=float(cylinder_fit.inlier_ratio), root_mean_square_error=float(cylinder_fit.root_mean_square_error), radius=float(c`.

**Implementation Details:**
- Key calls: `CylinderFitSummary`, `float`, `_as_cylinder_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.summary) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.summary`
- Test references: `test/robokudo_test/test_utils_shape_estimator_adapters.py:35 (TestUtilsShapeEstimatorAdapters.test_sphere_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:56 (TestUtilsShapeEstimatorAdapters.test_cylinder_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:76 (TestUtilsShapeEstimatorAdapters.test_cuboid_summary_returns_dataclass_with_compact_text)`

### Class `CuboidFitAdapter`

**Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L459-L550`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L459-L550) | **Bases:** `ShapeFitAdapter` | **Class references:** 1 prod, 0 test

Adapter for cuboid fit results.

#### `CuboidFitAdapter.matches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L466-L470`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L466-L470) (5 LOC)

```python
def matches(self, *, fit_result: FittedShape) -> bool
```

**Explanation:** Return whether this adapter handles the fit result.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `bool` — Returns `isinstance(fit_result, CuboidFit)`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.matches`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/query.py:389 (GenerateQueryResult.update)`, `robokudo/src/robokudo/utils/query.py:172 (ObjectHypothesisQueryMatcher.matches)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:569 (adapter_for_fit)`

#### `CuboidFitAdapter.fit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L472-L484`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L472-L484) (13 LOC)

```python
def fit(self, *, points: np.ndarray, parameters: ShapeFitParameters) -> CuboidFit | None
```

**Explanation:** Fit one cuboid candidate.

**Parameters:**
- `points`: `np.ndarray`
- `parameters`: `ShapeFitParameters`

**Returns:** `CuboidFit | None` — Returns `fit_cuboid(points=points, distance_threshold=fit_parameters.distance_threshold, max_extent=fit_parameters.max_extent, min_inlier_ratio=fit_parameters.min_inlier_ratio)`.

**Implementation Details:**
- Key calls: `fit_cuboid`, `_as_cuboid_fit_parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.fit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.fit`

#### `CuboidFitAdapter.to_annotation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L486-L510`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L486-L510) (25 LOC)

```python
def to_annotation(self, *, fit_result: FittedShape) -> Cuboid
```

**Explanation:** Converts an accepted `CuboidFit` result into a RoboKudo `Cuboid` annotation wrapping a `semantic_digital_twin` `Box`. Narrows `fit_result` via `_as_cuboid_fit`, converts `cuboid_fit.rotation_matrix` to a quaternion (`get_quaternion_from_rotation_matrix`), builds the `HomogeneousTransformationMatrix` origin from `cuboid_fit.center` and the quaternion, and sets `Scale(x, y, z)` from `cuboid_fit.extents`.

**Contract (Docstring):** Create a cuboid annotation from a cuboid fit.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `Cuboid`

**Implementation Details:**
- Key calls: `Cuboid`, `SemDTBox`, `Scale`, `float`, `HomogeneousTransformationMatrix.from_xyz_quaternion`, `get_quaternion_from_rotation_matrix`, `_as_cuboid_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_annotation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_annotation`

#### `CuboidFitAdapter.to_o3d_geometry`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L512-L524`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L512-L524) (13 LOC)

```python
def to_o3d_geometry(self, *, fit_result: FittedShape) -> o3d.geometry.Geometry
```

**Explanation:** Convert a fitted cuboid into an Open3D geometry.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.Geometry` — Returns `line_set`.

**Implementation Details:**
- Key calls: `line_set.paint_uniform_color`, `o3d.geometry.LineSet.create_from_oriented_bounding_box`, `o3d.geometry.OrientedBoundingBox`, `_as_cuboid_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_o3d_geometry) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_o3d_geometry`

#### `CuboidFitAdapter.to_coordinate_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L526-L538`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L526-L538) (13 LOC)

```python
def to_coordinate_frame(self, *, fit_result: FittedShape) -> o3d.geometry.TriangleMesh
```

**Explanation:** Create a coordinate frame at the fitted cuboid center.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `o3d.geometry.TriangleMesh` — Returns `_coordinate_frame(center=cuboid_fit.center, rotation_matrix=cuboid_fit.rotation_matrix, frame_size=frame_size)`.

**Implementation Details:**
- Key calls: `_coordinate_frame`, `max`, `float`, `np.max`, `_as_cuboid_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_coordinate_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.to_coordinate_frame`

#### `CuboidFitAdapter.summary`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/shape_estimator_adapters.py:L540-L550`](../../../../../../robokudo/src/robokudo/utils/shape_estimator_adapters.py#L540-L550) (11 LOC)

```python
def summary(self, *, fit_result: FittedShape) -> CuboidFitSummary
```

**Explanation:** Return compact metrics for one cuboid fit.

**Parameters:**
- `fit_result`: `FittedShape`

**Returns:** `CuboidFitSummary` — Returns `CuboidFitSummary(score=float(cuboid_fit.score), inlier_ratio=float(cuboid_fit.inlier_ratio), root_mean_square_error=float(cuboid_fit.root_mean_square_error), extents=np.round(cuboi`.

**Implementation Details:**
- Key calls: `CuboidFitSummary`, `float`, `np.round(cuboid_fit.extents, 3).tolist`, `np.round`, `_as_cuboid_fit`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.summary) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.utils.shape_estimator_adapters.ShapeFitAdapter.summary`
- Test references: `test/robokudo_test/test_utils_shape_estimator_adapters.py:35 (TestUtilsShapeEstimatorAdapters.test_sphere_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:56 (TestUtilsShapeEstimatorAdapters.test_cylinder_summary_returns_dataclass_with_compact_text)`, `test/robokudo_test/test_utils_shape_estimator_adapters.py:76 (TestUtilsShapeEstimatorAdapters.test_cuboid_summary_returns_dataclass_with_compact_text)`
