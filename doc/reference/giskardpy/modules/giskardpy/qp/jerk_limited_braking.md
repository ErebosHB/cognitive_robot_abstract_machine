[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.jerk_limited_braking`

- **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py) (143 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements the frozen `JerkLimitedBraking` model describing discrete-time, jerk-bounded braking of a single DOF from `velocity_limit` to rest on a fixed `time_step` grid with zero initial and final acceleration. Provides `from_braking_time()` (`jerk_limit = 4 * velocity_limit / braking_time^2`), `limited_to_acceleration()` (`min(jerk_limit, acc_limit^2 / (2 * velocity_limit))`), and step-count calculation via the discrete triangular ramp capacity `ceil(m/2) * ceil((m+1)/2)`.

> **Module docstring:** Jerk-limited braking of a single degree of freedom on the controller's grid of equal
time steps.

## Contents

- **Classes:** [`JerkLimitedBraking`](#class-jerklimitedbraking) (6 methods)

## Classes

### Class `JerkLimitedBraking`

**Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L14-L143`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L14-L143) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 10 prod, 28 test

Braking of a degree of freedom from its velocity limit to rest with bounded jerk, on
a grid of equal time steps, starting and ending with zero acceleration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `velocity_limit` | `float` | *(required)* | Velocity the degree of freedom brakes from. |
| `jerk_limit` | `float` | *(required)* | Largest jerk magnitude allowed while braking. |
| `time_step` | `timedelta` | *(required)* | Duration of a single step of the grid. |
| `relative_tolerance` | `float` | `field(init=False, default=1e-09)` | Relative tolerance with which a braking counts as removing a velocity, so that a jerk limit derived from a number of steps is not pushed to the next step by rounding. |

#### `JerkLimitedBraking.from_braking_time`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L43-L59`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L43-L59) (17 LOC)

```python
@classmethod
def from_braking_time(cls, *, velocity_limit: float, braking_time: timedelta, time_step: timedelta) -> JerkLimitedBraking
```

**Explanation:** Creates the braking whose jerk limit brings a continuous, jerk-limited braking
from the velocity limit to rest in exactly `braking_time`.

**Parameters:**
- `velocity_limit`: `float` — Velocity the degree of freedom brakes from.
- `braking_time`: `timedelta` — Duration of the continuous braking.
- `time_step`: `timedelta` — Duration of a single step of the grid.

**Returns:** `JerkLimitedBraking` — Braking with the jerk limit of `braking_time`.

**Implementation Details:**
- Key calls: `cls`, `braking_time.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:531 (DegreeOfFreedomLimitProfiler._braking)`
- Test references: `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:94 (test_jerk_limit_from_braking_time_does_not_depend_on_the_time_step)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:120 (test_every_velocity_limit_needs_the_same_steps_for_one_braking_time)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:66 (test_shifted_velocity_profile_covers_exactly_the_remaining_distance)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:90 (test_shifted_velocity_profile_has_no_velocity_a_hair_above_rest)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:173 (test_fastest_braking_stays_within_the_acceleration_limit_of_its_braking)`

#### `JerkLimitedBraking.number_of_steps_for_braking_time`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L62-L78`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L62-L78) (17 LOC)

```python
@classmethod
def number_of_steps_for_braking_time(cls, *, braking_time: timedelta, time_step: timedelta) -> int
```

**Explanation:** Returns the number of steps a braking created by `from_braking_time`
needs.

The jerk limit scales with the velocity limit, so every degree of freedom needs
the same number of steps.

**Parameters:**
- `braking_time`: `timedelta` — Duration of the continuous braking.
- `time_step`: `timedelta` — Duration of a single step of the grid.

**Returns:** `int` — Number of steps the braking needs.

**Implementation Details:**
- Key calls: `cls._smallest_number_of_steps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller_config.py:169 (QPControllerConfig.number_of_braking_steps)`
- Test references: `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:116 (test_every_velocity_limit_needs_the_same_steps_for_one_braking_time)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:152 (test_braking_time_of_a_whole_number_of_steps_needs_exactly_those_steps)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:109 (test_explicit_prediction_horizon_too_short_for_the_braking_raises)`

#### `JerkLimitedBraking.limited_to_acceleration`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L80-L100`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L80-L100) (21 LOC)

```python
def limited_to_acceleration(self, *, acceleration_limit: float) -> JerkLimitedBraking
```

**Explanation:** Returns this braking with its jerk limit lowered, where needed, so that its
acceleration stays within `acceleration_limit`.

