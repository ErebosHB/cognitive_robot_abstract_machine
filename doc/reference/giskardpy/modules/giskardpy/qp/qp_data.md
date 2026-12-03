[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.qp_data`

- **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py) (604 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 28 total functions/methods (25 active, 2 test-only, 1 unreferenced)

## Overview

Defines numeric per-tick QP solver containers (`QPData`, `QPDataExplicit`, `QPDataTwoSidedInequality`) along with fast sparse filtering, variable elimination, and numerical diagnostics. `QPDataExplicit` supports CSC diagonal Hessian assembly, conversion to two-sided inequality form, cached zero-weight slack filtering (`apply_filters`), column/row removal for analytically stopped DOFs (`without_variables`, `variables_without_coefficients`), copy-pasteable `pretty_print_problem()` serialization, and SVD-based `analyze_well_posedness()`; `QPDataTwoSidedInequality` filters zero-weight slacks and infinite box constraints using cached sparse identity slices.

> **Module docstring:** The input of a QP solver in the formats the solvers take, and the filters that remove
unused variables and constraints from it.

## Contents

- **Classes:** [`QPData`](#class-qpdata) (2 methods), [`QPDataExplicit`](#class-qpdataexplicit) (16 methods), [`QPDataTwoSidedInequality`](#class-qpdatatwosidedinequality) (10 methods)

## Classes

### Class `QPData`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L25-L53`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L25-L53) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 12 prod, 9 test

Parent class for a container of input for a QP solver.

Subclasses implement specific formats for the QP problem.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `num_equality_slack_variables` | `int` | *(required)* |  |
| `num_inequality_slack_variables` | `int` | *(required)* |  |

#### `QPData.num_slack_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L36-L40`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L36-L40) (5 LOC)

```python
@property
def num_slack_variables(self) -> int
```

**Explanation:** Returns the total number of slack variables.

**Returns:** `int` — Returns `self.num_inequality_slack_variables + self.num_equality_slack_variables`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:180 (QPDataExplicit.apply_filters)`, `giskardpy/src/giskardpy/qp/qp_data.py:536 (QPDataTwoSidedInequality.apply_filters)`

#### `QPData.apply_filters`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L43-L53`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L43-L53) (11 LOC)

```python
@abstractmethod
def apply_filters(self, *, submatrix_cache: SubmatrixCache | None=None) -> Self
```

**Explanation:** Applies filters to the QP data to remove constraints that have slack-variables
with 0 weight.

> **Warning:** With a `submatrix_cache`, the constraint matrices of the returned
    problem are valid only until the next call with the same cache.

**Parameters:**
- `submatrix_cache`: `SubmatrixCache | None` = `None` — May remember the filtered constraint matrices across calls; `None` filters them from scratch.

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overridden by: `giskardpy.qp.qp_data.QPDataExplicit.apply_filters`, `giskardpy.qp.qp_data.QPDataTwoSidedInequality.apply_filters`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:166 (QPController.compute_command)`
- Test references: `test/giskardpy_test/test_qp/test_submatrix_cache.py:233 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:232 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`

### Class `QPDataExplicit`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L57-L445`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L57-L445) | **Bases:** `QPData` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 30 prod, 32 test

Represents a QP problem for solvers that require the following format:

min_x 0.5 x^T diagonal(quadratic_weights) x + linear_weights^T x
s.t.  box_lower_constraints   <=            x          <= box_upper_constraints
                                  equality_matrix @ x  == equality_bounds
      inequality_lower_bounds <= inequality_matrix @ x <= inequality_upper_bounds

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quadratic_weights` | `np.ndarray` | *(required)* | The diagonal of the QP's Hessian matrix. |
| `linear_weights` | `np.ndarray` | *(required)* | The linear part of the QP's objective function. |
| `box_lower_constraints` | `np.ndarray` | *(required)* | Lower bounds for x. |
| `box_upper_constraints` | `np.ndarray` | *(required)* | Upper bounds for x. |
| `equality_matrix` | `sp.csc_matrix` | *(required)* | Equality constraints matrix. |
| `equality_bounds` | `np.ndarray` | *(required)* | Constraints for the equality matrix multiplied with x. |
| `inequality_matrix` | `sp.csc_matrix` | *(required)* | Inequality constraints matrix. |
| `inequality_lower_bounds` | `np.ndarray` | *(required)* | Lower bounds for the inequality matrix multiplied with x. |
| `inequality_upper_bounds` | `np.ndarray` | *(required)* | Upper bounds for the inequality matrix multiplied with x. |

#### `QPDataExplicit.dense_eq_matrix`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L113-L117`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L113-L117) (5 LOC)

