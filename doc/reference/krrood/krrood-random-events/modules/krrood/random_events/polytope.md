[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-random-events`)](../../../README.md)

# Module `krrood.random_events.polytope`

- **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py) (331 lines)
- **Package / Subpackage:** `krrood/krrood-random-events`
- **Definitions:** 2 classes, 0 top-level functions, 12 total functions/methods (11 active, 0 test-only, 1 unreferenced)

## Overview

Extends `polytope.Polytope` to bridge half-space convex polytopes (`A x <= b`) with `krrood.random_events` axis-aligned product events (`SimpleEvent` / `Event`). Implements convex-hull construction (`from_points`), Bemporad-style inner and outer box approximations (`inner_box_approximation`, `outer_box_approximation`, `maximum_inner_box` solved via OR-Tools GLOP linear programming), fast vectorized corner-check box detection (`is_box`), axis splitting (`split_on_axis_value`), and pre-cached box construction (`_box_polytope_from_bounds`), raising `NoOptimalSolutionError` if an LP fails to reach optimality.

> **Module docstring:** Convex polytopes and their approximation by events.

## Contents

- **Classes:** [`NoOptimalSolutionError`](#class-nooptimalsolutionerror) (0 methods), [`Polytope`](#class-polytope) (12 methods)

## Classes

### Class `NoOptimalSolutionError`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L21-L26`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L21-L26) | **Bases:** `Exception` | **Class references:** 1 prod, 0 test

Exception raised when the solver does not find an optimal solution.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Polytope`

**Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L29-L331`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L29-L331) | **Bases:** `polytope.Polytope` | **Class references:** 2 prod, 6 test

Extension of the polytope class from the polytope library.

This class enables conversion to simple events and provides the inner box and outer
box approximation from
https://cse.lab.imtlucca.it/~bemporad/publications/papers/compgeom-boxes.pdf.

#### `Polytope.from_polytope`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L39-L45`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L39-L45) (7 LOC)

```python
@classmethod
def from_polytope(cls, *, polytope_: polytope.Polytope) -> Self
```

**Explanation:** Create a polytope from a polytope object.

**Parameters:**
- `polytope_`: `polytope.Polytope` — The polytope object.

**Returns:** `Self` — Returns `cls(polytope_.A, polytope_.b)`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:154 (Polytope.copy)`

#### `Polytope.from_points`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L48-L58`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L48-L58) (11 LOC)

```python
@classmethod
def from_points(cls, *, points: npt.NDArray[np.float64]) -> Self
```

