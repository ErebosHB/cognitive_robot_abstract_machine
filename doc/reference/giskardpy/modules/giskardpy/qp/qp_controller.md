[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.qp_controller`

- **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py) (334 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Implements `QPController`, Giskard's per-tick whole-body MPC optimizer invoked by `MotionControl`. At initialization it filters active DOFs referenced by `ConstraintCollection`, constructs `QPDataSymbolic`, compiles the solver-specific `QPDataFactory`, and attaches `QuadraticProgramDebugger`; on each `compute_command()` call it evaluates the compiled CasADi functions, filters zero-weight inactive constraints via `SubmatrixCache`, analytically stops unconstrained DOFs that can halt in one step without invoking the solver, solves the reduced QP, and maps first-step `jerk * dt^2` solutions back into world-state jerk commands.

> **Module docstring:** The QP controller, which turns the constraints of a motion into a QP and solves it once
every control cycle.

## Contents

- **Classes:** [`QPController`](#class-qpcontroller) (12 methods)

## Classes

### Class `QPController`

**Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L37-L334`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L37-L334) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 3 test

Wraps around QP Solver.

Builds the required matrices from constraints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `config` | `QPControllerConfig` | *(required)* |  |
| `degrees_of_freedom` | `InitVar[list[DegreeOfFreedom]]` | *(required)* |  |
| `active_degrees_of_freedom` | `list[DegreeOfFreedom]` | `field(init=False)` |  |
| `constraint_collection` | `ConstraintCollection` | *(required)* |  |
| `world_state_symbols` | `list[sm.FloatVariable]` | *(required)* |  |
| `life_cycle_variables` | `list[sm.FloatVariable]` | *(required)* |  |
| `float_variables` | `list[sm.FloatVariable]` | *(required)* |  |
| `qp_data_factory` | `QPDataFactory` | `field(init=False)` | Evaluates the compiled QP for the current world state, in the problem format the solver expects. |
| `qp_solver` | `QPSolver` | `field(init=False)` | Solves the QP once every control cycle. |
| `debugger` | `QuadraticProgramDebugger` | `field(init=False)` | Labels the rows and columns of the QP with the names of its constraints and degrees of freedom, for debugging. |
| `active_world_state_indices` | `NDArray[np.intp]` | `field(init=False)` | Positions in `world_state_symbols` of the variables the constraints depend on. |
| `submatrix_cache` | `SubmatrixCache` | `field(default_factory=SubmatrixCache, init=False)` | Remembers the constraint matrices filtered in earlier control cycles, whose sparsity pattern the compiled QP keeps from one cycle to the next. |

#### `QPController.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L80-L114`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L80-L114) (35 LOC)

```python
def __post_init__(self, degrees_of_freedom: list[DegreeOfFreedom]) -> None
```

**Explanation:** Instantiates the configured `QPSolver`, logs controller parameters when `config.verbose` is enabled, and filters `degrees_of_freedom` down to those referenced by `constraint_collection` via `_set_active_degrees_of_freedom()` (raising `EmptyProblemException` if none remain). Assembles `QPDataSymbolic`, looks up the solver's matching `QPDataFactory` via `QPDataFactory.get_factory_from_qp_data_type()`, compiles its CasADi expressions against `(world_state_symbols, life_cycle_variables, float_variables)`, and initializes `QuadraticProgramDebugger`.