```python
@property
def dense_eq_matrix(self) -> np.ndarray
```

**Explanation:** Converts the sparse equality matrix into a dense array.

**Returns:** `np.ndarray` — Returns `self.equality_matrix.toarray()`.

**Implementation Details:**
- Key calls: `self.equality_matrix.toarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:570 (test_apply_filters_drops_slack_variables_without_weight_and_their_constraints)`, `test/giskardpy_test/test_qp/test_qp_data.py:649 (test_without_variables_drops_the_constraints_left_without_coefficients)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:235 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:266 (test_removing_variables_through_a_cache_reads_the_new_values)`

#### `QPDataExplicit.dense_neq_matrix`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L120-L124`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L120-L124) (5 LOC)

```python
@property
def dense_neq_matrix(self) -> np.ndarray
```

**Explanation:** Converts the sparse inequality matrix into a dense array.

**Returns:** `np.ndarray` — Returns `self.inequality_matrix.toarray()`.

**Implementation Details:**
- Key calls: `self.inequality_matrix.toarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:572 (test_apply_filters_drops_slack_variables_without_weight_and_their_constraints)`, `test/giskardpy_test/test_qp/test_qp_data.py:651 (test_without_variables_drops_the_constraints_left_without_coefficients)`, `test/giskardpy_test/test_qp/test_qp_data.py:665 (test_without_variables_keeps_matrices_without_constraints)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:236 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:267 (test_removing_variables_through_a_cache_reads_the_new_values)`

#### `QPDataExplicit.hessian`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L127-L142`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L127-L142) (16 LOC)

```python
@property
def hessian(self) -> sp.csc_matrix
```

**Explanation:** The QP's Hessian matrix, a sparse diagonal matrix of the quadratic weights.

> **Note:** Built directly in CSC form, which is faster than
    `scipy.sparse.diags`.

**Returns:** `sp.csc_matrix` — Returns `sp.csc_matrix((self.quadratic_weights, np.arange(number_of_variables), np.arange(number_of_variables + 1)), shape=(number_of_variables, number_of_variables))`.

**Implementation Details:**
- Key calls: `sp.csc_matrix`, `np.arange`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/solvers/qp_solver_gurobi.py:79 (QPSolverGurobi.init)`, `giskardpy/src/giskardpy/qp/solvers/qp_solver_piqp.py:83 (QPSolverPIQP.solver_call_explicit_interface)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:777 (test_hessian_is_the_sparse_diagonal_of_the_quadratic_weights)`

#### `QPDataExplicit.to_two_sided_inequality`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L144-L173`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L144-L173) (30 LOC)

```python
def to_two_sided_inequality(self) -> QPDataTwoSidedInequality
```

**Explanation:** Converts an explicit QP (separate box, equality, and inequality constraints) into a `QPDataTwoSidedInequality` representation consumed by solvers such as `QPSolverQPalm`. Vertically stacks a CSC identity matrix for box bounds with non-empty `equality_matrix` and `inequality_matrix` blocks, and concatenates `(box_lower, equality_bounds, inequality_lower)` and `(box_upper, equality_bounds, inequality_upper)` as unified two-sided bounds.

**Contract (Docstring):** Converts the explicit QP format to a format with only two-sided inequalities.

**Returns:** `QPDataTwoSidedInequality`