**Explanation:** Constructs a half-space `Polytope` (`A x <= b`) from an `(n, dimensions)` point cloud by running `scipy.spatial.ConvexHull(points)`. Extracts the outward facet normals `a = convex_hull.equations[:, :-1]` and offsets `b = -convex_hull.equations[:, -1]` (converting SciPy's `a . x + offset <= 0` convention to `A x <= b`) and returns `cls(a, b)`.

**Contract (Docstring):** Create a polytope from a set of points, by computing the convex hull of the
points and using the hull's facet equations as the polytope's inequalities.

**Parameters:**
- `points`: `npt.NDArray[np.float64]` — A numpy array with shape (n, dimensions) containing the points.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `ConvexHull`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:140 (run_benchmark)`
- Test references: `test/krrood_test/test_random_events/test_polytope.py:19 (PolytopeTestCase.test_from_points)`, `test/krrood_test/test_random_events/test_polytope.py:24 (PolytopeTestCase.test_from_points_3d)`, `test/krrood_test/test_random_events/test_polytope.py:28 (PolytopeTestCase.test_maximum_inner_box)`, `test/krrood_test/test_random_events/test_polytope.py:38 (PolytopeTestCase.test_inner_box_approximation)`, `test/krrood_test/test_random_events/test_polytope.py:48 (PolytopeTestCase.test_outer_box_approximation)`

#### `Polytope.inner_box_approximation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L60-L92`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L60-L92) (33 LOC)

```python
def inner_box_approximation(self, *, minimum_volume: float=0.1) -> Event
```

**Explanation:** Computes a disjoint `Event` that inner-approximates the convex polytope (Bemporad et al., Algorithm 5) via a breadth-first work queue initialized with `self`. Repeatedly pops a polytope, computes its `maximum_inner_box()` via LP, records it, and—whenever `inner_box.volume >= minimum_volume`—subtracts `inner_box` using `polytope.mldivide` to enqueue the remaining convex pieces before converting all boxes with `to_simple_event()` and calling `make_disjoint()`.

**Contract (Docstring):** Compute an inner box approximation of the polytope.

Similar to algorithm 5.

**Parameters:**
- `minimum_volume`: `float` = `0.1` — The minimum volume (epsilon) for the approximation. If a box is created in the induction with lower volume than epsilon, it will not be split further.

**Returns:** `Event` — The inner box approximation of the polytope as a random event.

**Implementation Details:**
- Key calls: `Event.from_simple_sets(*[box.to_simple_event() for box in resulting_boxes]).make_disjoint`, `Event.from_simple_sets`, `box.to_simple_event`, `working_queue.popleft`, `current_polytope.maximum_inner_box`, `resulting_boxes.append`, `polytope.mldivide`, `working_queue.extend`, `self.__class__.from_polytope`, `deque`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:145 (run_benchmark)`
- Test references: `test/krrood_test/test_random_events/test_polytope.py:39 (PolytopeTestCase.test_inner_box_approximation)`

#### `Polytope._box_polytope_from_bounds`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L95-L117`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L95-L117) (23 LOC)

```python
@classmethod
def _box_polytope_from_bounds(cls, *, lower: npt.NDArray[np.float64], upper: npt.NDArray[np.float64]) -> Self
```

**Explanation:** Build a box-shaped polytope from already-known per-dimension bounds, and pre-
populate its bounding-box and volume caches (`bbox`/`_volume`, read by the
`bounding_box`/`volume` properties inherited from the `polytope` library).

Without this, a box built via `from_box` still recomputes its bounding box via
`2 * n_dimensions` LP solves and its volume via randomized Monte-Carlo sampling
the first time either is accessed, even though both are already known exactly at
construction time here.

**Parameters:**
- `lower`: `npt.NDArray[np.float64]` — The lower bound per dimension.
- `upper`: `npt.NDArray[np.float64]` — The upper bound per dimension.

**Returns:** `Self` — The box polytope, with `.bounding_box` and `.volume` pre-cached.

**Implementation Details:**
- Key calls: `result._set_volume`, `float`, `np.prod`, `cls.from_box`, `list`, `zip`, `lower.flatten`, `upper.flatten`, `np.asarray(upper).reshape`, `np.asarray` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:124 (Polytope.as_box_polytope)`

#### `Polytope.as_box_polytope`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L119-L124`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L119-L124) (6 LOC)

```python
def as_box_polytope(self) -> Self
```

**Explanation:** Implementation defined in source.

**Returns:** `Self` — The polytope as box polytope.

**Implementation Details:**
- Key calls: `self._box_polytope_from_bounds`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Polytope.is_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L126-L151`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L126-L151) (26 LOC)

```python
def is_box(self, *, lower: npt.NDArray[np.float64], upper: npt.NDArray[np.float64], tolerance: float=1e-07) -> bool
```

**Explanation:** Checks in a single vectorized NumPy matrix multiplication whether the polytope coincides with its axis-aligned bounding box `[lower, upper]` within `tolerance` (default `1e-7`). Generates all `2**n_dimensions` corners via `itertools.product` and tests `np.all(self.A @ corners.T <= self.b[:, None] + tolerance)`, avoiding the expensive LP-based set-difference check `self.as_box_polytope() <= self` inside `outer_box_approximation`.

**Contract (Docstring):** Check whether this polytope is exactly its own axis-aligned bounding box.

The bounding box always contains the polytope, so it is a subset of the polytope
too (making the two equal) exactly when every one of the box's 2**n_dimensions
corners already satisfies this polytope's inequalities. This answers the same
question as `self.as_box_polytope() <= self`, but with a single matrix
multiplication instead of polytope's LP-based set-difference machinery, which
dominates the runtime of `outer_box_approximation`.

**Parameters:**
- `lower`: `npt.NDArray[np.float64]` — The lower bounds of the polytope's bounding box.
- `upper`: `npt.NDArray[np.float64]` — The upper bounds of the polytope's bounding box.
- `tolerance`: `float` = `1e-07` — The numerical tolerance for the inequality check.

**Returns:** `bool` — Whether this polytope equals its own bounding box.

**Implementation Details:**
- Key calls: `bool`, `np.all`, `np.array`, `list`, `itertools.product`, `zip`, `lower.flatten`, `upper.flatten`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:198 (Polytope.outer_box_approximation)`
- Test references: `test/krrood_test/test_random_events/test_product_algebra.py:329 (EventTestCase.test_several_simple_events_are_not_a_box)`

