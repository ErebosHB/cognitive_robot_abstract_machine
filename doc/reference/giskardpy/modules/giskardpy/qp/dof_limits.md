[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.dof_limits`

- **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py) (783 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 6 classes, 0 top-level functions, 27 total functions/methods (27 active, 0 test-only, 0 unreferenced)

## Overview

Computes per-DOF decision-variable box bounds, horizon-ramped quadratic weights, and symbolic MPC velocity/jerk limit profiles (`VelocityBoundProfiles`, `BoundDirection`, `DirectLimits`, `DegreeOfFreedomLimitProfiler`, `DecisionVariableSlot`, `DegreeOfFreedomDecisionVariables`). Pairs exact HiGHS-solved `BrakingProfile` shifts against joint position limits with `SlowdownProfile` projections to detect unavoidable limit violations and selectively relax jerk limits on the initial `max_derivative - position` steps so the QP remains feasible.

> **Module docstring:** Per-degree-of-freedom decision-variable limits, weights, and the MPC-based velocity
profiles that keep each degree of freedom within its position limits across the
prediction horizon.

## Contents

- **Classes:** [`VelocityBoundProfiles`](#class-velocityboundprofiles) (2 methods), [`BoundDirection`](#class-bounddirection) (1 methods), [`DirectLimits`](#class-directlimits) (2 methods), [`DegreeOfFreedomLimitProfiler`](#class-degreeoffreedomlimitprofiler) (13 methods), [`DecisionVariableSlot`](#class-decisionvariableslot) (1 methods), [`DegreeOfFreedomDecisionVariables`](#class-degreeoffreedomdecisionvariables) (8 methods)

## Classes

### Class `VelocityBoundProfiles`

**Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L37-L101`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L37-L101) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Per-step velocity bounds of a degree of freedom across the prediction horizon,
together with the goal velocity profile and the flag marking when the first step is
already at rest against a position limit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_bound` | `sm.Vector` | *(required)* | Lower velocity bound at each step of the prediction horizon. |
| `upper_bound` | `sm.Vector` | *(required)* | Upper velocity bound at each step of the prediction horizon. |
| `goal_profile` | `sm.Vector` | *(required)* | Goal velocity profile derived from the lower and upper bounds. |
| `skip_first` | `sm.Scalar` | *(required)* | Flag marking that the first step is already at rest against a position limit. |

#### `VelocityBoundProfiles.unconstrained`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L65-L83`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L65-L83) (19 LOC)

```python
@classmethod
def unconstrained(cls, *, velocity_limit: float, prediction_horizon: int) -> VelocityBoundProfiles
```

**Explanation:** Creates flat bounds at the velocity limit for a degree of freedom without
position limits.

**Parameters:**
- `velocity_limit`: `float` — Velocity limit applied at every horizon step.
- `prediction_horizon`: `int` — Number of steps in the prediction horizon.

**Returns:** `VelocityBoundProfiles` — Bounds at plus and minus the velocity limit, with a goal profile at rest.

**Implementation Details:**
- Key calls: `cls`, `sm.Vector.zeros`, `sm.Scalar.const_false`, `sm.Vector.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:247 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:335 (test_unconstrained_velocity_bounds_are_flat)`, `test/giskardpy_test/test_qp/test_dof_limits.py:390 (test_detect_velocity_bound_violation)`

#### `VelocityBoundProfiles.is_violated_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L85-L101`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L85-L101) (17 LOC)

```python
def is_violated_by(self, *, velocity_profile: sm.Vector, epsilon: float) -> sm.Scalar
```

**Explanation:** Returns whether a velocity profile leaves these bounds or fails to come to rest
by the end of the horizon.

**Parameters:**
- `velocity_profile`: `sm.Vector` — Velocity at each step of the prediction horizon.
- `epsilon`: `float` — Tolerance below which a violation is ignored.

**Returns:** `sm.Scalar` — Symbolic flag that is true when the velocity profile violates the bounds.

**Implementation Details:**
- Key calls: `sm.logic_or`, `sm.abs`, `sm.logic_any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:372 (DegreeOfFreedomLimitProfiler.compute_horizon_bounds)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:397 (test_detect_velocity_bound_violation)`, `test/giskardpy_test/test_qp/test_dof_limits.py:402 (test_detect_velocity_bound_violation)`, `test/giskardpy_test/test_qp/test_dof_limits.py:407 (test_detect_velocity_bound_violation)`

### Class `BoundDirection`

**Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L104-L125`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L104-L125) | **Bases:** `enum.Enum` | **Class references:** 3 prod, 3 test

Selects whether a velocity bound brakes the degree of freedom against its lower or
upper position limit.

#### `BoundDirection.sign`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L121-L125`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L121-L125) (5 LOC)

```python
@property
def sign(self) -> int
```

**Explanation:** Returns the sign that mirrors the upper-bound computation onto the lower bound.

**Returns:** `int` — Returns `self.value`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:314 (DegreeOfFreedomLimitProfiler._directional_velocity_bound)`

### Class `DirectLimits`

**Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L129-L187`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L129-L187) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 5 test

Represents weights and limits of decision variables in a QP.

All fields must have the same length.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lower_bounds` | `sm.Vector` | *(required)* | Lower box limit of each decision variable. |
| `upper_bounds` | `sm.Vector` | *(required)* | Upper box limit of each decision variable. |
| `quadratic_weights` | `sm.Vector` | *(required)* | Quadratic objective weight of each decision variable. |
| `linear_weights` | `sm.Vector` | *(required)* | Linear objective weight of each decision variable. |
| `names` | `list[str]` | *(required)* | Human readable name of each decision variable, used for debugging. |

#### `DirectLimits.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L161-L174`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L161-L174) (14 LOC)

```python
def __post_init__(self)
```

**Explanation:** Ensures all bound, weight, and name fields describe the same number of decision
variables.

**Implementation Details:**
- Key calls: `len`, `set`, `lengths.values`, `MismatchedLimitLengthsError`
- Raises: `MismatchedLimitLengthsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DirectLimits.empty`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L177-L187`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L177-L187) (11 LOC)

```python
@classmethod
def empty(cls) -> DirectLimits
```

**Explanation:** Creates a DirectLimits without any decision variables.

**Returns:** `DirectLimits` — Returns `cls(lower_bounds=sm.Vector([]), upper_bounds=sm.Vector([]), quadratic_weights=sm.Vector([]), linear_weights=sm.Vector([]), names=[])`.

**Implementation Details:**
- Key calls: `cls`, `sm.Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:664 (SystemDynamicsStrategy.create_slack_variables)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:65 (test_direct_limits_empty)`

### Class `DegreeOfFreedomLimitProfiler`

**Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L191-L586`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L191-L586) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 10 test

Computes the per-degree-of-freedom velocity, acceleration, and jerk bounds across
the prediction horizon, including the MPC-based position-aware slowdown profiles.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `qp_controller_config` | `QPControllerConfig` | *(required)* | Controller configuration providing horizon length, time step, and solver. |

#### `DegreeOfFreedomLimitProfiler.time_step`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L203-L207`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L203-L207) (5 LOC)

```python
@property
def time_step(self) -> timedelta
```

**Explanation:** Duration of a single step of the prediction horizon.

**Returns:** `timedelta` — Returns `self.qp_controller_config.control_time_step`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 5, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:243 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`, `giskardpy/src/giskardpy/qp/dof_limits.py:315 (DegreeOfFreedomLimitProfiler._directional_velocity_bound)`, `giskardpy/src/giskardpy/qp/dof_limits.py:413 (DegreeOfFreedomLimitProfiler._project_velocity_profiles)`, `giskardpy/src/giskardpy/qp/dof_limits.py:422 (DegreeOfFreedomLimitProfiler._project_velocity_profiles)`, `giskardpy/src/giskardpy/qp/dof_limits.py:473 (DegreeOfFreedomLimitProfiler._assemble_degree_of_freedom_limits)`, `giskardpy/src/giskardpy/qp/dof_limits.py:529 (DegreeOfFreedomLimitProfiler._braking)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:78 (_directional_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:441 (test_final_braking_step_uses_exactly_the_jerk_limit)`, `test/giskardpy_test/test_qp/test_jerk_limited_braking.py:190 (test_acceleration_limit_lowers_a_jerk_limit_that_would_exceed_it)`, `test/giskardpy_test/test_qp/test_position_limits.py:493 (JointMotionRecording.peak_jerk)`

#### `DegreeOfFreedomLimitProfiler.prediction_horizon`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L210-L214`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L210-L214) (5 LOC)

```python
@property
def prediction_horizon(self) -> int
```

**Explanation:** Number of steps in the prediction horizon.

