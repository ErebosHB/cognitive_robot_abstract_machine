[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.derivatives`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py) (93 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Derivatives` enum (`position`, `velocity`, `acceleration`, `jerk`) and generic `DerivativeMap` container supporting indexing, hashing, and broadcast arithmetic over derivative orders.

## Contents

- **Classes:** [`Derivatives`](#class-derivatives) (1 methods), [`DerivativeMap`](#class-derivativemap) (7 methods)

## Classes

### Class `Derivatives`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L11-L26`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L11-L26) | **Bases:** `IntEnum` | **Class references:** 50 prod, 45 test

Enumeration of interpretation for the order of derivatives on spatial positions.

#### `Derivatives.range`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L22-L26`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L22-L26) (5 LOC)

```python
@classmethod
def range(cls, start: Derivatives, stop: Derivatives, step: int=1)
```

**Explanation:** Returns an inclusive slice of `Derivatives` enum members from `start` through `stop` (inclusive) with stride `step`. Used across `semantic_digital_twin` and `giskardpy` to iterate over contiguous derivative orders such as position through jerk.

**Contract (Docstring):** Includes stop!

**Parameters:**
- `start`: `Derivatives`
- `stop`: `Derivatives`
- `step`: `int` = `1`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:146 (BrakingProfile._derivative_link_model)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:320 (DegreeOfFreedom._overwrite_dof_limits)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_base_pose_goals.py:228 (test_a_base_turns_as_fast_towards_a_far_away_yaw_as_towards_a_close_one)`

### Class `DerivativeMap`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L30-L93`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L30-L93) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass` | **Class references:** 31 prod, 28 test

A container class that maps derivatives (position, velocity, acceleration, jerk) to
values of type T.

This class provides a structured way to store and access different orders of
derivatives. Each derivative order can hold a value of type T or None.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `T \| None` | `None` |  |
| `velocity` | `T \| None` | `None` |  |
| `acceleration` | `T \| None` | `None` |  |
| `jerk` | `T \| None` | `None` |  |

#### `DerivativeMap.data`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L45-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L45-L49) (5 LOC)

```python
@property
def data(self) -> list[T | None]
```

**Explanation:** Read-only property returning `[self[d] for d in Derivatives]`.

**Returns:** `list[T | None]` — A list of all derivative values.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:52 (DerivativeMap.__hash__)`
- Test references: `test/semantic_digital_twin_test/test_orm/test_orm.py:504 (test_the_inertia_tensor_of_a_body_survives_a_round_trip)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1996 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1997 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1998 (test_world_state_trajectory)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2010 (test_world_state_trajectory)` (+5 more)

#### `DerivativeMap.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L51-L52`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L51-L52) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash from `tuple(self.data)` so `DerivativeMap` instances can be used in sets or dictionary keys when their stored values are hashable.

**Implementation Details:**
- Key calls: `hash`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DerivativeMap._broadcast_callable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L54-L67`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L54-L67) (14 LOC)

```python
def _broadcast_callable(self, operand: Callable[[T | None], T]) -> Self
```

**Explanation:** Apply a callable to each derivative value and return a new instance with the
resulting values.

**Parameters:**
- `operand`: `Callable[[T | None], T]` — The callable to apply. Make sure it can deal with None values.

**Returns:** `Self` — The new instance with the resulting values.

**Implementation Details:**
- Key calls: `type(self)`, `type`, `operand`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:70 (DerivativeMap.__mul__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:73 (DerivativeMap.__add__)`

#### `DerivativeMap.__mul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L69-L70`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L69-L70) (2 LOC)

```python
def __mul__(self, other: float) -> DerivativeMap[T]
```

**Explanation:** Scalar-multiplies every non-`None` entry in the `DerivativeMap` by `other` via `_broadcast_callable`, preserving `None` entries as unbounded/unset.

**Parameters:**
- `other`: `float`

**Returns:** `DerivativeMap[T]`

**Implementation Details:**
- Key calls: `self._broadcast_callable`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DerivativeMap.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L72-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L72-L73) (2 LOC)

```python
def __add__(self, other: float) -> DerivativeMap[T]
```

**Explanation:** Adds scalar `other` to every non-`None` entry in the `DerivativeMap` via `_broadcast_callable`, leaving `None` entries unchanged.

**Parameters:**
- `other`: `float`

**Returns:** `DerivativeMap[T]`

**Implementation Details:**
- Key calls: `self._broadcast_callable`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DerivativeMap.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L75-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L75-L83) (9 LOC)

```python
def __setitem__(self, key: Derivatives, value: T)
```

**Explanation:** Set an attribute using the `Derivatives` Enum.

**Parameters:**
- `key`: `Derivatives` — The derivative to set.
- `value`: `T` — The value to set.

**Implementation Details:**
- Key calls: `self.__setattr__`, `hasattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DerivativeMap.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py:L85-L93`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/derivatives.py#L85-L93) (9 LOC)

```python
def __getitem__(self, item: Derivatives) -> T
```

**Explanation:** Get an attribute using the `Derivatives` Enum.

**Parameters:**
- `item`: `Derivatives` — The derivative.

**Returns:** `T` — The value.

**Implementation Details:**
- Key calls: `self.__getattribute__`, `hasattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
