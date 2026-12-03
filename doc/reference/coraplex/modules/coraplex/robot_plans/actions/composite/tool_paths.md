[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.composite.tool_paths`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py) (927 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 5 classes, 19 top-level functions, 32 total functions/methods (32 active, 0 test-only, 0 unreferenced)

## Overview

Provides parametric 3D trajectory primitives, geometric clamping/convex-hull utilities, and object-sized path builders (`ToolPathSegment`, `ToolPath`, `ShearProfile`, `ShearXYProfile`, `SliceAnchorPlacement`, `build_container_path`, `build_surface_path`, `build_cutting_path`) for tool-based robot actions. All path builders derive scale, bounds, and duration factors from target body bounding boxes or upward-facing mesh face hulls so spiral/stirring, wiping/raster/shear, and sawing/slicing/halving trajectories adapt automatically to object geometry.

> **Module docstring:** Paths for the tool center point of a held tool, such as the cutting, container and
surface paths of the tool-based actions.

## Contents

- **Top-Level Functions:** [`_local_bounding_box`](#_local_bounding_box), [`ramp`](#ramp), [`planar_spiral_xy`](#planar_spiral_xy), [`planar_sweep_x`](#planar_sweep_x), [`planar_raster_xy`](#planar_raster_xy), [`oscillatory_shear_local_profiled`](#oscillatory_shear_local_profiled), [`oscillatory_shear_xy_profiled`](#oscillatory_shear_xy_profiled), [`clamp_to_cylinder_xy`](#clamp_to_cylinder_xy), [`make_constrained_curve`](#make_constrained_curve), [`_cross_2d`](#_cross_2d), [`_convex_hull_xy`](#_convex_hull_xy), [`_point_in_convex_polygon_xy`](#_point_in_convex_polygon_xy), [`_project_point_to_segment_xy`](#_project_point_to_segment_xy), [`_constrain_to_convex_hull_xy`](#_constrain_to_convex_hull_xy), [`_top_surface_hull_xy`](#_top_surface_hull_xy), [`_duration_scale_from_body`](#_duration_scale_from_body), [`build_container_path`](#build_container_path), [`build_surface_path`](#build_surface_path), [`build_cutting_path`](#build_cutting_path)
- **Classes:** [`ToolPathSegment`](#class-toolpathsegment) (1 methods), [`ToolPath`](#class-toolpath) (2 methods), [`ShearProfile`](#class-shearprofile) (0 methods), [`ShearXYProfile`](#class-shearxyprofile) (0 methods), [`SliceAnchorPlacement`](#class-sliceanchorplacement) (2 methods)

## Top-Level Functions

### `_local_bounding_box`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L31-L38`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L31-L38) (8 LOC)