**Parameters:**
- `degrees_of_freedom`: `list[DegreeOfFreedom]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.debugger`, `self.qp_data_factory`, `self.qp_solver`
- Key calls: `QuadraticProgramDebugger`, `self.qp_data_factory.compile`, `qp_data_factory_class`, `QPDataFactory.get_factory_from_qp_data_type`, `self.qp_solver.qp_data_type`, `QPDataSymbolic`, `self.has_not_free_variables`, `EmptyProblemException`, `self._set_active_degrees_of_freedom`, `logger.info` (+2 more)
- Raises: `EmptyProblemException` (If the constraints do not depend on any of the given degrees of freedom.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPController._set_active_degrees_of_freedom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L116-L146`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L116-L146) (31 LOC)

```python
def _set_active_degrees_of_freedom(self, *, degrees_of_freedom: list[DegreeOfFreedom]) -> None
```

**Explanation:** Intersects the free variable names used across `constraint_collection` with each candidate DOF's `(position, velocity, acceleration, jerk)` symbol names to populate `self.active_degrees_of_freedom`. Simultaneously computes the sorted integer index array `self.active_world_state_indices` locating those active DOF variables inside `self.world_state_symbols` for scattering solved commands back into the full world state vector.

**Contract (Docstring):** Sets `active_degrees_of_freedom` and `active_world_state_indices` to
the degrees of freedom and world state variables the constraints depend on.

**Parameters:**
- `degrees_of_freedom`: `list[DegreeOfFreedom]` — The degrees of freedom the QP may move.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.active_degrees_of_freedom`, `self.active_world_state_indices`
- Key calls: `np.array`, `enumerate`, `self.active_degrees_of_freedom.append`, `set`, `self.constraint_collection.get_all_float_variable_names`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:94 (QPController.__post_init__)`

#### `QPController.has_not_free_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L148-L149`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L148-L149) (2 LOC)

```python
def has_not_free_variables(self) -> bool
```

**Explanation:** Returns `True` when `self.active_degrees_of_freedom` is empty, indicating that no constraint depends on any controllable DOF. Checked in `__post_init__` to fail fast with `EmptyProblemException` before attempting symbolic QP assembly.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:95 (QPController.__post_init__)`

#### `QPController.compute_command`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L151-L180`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L151-L180) (30 LOC)

```python
def compute_command(self, *, world_state: np.ndarray, life_cycle_state: np.ndarray, float_variables: np.ndarray) -> np.ndarray
```

**Explanation:** Executes one complete control-loop QP solve given the current `world_state`, `life_cycle_state`, and `float_variables` NumPy arrays. Evaluates the compiled `qp_data_factory`, removes zero-weight inactive constraints via `apply_filters(submatrix_cache=self.submatrix_cache)`, identifies unconstrained DOFs that can halt immediately via `_unconstrained_degrees_of_freedom_able_to_stop()`, solves either the full filtered problem (`_solve`) or the reduced problem (`_solve_without_stopped`), and extracts the full-world jerk command array via `extract_control_commands()`.

**Contract (Docstring):** Uses substitutions for each symbol to compute the next commands for each joint.

**Parameters:**
- `world_state`: `np.ndarray`
- `life_cycle_state`: `np.ndarray`
- `float_variables`: `np.ndarray`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `self.extract_control_commands`, `self._solve_without_stopped`, `stopped.any`, `self._solve`, `self._unconstrained_degrees_of_freedom_able_to_stop`, `qp_data_raw.apply_filters`, `self.qp_data_factory.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_control.py:115 (MotionControl.after_tick)`

#### `QPController._solve_without_stopped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L182-L210`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L182-L210) (29 LOC)

```python
def _solve_without_stopped(self, *, qp_data: QPDataExplicit, stopped: NDArray[np.bool_]) -> NDArray[np.float64]
```

**Explanation:** Eliminates all velocity and jerk variables belonging to `stopped` DOFs from an explicit QP before invoking `_solve()`, preventing interior-point tolerance creep on idle joints. Tiles the per-DOF `stopped` mask across all horizon steps, seeds `solution` with analytical one-step stopping values from `_stopping_solution()`, solves the reduced problem returned by `qp_data.without_variables(...)` if any variables remain, and merges the solved entries back into `solution[~removed_variables]`.

**Parameters:**
- `qp_data`: `QPDataExplicit` — The problem of this control cycle.
- `stopped`: `NDArray[np.bool_]` — Which degrees of freedom are stopped instead of solved for, one flag per active degree of freedom.

**Returns:** `NDArray[np.float64]` — The value of every variable of `qp_data`: the solution of the problem without the stopped degrees of freedom, and for those the values that bring them to rest.

**Implementation Details:**
- Key calls: `removed_variables.all`, `self._solve`, `qp_data.without_variables`, `self._stopping_solution`, `np.zeros`, `np.tile`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:177 (QPController.compute_command)`

#### `QPController._solve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L212-L223`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L212-L223) (12 LOC)

```python
def _solve(self, *, qp_data: QPData) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `qp_data`: `QPData` — The problem to solve.

**Returns:** `np.ndarray` — The value of every variable of `qp_data`.

**Implementation Details:**
- Key calls: `self.qp_solver.solver_call`, `self.report_unsolvable_problem`
- Raises: `InfeasibleException` (If the problem has no solution.); `SolverReturnedFailureError` (If the solver gave up on the problem.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:174 (QPController.compute_command)`, `giskardpy/src/giskardpy/qp/qp_controller.py:204 (QPController._solve_without_stopped)`

#### `QPController._number_of_velocity_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L226-L233`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L226-L233) (8 LOC)

```python
@property
def _number_of_velocity_variables(self) -> int
```

**Explanation:** Read-only property returning `len(self.active_degrees_of_freedom) * (self.config.prediction_horizon - 2)`.

**Returns:** `int` — How many velocity variables the degrees of freedom have over the prediction horizon.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:251 (QPController._stopping_solution)`, `giskardpy/src/giskardpy/qp/qp_controller.py:280 (QPController._unconstrained_degrees_of_freedom_able_to_stop)`

#### `QPController._number_of_degree_of_freedom_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L236-L241`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L236-L241) (6 LOC)

```python
@property
def _number_of_degree_of_freedom_variables(self) -> int
```

**Explanation:** Read-only property returning `self.qp_data_factory.qp_data.number_non_slack_variables`.

**Returns:** `int` — How many velocity and jerk variables the degrees of freedom have over the prediction horizon.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:194 (QPController._solve_without_stopped)`, `giskardpy/src/giskardpy/qp/qp_controller.py:196 (QPController._solve_without_stopped)`, `giskardpy/src/giskardpy/qp/qp_controller.py:200 (QPController._solve_without_stopped)`, `giskardpy/src/giskardpy/qp/qp_controller.py:252 (QPController._stopping_solution)`, `giskardpy/src/giskardpy/qp/qp_controller.py:278 (QPController._unconstrained_degrees_of_freedom_able_to_stop)`

#### `QPController._stopping_solution`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L243-L258`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L243-L258) (16 LOC)

```python
def _stopping_solution(self, *, qp_data: QPDataExplicit) -> NDArray[np.float64]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `qp_data`: `QPDataExplicit` — The problem of this control cycle.

**Returns:** `NDArray[np.float64]` — The value of every velocity and jerk variable with which each degree of freedom is at rest after one control cycle, wherever the constraints would rather have it go.

**Implementation Details:**
- Key calls: `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:201 (QPController._solve_without_stopped)`, `giskardpy/src/giskardpy/qp/qp_controller.py:286 (QPController._unconstrained_degrees_of_freedom_able_to_stop)`

#### `QPController._unconstrained_degrees_of_freedom_able_to_stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L260-L294`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L260-L294) (35 LOC)

```python
def _unconstrained_degrees_of_freedom_able_to_stop(self, *, qp_data: QPData) -> NDArray[np.bool_]
```

**Explanation:** Determines which active DOFs can be brought to rest analytically without invoking the QP solver on the current cycle (returning all-False for non-`QPDataExplicit` formats). Uses `qp_data.variables_without_coefficients()` ignoring the leading system-dynamics equality rows to find DOFs referenced by no active task constraint, verifies that `_stopping_solution()` satisfies all box bounds across every horizon step for that DOF, and returns a per-DOF boolean mask.

**Contract (Docstring):** A degree of freedom that no constraint of the problem refers to only has to
stand still. A solver finds that within its tolerance only, which lets the
degree of freedom creep, so it is stopped without the solver once its limits
allow coming to rest within one control cycle.

**Parameters:**
- `qp_data`: `QPData` — The problem of this control cycle, without the constraints of nodes that are not running.

**Returns:** `NDArray[np.bool_]` — Which degrees of freedom are stopped without the solver, one flag per active degree of freedom. None is stopped for a problem that is not a `giskardpy.qp.qp_data.QPDataExplicit`.

**Implementation Details:**
- Key calls: `(unconstrained & within_limits).reshape(-1, number_of_degrees_of_freedom).all`, `(unconstrained & within_limits).reshape`, `self._stopping_solution`, `qp_data.variables_without_coefficients`, `isinstance`, `np.zeros`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:169 (QPController.compute_command)`

#### `QPController.report_unsolvable_problem`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L297-L313`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L297-L313) (17 LOC)

```python
@staticmethod
def report_unsolvable_problem(*, qp_data: QPData) -> None
```

**Explanation:** Log a problem the solver failed on, so it can be turned into a test case.

Only `giskardpy.qp.qp_data.QPDataExplicit` is printed and its numerical
problems logged; other formats only report the failure.

**Parameters:**
- `qp_data`: `QPData` — The problem the solver failed on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `qp_data.analyze_well_posedness`, `logger.warning`, `qp_data.pretty_print_problem`, `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:222 (QPController._solve)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:797 (test_a_problem_in_any_format_can_be_reported_as_unsolvable)`, `test/giskardpy_test/test_qp/test_qp_data.py:806 (test_an_explicit_problem_is_reported_in_full)`

#### `QPController.extract_control_commands`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_controller.py:L315-L334`](../../../../../../giskardpy/src/giskardpy/qp/qp_controller.py#L315-L334) (20 LOC)

```python
def extract_control_commands(self, *, solution: np.ndarray) -> np.ndarray
```

**Explanation:** Reads the control command of every degree of freedom out of the QP solution.

**Parameters:**
- `solution`: `np.ndarray` — The QP decision vector returned by the solver.

**Returns:** `np.ndarray` — One control command per degree of freedom of the world state, zero for degrees of freedom that are not active in this QP.

**Implementation Details:**
- Key calls: `np.zeros`, `len`, `self.config.control_time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:173 (QPController.compute_command)`, `giskardpy/src/giskardpy/qp/qp_controller.py:176 (QPController.compute_command)`
