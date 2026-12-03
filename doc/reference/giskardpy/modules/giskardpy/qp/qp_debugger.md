[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.qp_debugger`

- **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py) (233 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DebuggerColumn` and `QuadraticProgramDebugger`, which evaluate `QPDataSymbolic` against an optional solver output vector and materialize labeled `pandas.DataFrame` tables (`direct_limits`, `equality_constraints`, `equality_matrix`, `inequality_constraints`, `inequality_matrix`). Pads filtered solver solutions back to the full variable layout using `quadratic_weight_filter` and computes per-row slack residuals (`bounds - A_dof @ x_dof`) for interactive QP inspection.

## Contents

- **Classes:** [`DebuggerColumn`](#class-debuggercolumn) (0 methods), [`QuadraticProgramDebugger`](#class-quadraticprogramdebugger) (10 methods)

## Classes

### Class `DebuggerColumn`

**Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L15-L46`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L15-L46) | **Bases:** `StrEnum` | **Class references:** 11 prod, 0 test

Column labels for the debugger's pandas frames.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QuadraticProgramDebugger`

**Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L50-L233`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L50-L233) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

This class is designed to help you debug Giskard's quadratic programs (QP) by using names of constraints and
degrees of freedom to create panda arrays with names rows and columns.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `qp_data_symbolic` | `QPDataSymbolic` | *(required)* | The symbolic casadi expressions for computing the QP components. |
| `current_solution` | `np.ndarray \| None` | `field(default=None)` | The raw solver solution of the QP, None if there is none. |
| `padded_solution` | `np.ndarray` | `field(init=False)` | The solution expanded to the full decision-variable layout, with nan in filtered-out slots. |
| `direct_limits` | `pd.DataFrame` | `field(init=False)` | This panda array gives you insights into the decision variables of the QP. It contains columns for direct upper and lower bounds, last solution and weights. |
| `equality_constraints` | `pd.DataFrame` | `field(init=False)` | This panda array gives insight in the equality constraints. It contains columns for the equality bounds, the result of the equality matrix * decision variables (without slack), and the slack, which is essentially how much the constraints are violated. |
| `equality_matrix` | `pd.DataFrame` | `field(init=False)` | Panda array representing the equality constraint matrix. |
| `inequality_constraints` | `pd.DataFrame` | `field(init=False)` | Panda array giving insights into the inequality constraints. It contains columns for the inequality bounds, the result of the inequality matrix * decision variables (without slack), and the slack, which is essentially how much the constraints are violated. |
| `inequality_matrix` | `pd.DataFrame` | `field(init=False)` | Panda array representing the inequality constraint matrix. |

#### `QuadraticProgramDebugger.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L94-L95`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L94-L95) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes all inspection DataFrames immediately after construction by calling `self.update(current_solution=self.current_solution)`, populating `padded_solution`, `direct_limits`, `equality_constraints`, `equality_matrix`, `inequality_constraints`, and `inequality_matrix`.

**Implementation Details:**
- Key calls: `self.update`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QuadraticProgramDebugger.update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L97-L111`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L97-L111) (15 LOC)

```python
def update(self, *, current_solution: np.ndarray | None) -> None
```

**Explanation:** Updates the debugger with a new solution.

**Parameters:**
- `current_solution`: `np.ndarray | None`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.current_solution`, `self.padded_solution`
- Key calls: `self.create_inequality_constraints`, `self.create_equality_constraints`, `self.create_direct_limits`, `np.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:95 (QuadraticProgramDebugger.__post_init__)`

#### `QuadraticProgramDebugger.quadratic_weight_filter`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L114-L127`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L114-L127) (14 LOC)

```python
@property
def quadratic_weight_filter(self) -> np.ndarray
```

**Explanation:** Returns a filter for the quadratic weights.

**Returns:** `np.ndarray` — Returns `quadratic_weight_filter.astype(bool)`.

**Implementation Details:**
- Key calls: `quadratic_weight_filter.astype`, `self.qp_data_symbolic.quadratic_weights.evaluate`, `np.ones`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:106 (QuadraticProgramDebugger.update)`

#### `QuadraticProgramDebugger.create_direct_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L129-L143`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L129-L143) (15 LOC)

```python
def create_direct_limits(self) -> None
```

**Explanation:** Creates a panda array for decision variable insights.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.direct_limits`
- Key calls: `pd.DataFrame`, `self.qp_data_symbolic.box_lower_constraints.evaluate`, `self.qp_data_symbolic.box_upper_constraints.evaluate`, `self.qp_data_symbolic.quadratic_weights.evaluate`, `self.qp_data_symbolic.linear_weights.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:109 (QuadraticProgramDebugger.update)`