```python
def _local_bounding_box(body: Body, use_visual: bool=False) -> VolumetricBoundingBox
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body whose bounding box is computed.
- `use_visual`: `bool` = `False` — Use the visual geometry instead of the collision geometry.

**Returns:** `VolumetricBoundingBox` — The local axis-aligned bounding box of the body in its own frame.

**Implementation Details:**
- Key calls: `geometry.as_bounding_box_collection_in_frame(body).bounding_box`, `geometry.as_bounding_box_collection_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:476 (_duration_scale_from_body)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:505 (build_container_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:596 (build_surface_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:803 (build_cutting_path)`
- Test references: `test/coraplex_test/test_tool_paths.py:52 (test_local_bounding_box_returns_box_extents)`

### `ramp`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L151-L162`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L151-L162) (12 LOC)

```python
def ramp(tau: float, tau_end: float, d_max: float) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `tau_end`: `float` — Normalized time at which the ramp reaches its maximum.
- `d_max`: `float` — Maximum value of the ramp.

**Returns:** `float` — A linear ramp from 0 to `d_max` over `tau_end`.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:265 (oscillatory_shear_local_profiled)`
- Test references: `test/coraplex_test/test_tool_paths.py:62 (test_ramp_is_linear_and_saturates)`, `test/coraplex_test/test_tool_paths.py:63 (test_ramp_is_linear_and_saturates)`, `test/coraplex_test/test_tool_paths.py:64 (test_ramp_is_linear_and_saturates)`, `test/coraplex_test/test_tool_paths.py:65 (test_ramp_is_linear_and_saturates)`

### `planar_spiral_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L165-L175`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L165-L175) (11 LOC)

```python
def planar_spiral_xy(tau: float, r0: float, r1: float, cycles: float) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `r0`: `float` — Radius of the spiral at the start of the motion.
- `r1`: `float` — Radius of the spiral at the end of the motion.
- `cycles`: `float` — Number of revolutions over the motion.

**Returns:** `np.ndarray` — A point on a planar spiral in XY with linearly growing radius.

**Implementation Details:**
- Key calls: `np.array`, `np.cos`, `np.sin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:373 (WipingAction._build_tool_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:545 (build_container_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:643 (build_surface_path)`

### `planar_sweep_x`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L178-L186`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L178-L186) (9 LOC)

```python
def planar_sweep_x(tau: float, length: float, cycles: float) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `length`: `float` — Amplitude of the sweep in meters.
- `cycles`: `float` — Number of sweep oscillations over the motion.

**Returns:** `np.ndarray` — A point on a sinusoidal sweep along the X axis.

**Implementation Details:**
- Key calls: `np.array`, `float`, `np.sin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:360 (WipingAction._build_tool_path)`

### `planar_raster_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L189-L212`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L189-L212) (24 LOC)

```python
def planar_raster_xy(tau: float, width: float, height: float, lanes: int) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `width`: `float` — Width of the covered rectangle along X in meters.
- `height`: `float` — Height of the covered rectangle along Y in meters.
- `lanes`: `int` — Number of parallel lanes of the raster scan.

**Returns:** `np.ndarray` — A point on a raster scan covering a rectangle in XY.

**Implementation Details:**
- Key calls: `np.array`, `float`, `min`, `int`, `np.floor`, `np.clip`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:674 (build_surface_path)`

### `oscillatory_shear_local_profiled`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L259-L269`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L259-L269) (11 LOC)

```python
def oscillatory_shear_local_profiled(tau: float, profile: ShearProfile) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `profile`: `ShearProfile` — Depth and oscillation parameters of the shear motion.

**Returns:** `np.ndarray` — A point on an oscillatory shear curve with a monotone depth profile.

**Implementation Details:**
- Key calls: `np.array`, `float`, `np.sin`, `ramp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:897 (build_cutting_path._saw_segment._saw_curve)`

### `oscillatory_shear_xy_profiled`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L272-L283`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L272-L283) (12 LOC)

```python
def oscillatory_shear_xy_profiled(tau: float, profile: ShearXYProfile) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `profile`: `ShearXYProfile` — Oscillation parameters of the shear motion.

**Returns:** `np.ndarray` — A point on an oscillatory shear curve in the XY plane with no depth change.

**Implementation Details:**
- Key calls: `np.array`, `np.sin`, `np.cos`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:567 (build_container_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:657 (build_surface_path)`

### `clamp_to_cylinder_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L286-L308`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L286-L308) (23 LOC)

```python
def clamp_to_cylinder_xy(q_local: np.ndarray, radius: float, z_min: float, z_max: float, margin: float=0.0) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `q_local`: `np.ndarray` — The local 3D point to clamp.
- `radius`: `float` — Radius of the cylinder in meters.
- `z_min`: `float` — Lower Z bound in meters.
- `z_max`: `float` — Upper Z bound in meters.
- `margin`: `float` = `0.0` — Safety margin in meters kept from the cylinder walls and Z bounds.

**Returns:** `np.ndarray` — The point clamped to a vertical cylinder in XY and to the Z bounds.

**Implementation Details:**
- Key calls: `np.array`, `np.clip`, `float`, `np.linalg.norm`, `np.asarray(q_local, dtype=float).reshape`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:525 (build_container_path._container_constraint)`
- Test references: `test/coraplex_test/test_tool_paths.py:219 (test_clamp_to_cylinder_xy_clamps_radius_and_height)`, `test/coraplex_test/test_tool_paths.py:222 (test_clamp_to_cylinder_xy_clamps_radius_and_height)`

### `make_constrained_curve`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L311-L320`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L311-L320) (10 LOC)

