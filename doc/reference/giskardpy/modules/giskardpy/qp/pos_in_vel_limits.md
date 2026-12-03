[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.pos_in_vel_limits`

- **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py) (457 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Computes position-aware velocity and jerk limit profiles across the prediction horizon via `BrakingProfile` and `SlowdownProfile`. `BrakingProfile.fastest()` solves a memoized exact dual-simplex HiGHS LP for the fastest braking curve and `shifted_by()` builds a symbolic piecewise-linear interpolation across distance-ordered braking tails; `SlowdownProfile.immediate()` symbolically projects an immediate slowdown trajectory using a closed-form reverse-Gauss peak-acceleration cap (`_acceleration_cap`) to determine whether jerk relaxation is required.

> **Module docstring:** Velocity profiles that keep a degree of freedom within its position limits across the
prediction horizon.

## Contents

- **Classes:** [`BrakingProfile`](#class-brakingprofile) (5 methods), [`SlowdownProfile`](#class-slowdownprofile) (5 methods)

## Classes

### Class `BrakingProfile`

**Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L32-L238`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L32-L238) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 12 test

Velocity of a degree of freedom at each step of the prediction horizon while it
brakes from a velocity to rest.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `velocity` | `npt.NDArray` | *(required)* | Velocity at each step of the prediction horizon. |
| `time_step` | `timedelta` | *(required)* | Duration of a single step of the prediction horizon. |

#### `BrakingProfile.fastest`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L49-L72`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L49-L72) (24 LOC)

```python
@classmethod
def fastest(cls, *, braking: JerkLimitedBraking, prediction_horizon: int) -> BrakingProfile
```

**Explanation:** Creates the profile that brakes from the velocity limit of `braking` to rest
as fast as its jerk limit allows, starting with zero acceleration.

The profile solves a linear program to a vertex, so its velocity levels are
exact rather than accurate only up to a solver tolerance.

> **Note:** The acceleration is not bounded separately; a braking limited by
    `JerkLimitedBraking.limited_to_acceleration` already keeps it.

**Parameters:**
- `braking`: `JerkLimitedBraking` — Braking whose velocity limit, jerk limit, and time step the profile follows.
- `prediction_horizon`: `int` — Number of steps in the prediction horizon.

**Returns:** `BrakingProfile` — Fastest braking profile from the velocity limit of `braking` to rest.

**Implementation Details:**
- Key calls: `cls`, `cls._solve_fastest_braking`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:258 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:84 (_directional_bounds_at)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:65 (test_shifted_velocity_profile_covers_exactly_the_remaining_distance)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:89 (test_shifted_velocity_profile_has_no_velocity_a_hair_above_rest)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:177 (test_fastest_braking_stays_within_the_acceleration_limit_of_its_braking)`

#### `BrakingProfile._solve_fastest_braking`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L76-L120`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L76-L120) (45 LOC)

```python
@classmethod
@memoize
def _solve_fastest_braking(cls, *, braking: JerkLimitedBraking, prediction_horizon: int) -> npt.NDArray
```

**Explanation:** Memoized classmethod that formulates and solves a linear program via `LinearProgramSolverHighs` to find the exact fastest discrete-time jerk-limited braking trajectory from `braking.velocity_limit` to rest over `prediction_horizon` steps. Sets box bounds `(velocity_limit, inf, jerk_limit)` with zero terminal velocity and acceleration at the final horizon step, links velocity/acceleration/jerk via `_derivative_link_model()` with initial condition `v_{-1} = velocity_limit`, and maximizes the sum of velocities (`linear_weights[:N] = -1`) so the dual-simplex solution lands on an exact vertex.

**Contract (Docstring):** Solves the linear program behind `fastest` and returns its solution: the
velocity, acceleration, and jerk at each step, one derivative after the other.

**Parameters:**
- `braking`: `JerkLimitedBraking` — Braking whose velocity limit, jerk limit, and time step the profile follows.
- `prediction_horizon`: `int` — Number of steps in the prediction horizon.

**Returns:** `npt.NDArray` — Velocity, acceleration, and jerk at each step, one derivative after the other.

**Implementation Details:**
- Key calls: `LinearProgramSolverHighs().solver_call_explicit_interface`, `LinearProgramSolverHighs`, `QPDataExplicit`, `np.zeros`, `sp.csc_matrix`, `np.array`, `cls._derivative_link_model`, `range`, `np.repeat`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:68 (BrakingProfile.fastest)`

#### `BrakingProfile._derivative_link_model`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L123-L154`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L123-L154) (32 LOC)