**Implementation Details:**
- Key calls: `QPDataTwoSidedInequality`, `np.concatenate`, `sp.vstack`, `sp.eye`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/solvers/qp_solver_qpalm.py:60 (QPSolverQPalm.solver_call_explicit_interface)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:794 (test_a_problem_in_any_format_can_be_reported_as_unsolvable)`

#### `QPDataExplicit.apply_filters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L175-L220`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L175-L220) (46 LOC)

```python
def apply_filters(self, *, submatrix_cache: SubmatrixCache | None=None) -> Self
```

**Explanation:** Strips slack variables whose `quadratic_weights` evaluate to zero (corresponding to inactive statechart nodes or far-away collision pairs) while always preserving non-slack DOF columns. Maps the active slack masks onto the trailing rows of `equality_matrix` and `inequality_matrix` (leaving leading system-dynamics rows intact) and slices both sparse CSC matrices via `submatrix_cache.take_submatrix()` to avoid reallocating sparsity structures across control ticks.

**Inherited Contract (`giskardpy.qp.qp_data.QPData.apply_filters`):** Applies filters to the QP data to remove constraints that have slack-variables
with 0 weight.

> **Warning:** With a `submatrix_cache`, the constraint matrices of the returned
    problem are valid only until the next call with the same cache.

**Parameters:**
- `submatrix_cache`: `SubmatrixCache | None` = `None` — May remember the filtered constraint matrices across calls; `None` filters them from scratch.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `QPDataExplicit`, `submatrix_cache.take_submatrix`, `len`, `np.ones`, `SubmatrixCache`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.qp_data.QPData.apply_filters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `giskardpy.qp.qp_data.QPData.apply_filters`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:518 (test_qp_data_symbolic)`, `test/giskardpy_test/test_qp/test_qp_data.py:533 (test_apply_filters_keeps_dof_columns_without_slack)`, `test/giskardpy_test/test_qp/test_qp_data.py:564 (test_apply_filters_drops_slack_variables_without_weight_and_their_constraints)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:233 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:232 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`

#### `QPDataExplicit.without_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L222-L267`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L222-L267) (46 LOC)

```python
def without_variables(self, *, removed_variables: NDArray[np.bool_], submatrix_cache: SubmatrixCache | None=None) -> QPDataExplicit
```

**Explanation:** Produces a reduced `QPDataExplicit` excluding every variable flagged in `removed_variables` along with any equality or inequality row that loses all remaining nonzero entries (`_rows_keeping_coefficients`). Slices all cost, box-bound, and RHS vectors by `~removed_variables` / kept row masks and extracts reduced CSC constraint matrices via `submatrix_cache.take_submatrix()`; called by `QPController._solve_without_stopped` when idle DOFs are halted analytically.

**Contract (Docstring):** > **Warning:** With a `submatrix_cache`, the constraint matrices of the returned
    problem are valid only until the next call with the same cache.

**Parameters:**
- `removed_variables`: `NDArray[np.bool_]` — Which variables to leave out, one flag per variable.
- `submatrix_cache`: `SubmatrixCache | None` = `None` — Remembers the reduced constraint matrices across calls; `None` reduces them from scratch.

**Returns:** `QPDataExplicit` — This problem without the flagged variables and without the constraints that have no coefficient left once they are gone.

**Implementation Details:**
- Key calls: `QPDataExplicit`, `submatrix_cache.take_submatrix`, `self._rows_keeping_coefficients`, `SubmatrixCache`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:205 (QPController._solve_without_stopped)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:641 (test_without_variables_drops_the_constraints_left_without_coefficients)`, `test/giskardpy_test/test_qp/test_qp_data.py:661 (test_without_variables_keeps_matrices_without_constraints)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:255 (test_removing_variables_through_a_cache_reads_the_new_values)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:261 (test_removing_variables_through_a_cache_reads_the_new_values)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:264 (test_removing_variables_through_a_cache_reads_the_new_values)`

#### `QPDataExplicit.variables_without_coefficients`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L269-L288`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L269-L288) (20 LOC)

```python
def variables_without_coefficients(self, *, number_of_variables: int, number_of_ignored_equalities: int) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `number_of_variables`: `int` — How many variables are checked, from the first on.
- `number_of_ignored_equalities`: `int` — How many equalities, from the first on, are not checked.

**Returns:** `NDArray[np.bool_]` — Which of the checked variables have a coefficient of zero in every checked equality and in every inequality, one flag per variable.

**Implementation Details:**
- Key calls: `self._columns_with_coefficients`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_controller.py:282 (QPController._unconstrained_degrees_of_freedom_able_to_stop)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:703 (test_coefficients_in_ignored_equalities_do_not_count)`, `test/giskardpy_test/test_qp/test_qp_data.py:716 (test_inequalities_refer_to_variables)`, `test/giskardpy_test/test_qp/test_qp_data.py:735 (test_stored_zeros_are_no_coefficients)`, `test/giskardpy_test/test_qp/test_qp_data.py:748 (test_only_the_leading_variables_are_checked)`, `test/giskardpy_test/test_qp/test_qp_data.py:764 (test_a_matrix_without_rows_refers_to_no_variable)`

