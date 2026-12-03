[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.math_helper`

- **Source:** [`robokudo/src/robokudo/utils/math_helper.py`](../../../../../../robokudo/src/robokudo/utils/math_helper.py) (348 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 7 top-level functions, 7 total functions/methods (3 active, 4 test-only, 0 unreferenced)

## Overview

Provides analytical 3D line-segment geometry utilities: linear segment interpolation (`intersection_point`), Euclidean `distance`, quadratic ray/segment-sphere intersection (`compute_line_intersection_point`, `does_line_intersect_sphere`, `intersecting_spheres`), floor-relative direction angles, and slab-method segment-vs-oriented-cuboid intersection (`intersecting_cuboids`).

> **Module docstring:** 3D geometry math utilities for RoboKudo.

This module provides utilities for 3D geometric calculations.

:module: math_helper :synopsis: 3D geometric calculations and utilities :moduleauthor:
RoboKudo Team

## Contents

- **Top-Level Functions:** [`intersection_point`](#intersection_point), [`distance`](#distance), [`intersecting_spheres`](#intersecting_spheres), [`compute_line_intersection_point`](#compute_line_intersection_point), [`does_line_intersect_sphere`](#does_line_intersect_sphere), [`compute_direction_vector_angle`](#compute_direction_vector_angle), [`intersecting_cuboids`](#intersecting_cuboids)

## Top-Level Functions

### `intersection_point`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L15-L44`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L15-L44) (30 LOC)

```python
def intersection_point(point1: tuple[float, float, float], point2: tuple[float, float, float], t: float) -> tuple[float, float, float]
```

**Explanation:** Computes linear interpolation along the 3D segment from `point1` to `point2` at parameter `t`, returning `(x1 + t*(x2-x1), y1 + t*(y2-y1), z1 + t*(z2-z1))`. Validates that `0 <= t <= 1`, raising `ValueError` for out-of-range parameters.

**Contract (Docstring):** Calculate point along line segment using parameter t.

:Example:

.. code-block:: python

    P1 = (0, 0, 0)
    P2 = (1, 1, 1)
    mid = intersection_point(P1, P2, 0.5)  # Returns (0.5, 0.5, 0.5)

> **Note:**
    Uses linear interpolation: P = P1 + t*(P2 - P1)

**Parameters:**
- `point1`: `tuple[float, float, float]` — Start point (x,y,z)
- `point2`: `tuple[float, float, float]` — End point (x,y,z)
- `t`: `float` — Interpolation parameter [0,1]

**Returns:** `tuple[float, float, float]` — Interpolated point (x,y,z)

**Implementation Details:**
- Key calls: `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/math_helper.py:109 (intersecting_spheres)`, `robokudo/src/robokudo/utils/math_helper.py:336 (intersecting_cuboids)`, `robokudo/src/robokudo/utils/math_helper.py:331 (intersecting_cuboids)`
- Test references: `test/robokudo_test/test_utils_math_helper.py:40 (TestUtilsMathHelper.test_intersection_point_valid_input)`, `test/robokudo_test/test_utils_math_helper.py:58 (TestUtilsMathHelper.test_intersection_point_invalid_t)`

### `distance`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L47-L66`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L47-L66) (20 LOC)

```python
def distance(point1: tuple[float, float, float], point2: tuple[float, float, float]) -> float
```

**Explanation:** Calculate Euclidean distance between two 3D points.

:Example:

.. code-block:: python

    p1 = (0, 0, 0)
    p2 = (1, 1, 1)
    d = distance(p1, p2)  # Returns sqrt(3)

**Parameters:**
- `point1`: `tuple[float, float, float]` — First point (x,y,z)
- `point2`: `tuple[float, float, float]` — Second point (x,y,z)

**Returns:** `float` — Euclidean distance

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/math_helper.py:110 (intersecting_spheres)`, `robokudo/src/robokudo/utils/math_helper.py:137 (compute_line_intersection_point)`, `robokudo/src/robokudo/utils/math_helper.py:143 (compute_line_intersection_point)`, `robokudo/src/robokudo/utils/math_helper.py:225 (does_line_intersect_sphere)`, `robokudo/src/robokudo/utils/math_helper.py:338 (intersecting_cuboids)`, `robokudo/src/robokudo/utils/math_helper.py:333 (intersecting_cuboids)`
- Test references: `test/robokudo_test/test_utils_math_helper.py:79 (TestUtilsMathHelper.test_distance)`

### `intersecting_spheres`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L69-L116`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L69-L116) (48 LOC)

```python
def intersecting_spheres(point1: tuple[float, float, float], point2: tuple[float, float, float], spheres: Iterable[tuple[str, tuple[float, float, float], float]]) -> list[tuple[float, str, tuple[float, float, float], float, tuple[float, float, float]]]
```

**Explanation:** Finds all spheres in `spheres` (tuples of `(name, center, radius)`) intersected by the 3D line segment `[point1, point2]`. For each sphere, computes candidate intersection parameters via `compute_line_intersection_point`, picks `min(t)` as the closest entry point, evaluates the 3D hit coordinates with `intersection_point` and Euclidean distance from `point1`, and returns the matches sorted by ascending distance.