```python
@staticmethod
def _derivative_link_model(*, time_step: timedelta, prediction_horizon: int, number_of_derivatives: int) -> npt.NDArray
```

**Explanation:** Builds the dense `(N*(D-1), N*D)` discrete integration equality matrix coupling each derivative to the next higher derivative via `x_k - x_{k-1} - dt * xdot_k = 0` for `D = number_of_derivatives` and `N = prediction_horizon`. Places `+I` on the `x_k` diagonal, `-dt * I` on the shifted `xdot_k` block, and `-I` subdiagonal blocks for `k >= 1` within each derivative tier so row 0 of each tier leaves `x_{-1}` on the RHS.

**Contract (Docstring):** Returns the equality matrix that integrates each derivative into the one below
it, `x_k = x_(k-1) + time_step * xdot_k`, with `x_(-1)` the current state.

**Parameters:**
- `time_step`: `timedelta` — Duration of a single step of the prediction horizon.
- `prediction_horizon`: `int` — Number of steps in the prediction horizon.
- `number_of_derivatives`: `int` — Number of derivatives, starting at velocity.

**Returns:** `npt.NDArray` — Equality matrix linking each derivative to the one below it.

**Implementation Details:**
- Key calls: `Derivatives.range`, `np.eye`, `time_step.total_seconds`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:96 (BrakingProfile._solve_fastest_braking)`

#### `BrakingProfile.shifted_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L156-L214`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L156-L214) (59 LOC)

```python
def shifted_by(self, *, distance: Scalar, negligible_velocity: float=0.0001) -> Vector
```

**Explanation:** Constructs a symbolic horizon velocity profile that brakes to rest after traveling exactly `distance`, remaining valid inside CasADi graphs. Clears numerical leftovers below `negligible_velocity`, builds distance-ordered zero-padded tails of `self.velocity`, piecewise-linearly interpolates between adjacent tails across `distance`, zeroes tiny positive interpolation residuals below `negligible_velocity` (preventing near-degenerate interior-point bounds), and switches to a constant `velocity_profile[0]` vector when `distance` exceeds `full_profile_reach`.

**Contract (Docstring):** Returns the velocity profile that brakes to rest after covering exactly
`distance`, padded with rest, for any distance up to the one this whole
profile covers. A longer distance gets this whole profile and, further away, its
first velocity at every step. A velocity in it that lies between rest and
`negligible_velocity` is exactly rest.

**Parameters:**
- `distance`: `Scalar` — Remaining distance to cover before coming to rest.
- `negligible_velocity`: `float` = `0.0001` — See `zero_negligible_velocities`.

**Returns:** `Vector` — Velocity at each step of the prediction horizon.

**Implementation Details:**
- Key calls: `sm.if_less_eq`, `sm.Vector`, `np.full`, `sm.if_less`, `range`, `len`, `sm.min`, `sm.limit`, `reversed`, `sum` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:317 (DegreeOfFreedomLimitProfiler._directional_velocity_bound)`
- Test references: `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:26 (_shifted_velocities)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:77 (test_shifted_velocity_profile_covers_exactly_the_remaining_distance)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:107 (test_shifted_velocity_profile_has_no_velocity_a_hair_above_rest)`

#### `BrakingProfile.zero_negligible_velocities`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L217-L238`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L217-L238) (22 LOC)

```python
@staticmethod
def zero_negligible_velocities(*, velocity_profile: npt.NDArray, negligible_velocity=0.0001) -> npt.NDArray
```

**Explanation:** Returns a copy of a braking profile in which every velocity below
negligible_velocity is exactly zero.

A profile that brakes to a standstill ends at rest, while one computed
numerically ends at the solver's tolerance instead. Those leftovers become
velocity bounds that are a hair apart rather than identical, which no interior
point method can resolve.

**Parameters:**
- `velocity_profile`: `npt.NDArray` — Velocity values over the prediction horizon.
- `negligible_velocity` = `0.0001` — Velocity below which a velocity is considered to be at rest. Sits above the absolute tolerance of every solver the controller can be configured with, and far below the smallest velocity a braking profile genuinely contains.

**Returns:** `npt.NDArray` — Copy of `velocity_profile` with negligible velocities set to zero.

**Implementation Details:**
- Key calls: `copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:171 (BrakingProfile.shifted_by)`
- Test references: `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:98 (test_shifted_velocity_profile_has_no_velocity_a_hair_above_rest)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:119 (test_zero_negligible_velocities_clears_small_positive_velocities)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:127 (test_zero_negligible_velocities_keeps_velocities_at_the_threshold)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:135 (test_zero_negligible_velocities_clears_negative_velocities)`, `test/giskardpy_test/test_qp/test_pos_in_vel_limits.py:149 (test_zero_negligible_velocities_leaves_the_input_unchanged)`