#### `QPDataExplicit._columns_with_coefficients`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L291-L314`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L291-L314) (24 LOC)

```python
@staticmethod
def _columns_with_coefficients(*, matrix: sp.csc_matrix, first_row: int, number_of_columns: int) -> NDArray[np.bool_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `matrix`: `sp.csc_matrix` — A constraint matrix.
- `first_row`: `int` — The first row of `matrix` that is checked.
- `number_of_columns`: `int` — How many columns of `matrix` are checked, from the first on.

**Returns:** `NDArray[np.bool_]` — Which of the checked columns have a nonzero value in a checked row, one flag per column.

**Implementation Details:**
- Key calls: `SubmatrixSelection.find_column_of_each_entry`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:283 (QPDataExplicit.variables_without_coefficients)`, `giskardpy/src/giskardpy/qp/qp_data.py:279 (QPDataExplicit.variables_without_coefficients)`

#### `QPDataExplicit._rows_keeping_coefficients`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L317-L335`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L317-L335) (19 LOC)

```python
@staticmethod
def _rows_keeping_coefficients(*, matrix: sp.csc_matrix, kept_variables: np.ndarray) -> np.ndarray
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `matrix`: `sp.csc_matrix` — A constraint matrix.
- `kept_variables`: `np.ndarray` — Which columns of `matrix` are kept, one flag per column.

**Returns:** `np.ndarray` — Which rows do not lose all of their entries with the columns that are not kept, one flag per row.

**Implementation Details:**
- Key calls: `np.bincount`, `SubmatrixSelection.find_column_of_each_entry`, `np.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:241 (QPDataExplicit.without_variables)`, `giskardpy/src/giskardpy/qp/qp_data.py:244 (QPDataExplicit.without_variables)`

#### `QPDataExplicit.pretty_print_problem`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L337-L357`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L337-L357) (21 LOC)

```python
def pretty_print_problem(self)
```

**Explanation:** Returns a human-readable string representation of the QP problem.

Use this to create test cases for QPs that cannot be solved.

**Returns:** Returns `f'QPDataExplicit(\n    quadratic_weights={self._np_array_to_str(array=self.quadratic_weights)},\n    linear_weights={self._np_array_to_str(array=self.linear_weights)},\n    box_low`.

**Implementation Details:**
- Key calls: `self._np_array_to_str`, `self._sparse_matrix_to_str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_controller.py:312 (QPController.report_unsolvable_problem)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:432 (test_pretty_print)`, `test/giskardpy_test/test_qp/test_qp_data.py:808 (test_an_explicit_problem_is_reported_in_full)`

#### `QPDataExplicit._np_array_to_str`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L359-L363`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L359-L363) (5 LOC)

```python
def _np_array_to_str(self, *, array: np.ndarray, dtype: str='float') -> str
```

**Explanation:** Converts a numpy array to a string representation for debugging.

**Parameters:**
- `array`: `np.ndarray`
- `dtype`: `str` = `'float'`

**Returns:** `str` — Returns `f'np.array({array.tolist()}, dtype={dtype})'.replace('inf', 'np.inf')`.

**Implementation Details:**
- Key calls: `f'np.array({array.tolist()}, dtype={dtype})'.replace`, `array.tolist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:353 (QPDataExplicit.pretty_print_problem)`, `giskardpy/src/giskardpy/qp/qp_data.py:352 (QPDataExplicit.pretty_print_problem)`, `giskardpy/src/giskardpy/qp/qp_data.py:350 (QPDataExplicit.pretty_print_problem)`, `giskardpy/src/giskardpy/qp/qp_data.py:348 (QPDataExplicit.pretty_print_problem)`, `giskardpy/src/giskardpy/qp/qp_data.py:347 (QPDataExplicit.pretty_print_problem)`, `giskardpy/src/giskardpy/qp/qp_data.py:346 (QPDataExplicit.pretty_print_problem)` (+4 more)