```python
def make_constrained_curve(local_curve: LocalCurve, constraint_fn: Callable[[np.ndarray], np.ndarray]) -> LocalCurve
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `local_curve`: `LocalCurve` — The curve to constrain.
- `constraint_fn`: `Callable[[np.ndarray], np.ndarray]` — Function that maps a curve point to its constrained counterpart.

**Returns:** `LocalCurve` — The curve wrapped so every point respects the constraint function.

**Implementation Details:**
- Key calls: `constraint_fn`, `local_curve`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:534 (build_container_path._with_offset)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:631 (build_surface_path._with_hull_constraint)`

### `_cross_2d`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L323-L330`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L323-L330) (8 LOC)

```python
def _cross_2d(o: np.ndarray, a: np.ndarray, b: np.ndarray) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `o`: `np.ndarray` — Origin point of the two spanning vectors.
- `a`: `np.ndarray` — End point of the first vector.
- `b`: `np.ndarray` — End point of the second vector.

**Returns:** `float` — The 2D cross product of the vectors `o -> a` and `o -> b`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:348 (_convex_hull_xy)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:354 (_convex_hull_xy)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:376 (_point_in_convex_polygon_xy)`

### `_convex_hull_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L333-L358`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L333-L358) (26 LOC)

```python
def _convex_hull_xy(points_xy: np.ndarray) -> np.ndarray
```

**Explanation:** Computes the counter-clockwise 2D convex hull of an Nx2 point array using Andrew's monotone chain algorithm. After deduplicating points rounded to 8 decimal places and sorting lexicographically by `(x, y)`, it constructs lower and upper hulls by popping non-left turns via `_cross_2d(o, a, b) <= 0` and concatenates `lower[:-1] + upper[:-1]`.

**Parameters:**
- `points_xy`: `np.ndarray` — The 2D points to compute the hull of, as an Nx2 array.

**Returns:** `np.ndarray` — The convex hull of 2D points, ordered counter-clockwise.

**Implementation Details:**
- Key calls: `np.asarray`, `len`, `_cross_2d`, `upper.pop`, `upper.append`, `lower.pop`, `lower.append`, `np.lexsort`, `np.unique`, `np.round` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:463 (_top_surface_hull_xy)`

### `_point_in_convex_polygon_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L361-L384`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L361-L384) (24 LOC)

```python
def _point_in_convex_polygon_xy(point_xy: np.ndarray, hull_xy: np.ndarray) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `point_xy`: `np.ndarray` — The 2D point to test.
- `hull_xy`: `np.ndarray` — The convex polygon as an Nx2 array of ordered vertices.

**Returns:** `bool` — True if the point lies inside or on the boundary of the polygon.

**Implementation Details:**
- Key calls: `range`, `len`, `_cross_2d`, `abs`, `np.sign`, `np.asarray(point_xy, dtype=float).reshape`, `np.asarray`, `np.asarray(hull_xy, dtype=float).reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:417 (_constrain_to_convex_hull_xy)`

### `_project_point_to_segment_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L387-L405`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L387-L405) (19 LOC)