**Returns:** `int` — Returns `self.qp_controller_config.prediction_horizon`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 25, tests: 9)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:249 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`, `giskardpy/src/giskardpy/qp/dof_limits.py:264 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`, `giskardpy/src/giskardpy/qp/dof_limits.py:414 (DegreeOfFreedomLimitProfiler._project_velocity_profiles)`, `giskardpy/src/giskardpy/qp/dof_limits.py:423 (DegreeOfFreedomLimitProfiler._project_velocity_profiles)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:90 (_directional_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:480 (test_degree_of_freedom_with_jerk_limit_has_no_jerk_cost_by_default)`, `test/giskardpy_test/test_qp/test_position_limits.py:518 (_config_covering_braking)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:58 (test_derived_prediction_horizon_covers_braking_and_resting_steps)`, `test/giskardpy_test/test_qp/test_qp_controller_config.py:72 (test_default_configuration_keeps_the_former_default_horizon)` (+4 more)

#### `DegreeOfFreedomLimitProfiler.number_of_jerk_relaxed_steps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L217-L226`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L217-L226) (10 LOC)

```python
@property
def number_of_jerk_relaxed_steps(self) -> int
```

**Explanation:** Number of initial horizon steps whose jerk limit may be relaxed to keep the
position goal reachable.

One step is needed to bring each derivative from velocity up to
`QPControllerConfig.max_derivative` to zero: three when it is jerk, two
when it is acceleration.

**Returns:** `int` — Returns `self.qp_controller_config.max_derivative - Derivatives.position`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:448 (DegreeOfFreedomLimitProfiler._relax_jerk_on_initial_steps)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:176 (test_jerk_relaxed_steps_follow_the_highest_optimized_derivative)`

#### `DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L228-L289`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L228-L289) (62 LOC)

```python
def _compute_position_constrained_velocity_bounds(self, *, degree_of_freedom_symbols: DerivativeMap[FloatVariable], limits: DegreeOfFreedomLimits[float]) -> VelocityBoundProfiles
```

**Explanation:** Computes per-step symbolic lower and upper velocity bounds over the prediction horizon for one DOF given its symbolic state (`degree_of_freedom_symbols`) and resolved `limits`. When the DOF has no position limits (`lower_limits.position is None`), it immediately returns flat symmetric bounds via `VelocityBoundProfiles.unconstrained()`. Otherwise, it clamps `velocity_limit` to at most half the total position range per `time_step`, builds the exact `BrakingProfile.fastest()`, computes directional braking bounds against both lower and upper position limits via `_directional_velocity_bound()`, derives `goal_profile = max(lb, 0) + min(ub, 0)`, and sets `skip_first` when step 0 is already pressed against a position limit.

**Contract (Docstring):** Computes per-step velocity bounds that keep the degree of freedom within its
position limits, slowing it down early enough to stop before a limit is reached.

**Parameters:**
- `degree_of_freedom_symbols`: `DerivativeMap[FloatVariable]` — Symbolic current state of the degree of freedom.
- `limits`: `DegreeOfFreedomLimits[float]` — Resolved limits of the degree of freedom.

**Returns:** `VelocityBoundProfiles` — Velocity bounds across the prediction horizon.

**Implementation Details:**
- Key calls: `VelocityBoundProfiles`, `sm.logic_or`, `sm.max`, `sm.min`, `self._directional_velocity_bound`, `BrakingProfile.fastest`, `JerkLimitedBraking`, `min`, `time_step.total_seconds`, `VelocityBoundProfiles.unconstrained`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:356 (DegreeOfFreedomLimitProfiler.compute_horizon_bounds)`

#### `DegreeOfFreedomLimitProfiler._directional_velocity_bound`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L291-L334`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L291-L334) (44 LOC)

```python
def _directional_velocity_bound(self, *, braking_profile: BrakingProfile, position_error: sm.Scalar, jerk_limit: float, velocity_limit: float, direction: BoundDirection) -> sm.Vector
```

**Explanation:** Computes the symbolic horizon velocity bound that stops a DOF before reaching either its lower (`BoundDirection.LOWER`, sign `-1`) or upper (`BoundDirection.UPPER`, sign `+1`) position limit. Shifts the nominal `braking_profile` by `sign * position_error` and reflects it by `sign`, then handles the already-violated case (`sign * position_error < 0`) by overriding step 0 with a recovery velocity `position_error / time_step` clamped both to one jerk step (`jerk_limit * time_step^2`) and to `[-velocity_limit, velocity_limit]`.

**Contract (Docstring):** Computes the velocity bound that brakes the degree of freedom against one
position limit, shifting the nominal braking profile by the remaining distance
to that limit and capping the first step to a single jerk-limited change.