#### `QPDataExplicit._sparse_matrix_to_str`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L365-L378`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L365-L378) (14 LOC)

```python
def _sparse_matrix_to_str(self, *, matrix: sp.csc_matrix, spaces: int=4) -> str
```

**Explanation:** Converts a sparse matrix to a string representation for debugging.

**Parameters:**
- `matrix`: `sp.csc_matrix`
- `spaces`: `int` = `4`

**Returns:** `str` — Returns `f"sp.csc_matrix(\n{' ' * spaces}(\n{' ' * spaces}    {self._np_array_to_str(array=matrix.data)},\n{' ' * spaces}    {self._np_array_to_str(array=matrix.indices, dtype='int')},\n{' `.

**Implementation Details:**
- Key calls: `self._np_array_to_str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:351 (QPDataExplicit.pretty_print_problem)`, `giskardpy/src/giskardpy/qp/qp_data.py:349 (QPDataExplicit.pretty_print_problem)`

#### `QPDataExplicit.analyze_well_posedness`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L380-L389`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L380-L389) (10 LOC)

```python
def analyze_well_posedness(self)
```

**Explanation:** Analyzes the QP problem data for numerical issues and poor posing.

Logs statistics and warnings for potentially ill-posed problems.

**Implementation Details:**
- Key calls: `logger.info`, `self._analyze_constraints`, `self._analyze_hessian`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_controller.py:313 (QPController.report_unsolvable_problem)`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:820 (test_a_problem_without_weights_can_be_analysed)`, `test/giskardpy_test/test_qp/test_qp_data.py:833 (test_infeasible_box_constraints_are_reported_as_a_warning)`

#### `QPDataExplicit._analyze_hessian`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L391-L407`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L391-L407) (17 LOC)

```python
def _analyze_hessian(self)
```

**Explanation:** Checks the condition number of the Hessian.

**Implementation Details:**
- Key calls: `np.abs`, `np.any`, `logger.warning`, `np.max`, `np.min`, `logger.info`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:387 (QPDataExplicit.analyze_well_posedness)`

#### `QPDataExplicit._analyze_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L409-L429`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L409-L429) (21 LOC)

```python
def _analyze_constraints(self)
```

**Explanation:** Checks for scale imbalances and potential rank issues in constraints.

**Implementation Details:**
- Key calls: `np.any`, `logger.warning`, `np.where`, `self._check_matrix_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:388 (QPDataExplicit.analyze_well_posedness)`

#### `QPDataExplicit._check_matrix_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L431-L445`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L431-L445) (15 LOC)

```python
def _check_matrix_condition(self, *, matrix: sp.csc_matrix | np.ndarray, name: str)
```

**Explanation:** Diagnostic helper invoked by `_analyze_constraints()` during failure reporting (`report_unsolvable_problem`). Densifies `matrix` if sparse, computes its singular values via `np.linalg.svd(..., compute_uv=False)`, logs max/min singular values and their condition number ratio, and emits a warning whenever the condition number exceeds `1_000`.

**Parameters:**
- `matrix`: `sp.csc_matrix | np.ndarray`
- `name`: `str`

**Implementation Details:**
- Key calls: `logger.warning`, `logger.info`, `np.linalg.svd`, `issparse`, `matrix.toarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:413 (QPDataExplicit._analyze_constraints)`, `giskardpy/src/giskardpy/qp/qp_data.py:416 (QPDataExplicit._analyze_constraints)`

### Class `QPDataTwoSidedInequality`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L449-L604`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L449-L604) | **Bases:** `QPData` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 11 prod, 6 test

Represents a QP problem for solvers that require the following format:

min_x 0.5 x^T diagonal(quadratic_weights) x + linear_weights^T x
s.t.  inequality_lower_bounds <= inequality_matrix @ x <= inequality_upper_bounds

Box constraints and equality constraints must be integrated into the inequality constraints.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quadratic_weights` | `np.ndarray` | *(required)* |  |
| `linear_weights` | `np.ndarray` | *(required)* |  |
| `inequality_matrix` | `sp.csc_matrix` | *(required)* |  |
| `inequality_lower_bounds` | `np.ndarray` | *(required)* |  |
| `inequality_upper_bounds` | `np.ndarray` | *(required)* |  |

#### `QPDataTwoSidedInequality.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L466-L467`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L466-L467) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Returns `id(self)` so `QPDataTwoSidedInequality` instances (declared with `eq=False` because they hold NumPy arrays and sparse matrices) remain hashable for the `@lru_cache` decorator on `_cached_eyes()`.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPDataTwoSidedInequality.num_box_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L470-L474`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L470-L474) (5 LOC)

