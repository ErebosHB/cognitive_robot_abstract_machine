[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.bound_cap`

- **Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py) (95 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 4 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `BoundCap` strategy hierarchy (`ScalarBoundCap`, `VectorBoundCap`, `RotationBoundCap`) that limits what an equality constraint may demand over the QP control horizon so distant goals do not demand unreachable motion. `ScalarBoundCap` clips an individual bound by `reachable_change / |bound|`, `VectorBoundCap` scales coupled Cartesian vector components uniformly by their Euclidean norm to preserve straight-line direction, and `RotationBoundCap` caps quaternion vector-part error bounds in angle space (`2 * atan2(||q_vec||, cos(theta/2))`) so angular demand stays independent of distance to the orientation goal.

> **Module docstring:** Rules for capping what an equality constraint may demand within the control horizon
(`BoundCap` and subclasses).

## Contents

- **Classes:** [`BoundCap`](#class-boundcap) (2 methods), [`ScalarBoundCap`](#class-scalarboundcap) (1 methods), [`VectorBoundCap`](#class-vectorboundcap) (1 methods), [`RotationBoundCap`](#class-rotationboundcap) (1 methods)

## Classes

### Class `BoundCap`

**Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L16-L42`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L16-L42) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

Limits the bound of an equality constraint to the largest change that may be
demanded within the control horizon, so that a far away goal does not ask for more
motion than is reachable.

#### `BoundCap.kept_fraction`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L24-L31`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L24-L31) (8 LOC)

```python
@abstractmethod
def kept_fraction(self, *, bound: Scalar, reachable_change: Scalar) -> Scalar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `bound`: `Scalar` — The bound of one constraint.
- `reachable_change`: `Scalar` — The largest change of the constraint's expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the bound that is kept when it is capped, 1 for a bound within reach.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.bound_cap.ScalarBoundCap.kept_fraction`, `giskardpy.qp.bound_cap.VectorBoundCap.kept_fraction`, `giskardpy.qp.bound_cap.RotationBoundCap.kept_fraction`
- Intra-package callers: `giskardpy/src/giskardpy/qp/bound_cap.py:40 (BoundCap.cap_bound)`, `giskardpy/src/giskardpy/qp/constraint.py:114 (GiskardEqualityConstraint.kept_fraction_of_demand)`

#### `BoundCap.cap_bound`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L33-L42`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L33-L42) (10 LOC)

```python
def cap_bound(self, *, bound: Scalar, reachable_change: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bound`: `Scalar` — The bound of one constraint.
- `reachable_change`: `Scalar` — The largest change of the constraint's expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The bound, limited to the reachable change.

**Implementation Details:**
- Key calls: `self.kept_fraction`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:405 (IntegralStrategy.equality_bound_of_constraint)`

### Class `ScalarBoundCap`

**Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L46-L54`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L46-L54) | **Bases:** `BoundCap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

Caps a bound on its own, independently of any other constraint.

#### `ScalarBoundCap.kept_fraction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L51-L54`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L51-L54) (4 LOC)

```python
def kept_fraction(self, *, bound: Scalar, reachable_change: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bound`: `Scalar` — The bound of one constraint.
- `reachable_change`: `Scalar` — The largest change of the constraint's expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the bound that is kept when it is capped, 1 for a bound within reach.

**Implementation Details:**
- Key calls: `sm.min`, `sm.Scalar(reachable_change).safe_division`, `sm.Scalar`, `sm.abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.bound_cap.BoundCap.kept_fraction`
- Intra-package callers: `giskardpy/src/giskardpy/qp/constraint.py:140 (GiskardInequalityConstraint.kept_fraction_of_demand)`

### Class `VectorBoundCap`

**Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L58-L74`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L58-L74) | **Bases:** `BoundCap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Caps the bounds of the constraints that together describe one vector, such as the
three axes of a point goal, by the length of that vector.

Every bound is scaled by the same factor, so the capped vector keeps its direction.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `vector_bounds` | `sm.Vector` | *(required)* | The bounds of all constraints that make up the vector. |

#### `VectorBoundCap.kept_fraction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L71-L74`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L71-L74) (4 LOC)

```python
def kept_fraction(self, *, bound: Scalar, reachable_change: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bound`: `Scalar` — The bound of one constraint.
- `reachable_change`: `Scalar` — The largest change of the constraint's expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the bound that is kept when it is capped, 1 for a bound within reach.

**Implementation Details:**
- Key calls: `sm.min`, `reachable_change.safe_division`, `self.vector_bounds.norm`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.bound_cap.BoundCap.kept_fraction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.bound_cap.BoundCap.kept_fraction`

### Class `RotationBoundCap`

**Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L78-L95`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L78-L95) | **Bases:** `BoundCap` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Caps the three constraints of a rotation goal by the rotation angle, so the angle
demanded within the control horizon does not depend on how far away the goal is.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quaternion_error_bounds` | `sm.Vector` | *(required)* | The bounds of the three constraints, the vector part of the quaternion error. |

#### `RotationBoundCap.kept_fraction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/bound_cap.py:L89-L95`](../../../../../../giskardpy/src/giskardpy/qp/bound_cap.py#L89-L95) (7 LOC)

```python
def kept_fraction(self, *, bound: Scalar, reachable_change: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `bound`: `Scalar` — The bound of one constraint.
- `reachable_change`: `Scalar` — The largest change of the constraint's expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the bound that is kept when it is capped, 1 for a bound within reach.

**Implementation Details:**
- Key calls: `capped_sine_change.safe_division`, `sm.sin`, `sm.min`, `sm.atan2`, `sm.max`, `self.quaternion_error_bounds.norm`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.bound_cap.BoundCap.kept_fraction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.bound_cap.BoundCap.kept_fraction`