**Parameters:**
- `braking_profile`: `BrakingProfile` — Fastest braking from the velocity limit to rest.
- `position_error`: `sm.Scalar` — Remaining distance to the position limit being braked against.
- `jerk_limit`: `float` — Jerk limit used to cap the first step change.
- `velocity_limit`: `float` — Velocity limit clamping the first step change.
- `direction`: `BoundDirection` — Whether the bound brakes against the lower or upper position limit.

**Returns:** `sm.Vector` — Velocity bound at each step of the prediction horizon.

**Implementation Details:**
- Key calls: `sm.if_less`, `copy`, `sm.limit`, `min`, `max`, `braking_profile.shifted_by`, `self.time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:266 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`, `giskardpy/src/giskardpy/qp/dof_limits.py:273 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:92 (_directional_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:99 (_directional_bounds_at)`

#### `DegreeOfFreedomLimitProfiler.compute_horizon_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L336-L385`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L336-L385) (50 LOC)

```python
def compute_horizon_bounds(self, *, degree_of_freedom_symbols: DerivativeMap[FloatVariable], limits: DegreeOfFreedomLimits[float], epsilon: float=1e-05) -> DegreeOfFreedomLimits[sm.Vector]
```

**Explanation:** Orchestrates computation of the full horizon velocity and jerk box bounds for a single DOF. Calls `_compute_position_constrained_velocity_bounds()` to obtain position-aware velocity profiles, initializes a flat `jerk_profile` at `limits.upper.jerk`, projects both jerk-limited and unconstrained-jerk slowdown trajectories via `_project_velocity_profiles()`, checks whether the jerk-limited slowdown violates the velocity bounds or fails to reach rest within `epsilon` (`is_violated_by`), relaxes jerk on the initial steps via `_relax_jerk_on_initial_steps()`, and packages the scaled bounds via `_assemble_degree_of_freedom_limits()`.

**Contract (Docstring):** Computes the velocity and jerk bounds for one degree of freedom across the whole
prediction horizon, relaxing the jerk limit on the first steps when the position
goal would otherwise be unreachable.

**Parameters:**
- `degree_of_freedom_symbols`: `DerivativeMap[FloatVariable]` — Symbolic current state of the degree of freedom.
- `limits`: `DegreeOfFreedomLimits[float]` — Resolved limits of the degree of freedom.
- `epsilon`: `float` = `1e-05` — Tolerance below which a velocity bound violation is ignored.

**Returns:** `DegreeOfFreedomLimits[sm.Vector]` — Velocity and jerk bounds at each step of the prediction horizon.

**Implementation Details:**
- Key calls: `self._assemble_degree_of_freedom_limits`, `self._relax_jerk_on_initial_steps`, `velocity_bounds.is_violated_by`, `self._project_velocity_profiles`, `sm.Vector.ones`, `self._compute_position_constrained_velocity_bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:561 (DegreeOfFreedomLimitProfiler.compute)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:127 (_horizon_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:416 (test_compute_horizon_bounds_flat_at_center)`

#### `DegreeOfFreedomLimitProfiler._project_velocity_profiles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L387-L426`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L387-L426) (40 LOC)

```python
def _project_velocity_profiles(self, *, degree_of_freedom_symbols: DerivativeMap[FloatVariable], goal_profile: sm.Vector, jerk_limit: float, skip_first: sm.Scalar) -> tuple[sm.Vector, sm.Vector]
```

**Explanation:** Runs `SlowdownProfile.immediate()` twice from the DOF's symbolic `current_velocity` and `current_acceleration` toward `goal_profile` over `prediction_horizon`. The first call applies the real `jerk_limit` to obtain the reachable `projected_velocity_profile`, while the second sets `jerk_limit=np.inf` to compute `projected_jerk_profile_violated`—the minimum jerk magnitudes needed if normal braking cannot stay inside the position-constrained velocity envelope.

**Contract (Docstring):** Projects the slow-down-as-fast-as-possible velocity profile under the real jerk
limit and the jerk profile that would be required without a jerk limit.

**Parameters:**
- `degree_of_freedom_symbols`: `DerivativeMap[FloatVariable]` — Symbolic current state of the degree of freedom.
- `goal_profile`: `sm.Vector` — Goal velocity profile the projection drives towards.
- `jerk_limit`: `float` — Jerk limit applied while projecting the velocity profile.
- `skip_first`: `sm.Scalar` — Flag marking that the first step is already at rest against a limit.