```python
@property
def num_box_constraints(self) -> int
```

**Explanation:** Returns the number of box constraints.

**Returns:** `int` — Returns `self.quadratic_weights.shape[0]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:481 (QPDataTwoSidedInequality.box_lower_constraints)`, `giskardpy/src/giskardpy/qp/qp_data.py:488 (QPDataTwoSidedInequality.box_upper_constraints)`, `giskardpy/src/giskardpy/qp/qp_data.py:505 (QPDataTwoSidedInequality.start_index_of_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data.py:522 (QPDataTwoSidedInequality.apply_filters)`, `giskardpy/src/giskardpy/qp/qp_data.py:558 (QPDataTwoSidedInequality.apply_filters)`

#### `QPDataTwoSidedInequality.box_lower_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L477-L481`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L477-L481) (5 LOC)

```python
@property
def box_lower_constraints(self) -> np.ndarray
```

**Explanation:** Returns the lower bounds of the box constraints.

**Returns:** `np.ndarray` — Returns `self.inequality_lower_bounds[:self.num_box_constraints]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 19, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:549 (QPDataTwoSidedInequality.apply_filters)`
- Test references: `test/giskardpy_test/test_orm/test_orm.py:78 (TestNumpyColumnsSurviveRoundTrip.test_arrays_are_read_back_unchanged)`, `test/giskardpy_test/test_qp/test_qp_data.py:486 (test_nearly_parallel_active_rows_qp)`, `test/giskardpy_test/test_qp/test_qp_data.py:504 (test_a_loose_infeasibility_certificate_does_not_reject_a_feasible_qp)`, `test/giskardpy_test/test_qp/test_qp_data.py:568 (test_apply_filters_drops_slack_variables_without_weight_and_their_constraints)`, `test/giskardpy_test/test_qp/test_qp_data.py:647 (test_without_variables_drops_the_constraints_left_without_coefficients)` (+1 more)

#### `QPDataTwoSidedInequality.box_upper_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L484-L488`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L484-L488) (5 LOC)

```python
@property
def box_upper_constraints(self) -> np.ndarray
```

**Explanation:** Returns the upper bounds of the box constraints.

**Returns:** `np.ndarray` — Returns `self.inequality_upper_bounds[:self.num_box_constraints]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 19, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:550 (QPDataTwoSidedInequality.apply_filters)`
- Test references: `test/giskardpy_test/test_orm/test_orm.py:81 (TestNumpyColumnsSurviveRoundTrip.test_arrays_are_read_back_unchanged)`, `test/giskardpy_test/test_qp/test_qp_data.py:487 (test_nearly_parallel_active_rows_qp)`, `test/giskardpy_test/test_qp/test_qp_data.py:505 (test_a_loose_infeasibility_certificate_does_not_reject_a_feasible_qp)`, `test/giskardpy_test/test_qp/test_qp_data.py:569 (test_apply_filters_drops_slack_variables_without_weight_and_their_constraints)`, `test/giskardpy_test/test_qp/test_qp_data.py:648 (test_without_variables_drops_the_constraints_left_without_coefficients)` (+1 more)

#### `QPDataTwoSidedInequality.eq_matrix`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L491-L498`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L491-L498) (8 LOC)

```python
@property
def eq_matrix(self) -> sp.csc_matrix
```

**Explanation:** Extracts the equality constraint matrix from the combined inequality matrix.

**Returns:** `sp.csc_matrix` — Returns `self.inequality_matrix[self.start_index_of_equality_constraints:self.start_index_of_inequality_constraints, :]`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPDataTwoSidedInequality.start_index_of_equality_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L501-L505`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L501-L505) (5 LOC)

```python
@property
def start_index_of_equality_constraints(self) -> int
```

**Explanation:** Returns the starting index of the equality constraints in the combined bounds.

**Returns:** `int` — Returns `self.num_box_constraints`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:496 (QPDataTwoSidedInequality.eq_matrix)`, `giskardpy/src/giskardpy/qp/qp_data.py:525 (QPDataTwoSidedInequality.apply_filters)`, `giskardpy/src/giskardpy/qp/qp_data.py:531 (QPDataTwoSidedInequality.apply_filters)`