```python
def _project_point_to_segment_xy(point_xy: np.ndarray, a_xy: np.ndarray, b_xy: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `point_xy`: `np.ndarray` — The 2D point to project.
- `a_xy`: `np.ndarray` — Start point of the segment.
- `b_xy`: `np.ndarray` — End point of the segment.

**Returns:** `np.ndarray` — The closest point to `point_xy` on the segment.

**Implementation Details:**
- Key calls: `np.clip`, `float`, `np.dot`, `a.copy`, `np.asarray(b_xy, dtype=float).reshape`, `np.asarray`, `np.asarray(a_xy, dtype=float).reshape`, `np.asarray(point_xy, dtype=float).reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:425 (_constrain_to_convex_hull_xy)`

### `_constrain_to_convex_hull_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L408-L431`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L408-L431) (24 LOC)

```python
def _constrain_to_convex_hull_xy(q_local: np.ndarray, hull_xy: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `q_local`: `np.ndarray` — The local 3D point to constrain.
- `hull_xy`: `np.ndarray` — The convex hull as an Nx2 array of ordered vertices.

**Returns:** `np.ndarray` — The point moved to the closest hull edge if it lies outside the hull.

**Implementation Details:**
- Key calls: `np.array`, `range`, `len`, `_project_point_to_segment_xy`, `float`, `np.linalg.norm`, `_point_in_convex_polygon_xy`, `np.asarray(q_local, dtype=float).reshape`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:633 (build_surface_path._with_hull_constraint)`
- Test references: `test/coraplex_test/test_tool_paths.py:231 (test_constrain_to_convex_hull_moves_outside_points_onto_hull)`, `test/coraplex_test/test_tool_paths.py:235 (test_constrain_to_convex_hull_moves_outside_points_onto_hull)`

### `_top_surface_hull_xy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L434-L463`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L434-L463) (30 LOC)

```python
def _top_surface_hull_xy(surface_body: Body, upward_threshold: float=0.6) -> np.ndarray | None
```

**Explanation:** Extracts the 2D XY convex hull of the upward-facing top surface of `surface_body` from `surface_body.combined_mesh`. It filters mesh faces whose `face_normals[:, 2]` exceed `upward_threshold` (default 0.6), collects the unique vertex indices of those faces, and returns `_convex_hull_xy(top_vertices[:, :2])` (or `None` if the mesh is missing, empty, or has fewer than 3 upward vertices).

**Parameters:**
- `surface_body`: `Body` — The body whose top surface is computed.
- `upward_threshold`: `float` = `0.6` — Minimum Z component of a face normal for the face to count as upward-facing.

**Returns:** `np.ndarray | None` — The convex hull in XY of the body's upward-facing mesh faces, or None if the body has no usable mesh.

**Implementation Details:**
- Key calls: `_convex_hull_xy`, `len`, `np.unique`, `upward_faces.reshape`, `upward_mask.any`, `float`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:622 (build_surface_path)`

### `_duration_scale_from_body`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L466-L483`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L466-L483) (18 LOC)

```python
def _duration_scale_from_body(body: Body, reference_size: float=0.1, use_visual_aabb: bool=False) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `body`: `Body` — The body the motion acts on.
- `reference_size`: `float` = `0.1` — Reference size in meters the diagonal is compared against.
- `use_visual_aabb`: `bool` = `False` — Use the visual geometry instead of the collision geometry.

**Returns:** `float` — A duration scaling factor derived from the body's bounding box diagonal relative to a reference size.

**Implementation Details:**
- Key calls: `max`, `ValueError`, `float`, `np.linalg.norm`, `_local_bounding_box`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:515 (build_container_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:612 (build_surface_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:809 (build_cutting_path)`

### `build_container_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L486-L577`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L486-L577) (92 LOC)

```python
def build_container_path(container_body: Body, pattern: MixingPattern=MixingPattern.SPIRAL, mix_duration: float | None=None, reference_size: float=0.1, approach_clearance: float=0.02) -> ToolPath
```

**Explanation:** Constructs a mixing `ToolPath` in `container_body`'s local frame sized from its collision bounding box (`radius_xy = 0.5 * min(depth, width)`) and scaled in duration by `_duration_scale_from_body`. Every curve is offset to the container top (`z_max + approach_clearance - 0.005`) and wrapped with `clamp_to_cylinder_xy` (5 mm wall margin), generating either a 2-revolution outward `planar_spiral_xy` (`MixingPattern.SPIRAL`) or a circular `oscillatory_shear_xy_profiled` stirring loop (`MixingPattern.STIR`) sized to `mix_duration`.

**Contract (Docstring):** Build a mixing tool path sized to a container-like object.

**Parameters:**
- `container_body`: `Body` — The container whose contents are mixed.
- `pattern`: `MixingPattern` = `MixingPattern.SPIRAL` — The mixing pattern to use.
- `mix_duration`: `float | None` = `None` — Total duration in seconds of the stirring pattern; only used for `MixingPattern.STIR`.
- `reference_size`: `float` = `0.1` — Reference size in meters that scales the motion duration.
- `approach_clearance`: `float` = `0.02` — Extra vertical clearance in meters when approaching the container from above.

**Returns:** `ToolPath` — The mixing tool path in the container's frame.

**Implementation Details:**
- Key calls: `ToolPath`, `ToolPathSegment`, `_with_offset`, `oscillatory_shear_xy_profiled`, `ShearXYProfile`, `max`, `int`, `np.ceil`, `float`, `planar_spiral_xy` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:225 (MixingAction._build_tool_path)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:230 (MixingAction._build_tool_path)`
- Test references: `test/coraplex_test/test_tool_paths.py:69 (test_container_path_spiral_stays_inside_cylinder)`, `test/coraplex_test/test_tool_paths.py:82 (test_container_path_stir_matches_requested_duration)`

#### `build_container_path.<locals>._container_constraint`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L520-L527`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L520-L527) (8 LOC)