**Returns:** `tuple[sm.Vector, sm.Vector]` — The projected velocity profile and the jerk profile required without a jerk limit.

**Implementation Details:**
- Key calls: `SlowdownProfile.immediate`, `Scalar`, `self.time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:365 (DegreeOfFreedomLimitProfiler.compute_horizon_bounds)`

#### `DegreeOfFreedomLimitProfiler._relax_jerk_on_initial_steps`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L428-L455`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L428-L455) (28 LOC)

```python
def _relax_jerk_on_initial_steps(self, *, jerk_profile: sm.Vector, projected_jerk_profile_violated: sm.Vector, needs_relaxed_jerk_limits: sm.Scalar, jerk_limit: float) -> None
```

**Explanation:** Mutates the first `number_of_jerk_relaxed_steps` (`max_derivative - Derivatives.position`, i.e., 3 for jerk control) entries of `jerk_profile` in place. Wraps each initial step in a symbolic `sm.if_else` gated by `needs_relaxed_jerk_limits`, raising the step's jerk bound to `max(jerk_limit, |projected_jerk_profile_violated[step]|)` only when the unrelaxed slowdown would violate velocity or terminal-rest bounds, preventing QP infeasibility when a robot starts moving rapidly near a joint limit.

**Contract (Docstring):** Raises the jerk limit on the first horizon steps to the magnitude required to
reach the position goal, but only when normal braking would otherwise be
insufficient.

**Parameters:**
- `jerk_profile`: `sm.Vector` — Per-step jerk profile that is modified in place.
- `projected_jerk_profile_violated`: `sm.Vector` — Jerk magnitudes required without a jerk limit.
- `needs_relaxed_jerk_limits`: `sm.Scalar` — Flag marking that the jerk limit must be relaxed.
- `jerk_limit`: `float` — Nominal jerk limit used when no relaxation is needed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `range`, `sm.if_else`, `sm.max`, `Scalar`, `sm.abs`, `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:375 (DegreeOfFreedomLimitProfiler.compute_horizon_bounds)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:368 (test_relax_jerk_on_initial_steps_relaxes_only_when_needed)`, `test/giskardpy_test/test_qp/test_dof_limits.py:379 (test_relax_jerk_on_initial_steps_relaxes_only_when_needed)`

#### `DegreeOfFreedomLimitProfiler._assemble_degree_of_freedom_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L457-L481`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L457-L481) (25 LOC)

```python
def _assemble_degree_of_freedom_limits(self, *, velocity_lower_bound: sm.Vector, velocity_upper_bound: sm.Vector, jerk_profile: sm.Vector) -> DegreeOfFreedomLimits[sm.Vector]
```

**Explanation:** Combines the computed symbolic velocity bounds and relaxed `jerk_profile` into a `DegreeOfFreedomLimits[sm.Vector]` container. Guards against inverted velocity intervals by clamping `velocity_lower_bound = min(lb, ub)` and `velocity_upper_bound = max(lb, ub)` (note: after `velocity_lower_bound` is reassigned, `max(lb, ub)` still preserves `ub`), and scales symmetric jerk bounds by `time_step^2` to match the QP's `jerk * dt^2` decision-variable scaling.

**Contract (Docstring):** Combines the velocity and jerk profiles into the horizon limits, ensuring the
lower bound never exceeds the upper bound.

**Parameters:**
- `velocity_lower_bound`: `sm.Vector` — Per-step lower velocity bound.
- `velocity_upper_bound`: `sm.Vector` — Per-step upper velocity bound.
- `jerk_profile`: `sm.Vector` — Per-step jerk magnitude.

**Returns:** `DegreeOfFreedomLimits[sm.Vector]` — Velocity and jerk bounds at each step of the prediction horizon.

**Implementation Details:**
- Key calls: `DegreeOfFreedomLimits[sm.Vector]`, `DerivativeMap`, `sm.max`, `sm.min`, `self.time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:381 (DegreeOfFreedomLimitProfiler.compute_horizon_bounds)`

#### `DegreeOfFreedomLimitProfiler.resolve_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L483-L514`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L483-L514) (32 LOC)

```python
def resolve_limits(self, *, degree_of_freedom: DegreeOfFreedom) -> DegreeOfFreedomLimits[float]
```

**Explanation:** Extracts and normalizes the scalar limits of a `DegreeOfFreedom` into a symmetric `DegreeOfFreedomLimits[float]` bundle consumed by horizon profiling and weight normalization. Defaults missing upper acceleration limits to `np.inf`, reads lower/upper position limits only when `degree_of_freedom.has_position_limits()` holds, and resolves the effective upper jerk limit through `_braking()` (which incorporates both `braking_time` fallback and acceleration-limit capping).

