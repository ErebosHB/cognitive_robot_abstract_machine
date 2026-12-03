[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.qp.solvers.qp_solver_piqp`

- **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py) (111 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (1 active, 0 test-only, 1 unreferenced)

## Overview

Implements `QPSolverPIQP(QPSolver[QPDataExplicit])`, Giskard's default sparse proximal interior-point QP solver backed by `piqp.SparseSolver`. Tunes `tau` (`fraction_to_boundary=0.95`), `infeasibility_threshold=100.0`, `eps_primal_inf=1e-6`, and duality/regularization tolerances in `__post_init__` to handle tight braking boxes and large slack multipliers without spurious infeasibility reports, optionally allowing suboptimal returns under `big_ball_mode`.

> **Module docstring:** Solving giskardpy's explicit QPs with piqp.

## Contents

- **Classes:** [`QPSolverPIQP`](#class-qpsolverpiqp) (2 methods)

## Classes

### Class `QPSolverPIQP`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py:L18-L111`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py#L18-L111) | **Bases:** `QPSolver[QPDataExplicit]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 19 test

Solves explicit QPs with piqp's sparse proximal interior point solver.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `solver` | `piqp.SparseSolver` | `field(default_factory=piqp.SparseSolver)` | The solver object of piqp. |
| `fraction_to_boundary` | `float` | `0.95` | Fraction of the distance to the nearest constraint that piqp is allowed to step.  Our problems regularly put a constraint right where the solution lies: a joint braking at its position limit, or a box collapsed to almost nothing. At piqp's default of 0.99 the iterates then press against that constraint and stop improving, and the solve ends at the iteration limit with a dual residual it can no longer reduce. Keeping the steps further inside the feasible region leaves the iterates room to move along such a constraint instead. Every value from 0.8 to 0.98 solves all of the problems recorded from the test suites; 0.95 sits in the middle of that range and costs about a sixth more iterations than 0.99 on the problems that converge either way. |
| `infeasibility_threshold` | `float` | `100.0` | How far piqp's multipliers may drift from their last accepted values, scaled by the regularization, before piqp declares the problem infeasible.  Our problems cannot be infeasible, but tasks that cannot be reached push heavily weighted slack variables far from zero, and their multipliers legitimately grow to about 1e6. At piqp's default of 0.9 that drift already counts as infeasibility after a few iterations. 100 solves every problem recorded from the test suites at any fraction to boundary from 0.8 to 0.99; 10 is not enough. |
| `primal_infeasibility_tolerance` | `float` | `1e-06` | Relative tolerance of piqp's certificate of primal infeasibility: piqp reports a problem as infeasible only once a certificate meets it. |
| `big_ball_mode` | `bool` | `False` | If the QP is known to be feasible, ignore non-SOLVED solver statuses and return the (possibly suboptimal) solution instead of raising.  > **Warning:** This is unsafe because it might lead to instability if the QP was actually infeasible. Only enable it     when you are certain the problem is feasible. |

#### `QPSolverPIQP.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py:L69-L80`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py#L69-L80) (12 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Configure `solver` with this solver's tolerances and step settings.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPSolverPIQP.solver_call_explicit_interface`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py:L82-L109`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py#L82-L109) (28 LOC)

```python
def solver_call_explicit_interface(self, *, qp_data: QPDataExplicit) -> np.ndarray
```

**Explanation:** Giskard's default per-tick QP solve implementation (aliased as `QPSolverPIQP.solver_call` and invoked by `QPController._solve()`). Builds the sparse CSC diagonal Hessian via `qp_data.hessian`, configures `self.solver.setup(...)` (omitting `G`/`h_l`/`h_u` when there are no inequalities), calls `self.solver.solve()`, raises `InfeasibleException` if `status.value != piqp.PIQP_SOLVED` (unless `big_ball_mode` is enabled), and returns the primal solution `self.solver.result.x`.

**Inherited Contract (`giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`):** min_x 0.5 x^T H x + g^T x s.t.

lb <= x <= ub     (box constraints)        Ex <= bE     (equality constraints)
lbA <= Ax <= ubA    (lower/upper inequality constraints)

**Parameters:**
- `qp_data`: `QPDataExplicit`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `InfeasibleException`, `str`, `self.solver.solve`, `len`, `self.solver.setup`
- Raises: `InfeasibleException`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`