```python
def _container_constraint(q_local: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `q_local`: `np.ndarray` — The local 3D point to constrain.

**Returns:** `np.ndarray` — The point clamped to the inside of the container.

**Implementation Details:**
- Key calls: `clamp_to_cylinder_xy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_container_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `build_container_path.<locals>._with_offset`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L529-L536`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L529-L536) (8 LOC)

```python
def _with_offset(curve: LocalCurve) -> LocalCurve
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `curve`: `LocalCurve` — The curve to shift and constrain.

**Returns:** `LocalCurve` — The curve shifted to the start offset and kept inside the container.

**Implementation Details:**
- Key calls: `make_constrained_curve`, `curve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_container_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `build_surface_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L580-L683`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L580-L683) (104 LOC)

```python
def build_surface_path(surface_body: Body, technique: WipingTechnique=WipingTechnique.WIPE, reference_size: float=0.1, approach_clearance: float=0.02) -> ToolPath
```

**Explanation:** Constructs a planar wiping `ToolPath` in `surface_body`'s local frame using its visual bounding box and `_top_surface_hull_xy` convex hull constraint so every waypoint stays on the surface's top geometry. Depending on `technique`, it produces a `SPIRAL` (`WipingTechnique.WIPE`), a 5-cycle `SHEAR` (`WipingTechnique.SHEAR`), or a multi-lane `RASTER` scan (`WipingTechnique.RASTER`) sized to 90% of the surface's XY extent.

**Contract (Docstring):** Build a planar wiping tool path on a surface.

**Parameters:**
- `surface_body`: `Body` — The surface to act on.
- `technique`: `WipingTechnique` = `WipingTechnique.WIPE` — The wiping technique to use.
- `reference_size`: `float` = `0.1` — Reference size in meters that scales the motion duration.
- `approach_clearance`: `float` = `0.02` — Extra vertical clearance in meters when approaching the surface from above.

**Returns:** `ToolPath` — The wiping tool path in the surface's frame.

**Implementation Details:**
- Key calls: `ToolPath`, `ToolPathSegment`, `_with_hull_constraint`, `planar_raster_xy`, `oscillatory_shear_xy_profiled`, `ShearXYProfile`, `planar_spiral_xy`, `_top_surface_hull_xy`, `max`, `int` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:353 (WipingAction._build_tool_path)`
- Test references: `test/coraplex_test/test_tool_paths.py:209 (test_surface_path_stays_inside_xy_bounds)`

#### `build_surface_path.<locals>._with_hull_constraint`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L624-L634`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L624-L634) (11 LOC)

```python
def _with_hull_constraint(curve: LocalCurve) -> LocalCurve
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `curve`: `LocalCurve` — The curve to shift and constrain.

**Returns:** `LocalCurve` — The curve shifted to the start offset and kept on the surface.

**Implementation Details:**
- Key calls: `make_constrained_curve`, `curve`, `_constrain_to_convex_hull_xy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_surface_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `build_cutting_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L778-L927`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L778-L927) (150 LOC)

```python
def build_cutting_path(food_body: Body, technique: CuttingTechnique=CuttingTechnique.SAW, slice_thickness: float | None=None, number_of_cuts_on_local_x_axis: int | None=None, reference_size: float=0.1, slicing_priority: SlicingPriority=SlicingPriority.THICKNESS, approach_clearance: float=0.02) -> ToolPath
```

**Explanation:** Constructs a multi-cut `ToolPath` in `food_body`'s local frame from its visual bounding box, computing cut x-anchors either at the midpoint (`CuttingTechnique.HALVING`) or via `SliceAnchorPlacement` honoring `slice_thickness`, `number_of_cuts_on_local_x_axis`, and `slicing_priority`. For each anchor it chains an `APPROACH` segment from `z_top` to `z_surface`, either a `_saw_segment` (`CuttingTechnique.SAW`) or a straight vertical `_descend_segment` to `z_cut`, and a `RETRACT` segment back to `z_top`.

**Contract (Docstring):** Build a cutting tool path sized to a food object.