**Contract (Docstring):** Returns the limits the horizon bounds of a degree of freedom are built from:
its position limits, and the upper velocity, acceleration, and jerk limits, with
an unbounded acceleration limit when none is declared and the jerk limit of its
`_braking`.

> **Note:** The horizon bounds are symmetric, so the lower velocity, acceleration,
    and jerk limits of the degree of freedom are not used.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — Degree of freedom whose limits are resolved.

**Returns:** `DegreeOfFreedomLimits[float]` — Limits the horizon bounds of the degree of freedom are built from.

**Implementation Details:**
- Key calls: `DegreeOfFreedomLimits`, `DerivativeMap`, `self._braking`, `degree_of_freedom.has_position_limits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:563 (DegreeOfFreedomLimitProfiler.compute)`, `giskardpy/src/giskardpy/qp/dof_limits.py:719 (DegreeOfFreedomDecisionVariables.init_weights)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:76 (_directional_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:121 (_horizon_bounds_at)`, `test/giskardpy_test/test_qp/test_dof_limits.py:143 (test_resolve_limits_with_position_limits)`, `test/giskardpy_test/test_qp/test_dof_limits.py:152 (test_resolve_limits_without_position_limits)`, `test/giskardpy_test/test_qp/test_dof_limits.py:189 (test_derived_jerk_limit_follows_the_braking_time_at_every_control_frequency)` (+5 more)

#### `DegreeOfFreedomLimitProfiler._braking`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L516-L545`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L516-L545) (30 LOC)

```python
def _braking(self, *, degree_of_freedom: DegreeOfFreedom) -> JerkLimitedBraking
```

**Explanation:** Constructs the `JerkLimitedBraking` model for a single `DegreeOfFreedom` from its `limits.upper.velocity` and controller `time_step`. Uses the DOF's declared `limits.upper.jerk` when present or derives it from `qp_controller_config.braking_time` via `JerkLimitedBraking.from_braking_time()`, then lowers the jerk limit via `limited_to_acceleration()` whenever an explicit `limits.upper.acceleration` is declared.

**Contract (Docstring):** Returns the braking of a degree of freedom from its velocity limit, with its
declared jerk limit or, without one, the jerk limit of the configured braking
time, lowered to keep a declared acceleration limit.

> **Warning:** Relaxing the jerk limit near a position limit can exceed the
    acceleration limit as well.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — Degree of freedom that brakes.

**Returns:** `JerkLimitedBraking` — Braking of the degree of freedom from its velocity limit to rest.

**Implementation Details:**
- Key calls: `braking.limited_to_acceleration`, `JerkLimitedBraking.from_braking_time`, `JerkLimitedBraking`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:512 (DegreeOfFreedomLimitProfiler.resolve_limits)`, `giskardpy/src/giskardpy/qp/dof_limits.py:576 (DegreeOfFreedomLimitProfiler._raise_if_braking_exceeds_horizon)`

#### `DegreeOfFreedomLimitProfiler.compute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L547-L564`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L547-L564) (18 LOC)

```python
def compute(self, *, degree_of_freedom: DegreeOfFreedom) -> DegreeOfFreedomLimits[sm.Vector]
```

**Explanation:** Computes the horizon bounds for a single degree of freedom, filling in missing
acceleration and jerk limits.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — Degree of freedom whose horizon bounds are computed.

**Returns:** `DegreeOfFreedomLimits[sm.Vector]` — Returns `self.compute_horizon_bounds(degree_of_freedom_symbols=degree_of_freedom.variables, limits=self.resolve_limits(degree_of_freedom=degree_of_freedom))`.

**Implementation Details:**
- Key calls: `self.compute_horizon_bounds`, `self.resolve_limits`, `self._raise_if_braking_exceeds_horizon`
- Raises: `DegreeOfFreedomBrakingExceedsHorizonError` (If the degree of freedom cannot brake from its velocity limit to rest within the prediction horizon.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:695 (DegreeOfFreedomDecisionVariables.free_variable_bounds)`

#### `DegreeOfFreedomLimitProfiler._raise_if_braking_exceeds_horizon`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L566-L586`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L566-L586) (21 LOC)

```python
def _raise_if_braking_exceeds_horizon(self, *, degree_of_freedom: DegreeOfFreedom) -> None
```

