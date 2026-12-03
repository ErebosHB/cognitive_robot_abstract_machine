[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.constraint`

- **Source:** [`giskardpy/src/giskardpy/qp/constraint.py`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py) (142 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines the core symbolic QP constraint descriptions (`GiskardConstraint`, `GiskardEqualityConstraint`, `GiskardInequalityConstraint`) and the `LargeNumber` (`1e4`) default slack bound constant. Each constraint bundles a scalar CasADi expression, quadratic/linear slack weights, a `velocity_scale` for cross-unit weight normalization, an optional `cruise_velocity`, slack limits, and an `EnforcementStrategy` class, and implements `kept_fraction_of_demand()` so `IntegralStrategy` can compensate slack weights when demands are horizon-capped.

> **Module docstring:** Constraint description classes for the QP controller (`GiskardConstraint` and
subclasses).

## Contents

- **Classes:** [`GiskardConstraint`](#class-giskardconstraint) (1 methods), [`GiskardEqualityConstraint`](#class-giskardequalityconstraint) (1 methods), [`GiskardInequalityConstraint`](#class-giskardinequalityconstraint) (1 methods)

## Classes

### Class `GiskardConstraint`

**Source:** [`giskardpy/src/giskardpy/qp/constraint.py:L24-L94`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py#L24-L94) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 15 prod, 0 test

Defines a (slack-relaxed) constraint on expression for a quadratic program.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Human readable name of the constraint, used for debugging. |
| `expression` | `Scalar` | *(required)* | The expression that is being constrained. |
| `quadratic_weight` | `sm.ScalarData` | *(required)* | The quadratic weight of this constraint.  Describes how expensive it is to violate. |
| `linear_weight` | `sm.ScalarData` | `field(default=0)` | The linear weight of this constraint.  It is only here for completeness, no use case has been found for it yet. |
| `velocity_scale` | `sm.ScalarData` | *(required)* | The speed at which the expression typically changes in its space, such as the velocity limit of a joint.  It scales the weight so that constraints of different units become comparable, and does not depend on the speed the constraint drives at. |
| `cruise_velocity` | `sm.ScalarData \| None` | `None` | The velocity a constraint on the expression's position drives at, from which the change it may demand within the control horizon is derived.  None for a constraint on the expression's velocity, which demands no change of position. |
| `enforcement_strategy` | `type[EnforcementStrategy]` | *(required)* | The strategy used to enforce this constraint within the QP. |
| `lower_slack_limit` | `sm.ScalarData` | `field(default=-LargeNumber)` | How far the constraint may be violated below its bound. |
| `upper_slack_limit` | `sm.ScalarData` | `field(default=LargeNumber)` | How far the constraint may be violated above its bound. |

#### `GiskardConstraint.kept_fraction_of_demand`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/constraint.py:L87-L94`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py#L87-L94) (8 LOC)

```python
@abstractmethod
def kept_fraction_of_demand(self, *, reachable_change: Scalar) -> Scalar
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `reachable_change`: `Scalar` — The largest change of the expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the motion this constraint demands that is kept when its bounds are capped to the reachable change, 1 for a demand within reach or for a constraint that demands no motion.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.constraint.GiskardEqualityConstraint.kept_fraction_of_demand`, `giskardpy.qp.constraint.GiskardInequalityConstraint.kept_fraction_of_demand`
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:338 (IntegralStrategy.demand_compensation_of_constraint)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:335 (IntegralStrategy.demand_compensation_of_constraint)`

### Class `GiskardEqualityConstraint`

**Source:** [`giskardpy/src/giskardpy/qp/constraint.py:L98-L116`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py#L98-L116) | **Bases:** `GiskardConstraint` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 2 test

A constraint that drives the expression to a single target value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bound` | `Scalar` | *(required)* | The target value the expression should reach. |
| `bound_cap` | `BoundCap` | `field(default_factory=ScalarBoundCap)` | How the bound is limited to what may be demanded within the control horizon. |

#### `GiskardEqualityConstraint.kept_fraction_of_demand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/constraint.py:L113-L116`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py#L113-L116) (4 LOC)

```python
def kept_fraction_of_demand(self, *, reachable_change: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reachable_change`: `Scalar` — The largest change of the expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the motion this constraint demands that is kept when its bounds are capped to the reachable change, 1 for a demand within reach or for a constraint that demands no motion.

**Implementation Details:**
- Key calls: `self.bound_cap.kept_fraction`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.constraint.GiskardConstraint.kept_fraction_of_demand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.constraint.GiskardConstraint.kept_fraction_of_demand`

### Class `GiskardInequalityConstraint`

**Source:** [`giskardpy/src/giskardpy/qp/constraint.py:L120-L142`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py#L120-L142) | **Bases:** `GiskardConstraint` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 0 test

A constraint that keeps the expression between a lower and upper bound.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_bound` | `Scalar` | *(required)* | The lowest allowed value of the expression. |
| `upper_bound` | `Scalar` | *(required)* | The highest allowed value of the expression. |

#### `GiskardInequalityConstraint.kept_fraction_of_demand`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/constraint.py:L135-L142`](../../../../../../giskardpy/src/giskardpy/qp/constraint.py#L135-L142) (8 LOC)

```python
def kept_fraction_of_demand(self, *, reachable_change: Scalar) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reachable_change`: `Scalar` — The largest change of the expression that may be demanded within the control horizon.

**Returns:** `Scalar` — The fraction of the motion this constraint demands that is kept when its bounds are capped to the reachable change, 1 for a demand within reach or for a constraint that demands no motion.

**Implementation Details:**
- Key calls: `ScalarBoundCap().kept_fraction`, `ScalarBoundCap`, `sm.max`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.constraint.GiskardConstraint.kept_fraction_of_demand) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.constraint.GiskardConstraint.kept_fraction_of_demand`