**Parameters:**
- `food_body`: `Body` — The object to cut.
- `technique`: `CuttingTechnique` = `CuttingTechnique.SAW` — The cutting technique to use.
- `slice_thickness`: `float | None` = `None` — Thickness of each slice in meters. Derived from `number_of_cuts_on_local_x_axis` if None.
- `number_of_cuts_on_local_x_axis`: `int | None` = `None` — Number of cuts along the object's local X axis. Derived from `slice_thickness` if None.
- `reference_size`: `float` = `0.1` — Reference size in meters that scales the motion duration.
- `slicing_priority`: `SlicingPriority` = `SlicingPriority.THICKNESS` — Parameter that is kept when `slice_thickness` and `number_of_cuts_on_local_x_axis` do not both fit the object.
- `approach_clearance`: `float` = `0.02` — Extra vertical clearance in meters when approaching the object from above.

**Returns:** `ToolPath` — The cutting tool path in the food object's frame.

**Implementation Details:**
- Key calls: `ToolPath`, `enumerate`, `segments.append`, `_approach_segment`, `_saw_segment`, `_descend_segment`, `_retract_segment`, `max`, `round`, `SliceAnchorPlacement(interval_start=bounding_box.min_x + margin_x, interval_end=bounding_box.max_x - margin_x, slice_thi` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:277 (CuttingAction._build_tool_path)`
- Test references: `test/coraplex_test/test_tool_paths.py:90 (test_cutting_path_descends_to_cut_depth)`, `test/coraplex_test/test_tool_paths.py:100 (test_cutting_path_has_three_segments_per_cut)`, `test/coraplex_test/test_tool_paths.py:116 (test_cutting_path_halving_cuts_center_at_half_height)`, `test/coraplex_test/test_tool_paths.py:190 (test_cutting_path_spaces_cuts_by_slice_thickness)`

#### `build_cutting_path.<locals>._approach_segment`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L838-L851`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L838-L851) (14 LOC)

```python
def _approach_segment(cut_index: int, x_value: float) -> ToolPathSegment
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cut_index`: `int` — Index of the cut the segment belongs to.
- `x_value`: `float` — X position of the cut in the object's frame.

**Returns:** `ToolPathSegment` — A segment approaching the object's surface from above.

**Implementation Details:**
- Key calls: `ToolPathSegment`, `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_cutting_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `build_cutting_path.<locals>._retract_segment`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L853-L866`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L853-L866) (14 LOC)

```python
def _retract_segment(cut_index: int, x_value: float) -> ToolPathSegment
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cut_index`: `int` — Index of the cut the segment belongs to.
- `x_value`: `float` — X position of the cut in the object's frame.

**Returns:** `ToolPathSegment` — A segment retracting from the cut depth back above the object.

**Implementation Details:**
- Key calls: `ToolPathSegment`, `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_cutting_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `build_cutting_path.<locals>._descend_segment`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L868-L882`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L868-L882) (15 LOC)

```python
def _descend_segment(cut_index: int, x_value: float) -> ToolPathSegment
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `cut_index`: `int` — Index of the cut the segment belongs to.
- `x_value`: `float` — X position of the cut in the object's frame.

**Returns:** `ToolPathSegment` — A segment pressing straight down to the cut depth.

**Implementation Details:**
- Key calls: `ToolPathSegment`, `np.array`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_cutting_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `build_cutting_path.<locals>._saw_segment`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L884-L916`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L884-L916) (33 LOC)

```python
def _saw_segment(cut_index: int, x_value: float) -> ToolPathSegment
```

**Explanation:** Closure inside `build_cutting_path` that creates a `ToolPathSegmentKind.SAW` segment of duration `5.0 * duration_scale` at local coordinate `x_value`. Its inner `_saw_curve` evaluates `oscillatory_shear_local_profiled` with `depth_ramp_end=0.7`, `depth_max=shear_depth_max`, `shear_amp=shear_amplitude`, and `saw_cycles`, mapping shear displacement onto local Y (`center_y + shear_point[0]`) and progressive cut depth onto local Z (`z_surface + shear_point[2]`).

**Parameters:**
- `cut_index`: `int` — Index of the cut the segment belongs to.
- `x_value`: `float` — X position of the cut in the object's frame.

**Returns:** `ToolPathSegment` — A segment sawing down to the cut depth with a shear oscillation.

