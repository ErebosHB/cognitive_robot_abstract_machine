[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.qp.solvers.linear_program_solver_highs`

- **Source:** [`giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py) (119 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `HighsMethod`, `LinearProgramStatus`, and `LinearProgramSolverHighs(QPSolver[QPDataExplicit])`, an exact dual-simplex linear program solver backed by `scipy.optimize.linprog(..., method='highs-ds')`. Rejects non-zero quadratic weights with `QuadraticObjectiveUnsupportedError`, converts two-sided inequalities into one-sided upper bounds (`_one_sided_inequalities`), and is used by `BrakingProfile._solve_fastest_braking` to obtain exact vertex velocity profiles.

## Contents

- **Classes:** [`HighsMethod`](#class-highsmethod) (0 methods), [`LinearProgramStatus`](#class-linearprogramstatus) (0 methods), [`LinearProgramSolverHighs`](#class-linearprogramsolverhighs) (2 methods)

## Classes

### Class `HighsMethod`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py:L19-L27`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py#L19-L27) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Algorithms of HiGHS selectable through `scipy.optimize.linprog`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LinearProgramStatus`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py:L30-L58`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py#L30-L58) | **Bases:** `IntEnum` | **Class references:** 3 prod, 0 test

Exit statuses of `scipy.optimize.linprog`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LinearProgramSolverHighs`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py:L62-L119`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py#L62-L119) | **Bases:** `QPSolver[QPDataExplicit]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Solves problems without a quadratic objective exactly with the HiGHS simplex method.

The solution is a vertex of the feasible set, so every binding bound holds up to
floating point precision instead of up to a convergence tolerance.

#### `LinearProgramSolverHighs.solver_call_explicit_interface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py:L70-L90`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py#L70-L90) (21 LOC)

```python
def solver_call_explicit_interface(self, *, qp_data: QPDataExplicit) -> np.ndarray
```

**Explanation (Inherited from `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`):** min_x 0.5 x^T H x + g^T x s.t.

lb <= x <= ub     (box constraints)        Ex <= bE     (equality constraints)
lbA <= Ax <= ubA    (lower/upper inequality constraints)

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `qp_data`: `QPDataExplicit`

**Returns:** `np.ndarray` — Returns `result.x`.

**Implementation Details:**
- Key calls: `SolverReturnedFailureError`, `InfeasibleException`, `LinearProgramStatus`, `scipy.optimize.linprog`, `np.column_stack`, `self._one_sided_inequalities`, `np.any`, `QuadraticObjectiveUnsupportedError`, `type`
- Raises: `InfeasibleException`; `QuadraticObjectiveUnsupportedError`; `SolverReturnedFailureError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`
- Intra-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:118 (BrakingProfile._solve_fastest_braking)`

#### `LinearProgramSolverHighs._one_sided_inequalities`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py:L95-L119`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py#L95-L119) (25 LOC)

```python
@staticmethod
def _one_sided_inequalities(*, qp_data: QPDataExplicit) -> tuple[sp.csc_matrix | None, np.ndarray | None]
```

**Explanation:** Converts two-sided inequality constraints `lbA <= A x <= ubA` from `QPDataExplicit` into the one-sided upper-bound form `A_ub x <= b_ub` required by `scipy.optimize.linprog`. Filters to finite lower and upper bounds, drops completely unbounded sides (returning `(None, None)` if none remain), converts `inequality_matrix` to CSR for row indexing, and vertically stacks `A[upper_finite]` with `-A[lower_finite]` alongside `(ubA[upper_finite], -lbA[lower_finite])` in CSC format.

**Contract (Docstring):** Rewrites the two-sided inequality rows as rows bounded from above only, dropping
every side that is unbounded.

**Parameters:**
- `qp_data`: `QPDataExplicit` — Problem whose inequality rows are rewritten.

**Returns:** `tuple[sp.csc_matrix | None, np.ndarray | None]` — The rewritten rows and their upper bounds, or `None` for both when no bounded side remains.

**Implementation Details:**
- Key calls: `np.concatenate`, `sp.vstack`, `sp.csr_matrix`, `lower_finite.any`, `upper_finite.any`, `np.isfinite`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/solvers/linear_program_solver_highs.py:73 (LinearProgramSolverHighs.solver_call_explicit_interface)`