### Class `SlowdownProfile`

**Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L245-L457`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L245-L457) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Velocity and jerk of a degree of freedom at each step of the prediction horizon
while it slows down towards a target velocity profile as soon as possible.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `velocity` | `Vector` | *(required)* | Velocity at each step of the prediction horizon. |
| `jerk` | `Vector` | *(required)* | Jerk at each step of the prediction horizon. |

#### `SlowdownProfile.immediate`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L262-L296`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L262-L296) (35 LOC)

```python
@classmethod
def immediate(cls, *, current_velocity: Scalar, current_acceleration: Scalar, target_velocity_profile: Vector, jerk_limit: Scalar, time_step: Scalar, prediction_horizon: int, skip_first: Scalar) -> SlowdownProfile
```

**Explanation:** Factory classmethod that delegates to the substitution-cached `_profiles()` helper to symbolically roll out the fastest jerk-limited velocity and jerk trajectories driving a DOF from `(current_velocity, current_acceleration)` toward `target_velocity_profile` over `prediction_horizon` steps, wrapping the returned vectors into a `SlowdownProfile` instance. Called twice per constrained DOF by `DegreeOfFreedomLimitProfiler._project_velocity_profiles` (once with the real jerk limit and once with `np.inf`).

**Contract (Docstring):** Creates the profile that slows down towards `target_velocity_profile` as soon
as the jerk limit and the remaining horizon allow.

**Parameters:**
- `current_velocity`: `Scalar` — Velocity at the start of the horizon.
- `current_acceleration`: `Scalar` — Acceleration at the start of the horizon.
- `target_velocity_profile`: `Vector` — Per-step target velocities the motion is driven towards.
- `jerk_limit`: `Scalar` — Maximum allowed change of acceleration per time step.
- `time_step`: `Scalar` — Duration of a single time step.
- `prediction_horizon`: `int` — Number of time steps in the profile.
- `skip_first`: `Scalar` — When truthy, the horizon cap is disabled for the first step.

**Returns:** `SlowdownProfile` — Profile slowing down towards `target_velocity_profile`.

**Implementation Details:**
- Key calls: `cls`, `cls._profiles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:408 (DegreeOfFreedomLimitProfiler._project_velocity_profiles)`, `giskardpy/src/giskardpy/qp/dof_limits.py:417 (DegreeOfFreedomLimitProfiler._project_velocity_profiles)`

#### `SlowdownProfile._profiles`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L300-L346`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L300-L346) (47 LOC)

```python
@staticmethod
@substitution_cache
def _profiles(*, current_velocity: Scalar, current_acceleration: Scalar, target_velocity_profile: Vector, jerk_limit: Scalar, time_step: Scalar, prediction_horizon: int, skip_first: Scalar) -> tuple[Vector, Vector]
```

**Explanation:** Substitution-cached symbolic rollout over `range(prediction_horizon)` that iteratively invokes `_next_velocity_and_acceleration()` with decreasing `remaining_prediction_horizon = N - i - 1` and step-0 `no_cap = skip_first & (i == 0)`. Collects the per-step velocity and acceleration vectors, computes backward-difference jerk `(a_k - a_{k-1}) / time_step` seeded with `current_acceleration` at step 0, and returns `(velocity_profile, jerk_profile)`.

**Contract (Docstring):** Computes the velocity and jerk profiles of `immediate`.

**Parameters:**
- `current_velocity`: `Scalar` — Velocity at the start of the horizon.
- `current_acceleration`: `Scalar` — Acceleration at the start of the horizon.
- `target_velocity_profile`: `Vector` — Per-step target velocities the motion is driven towards.
- `jerk_limit`: `Scalar` — Maximum allowed change of acceleration per time step.
- `time_step`: `Scalar` — Duration of a single time step.
- `prediction_horizon`: `int` — Number of time steps in the profile.
- `skip_first`: `Scalar` — When truthy, the horizon cap is disabled for the first step.

**Returns:** `tuple[Vector, Vector]` — Velocity and jerk at each step of the prediction horizon.

**Implementation Details:**
- Key calls: `Vector`, `copy`, `range`, `SlowdownProfile._next_velocity_and_acceleration`, `sm.logic_and`, `sm.Scalar`, `velocity_profile.append`, `acceleration_profile.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:287 (SlowdownProfile.immediate)`

