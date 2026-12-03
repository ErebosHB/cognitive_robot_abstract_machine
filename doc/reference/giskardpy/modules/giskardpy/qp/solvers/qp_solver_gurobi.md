[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.qp.solvers.qp_solver_gurobi`

- **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py) (156 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (1 active, 0 test-only, 3 unreferenced)

## Overview

Implements `QPSolverGurobi(QPSolver[QPDataExplicit])`, an optional commercial Gurobi backend configured globally for single-threaded barrier solves (`Method=2`, `FeasibilityTol=2.5e-5`, `ScaleFlag=2`). Builds a `gurobipy.Model` with sparse CSC quadratic objectives and equality/inequality constraints in `init()`, raises `InfeasibleException` or `SolverReturnedFailureError` on non-optimal statuses, and includes diagnostic helpers `print_debug()` and `analyze_infeasibility()` (IIS computation).

## Contents

- **Classes:** [`QPSolverGurobi`](#class-qpsolvergurobi) (4 methods)

## Classes

### Class `QPSolverGurobi`

**Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L63-L156`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py#L63-L156) | **Bases:** `QPSolver[QPDataExplicit]` | **Class references:** 0 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_times` | `dict[tuple[int, int, int], list]` | `defaultdict(list)` |  |

#### `QPSolverGurobi.init`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L72-L107`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py#L72-L107) (36 LOC)

```python
def init(self, *, qp_data: QPDataExplicit)
```

**Explanation:** Constructs a fresh `gurobipy.Model('qp')` from `QPDataExplicit` by adding a vector decision variable `self.x` with box limits, setting the sparse diagonal quadratic objective `0.5 x^T H x + c^T x` via `setMObjective(..., sense=GRB.MINIMIZE)`, and attaching sparse `EQUAL`, `GREATER_EQUAL`, and `LESS_EQUAL` matrix constraints via `addMConstr` whenever the equality or inequality matrices are non-empty.

**Parameters:**
- `qp_data`: `QPDataExplicit`

**Implementation Details:**
- Mutates state: `self.qpProblem`, `self.x`
- Key calls: `self.qpProblem.addMConstr`, `self.qpProblem.setMObjective`, `self.qpProblem.addMVar`, `gurobipy.Model`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:137 (QPSolverGurobi.solver_call_explicit_interface)`
- Test references: `test/coraplex_test/conftest.py:109 (viz_marker_publisher)`

#### `QPSolverGurobi.print_debug`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L109-L116`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py#L109-L116) (8 LOC)

```python
def print_debug(self)
```

**Explanation:** Interactive debugging helper (statically unreferenced in production) that temporarily enables Gurobi console logging, logs the human-readable `error_info` text for the current `qpProblem.status`, resets and re-optimizes the model, prints Gurobi model statistics and solution quality metrics, and disables console logging again.

**Implementation Details:**
- Key calls: `gurobipy.setParam`, `self.qpProblem.printQuality`, `self.qpProblem.printStats`, `self.qpProblem.optimize`, `self.qpProblem.reset`, `logger.warning`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPSolverGurobi.analyze_infeasibility`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L118-L134`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py#L118-L134) (17 LOC)

```python
def analyze_infeasibility(self)
```

**Explanation:** Legacy Gurobi infeasibility analysis helper (statically unreferenced in production) that invokes `self.qpProblem.computeIIS()` to extract an Irreducible Inconsistent Subsystem and splits Gurobi's `IISLB`, `IISUB`, and `IISConstr` boolean masks into box, equality, and lower/upper inequality constraint subsets.

**Implementation Details:**
- Key calls: `np.array`, `np.where`, `self.qpProblem.computeIIS`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPSolverGurobi.solver_call_explicit_interface`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:L136-L154`](../../../../../../../giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py#L136-L154) (19 LOC)

```python
def solver_call_explicit_interface(self, *, qp_data: QPDataExplicit) -> np.ndarray
```

**Explanation (Inherited from `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`):** min_x 0.5 x^T H x + g^T x s.t.

lb <= x <= ub     (box constraints)        Ex <= bE     (equality constraints)
lbA <= Ax <= ubA    (lower/upper inequality constraints)

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `qp_data`: `QPDataExplicit`

**Returns:** `np.ndarray` — Returns `np.array(self.qpProblem.X)`.

**Implementation Details:**
- Key calls: `SolverReturnedFailureError`, `str`, `InfeasibleException`, `logger.warning`, `np.array`, `self.qpProblem.optimize`, `self.init`
- Raises: `InfeasibleException`; `SolverReturnedFailureError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.solvers.qp_solver.QPSolver.solver_call_explicit_interface`