#### `QuadraticProgramDebugger.create_equality_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L145-L170`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L145-L170) (26 LOC)

```python
def create_equality_constraints(self) -> None
```

**Explanation:** Evaluates `qp_data_symbolic.equality_matrix_degrees_of_freedom` and `equality_bounds` numerically, multiplies the DOF matrix block by the non-slack slice of `padded_solution` to get `constraint_value_without_slack`, and computes the residual slack `bounds - constraint_value_without_slack`. Materializes labeled `pandas.DataFrame` views in `self.equality_constraints` and `self.equality_matrix` indexed by `equality_constraint_names` and `degree_of_freedom_names`.

**Contract (Docstring):** Creates panda arrays for equality constraint insights.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.equality_constraints`, `self.equality_matrix`
- Key calls: `pd.DataFrame`, `self.qp_data_symbolic.equality_bounds.evaluate`, `self.qp_data_symbolic.equality_matrix_degrees_of_freedom.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:110 (QuadraticProgramDebugger.update)`

#### `QuadraticProgramDebugger.create_inequality_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L172-L202`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L172-L202) (31 LOC)

```python
def create_inequality_constraints(self) -> None
```

**Explanation:** Evaluates `qp_data_symbolic.inequality_matrix_degrees_of_freedom`, `inequality_lower_bounds`, and `inequality_upper_bounds` numerically and multiplies the DOF matrix against `padded_solution` to compute un-slacked constraint values. Populates labeled `self.inequality_constraints` and `self.inequality_matrix` DataFrames when inequality constraints are present, or assigns empty `pd.DataFrame()` instances when there are none.

**Contract (Docstring):** Creates panda arrays for inequality constraint insights.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.inequality_constraints`, `self.inequality_matrix`
- Key calls: `len`, `pd.DataFrame`, `self.qp_data_symbolic.inequality_upper_bounds.evaluate`, `self.qp_data_symbolic.inequality_lower_bounds.evaluate`, `self.qp_data_symbolic.inequality_matrix_degrees_of_freedom.evaluate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:111 (QuadraticProgramDebugger.update)`

#### `QuadraticProgramDebugger.free_variable_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L205-L209`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L205-L209) (5 LOC)

```python
@property
def free_variable_names(self) -> list[str]
```

**Explanation:** Returns the names of all free variables.

**Returns:** `list[str]` — Returns `self.qp_data_symbolic.free_variable_names`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:141 (QuadraticProgramDebugger.create_direct_limits)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:217 (QuadraticProgramDebugger.degree_of_freedom_names)`

#### `QuadraticProgramDebugger.degree_of_freedom_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L212-L219`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L212-L219) (8 LOC)

```python
@property
def degree_of_freedom_names(self) -> list[str]
```

**Explanation:** Returns the names of the degree-of-freedom decision variables, excluding slack variables, in
the same column order that `DofLimits` uses to build the QP matrices.

**Returns:** `list[str]` — Returns `self.free_variable_names[:self.qp_data_symbolic.number_non_slack_variables]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:168 (QuadraticProgramDebugger.create_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:197 (QuadraticProgramDebugger.create_inequality_constraints)`

#### `QuadraticProgramDebugger.equality_constraint_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L222-L226`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L222-L226) (5 LOC)

```python
@property
def equality_constraint_names(self) -> list[str]
```

**Explanation:** Returns the names of all equality constraints.

**Returns:** `list[str]` — Returns `self.qp_data_symbolic.equality_constraint_names`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:162 (QuadraticProgramDebugger.create_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:167 (QuadraticProgramDebugger.create_equality_constraints)`

#### `QuadraticProgramDebugger.inequality_constraint_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_debugger.py:L229-L233`](../../../../../../giskardpy/src/giskardpy/qp/qp_debugger.py#L229-L233) (5 LOC)

```python
@property
def inequality_constraint_names(self) -> list[str]
```

**Explanation:** Returns the names of all inequality constraints.

**Returns:** `list[str]` — Returns `self.qp_data_symbolic.inequality_constraint_names`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_debugger.py:196 (QuadraticProgramDebugger.create_inequality_constraints)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:191 (QuadraticProgramDebugger.create_inequality_constraints)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:184 (QuadraticProgramDebugger.create_inequality_constraints)`