#### `SlowdownProfile._next_velocity_and_acceleration`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L350-L414`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L350-L414) (65 LOC)

```python
@staticmethod
@substitution_cache
def _next_velocity_and_acceleration(*, current_velocity: Scalar, current_acceleration: Scalar, velocity_limit: Scalar, jerk_limit: Scalar, delta_time: Scalar, remaining_prediction_horizon: Scalar, no_cap: Scalar) -> tuple[Scalar, Scalar]
```

**Explanation:** Advances symbolic `(current_velocity, current_acceleration)` by one `delta_time` step toward `velocity_limit` while respecting both the per-step jerk envelope `current_acceleration +/- jerk_limit * delta_time` and the recoverable acceleration ceiling `min(_acceleration_cap(...), remaining_prediction_horizon * jerk_limit * delta_time)`. Computes the desired one-step acceleration `(velocity_limit - current_velocity) / delta_time`, applies the symmetric horizon cap unless `no_cap` is truthy, clamps to the jerk-reachable interval, and integrates `next_velocity = current_velocity + next_acceleration * delta_time`.

**Contract (Docstring):** Advance velocity and acceleration by one time step while respecting jerk and
horizon limits.

Picks the acceleration that drives the velocity towards `velocity_limit` as
fast as allowed, bounded both by the jerk-reachable acceleration and by the
acceleration still recoverable within the remaining horizon.

**Parameters:**
- `current_velocity`: `Scalar` — Velocity at the current time step.
- `current_acceleration`: `Scalar` — Acceleration at the current time step.
- `velocity_limit`: `Scalar` — Target velocity the step moves towards.
- `jerk_limit`: `Scalar` — Maximum allowed change of acceleration per time step.
- `delta_time`: `Scalar` — Duration of a single time step.
- `remaining_prediction_horizon`: `Scalar` — Number of time steps left in the horizon.
- `no_cap`: `Scalar` — When truthy, skips the horizon-based acceleration capping.

**Returns:** `tuple[Scalar, Scalar]` — The velocity and acceleration of the next time step.

**Implementation Details:**
- Key calls: `sm.limit`, `sm.if_else`, `sm.max`, `sm.min`, `SlowdownProfile._acceleration_cap`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:328 (SlowdownProfile._profiles)`

#### `SlowdownProfile._acceleration_cap`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L418-L443`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L418-L443) (26 LOC)

```python
@staticmethod
@substitution_cache
def _acceleration_cap(*, current_velocity: Scalar, jerk_limit: Scalar, delta_time: Scalar) -> Scalar
```

**Explanation:** Computes the symbolic peak acceleration of a discrete jerk-limited braking ramp that removes `|current_velocity|` down to zero in minimum steps. Converts velocity to an acceleration-sum budget `|v| / dt`, finds the integer number of full triangular ramp steps `n = floor(_reverse_gauss(|budget / (j_max * dt)|))`, distributes the remaining area evenly across `n + 1` steps, and returns the resulting peak acceleration magnitude `|n * jerk_step + leftover_per_step|`.

**Contract (Docstring):** Compute the largest acceleration that can be reached when braking to a stop
under the jerk limit.

Distributes the velocity that has to be removed across the jerk-limited
acceleration steps and returns the peak acceleration of that braking ramp.

**Parameters:**
- `current_velocity`: `Scalar` — Velocity that needs to be reduced to zero.
- `jerk_limit`: `Scalar` — Maximum allowed change of acceleration per time step.
- `delta_time`: `Scalar` — Duration of a single time step.

**Returns:** `Scalar` — The peak acceleration of the jerk-limited braking ramp.

**Implementation Details:**
- Key calls: `sm.abs`, `sm.gauss`, `sm.floor`, `SlowdownProfile._reverse_gauss`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:377 (SlowdownProfile._next_velocity_and_acceleration)`

#### `SlowdownProfile._reverse_gauss`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:L446-L457`](../../../../../../giskardpy/src/giskardpy/qp/pos_in_vel_limits.py#L446-L457) (12 LOC)

```python
@staticmethod
def _reverse_gauss(*, integral: Scalar) -> Scalar
```

**Explanation:** Invert the Gauss summation formula to recover the term count from a triangular
sum.

Solves `n * (n + 1) / 2 == integral` for `n`, returning the continuous (non-
floored) solution.

**Parameters:**
- `integral`: `Scalar` — Value of the triangular sum.

**Returns:** `Scalar` — The number of terms that produce the given sum.

**Implementation Details:**
- Key calls: `sm.sqrt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:436 (SlowdownProfile._acceleration_cap)`