**Implementation Details:**
- Key calls: `ToolPathSegment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_cutting_path` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `build_cutting_path._saw_segment.<locals>._saw_curve`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L891-L909`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L891-L909) (19 LOC)

```python
def _saw_curve(tau: float, x: float=x_value) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tau`: `float` — Normalized time in [0, 1].
- `x`: `float` = `x_value` — X position of the cut in the object's frame.

**Returns:** `np.ndarray` — A point on the sawing curve.

**Implementation Details:**
- Key calls: `np.array`, `oscillatory_shear_local_profiled`, `ShearProfile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `build_cutting_path._saw_segment` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `ToolPathSegment`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L42-L93`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L42-L93) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 3 test

A local curve of one geometric pattern over a fixed duration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ToolPathSegmentKind` | *(required)* | The geometric pattern this segment follows. |
| `duration` | `float` | *(required)* | Duration of the segment in seconds. |
| `local_curve` | `LocalCurve` | *(required)* | Curve mapping normalized time to a local 3D point. |
| `cut_index` | `int \| None` | `None` | Index of the cut this segment belongs to, if the segment is part of a multi-cut path. |

#### `ToolPathSegment.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L68-L93`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L68-L93) (26 LOC)

```python
def sample(self, *, frame_np: np.ndarray, dt: float, t0: float=0.0) -> tuple[np.ndarray, np.ndarray]
```

**Explanation:** Discretizes a single `ToolPathSegment` over `[t0, t0 + self.duration]` at sampling interval `dt`, ensuring at least 2 points (`max(2, ceil(duration / dt) + 1)`). It evaluates `self.local_curve(u)` at normalized times `u in [0, 1]` and transforms the resulting Nx3 local points into the target frame via `local_points @ rotation.T + translation`, returning `(times, points)`.

**Contract (Docstring):** Sample the segment's curve in the given frame.

**Parameters:**
- `frame_np`: `np.ndarray` — Homogeneous 4x4 transformation of the frame the curve is expressed in.
- `dt`: `float` — Sampling period in seconds.
- `t0`: `float` = `0.0` — Start time of the segment.

**Returns:** `tuple[np.ndarray, np.ndarray]` — Sample times and the sampled points as an Nx3 array.

**Implementation Details:**
- Key calls: `np.array([self.local_curve(float(u)) for u in tau], dtype=float).reshape`, `np.array`, `self.local_curve`, `float`, `np.asarray`, `np.linspace`, `max`, `int`, `np.ceil`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:134 (ToolPath.sample)`
- Test references: `test/coraplex_test/test_tool_paths.py:48 (_sample)`

### Class `ToolPath`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L97-L148`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L97-L148) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 2 test

An ordered list of tool path segments forming one continuous path.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `segments` | `list[ToolPathSegment]` | *(required)* | The ordered segments of this path. |

#### `ToolPath.duration`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L108-L112`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L108-L112) (5 LOC)

```python
@property
def duration(self) -> float
```

**Explanation:** Read-only property returning `float(sum((segment.duration for segment in self.segments)))`.

**Returns:** `float` — Total duration across all segments in seconds.

**Implementation Details:**
- Key calls: `float`, `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 2)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:80 (ToolPathSegment.sample)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:81 (ToolPathSegment.sample)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:82 (ToolPathSegment.sample)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:142 (ToolPath.sample)`
- Test references: `test/coraplex_test/test_tool_paths.py:85 (test_container_path_stir_matches_requested_duration)`, `test/coraplex_test/test_tool_paths.py:256 (test_tool_path_sample_stitches_segments_without_duplicates)`

#### `ToolPath.sample`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L114-L148`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L114-L148) (35 LOC)

```python
def sample(self, *, frame: HomogeneousTransformationMatrix, dt: float=0.01, t0: float=0.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]
```

**Explanation:** Samples every segment in `self.segments` sequentially against `frame.to_np()` at period `dt` starting at `t0`, dropping the duplicate boundary sample `[1:]` on subsequent segments so concatenated paths are continuous without repeated endpoints. Returns `(times, points, segment_ids)` where `segment_ids` tracks which segment index produced each sampled 3D waypoint.

**Contract (Docstring):** Sample all segments into one concatenated path.

**Parameters:**
- `frame`: `HomogeneousTransformationMatrix` — The frame the path's curves are expressed in.
- `dt`: `float` = `0.01` — Sampling period in seconds.
- `t0`: `float` = `0.0` — Start time of the path.