**Explanation:** Raises when the degree of freedom needs more steps to brake from its velocity
limit to rest than the prediction horizon leaves before its resting steps.

**Parameters:**
- `degree_of_freedom`: `DegreeOfFreedom` — Degree of freedom whose braking is checked.

**Returns:** `None`

**Implementation Details:**
- Key calls: `DegreeOfFreedomBrakingExceedsHorizonError`, `str`, `self._braking`
- Raises: `DegreeOfFreedomBrakingExceedsHorizonError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:560 (DegreeOfFreedomLimitProfiler.compute)`

### Class `DecisionVariableSlot`

**Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L590-L616`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L590-L616) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

One decision variable of the QP: a derivative of a degree of freedom at one step of
the prediction horizon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `derivative` | `Derivatives` | *(required)* | Derivative the decision variable holds. |
| `step` | `int` | *(required)* | Step of the prediction horizon the decision variable belongs to. |
| `degree_of_freedom` | `DegreeOfFreedom` | *(required)* | Degree of freedom the decision variable belongs to. |

#### `DecisionVariableSlot.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L611-L616`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L611-L616) (6 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Name of the decision variable in the QP.

**Returns:** `str` — Returns `f'{self.degree_of_freedom.name}_{short_label[self.derivative]}_k_{self.step}'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `DegreeOfFreedomDecisionVariables`

**Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L620-L783`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L620-L783) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 9 test

The velocity and jerk decision variables of the robot's degrees of freedom across
the prediction horizon, with their bounds and objective weights.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | *(required)* | Degrees of freedom contributing decision variables. |
| `qp_controller_config` | `QPControllerConfig` | *(required)* | Controller configuration providing horizon, derivatives, and weights. |
| `profiler` | `DegreeOfFreedomLimitProfiler` | `field(init=False)` | Profiler resolving the limits and horizon bounds of each degree of freedom. |

#### `DegreeOfFreedomDecisionVariables.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L641-L644`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L641-L644) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass initialization hook that instantiates `self.profiler` as a `DegreeOfFreedomLimitProfiler` bound to `self.qp_controller_config`. Ensures subsequent calls to `free_variable_bounds()`, `init_weights()`, and `direct_limits()` share a configured profiler.

**Implementation Details:**
- Mutates state: `self.profiler`
- Key calls: `DegreeOfFreedomLimitProfiler`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `DegreeOfFreedomDecisionVariables.direct_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L646-L660`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L646-L660) (15 LOC)

```python
def direct_limits(self) -> DirectLimits
```

**Explanation:** Returns the bounds, weights, and names of the decision variables.

**Returns:** `DirectLimits` — Bounds, weights, and names of every decision variable.

**Implementation Details:**
- Key calls: `DirectLimits`, `str`, `self.init_weights`, `self.free_variable_bounds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:170 (QPDataSymbolic._collect_degree_of_freedom_limits)`
- Test references: `test/giskardpy_test/test_qp/test_dof_limits.py:225 (test_braking_that_does_not_fit_the_horizon_raises)`, `test/giskardpy_test/test_qp/test_dof_limits.py:474 (test_degree_of_freedom_with_jerk_limit_has_no_jerk_cost_by_default)`, `test/giskardpy_test/test_qp/test_dof_limits.py:502 (_first_jerk_weight)`, `test/giskardpy_test/test_qp/test_position_limits.py:217 (_compute_limits)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:96 (test_DofLimits)` (+1 more)

#### `DegreeOfFreedomDecisionVariables.number_of_steps`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L662-L672`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L662-L672) (11 LOC)

```python
def number_of_steps(self, *, derivative: Derivatives) -> int
```

**Explanation:** Returns the number of prediction horizon steps that have a decision variable for
`derivative`.

**Parameters:**
- `derivative`: `Derivatives` — Derivative whose decision variables are counted.

**Returns:** `int` — Number of steps with a decision variable for `derivative`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:684 (DegreeOfFreedomDecisionVariables.slots)`

#### `DegreeOfFreedomDecisionVariables.slots`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L675-L686`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L675-L686) (12 LOC)

```python
@property
def slots(self) -> list[DecisionVariableSlot]
```

**Explanation:** Every decision variable, in the order shared by bounds, weights, and names.

**Returns:** `list[DecisionVariableSlot]` — Returns `[DecisionVariableSlot(derivative=derivative, step=step, degree_of_freedom=degree_of_freedom) for derivative in (Derivatives.velocity, Derivatives.jerk) for step in range(self.numbe`.

