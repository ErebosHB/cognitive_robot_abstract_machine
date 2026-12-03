[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.qp.solvers.qp_solver_qpalm`

- **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py) (60 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (1 active, 0 test-only, 1 unreferenced)

## Overview

Implements `QPALMInfo` and `QPSolverQPalm(QPSolver[QPDataTwoSidedInequality])`, wrapping the QPALM proximal augmented Lagrangian QP solver for two-sided inequality problems (`lb <= Ax <= ub`). Configures `eps_abs=3e-5`, `eps_rel=1e-8`, and `nonconvex=False`, converts explicit problems via `to_two_sided_inequality()`, and raises `InfeasibleException` on any status other than `QPALMInfo.SOLVED`.

## Contents

- **Classes:** [`QPALMInfo`](#class-qpalminfo) (0 methods), [`QPSolverQPalm`](#class-qpsolverqpalm) (2 methods)

## Classes

### Class `QPALMInfo`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:L12-L24`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py#L12-L24) | **Bases:** `IntEnum` | **Class references:** 2 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QPSolverQPalm`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:L27-L60`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py#L27-L60) | **Bases:** `QPSolver[QPDataTwoSidedInequality]` | **Class references:** 0 prod, 2 test

min_x 0.5 x^T Q x + q^T x s.t.

lb <= Ax <= ub
https://github.com/kul-optec/QPALM

#### `QPSolverQPalm.solver_call`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:L41-L57`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py#L41-L57) (17 LOC)

```python
def solver_call(self, *, qp_data: QPDataTwoSidedInequality) -> np.ndarray
```

**Explanation:** Solves a `QPDataTwoSidedInequality` problem using the QPALM proximal augmented Lagrangian solver. Allocates a `qpalm.Data` container populated with CSC diagonal `Q`, linear weights `q`, combined constraint matrix `A`, and bounds `(bmin, bmax)`, instantiates and runs `qpalm.Solver(data, self.settings)`, raises `InfeasibleException` on any status other than `QPALMInfo.SOLVED`, and returns `solver.solution.x`.

**Parameters:**
- `qp_data`: `QPDataTwoSidedInequality`

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `InfeasibleException`, `str`, `QPALMInfo`, `solver.solve`, `qpalm.Solver`, `sp.diags`, `qpalm.Data`
- Raises: `InfeasibleException`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call`
- Intra-package callers: `giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:60 (QPSolverQPalm.solver_call_explicit_interface)`

#### `QPSolverQPalm.solver_call_explicit_interface`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:L59-L60`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py#L59-L60) (2 LOC)

```python
def solver_call_explicit_interface(self, *, qp_data: QPDataExplicit) -> np.ndarray
```

**Explanation (Inherited from `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`):** min_x 0.5 x^T H x + g^T x s.t.

lb <= x <= ub     (box constraints)        Ex <= bE     (equality constraints)
lbA <= Ax <= ubA    (lower/upper inequality constraints)

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `qp_data`: `QPDataExplicit`

**Returns:** `np.ndarray` — Returns `self.solver_call(qp_data=qp_data.to_two_sided_inequality())`.

**Implementation Details:**
- Key calls: `self.solver_call`, `qp_data.to_two_sided_inequality`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`
