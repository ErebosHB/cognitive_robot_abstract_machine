[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.qp.solvers.qp_solver`

- **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver.py`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver.py) (33 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Defines the generic abstract base class `QPSolver[T]` parameterized by its required `QPData` format (`QPDataExplicit` or `QPDataTwoSidedInequality`). Exposes `qp_data_type()` (via `__orig_bases__`) so `QPController` automatically selects the matching `QPDataFactory`, and declares the `solver_call` and `solver_call_explicit_interface` solver entry points.

## Contents

- **Classes:** [`QPSolver`](#class-qpsolver) (3 methods)

## Classes

### Class `QPSolver`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver.py:L14-L33`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver.py#L14-L33) | **Bases:** `Generic[T]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 2 test

#### `QPSolver.qp_data_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver.py:L17-L21`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver.py#L17-L21) (5 LOC)

```python
@classmethod
def qp_data_type(cls) -> type[T]
```

**Explanation:** The `QPData` subtype this solver consumes.

**Returns:** `type[T]` — Returns `get_args(cls.__orig_bases__[0])[0]`.

**Implementation Details:**
- Key calls: `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:104 (QPController.__post_init__)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:591 (test_qp_data_type_is_a_classmethod)`

#### `QPSolver.solver_call`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver.py:L23-L24`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver.py#L23-L24) (2 LOC)

```python
def solver_call(self, *, qp_data: T) -> np.ndarray
```

**Explanation:** Abstract solver dispatch entry point taking a format-specific `qp_data: T` and returning the primal decision vector `x` as a 1D NumPy array. Called every control cycle by `QPController._solve()`, and implemented (or aliased to `solver_call_explicit_interface`) by concrete solver backends such as `QPSolverPIQP`, `QPSolverGurobi`, `QPSolverQPSwift`, `QPSolverQPalm`, and `LinearProgramSolverHighs`.

**Parameters:**
- `qp_data`: `T`

**Returns:** `np.ndarray`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 18)
- Overridden by: `giskardpy.qp.solvers.qp_solver_qpalm.QPSolverQPalm.solver_call`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:220 (QPController._solve)`
- Test references: `test/giskardpy_test/test_qp/test_linear_program_solver_highs.py:58 (test_solution_lies_on_the_binding_bounds)`, `test/giskardpy_test/test_qp/test_linear_program_solver_highs.py:73 (test_two_sided_inequality_rows_bound_the_solution)`, `test/giskardpy_test/test_qp/test_linear_program_solver_highs.py:87 (test_infeasible_program_raises)`, `test/giskardpy_test/test_qp/test_linear_program_solver_highs.py:99 (test_quadratic_objective_is_rejected)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:519 (test_qp_data_symbolic)` (+13 more)

#### `QPSolver.solver_call_explicit_interface`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver.py:L26-L33`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver.py#L26-L33) (8 LOC)

```python
def solver_call_explicit_interface(self, *, qp_data: QPDataExplicit) -> np.ndarray
```

**Explanation:** min_x 0.5 x^T H x + g^T x s.t.

lb <= x <= ub     (box constraints)        Ex <= bE     (equality constraints)
lbA <= Ax <= ubA    (lower/upper inequality constraints)

**Parameters:**
- `qp_data`: `QPDataExplicit`

**Returns:** `np.ndarray`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.solvers.linear_program_solver_highs.LinearProgramSolverHighs.solver_call_explicit_interface`, `giskardpy.qp.solvers.qp_solver_gurobi.QPSolverGurobi.solver_call_explicit_interface`, `giskardpy.qp.solvers.qp_solver_piqp.QPSolverPIQP.solver_call_explicit_interface`, `giskardpy.qp.solvers.qp_solver_qpSWIFT.QPSolverQPSwift.solver_call_explicit_interface`, `giskardpy.qp.solvers.qp_solver_qpalm.QPSolverQPalm.solver_call_explicit_interface`