Starting and ending with zero acceleration, a jerk limit J changes the velocity
by at most 2 * velocity_limit, from one velocity limit to the other, with an
acceleration of at most sqrt(2 * velocity_limit * J). The acceleration of that
largest change, and so of every braking, stays within the limit.

**Parameters:**
- `acceleration_limit`: `float` — Largest acceleration magnitude allowed.

**Returns:** `JerkLimitedBraking` — Braking whose acceleration stays within `acceleration_limit`.

**Implementation Details:**
- Key calls: `replace`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/dof_limits.py:545 (DegreeOfFreedomLimitProfiler._braking)`
- Test references: `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:184 (test_acceleration_limit_lowers_a_jerk_limit_that_would_exceed_it)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:202 (test_acceleration_limit_keeps_a_jerk_limit_that_stays_within_it)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:173 (test_fastest_braking_stays_within_the_acceleration_limit_of_its_braking)`

#### `JerkLimitedBraking.number_of_steps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L103-L110`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L103-L110) (8 LOC)

```python
@property
def number_of_steps(self) -> int
```

**Explanation:** Smallest number of steps in which the braking reaches rest.

**Returns:** `int` — Returns `self._smallest_number_of_steps(velocity_in_jerk_steps=self.velocity_limit / (self.jerk_limit * self.time_step.total_seconds() ** 2))`.

**Implementation Details:**
- Key calls: `self._smallest_number_of_steps`, `self.time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 8)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:577 (DegreeOfFreedomLimitProfiler._raise_if_braking_exceeds_horizon)`, `giskardpy/src/giskardpy/qp/dof_limits.py:581 (DegreeOfFreedomLimitProfiler._raise_if_braking_exceeds_horizon)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:231 (test_braking_that_does_not_fit_the_horizon_raises)`, `test/giskardpy_test/test_qp/test_dof_limits.py:291 (_peak_acceleration_moving_to)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:50 (test_number_of_steps_is_the_fewest_that_remove_the_velocity)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:53 (test_number_of_steps_is_the_fewest_that_remove_the_velocity)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:82 (test_braking_that_exactly_fills_its_steps_needs_no_extra_step)` (+3 more)

#### `JerkLimitedBraking._smallest_number_of_steps`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L113-L129`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L113-L129) (17 LOC)

```python
@classmethod
def _smallest_number_of_steps(cls, *, velocity_in_jerk_steps: float) -> int
```

**Explanation:** Returns the smallest number of steps that removes the given velocity, expressed
in units of `jerk_limit * time_step**2`.

**Parameters:**
- `velocity_in_jerk_steps`: `float` — Velocity to remove, in units of ``jerk_limit * time_step**2``.

**Returns:** `int` — Smallest number of steps that removes the velocity.

**Implementation Details:**
- Key calls: `cls._removable_velocity_in_jerk_steps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/jerk_limited_braking.py:76 (JerkLimitedBraking.number_of_steps_for_braking_time)`, `giskardpy/src/giskardpy/qp/jerk_limited_braking.py:107 (JerkLimitedBraking.number_of_steps)`

#### `JerkLimitedBraking._removable_velocity_in_jerk_steps`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/jerk_limited_braking.py:L132-L143`](../../../../../../giskardpy/src/giskardpy/qp/jerk_limited_braking.py#L132-L143) (12 LOC)

```python
@staticmethod
def _removable_velocity_in_jerk_steps(*, number_of_steps: int) -> int
```

**Explanation:** Returns the largest velocity that `number_of_steps` steps remove, in units of
`jerk_limit * time_step**2`.

The acceleration ramps up and back down by one jerk step per time step, which
removes ⌈m/2⌉·⌈(m+1)/2⌉ units in m steps.

**Parameters:**
- `number_of_steps`: `int` — Number of steps the braking may take.

**Returns:** `int` — Largest removable velocity, in units of `jerk_limit * time_step**2`.

**Implementation Details:**
- Key calls: `math.ceil`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/qp/jerk_limited_braking.py:125 (JerkLimitedBraking._smallest_number_of_steps)`
- Test references: `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:27 (test_removable_velocity_is_a_triangular_acceleration_ramp)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:49 (test_number_of_steps_is_the_fewest_that_remove_the_velocity)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:52 (test_number_of_steps_is_the_fewest_that_remove_the_velocity)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:74 (test_braking_that_exactly_fills_its_steps_needs_no_extra_step)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:144 (test_braking_time_of_a_whole_number_of_steps_needs_exactly_those_steps)`