**Implementation Details:**
- Key calls: `DecisionVariableSlot`, `range`, `self.number_of_steps`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:659 (DegreeOfFreedomDecisionVariables.direct_limits)`, `giskardpy/src/giskardpy/qp/dof_limits.py:702 (DegreeOfFreedomDecisionVariables.free_variable_bounds)`, `giskardpy/src/giskardpy/qp/dof_limits.py:727 (DegreeOfFreedomDecisionVariables.init_weights)`

#### `DegreeOfFreedomDecisionVariables.free_variable_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L688-L706`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L688-L706) (19 LOC)

```python
def free_variable_bounds(self) -> tuple[sm.Vector, sm.Vector]
```

**Explanation:** Computes the lower and upper box limits of every decision variable.

**Returns:** `tuple[sm.Vector, sm.Vector]` — Lower and upper bound of every decision variable.

**Implementation Details:**
- Key calls: `sm.Vector`, `lower_bounds.append`, `upper_bounds.append`, `self.profiler.compute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:652 (DegreeOfFreedomDecisionVariables.direct_limits)`

#### `DegreeOfFreedomDecisionVariables.init_weights`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L708-L742`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L708-L742) (35 LOC)

```python
def init_weights(self) -> tuple[sm.Vector, sm.Vector]
```

**Explanation:** Builds the symbolic quadratic and zero linear objective weight vectors for every velocity and jerk `DecisionVariableSlot` in `self.slots`. Resolves per-DOF decision-variable limits (`velocity` and `jerk * dt^2`) via `self.profiler.resolve_limits()`, looks up each DOF's base derivative weight from `qp_controller_config.get_degree_of_freedom_weight()`, and normalizes it with `normalize_degree_of_freedom_weight()` using `horizon_weight_scale(step=slot.step)` so early horizon steps carry lower cost than later steps.

**Contract (Docstring):** Computes the quadratic and linear objective weights of every decision variable.

The weights ramp up to their full value at the last step with a velocity
decision variable.

**Returns:** `tuple[sm.Vector, sm.Vector]` — Quadratic and linear objective weight of every decision variable.

**Implementation Details:**
- Key calls: `sm.Vector`, `sm.Vector.zeros`, `len`, `self.normalize_degree_of_freedom_weight`, `qp_controller_config.get_degree_of_freedom_weight`, `qp_controller_config.horizon_weight_scale`, `quadratic_weights.append`, `self._decision_variable_limits`, `self.profiler.resolve_limits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:653 (DegreeOfFreedomDecisionVariables.direct_limits)`

#### `DegreeOfFreedomDecisionVariables._decision_variable_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L744-L760`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L744-L760) (17 LOC)

```python
def _decision_variable_limits(self, *, upper_limits: DerivativeMap[float], time_step: timedelta) -> DerivativeMap[float]
```

**Explanation:** Returns the bound of each kind of decision variable of a degree of freedom.

Jerk decision variables hold jerk times the squared time step, so their bound is
the jerk limit scaled the same way.

**Parameters:**
- `upper_limits`: `DerivativeMap[float]` — Resolved upper limits of the degree of freedom.
- `time_step`: `timedelta` — Duration of a single horizon step.

**Returns:** `DerivativeMap[float]` — Bound of the velocity and of the jerk decision variables.

**Implementation Details:**
- Key calls: `DerivativeMap`, `time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:718 (DegreeOfFreedomDecisionVariables.init_weights)`

#### `DegreeOfFreedomDecisionVariables.normalize_degree_of_freedom_weight`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/dof_limits.py:L762-L783`](../../../../../../giskardpy/src/giskardpy/qp/dof_limits.py#L762-L783) (22 LOC)

```python
def normalize_degree_of_freedom_weight(self, *, variable_limit: float | None, base_weight: float | None, horizon_weight_scale: float) -> sm.Scalar
```

**Explanation:** Scales a free variable weight by its limit so derivatives become comparable, and
by its step's place in the horizon so later time steps are penalized more.

**Parameters:**
- `variable_limit`: `float | None` — Limit of the free variable used to normalize the weight.
- `base_weight`: `float | None` — Base objective weight before normalization and ramping, `None` if the free variable is not weighted.
- `horizon_weight_scale`: `float` — The fraction of the weight applied at the free variable's step, see `QPControllerConfig.horizon_weight_scale`.

**Returns:** `sm.Scalar` — Normalized and ramped weight, `0` if the free variable is not limited or not weighted.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:728 (DegreeOfFreedomDecisionVariables.init_weights)`