#### `QPDataTwoSidedInequality.start_index_of_inequality_constraints`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L508-L514`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L508-L514) (7 LOC)

```python
@property
def start_index_of_inequality_constraints(self) -> int
```

**Explanation:** Returns the starting index of the inequality constraints in the combined bounds.

**Returns:** `int` — Returns `self.inequality_lower_bounds.shape[0] - self.num_inequality_slack_variables`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:496 (QPDataTwoSidedInequality.eq_matrix)`, `giskardpy/src/giskardpy/qp/qp_data.py:525 (QPDataTwoSidedInequality.apply_filters)`, `giskardpy/src/giskardpy/qp/qp_data.py:528 (QPDataTwoSidedInequality.apply_filters)`

#### `QPDataTwoSidedInequality.apply_filters`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L516-L578`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L516-L578) (63 LOC)

```python
def apply_filters(self, *, submatrix_cache: SubmatrixCache | None=None) -> Self
```

**Explanation:** Filters zero-weight slack variables and unbounded (`-inf`/`+inf`) box rows from a `QPDataTwoSidedInequality` problem. Builds a combined boolean mask across box, equality, and inequality bound segments, slices the non-box constraint block by active rows and columns, retrieves a cached sparse identity block for finite box bounds via `_direct_limit_model()`, and stacks them back into a compact `QPDataTwoSidedInequality`.

**Inherited Contract (`giskardpy.qp.qp_data.QPData.apply_filters`):** Applies filters to the QP data to remove constraints that have slack-variables
with 0 weight.

> **Warning:** With a `submatrix_cache`, the constraint matrices of the returned
    problem are valid only until the next call with the same cache.

**Parameters:**
- `submatrix_cache`: `SubmatrixCache | None` = `None` — May remember the filtered constraint matrices across calls; `None` filters them from scratch.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `QPDataTwoSidedInequality`, `sp.vstack`, `self._direct_limit_model`, `np.isfinite`, `len`, `np.ones`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.qp_data.QPData.apply_filters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `giskardpy.qp.qp_data.QPData.apply_filters`
- Test references: `test/giskardpy_test/test_qp/test_qp_data.py:593 (test_apply_filters_two_sided_inequality_with_box_and_inequality_rows)`, `test/giskardpy_test/test_qp/test_qp_data.py:614 (test_apply_filters_keeps_dof_columns_without_slack_two_sided_inequality)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:233 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`, `test/giskardpy_test/test_qp/test_submatrix_cache.py:232 (test_filtering_through_a_cache_gives_the_problem_of_every_control_cycle)`

#### `QPDataTwoSidedInequality._direct_limit_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L580-L594`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L580-L594) (15 LOC)

```python
def _direct_limit_model(self, *, dimensions_after_zero_filter: int, Ai_inf_filter: np.ndarray | None=None) -> sp.csc_matrix
```

**Explanation:** These models are often identical, yet the computation is expensive.

Caching to the rescue

**Parameters:**
- `dimensions_after_zero_filter`: `int`
- `Ai_inf_filter`: `np.ndarray | None` = `None`

**Returns:** `sp.csc_matrix`

**Implementation Details:**
- Key calls: `self._cached_eyes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:561 (QPDataTwoSidedInequality.apply_filters)`

#### `QPDataTwoSidedInequality._cached_eyes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data.py:L597-L604`](../../../../../../giskardpy/src/giskardpy/qp/qp_data.py#L597-L604) (8 LOC)

```python
@lru_cache
def _cached_eyes(self, *, dimensions: int) -> sp.csc_matrix
```

**Explanation:** Creates and caches identity or selection matrices for constraint models.

**Parameters:**
- `dimensions`: `int`

**Returns:** `sp.csc_matrix` — Returns `sp.csc_matrix((data, row_indices, col_indices))`.

**Implementation Details:**
- Key calls: `sp.csc_matrix`, `np.arange`, `np.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data.py:591 (QPDataTwoSidedInequality._direct_limit_model)`
