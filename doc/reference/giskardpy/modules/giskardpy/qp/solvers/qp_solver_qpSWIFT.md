[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.qp.solvers.qp_solver_qpSWIFT`

- **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py) (63 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 1 total functions/methods (0 active, 0 test-only, 1 unreferenced)

## Overview

Implements `QPSWIFTExitFlags` and `QPSolverQPSwift(QPSolver[QPDataExplicit])`, a sparse diagonal-Hessian QP solver wrapper around `qpSWIFT_sparse_bindings.solve_sparse_H_diag`. Configures `MAXITER=100` and `RELTOL=3.5e-5`, checks exit flags unless `big_ball_mode` is enabled, and raises `SolverReturnedFailureError` on KKT failure, iteration exhaustion, or unknown solver errors.

## Contents

- **Classes:** [`QPSWIFTExitFlags`](#class-qpswiftexitflags) (0 methods), [`QPSolverQPSwift`](#class-qpsolverqpswift) (1 methods)

## Classes

### Class `QPSWIFTExitFlags`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py:L14-L18`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py#L14-L18) | **Bases:** `IntEnum` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QPSolverQPSwift`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py:L22-L63`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py#L22-L63) | **Bases:** `QPSolver[QPDataExplicit]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `big_ball_mode` | `bool` | `False` | QpSWIFT does not have infeasible detection and cannot differentiate suboptimal from infeasible.  If you know your QP is actually feasible, you can just ignore the failures and use the suboptimal solution. > **Warning:** This is unsafe because it might lead to instability if the QP was actually infeasible. Only enable it     when you are certain the problem is feasible. |

#### `QPSolverQPSwift.solver_call_explicit_interface`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py:L43-L61`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpSWIFT.py#L43-L61) (19 LOC)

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
- Key calls: `QPSWIFTExitFlags`, `SolverReturnedFailureError`, `str`, `qpSWIFT.solve_sparse_H_diag`
- Raises: `SolverReturnedFailureError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`