**Returns:** `tuple[np.ndarray, np.ndarray, np.ndarray]` — Sample times, sampled points as an Nx3 array, and the segment index of every sample.

**Implementation Details:**
- Key calls: `np.concatenate`, `np.vstack`, `enumerate`, `segment.sample`, `frame.to_np`, `all_times.append`, `all_points.append`, `all_segment_ids.append`, `np.full`, `len` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:143 (ToolMotionAction._waypoints)`
- Test references: `test/coraplex_test/test_tool_paths.py:48 (_sample)`

### Class `ShearProfile`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L216-L239`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L216-L239) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Parameters for an oscillatory shear motion with a monotone depth profile.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth_max` | `float` | *(required)* | Maximum depth of the shear motion. |
| `depth_ramp_end` | `float` | *(required)* | Normalized time at which the maximum depth is reached. |
| `shear_amp` | `float` | *(required)* | Amplitude of the shear oscillation. |
| `shear_cycles` | `float` | *(required)* | Number of shear oscillations over the motion. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ShearXYProfile`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L243-L256`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L243-L256) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

Parameters for an oscillatory shear motion in the XY plane.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shear_amp` | `float` | *(required)* | Amplitude of the shear oscillation. |
| `shear_cycles` | `float` | *(required)* | Number of shear oscillations over the motion. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SliceAnchorPlacement`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L687-L775`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L687-L775) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 7 test

Places cut anchors along an axis interval from a requested slice thickness and
number of cuts.

Anchors are spaced by the slice thickness, starting one thickness after the
interval start, so every slice between two neighbouring cuts (and before the first
cut) has the requested thickness. A parameter left as `None` is derived from the
other one and the interval length.

> **Note:** If both parameters are requested but do not fit the interval together,
    `priority` decides which one is kept while the other is adjusted.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interval_start` | `float` | *(required)* | Lower bound of the usable cutting interval in meters. |
| `interval_end` | `float` | *(required)* | Upper bound of the usable cutting interval in meters. |
| `slice_thickness` | `float \| None` | `None` | Requested thickness of each slice in meters.  Derived from `number_of_cuts` if None. |
| `number_of_cuts` | `int \| None` | `None` | Requested number of cuts.  Derived from `slice_thickness` if None. |
| `priority` | `SlicingPriority` | `SlicingPriority.THICKNESS` | Parameter that is kept when the requested thickness and number of cuts conflict. |
| `default_slice_thickness` | `float` | `0.03` | Slice thickness in meters used when neither parameter is requested. |
| `minimum_slice_thickness` | `float` | `0.0001` | Lower bound on the slice thickness in meters to keep anchors distinct. |

#### `SliceAnchorPlacement.compute_anchor_positions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L740-L750`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L740-L750) (11 LOC)

```python
def compute_anchor_positions(self) -> list[float]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[float]` — The anchor positions along the axis, ordered from interval start to interval end.

**Implementation Details:**
- Key calls: `range`, `self._resolve_parameters`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:824 (build_cutting_path)`
- Test references: `test/coraplex_test/test_tool_paths.py:132 (test_slice_anchors_thickness_only_derives_cut_count)`, `test/coraplex_test/test_tool_paths.py:140 (test_slice_anchors_cut_count_only_fills_interval)`, `test/coraplex_test/test_tool_paths.py:151 (test_slice_anchors_use_both_parameters_when_they_fit)`, `test/coraplex_test/test_tool_paths.py:162 (test_slice_anchors_thickness_priority_reduces_cut_count)`, `test/coraplex_test/test_tool_paths.py:173 (test_slice_anchors_cut_count_priority_shrinks_thickness)` (+1 more)

#### `SliceAnchorPlacement._resolve_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:L752-L775`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py#L752-L775) (24 LOC)

```python
def _resolve_parameters(self, *, usable_length: float) -> tuple[float, int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `usable_length`: `float` — Length of the usable cutting interval in meters.

**Returns:** `tuple[float, int]` — The feasible `(slice_thickness, number_of_cuts)` pair after filling in missing parameters and applying `priority` on conflicts.

**Implementation Details:**
- Key calls: `min`, `max`, `int`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:746 (SliceAnchorPlacement.compute_anchor_positions)`