#### `Polytope.copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L153-L154`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L153-L154) (2 LOC)

```python
def copy(self)
```

**Explanation:** Returns a fresh `Polytope` subclass copy by wrapping the base `polytope.Polytope.__copy__()` result through `self.from_polytope`. Used by `split_on_axis_value` to clone `A` and `b` arrays before appending half-space cutting planes.

**Implementation Details:**
- Key calls: `self.from_polytope`, `self.__copy__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:169 (Polytope.split_on_axis_value)`, `krrood/krrood-random-events/src/krrood/random_events/polytope.py:174 (Polytope.split_on_axis_value)`

#### `Polytope.split_on_axis_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L156-L178`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L156-L178) (23 LOC)

```python
def split_on_axis_value(self, *, axis: int, value: np.ndarray) -> tuple[Self, Self]
```

**Explanation:** Split the polytope on a specific axis and value.

**Parameters:**
- `axis`: `int` — The axis to split on.
- `value`: `np.ndarray` — The value to split on.

**Returns:** `tuple[Self, Self]` — The left and right split of the polytope.

**Implementation Details:**
- Key calls: `np.concatenate`, `self.copy`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:210 (Polytope.outer_box_approximation)`

#### `Polytope.outer_box_approximation`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L180-L217`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L180-L217) (38 LOC)

```python
def outer_box_approximation(self, *, minimum_volume: float=0.1) -> Event
```

**Explanation:** Computes a disjoint `Event` that outer-approximates the polytope (Bemporad et al., Algorithm 6) via recursive axis-aligned bisection in a FIFO queue. Stops subdividing a piece when its bounding-box volume falls below `minimum_volume` or `current_polytope.is_box(lower=lower, upper=upper)` holds; otherwise bisects it at the midpoint of its longest bounding-box axis via `split_on_axis_value`, converts terminal pieces to `SimpleEvent` boxes, and returns `Event.from_simple_sets(...).make_disjoint()`.

**Contract (Docstring):** Compute an outer box approximation of the polytope.
This implements Algorithm 6 in https://cse.lab.imtlucca.it/~bemporad/publications/papers/compgeom-boxes.pdf

**Parameters:**
- `minimum_volume`: `float` = `0.1` — The minimum volume (epsilon) for the approximation.

**Returns:** `Event` — The outer box approximation of the polytope as a random event.