**Contract (Docstring):** Check where the first intersection between the line segment described by P1 and P2
and the spheres in our parameters happens.

Spheres must be a list of triples (name, center, radius)

:Example:

.. code-block:: python

    P1 = (0, 0, 0)
    P2 = (1, 1, 1)
    spheres = [
        ("sphere1", (0.5, 0.5, 0.5), 0.1),
        ("sphere2", (0.7, 0.7, 0.7), 0.1)
    ]
    intersections = intersecting_spheres(P1, P2, spheres)

> **Note:**
    Returns intersections sorted by distance from point1

**Parameters:**
- `point1`: `tuple[float, float, float]` — Start point of the line segment (x, y, z).
- `point2`: `tuple[float, float, float]` — End point of the line segment (x, y, z).
- `spheres`: `Iterable[tuple[str, tuple[float, float, float], float]]` — Iterable of tuples (name, center, radius) where center is a tuple (x, y, z).

**Returns:** `list[tuple[float, str, tuple[float, float, float], float, tuple[float, float, float]]]` — List of tuples (dist to point1, name, center, radius, first_intersection_from_point1).

**Implementation Details:**
- Key calls: `intersections.sort`, `compute_line_intersection_point`, `min`, `intersection_point`, `distance`, `intersections.append`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/robokudo_test/test_utils_math_helper.py:84 (TestUtilsMathHelper.test_intersecting_spheres_empty_list)`, `test/robokudo_test/test_utils_math_helper.py:91 (TestUtilsMathHelper.test_intersecting_spheres_input_order_kept)`, `test/robokudo_test/test_utils_math_helper.py:104 (TestUtilsMathHelper.test_intersecting_spheres_input_order_reversed)`, `test/robokudo_test/test_utils_math_helper.py:117 (TestUtilsMathHelper.test_intersecting_spheres_one_intersection)`, `test/robokudo_test/test_utils_math_helper.py:128 (TestUtilsMathHelper.test_intersecting_spheres_invalid_sphere_radius)`

### `compute_line_intersection_point`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L119-L190`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L119-L190) (72 LOC)

```python
def compute_line_intersection_point(point1: tuple[float, float, float], point2: tuple[float, float, float], sphere_center: tuple[float, float, float], sphere_radius: float) -> list[float] | None
```

**Explanation:** Solves analytically for the parametric intersection(s) `t in [0, 1]` between 3D line segment `[point1, point2]` and a sphere `(sphere_center, sphere_radius)`. Rejects negative radii (`ValueError`), handles degenerate zero-length segments (`point1 == point2`) and segments wholly inside the sphere (`[0.0, 1.0]`), and solves the standard quadratic `a*t^2 + b*t + c = 0`, returning all real roots lying within `[0, 1]` or `None` if no intersection occurs.

**Contract (Docstring):** Compute the intersection points between a sphere and a line segment.

**Parameters:**
- `point1`: `tuple[float, float, float]` — First point of the line (x, y, z)
- `point2`: `tuple[float, float, float]` — Second point of the line (x, y, z)
- `sphere_center`: `tuple[float, float, float]` — Center of the sphere
- `sphere_radius`: `float` — Radius of the sphere

**Returns:** `list[float] | None` — List of intersection points on the line or None if line does not intersect

**Implementation Details:**
- Key calls: `distance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/math_helper.py:105 (intersecting_spheres)`, `robokudo/src/robokudo/utils/math_helper.py:227 (does_line_intersect_sphere)`
- Test references: `test/robokudo_test/test_utils_math_helper.py:212 (TestUtilsMathHelper.test_compute_line_intersection_point)`

### `does_line_intersect_sphere`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L193-L229`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L193-L229) (37 LOC)

```python
def does_line_intersect_sphere(point1: tuple[float, float, float], point2: tuple[float, float, float], sphere_center: tuple[float, float, float], sphere_radius: float) -> bool
```

**Explanation:** Boolean predicate testing whether the 3D line segment `[point1, point2]` intersects or lies inside the sphere defined by `(sphere_center, sphere_radius)`. Validates non-negative radius (`ValueError`), handles zero-length segments explicitly, and delegates general segment queries to `compute_line_intersection_point(...) is not None`.

**Contract (Docstring):** Test if line segment intersects sphere.

:Example:

.. code-block:: python

    point1 = (0, 0, 0)
    point2 = (1, 1, 1)
    sphere_center = (0.5, 0.5, 0.5)
    sphere_radius = 0.1
    intersects = does_line_intersect_sphere(point1, point2, sphere_center, sphere_radius)

> **Note:**
    Uses quadratic equation to find intersection points

**Parameters:**
- `point1`: `tuple[float, float, float]` — Line segment start point (x,y,z)
- `point2`: `tuple[float, float, float]` — Line segment end point (x,y,z)
- `sphere_center`: `tuple[float, float, float]` — Sphere center point (x,y,z)
- `sphere_radius`: `float` — Sphere radius

**Returns:** `bool` — True if line segment intersects sphere