**Implementation Details:**
- Key calls: `Event.from_simple_sets(*[box.to_simple_event() for box in resulting_boxes]).make_disjoint`, `Event.from_simple_sets`, `box.to_simple_event`, `polytopes_to_split.popleft`, `np.prod`, `current_polytope.is_box`, `resulting_boxes.append`, `np.argmax`, `current_polytope.split_on_axis_value`, `polytopes_to_split.extend` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/polytope_approximation_benchmark.py:149 (run_benchmark)`
- Test references: `test/krrood_test/test_random_events/test_polytope.py:49 (PolytopeTestCase.test_outer_box_approximation)`

#### `Polytope._create_maximum_inner_box_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L219-L260`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L219-L260) (42 LOC)

```python
def _create_maximum_inner_box_constraints(self, *, solver: pywraplp.Solver, dimension_variables: list[pywraplp.Variable], scale: pywraplp.Variable, scale_of_box: npt.NDArray[np.float64]) -> None
```

**Explanation:** Adds the per-facet linear constraints `a . x_lower + (max(a, 0) . scale_of_box) * scale <= b` (Proposition 2 of Bemporad et al.) to an OR-Tools `pywraplp.Solver` for `maximum_inner_box`. Precomputes `scale_coefficients = np.maximum(0, self.A) @ scale_of_box` in NumPy and populates each constraint via low-level `Constraint.SetCoefficient` on nonzero entries only, avoiding the heavy Python `LinearExpr` operator-overloading overhead.

**Contract (Docstring):** Add `maximum_inner_box`'s per-facet constraints (Proposition 2 of the paper
referenced there) to `solver`.

For every facet `a . x <= b` of this polytope, adds the constraint::

    a . dimension_variables + (max(a, 0) . scale_of_box) * scale <= b

Built via OR-Tools' low-level `Constraint` API (`SetCoefficient` per
nonzero term) rather than its operator-overloaded `LinearExpr` API
(`sum(a * dimension_variables) + ...`): rebuilding one constraint per facet
with the latter spends most of its time in Python-level `LinearExpr` object
construction and dispatch rather than in the LP solve itself, which dominates
`maximum_inner_box`'s runtime.

**Parameters:**
- `solver`: `pywraplp.Solver` — The solver the constraints are added to.
- `dimension_variables`: `list[pywraplp.Variable]` — One LP variable per dimension of this polytope, representing the inner box's lower corner.
- `scale`: `pywraplp.Variable` — The LP variable scaling `scale_of_box` from that lower corner to the inner box's upper corner (lambda in the paper).
- `scale_of_box`: `npt.NDArray[np.float64]` — The bounding box's per-dimension side length, i.e. `maxima - minima`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `zip`, `solver.Constraint`, `float`, `enumerate`, `constraint.SetCoefficient`, `np.maximum`, `solver.infinity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:295 (Polytope.maximum_inner_box)`

#### `Polytope.maximum_inner_box`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L262-L317`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L262-L317) (56 LOC)

```python
def maximum_inner_box(self) -> Self
```

**Explanation:** Computes the largest-scale axis-aligned box inscribed inside the polytope whose aspect ratio matches the polytope's bounding box `scale_of_box = maxima - minima` (Bemporad et al., Algorithm 2). Formulates and solves a GLOP linear program maximizing `scale in [0, 1]` over lower-corner variables `dimension_variables` subject to `_create_maximum_inner_box_constraints`, raises `NoOptimalSolutionError` if `status != OPTIMAL`, and returns `_box_polytope_from_bounds(lower=box_lower, upper=box_upper)` with pre-cached bounding box and volume.

**Contract (Docstring):** Compute the maximum single inner box approximation of the polytope.

This implements Algorithm 2 in
https://cse.lab.imtlucca.it/~bemporad/publications/papers/compgeom-boxes.pdf

**Returns:** `Self` — The maximum inner box of the polytope.

**Implementation Details:**
- Key calls: `self.__class__._box_polytope_from_bounds`, `scale.solution_value`, `np.array`, `dimension.solution_value`, `NoOptimalSolutionError`, `solver.Solve`, `self._create_maximum_inner_box_constraints`, `objective.SetMaximization`, `objective.SetCoefficient`, `solver.Objective` (+6 more)
- Raises: `NoOptimalSolutionError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:77 (Polytope.inner_box_approximation)`
- Test references: `test/krrood_test/test_random_events/test_polytope.py:29 (PolytopeTestCase.test_maximum_inner_box)`

#### `Polytope.to_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-random-events/src/krrood/random_events/polytope.py:L319-L331`](../../../../../../../krrood/krrood-random-events/src/krrood/random_events/polytope.py#L319-L331) (13 LOC)

```python
def to_simple_event(self) -> SimpleEvent
```

**Explanation:** Convert the polytope to a simple event by using its bounding box.

**Returns:** `SimpleEvent` — Returns `SimpleEvent.from_data({Continuous(name=f'x_{i}'): closed_open(minimum, maximum) for i, (minimum, maximum) in enumerate(zip(minima, maxima))})`.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `Continuous`, `closed_open`, `enumerate`, `zip`, `maxima.flatten`, `minima.flatten`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:91 (Polytope.inner_box_approximation)`, `krrood/krrood-random-events/src/krrood/random_events/polytope.py:216 (Polytope.outer_box_approximation)`