**Implementation Details:**
- Key calls: `compute_line_intersection_point`, `distance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_math_helper.py:162 (TestUtilsMathHelper.test_does_line_intersect_sphere)`, `test/robokudo_test/test_utils_math_helper.py:169 (TestUtilsMathHelper.test_does_line_intersect_sphere_invalid_radius)`

### `compute_direction_vector_angle`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L232-L252`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L232-L252) (21 LOC)

```python
def compute_direction_vector_angle(direction_vector: np.ndarray, floor: np.ndarray=np.array([0, 1, 0], dtype=float)) -> float
```

**Explanation:** Computes the angle of a direction vector in degrees relative to the floor.

The angle is computed as the arctangent of the y and x components of the vector.

**Parameters:**
- `direction_vector`: `np.ndarray` — A 3D vector (numpy array) representing the direction.
- `floor`: `np.ndarray` = `np.array([0, 1, 0], dtype=float)` — A 3D vector (numpy array) representing the floor normal. Default is (0, 1, 0).

**Returns:** `float` — Angle in degrees.

**Implementation Details:**
- Key calls: `np.degrees`, `np.arctan2`, `np.linalg.norm`, `np.dot`, `np.allclose`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (12 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Test references: `test/robokudo_test/test_utils_math_helper.py:225 (TestUtilsMathHelper.test_compute_direction_vector_angle_small_vector)`, `test/robokudo_test/test_utils_math_helper.py:229 (TestUtilsMathHelper.test_zero_floor_vector)`, `test/robokudo_test/test_utils_math_helper.py:233 (TestUtilsMathHelper.test_vertical_direction_vector)`, `test/robokudo_test/test_utils_math_helper.py:237 (TestUtilsMathHelper.test_negative_vertical_direction_vector)`, `test/robokudo_test/test_utils_math_helper.py:241 (TestUtilsMathHelper.test_horizontal_direction_vector_x)` (+7 more)

### `intersecting_cuboids`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/math_helper.py:L255-L348`](../../../../../../robokudo/src/robokudo/utils/math_helper.py#L255-L348) (94 LOC)

```python
def intersecting_cuboids(point1: tuple[float, float, float], point2: tuple[float, float, float], cuboids: list[tuple[str, tuple[float, float, float], tuple[float, float, float, float], tuple[float, float, float]]]) -> list[tuple[float, str, np.ndarray, np.ndarray, np.ndarray]]
```

**Explanation:** Tests a 3D line segment `[point1, point2]` against a list of oriented cuboids `(name, position, orientation_xyzw, size)` using the slab intersection method in each cuboid's local frame. Rejects negative cuboid dimensions (`ValueError`), transforms `point1` and `point2` via the inverse rotation matrix `rot.T`, computes per-axis entry/exit intervals `[t_enter, t_exit]` (guarding zero direction components with `1e-12`), handles contained, exiting, and entering segments to determine the closest world-space intersection point and AABB bounds, and returns hits sorted by ascending distance from `point1`.

**Contract (Docstring):** Check where the first intersection between the line segment described by P1 and P2
and the cuboids in our parameters happens. The intersection problem is solved using the slab method (see
https://en.wikipedia.org/wiki/Slab_method).

Cuboids must be a list of tuples (name, position, orientation, size)

**Parameters:**
- `point1`: `tuple[float, float, float]` — Start point of the line segment (x, y, z).
- `point2`: `tuple[float, float, float]` — End point of the line segment (x, y, z).
- `cuboids`: `list[tuple[str, tuple[float, float, float], tuple[float, float, float, float], tuple[float, float, float]]]` — List of tuples (name, position, orientation, size) where position is a tuple (x, y, z), orientation is a tuple (x, y, z, w) representing a quaternion, and size is a tuple (width, height, depth).

**Returns:** `list[tuple[float, str, np.ndarray, np.ndarray, np.ndarray]]` — List of tuples (dist to P1, name, cuboid_min, cuboid_max, first_intersection_from_P1).

**Implementation Details:**
- Key calls: `intersections.sort`, `ValueError`, `np.array`, `get_rotation_matrix_from_q`, `np.where`, `np.minimum`, `np.maximum`, `np.max`, `np.min`, `intersection_point` (+2 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (12 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 12)
- Test references: `test/robokudo_test/test_utils_math_helper.py:287 (TestUtilsMathHelper.test_intersecting_cuboids_invalid_cuboid_dimensions)`, `test/robokudo_test/test_utils_math_helper.py:298 (TestUtilsMathHelper.test_intersecting_cuboids_invalid_rotation)`, `test/robokudo_test/test_utils_math_helper.py:303 (TestUtilsMathHelper.test_intersecting_cuboids_all_zero)`, `test/robokudo_test/test_utils_math_helper.py:312 (TestUtilsMathHelper.test_intersecting_cuboids_zero_length_line_segment_contained_inside_cuboid)`, `test/robokudo_test/test_utils_math_helper.py:319 (TestUtilsMathHelper.test_intersecting_cuboids_line_segment_contained_inside_cuboid)` (+7 more)
