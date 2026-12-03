[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.qp_data_symbolic`

- **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py) (340 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 15 total functions/methods (14 active, 0 test-only, 1 unreferenced)

## Overview

Defines `QPVariableAccumulator` and `QPDataSymbolic`, which assemble the complete symbolic MPC quadratic program from `DegreeOfFreedomDecisionVariables`, `SystemDynamicsStrategy`, and all equality/inequality `EnforcementStrategy` blocks in `ConstraintCollection`. Produces concatenated symbolic cost vectors (`quadratic_weights`, `linear_weights`), box bounds, equality/inequality DOF and slack matrices, bound vectors, and aligned debug variable/row names.

## Contents

- **Classes:** [`QPVariableAccumulator`](#class-qpvariableaccumulator) (0 methods), [`QPDataSymbolic`](#class-qpdatasymbolic) (15 methods)

## Classes

### Class `QPVariableAccumulator`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L26-L51`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L26-L51) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

Collects the per-block cost weights, box bounds, and variable names of all decision and slack
variables while the QP is assembled, so the assembly logic stays free of hidden side effects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `quadratic_weights` | `list[Vector]` | `field(default_factory=list)` | The quadratic cost blocks, one per registered variable block. |
| `linear_weights` | `list[Vector]` | `field(default_factory=list)` | The linear cost blocks, one per registered variable block. |
| `box_lower_constraints` | `list[Vector]` | `field(default_factory=list)` | The lower box-bound blocks, one per registered variable block. |
| `box_upper_constraints` | `list[Vector]` | `field(default_factory=list)` | The upper box-bound blocks, one per registered variable block. |
| `free_variable_names` | `list[str]` | `field(default_factory=list)` | The names of all registered variables, in column order. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QPDataSymbolic`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L55-L340`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L55-L340) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 4 test

Takes free variables and constraints and converts them to a QP problem in the following format, depending on the
class attributes:
min_x 0.5 x^T H x + g^T x
s.t.  box_lower_constraints <= x <= box_upper_constraints     (box constraints)
      equality_matrix x <= equality_bounds          (equality constraints)
      inequality_lower_bounds <= inequality_matrix x <= inequality_upper_bounds  (lower/upper inequality constraints)

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | *(required)* | The degrees of freedom whose decision variables make up the non-slack part of the QP. |
| `constraint_collection` | `ConstraintCollection` | *(required)* | The equality and inequality constraints to encode into the QP. |
| `qp_controller_config` | `QPControllerConfig` | *(required)* | Controller configuration, e.g. prediction horizon and time step. |
| `quadratic_weights` | `Vector` | `field(init=False)` | Diagonal of the QP cost matrix H, for all decision and slack variables. |
| `linear_weights` | `Vector` | `field(init=False)` | The linear cost vector g, for all decision and slack variables. |
| `box_lower_constraints` | `Vector` | `field(init=False)` | Lower box bounds lb for all decision and slack variables. |
| `box_upper_constraints` | `Vector` | `field(init=False)` | Upper box bounds ub for all decision and slack variables. |
| `free_variable_names` | `list[str]` | `field(init=False)` | Names of all decision and slack variables, in column order. |
| `equality_matrix_degrees_of_freedom` | `Matrix` | `field(init=False)` | Equality constraint matrix block acting on the degree-of-freedom variables. |
| `equality_matrix_slack` | `Matrix` | `field(init=False)` | Equality constraint matrix block acting on the equality slack variables. |
| `equality_bounds` | `Vector` | `field(init=False)` | Right-hand side bounds of the equality constraints. |
| `equality_constraint_names` | `list[str]` | `field(init=False)` | Names of the equality constraints, in row order. |
| `inequality_matrix_degrees_of_freedom` | `Matrix` | `field(init=False)` | Inequality constraint matrix block acting on the degree-of-freedom variables. |
| `inequality_matrix_slack` | `Matrix` | `field(init=False)` | Inequality constraint matrix block acting on the inequality slack variables. |
| `inequality_lower_bounds` | `Vector` | `field(init=False)` | Lower bounds of the inequality constraints. |
| `inequality_upper_bounds` | `Vector` | `field(init=False)` | Upper bounds of the inequality constraints. |
| `inequality_constraint_names` | `list[str]` | `field(init=False)` | Names of the inequality constraints, in row order. |

#### `QPDataSymbolic._append_slack_block`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L140-L157`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L140-L157) (18 LOC)

```python
@staticmethod
def _append_slack_block(*, strategy: EnforcementStrategy, constraint_names: list[str], accumulator: QPVariableAccumulator) -> tuple[Matrix, Matrix]
```

**Explanation:** Appends the strategy's slack weights, box bounds, and names to the accumulator and the given
constraint-name list, and returns its constraint matrix and slack matrix.

**Parameters:**
- `strategy`: `EnforcementStrategy`
- `constraint_names`: `list[str]`
- `accumulator`: `QPVariableAccumulator`

**Returns:** `tuple[Matrix, Matrix]` — Returns `(strategy.create_matrix(), strategy.create_slack_matrix())`.

**Implementation Details:**
- Key calls: `strategy.create_matrix`, `strategy.create_slack_matrix`, `accumulator.free_variable_names.extend`, `constraint_names.extend`, `strategy.create_names`, `accumulator.box_upper_constraints.append`, `accumulator.box_lower_constraints.append`, `accumulator.linear_weights.append`, `accumulator.quadratic_weights.append`, `strategy.create_slack_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:220 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:253 (QPDataSymbolic._assemble_inequality_constraints)`

#### `QPDataSymbolic.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L159-L163`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L159-L163) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Orchestrates full symbolic QP assembly immediately upon dataclass creation. Seeds a `QPVariableAccumulator` with DOF decision-variable bounds and weights via `_collect_degree_of_freedom_limits()`, appends system dynamics and equality constraint blocks via `_assemble_equality_constraints()`, appends inequality constraint blocks via `_assemble_inequality_constraints()`, and concatenates all accumulated cost and box-bound vectors via `_store_box_constraints()`.

**Implementation Details:**
- Key calls: `self._store_box_constraints`, `self._assemble_inequality_constraints`, `self._assemble_equality_constraints`, `self._collect_degree_of_freedom_limits`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPDataSymbolic._collect_degree_of_freedom_limits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L165-L180`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L165-L180) (16 LOC)

```python
def _collect_degree_of_freedom_limits(self) -> QPVariableAccumulator
```

**Explanation:** Creates the variable accumulator seeded with the box bounds, weights, and names of the
degree-of-freedom decision variables.

**Returns:** `QPVariableAccumulator` — Returns `QPVariableAccumulator(quadratic_weights=[direct_limits.quadratic_weights], linear_weights=[direct_limits.linear_weights], box_lower_constraints=[direct_limits.lower_bounds], box_up`.

**Implementation Details:**
- Key calls: `QPVariableAccumulator`, `list`, `DegreeOfFreedomDecisionVariables(degrees_of_freedom=self.degrees_of_freedom, qp_controller_config=self.qp_controller_con`, `DegreeOfFreedomDecisionVariables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:160 (QPDataSymbolic.__post_init__)`

#### `QPDataSymbolic._instantiate_strategy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L182-L196`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L182-L196) (15 LOC)

```python
def _instantiate_strategy(self, *, enforcement_strategy: type[EnforcementStrategy], constraints: list[GiskardConstraint]) -> EnforcementStrategy
```

**Explanation:** Instantiates an enforcement strategy for a constraint block with this QP's degrees of
freedom and controller configuration.

**Parameters:**
- `enforcement_strategy`: `type[EnforcementStrategy]`
- `constraints`: `list[GiskardConstraint]`

**Returns:** `EnforcementStrategy` — Returns `enforcement_strategy(degrees_of_freedom=self.degrees_of_freedom, qp_controller_config=self.qp_controller_config, constraints=constraints)`.

**Implementation Details:**
- Key calls: `enforcement_strategy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:205 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:217 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:250 (QPDataSymbolic._assemble_inequality_constraints)`

#### `QPDataSymbolic._assemble_equality_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L198-L231`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L198-L231) (34 LOC)

```python
def _assemble_equality_constraints(self, *, accumulator: QPVariableAccumulator) -> None
```

**Explanation:** Builds the symbolic equality system starting unconditionally with `SystemDynamicsStrategy` (which adds no slack variables), followed by each strategy block returned by `constraint_collection.get_equality_constraint_blocks()`. Appends each block's slack limits/weights/names to `accumulator` via `_append_slack_block()`, vertically stacks DOF matrices (`sm.vstack`), diagonally stacks slack matrices (`sm.diag_stack`), and concatenates all equality RHS bounds.

**Contract (Docstring):** Builds and stores the equality constraint matrices, slack blocks, bounds, and row names,
starting with the system dynamics block and followed by the per-strategy equality blocks.

**Parameters:**
- `accumulator`: `QPVariableAccumulator`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.equality_bounds`, `self.equality_constraint_names`, `self.equality_matrix_degrees_of_freedom`, `self.equality_matrix_slack`
- Key calls: `sm.concatenate`, `sm.diag_stack`, `sm.vstack`, `self.constraint_collection.get_equality_constraint_blocks().items`, `self.constraint_collection.get_equality_constraint_blocks`, `self._instantiate_strategy`, `self._append_slack_block`, `degree_of_freedom_matrices.append`, `slack_matrices.append`, `bounds.append` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:161 (QPDataSymbolic.__post_init__)`

#### `QPDataSymbolic._assemble_inequality_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L233-L268`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L233-L268) (36 LOC)

```python
def _assemble_inequality_constraints(self, *, accumulator: QPVariableAccumulator) -> None
```

**Explanation:** Iterates over every strategy group in `constraint_collection.get_inequality_constraint_blocks()`, instantiates its `EnforcementStrategy`, registers its slack variables into `accumulator` via `_append_slack_block()`, and collects its DOF matrix, slack matrix, and lower/upper bound vectors. Stores vertically stacked DOF rows, diagonally stacked slack blocks, and concatenated bounds (yielding empty symbolic matrices/vectors when no inequality constraints exist).

**Contract (Docstring):** Builds and stores the inequality constraint matrices, slack blocks, lower/upper bounds,
and row names from the per-strategy inequality blocks.

**Parameters:**
- `accumulator`: `QPVariableAccumulator`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.inequality_constraint_names`, `self.inequality_lower_bounds`, `self.inequality_matrix_degrees_of_freedom`, `self.inequality_matrix_slack`, `self.inequality_upper_bounds`
- Key calls: `self._concatenate_blocks`, `self._diagonally_stack`, `self._stack_rows`, `self.constraint_collection.get_inequality_constraint_blocks().items`, `self.constraint_collection.get_inequality_constraint_blocks`, `self._instantiate_strategy`, `self._append_slack_block`, `degree_of_freedom_matrices.append`, `slack_matrices.append`, `lower_bounds.append` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:162 (QPDataSymbolic.__post_init__)`

#### `QPDataSymbolic._store_box_constraints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L270-L279`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L270-L279) (10 LOC)

```python
def _store_box_constraints(self, *, accumulator: QPVariableAccumulator) -> None
```

**Explanation:** Concatenates the accumulated box bounds, weights, and names into the QP's box constraint
fields.

**Parameters:**
- `accumulator`: `QPVariableAccumulator`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.box_lower_constraints`, `self.box_upper_constraints`, `self.free_variable_names`, `self.linear_weights`, `self.quadratic_weights`
- Key calls: `sm.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:163 (QPDataSymbolic.__post_init__)`

#### `QPDataSymbolic._stack_rows`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L282-L287`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L282-L287) (6 LOC)

```python
@staticmethod
def _stack_rows(*, blocks: list[Matrix]) -> Matrix
```

**Explanation:** Vertically stacks the constraint matrix blocks, returning an empty matrix when there are
no blocks.

**Parameters:**
- `blocks`: `list[Matrix]`

**Returns:** `Matrix` — Returns `sm.vstack(blocks) if blocks else sm.Matrix()`.

**Implementation Details:**
- Key calls: `sm.vstack`, `sm.Matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:263 (QPDataSymbolic._assemble_inequality_constraints)`

#### `QPDataSymbolic._diagonally_stack`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L290-L295`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L290-L295) (6 LOC)

```python
@staticmethod
def _diagonally_stack(*, blocks: list[Matrix]) -> Matrix
```

**Explanation:** Diagonally stacks the slack matrix blocks, returning an empty matrix when there are no
blocks.

**Parameters:**
- `blocks`: `list[Matrix]`

**Returns:** `Matrix` — Returns `sm.diag_stack(blocks) if blocks else sm.Matrix()`.

**Implementation Details:**
- Key calls: `sm.diag_stack`, `sm.Matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:266 (QPDataSymbolic._assemble_inequality_constraints)`

#### `QPDataSymbolic._concatenate_blocks`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L298-L302`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L298-L302) (5 LOC)

```python
@staticmethod
def _concatenate_blocks(*, blocks: list[Vector]) -> Vector
```

**Explanation:** Concatenates the bound blocks, returning an empty vector when there are no blocks.

**Parameters:**
- `blocks`: `list[Vector]`

**Returns:** `Vector` — Returns `sm.concatenate(*blocks) if blocks else sm.Vector()`.

**Implementation Details:**
- Key calls: `sm.concatenate`, `sm.Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:267 (QPDataSymbolic._assemble_inequality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:268 (QPDataSymbolic._assemble_inequality_constraints)`

#### `QPDataSymbolic.number_degrees_of_freedom`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L305-L309`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L305-L309) (5 LOC)

```python
@property
def number_degrees_of_freedom(self) -> int
```

**Explanation:** The number of degrees of freedom.

**Returns:** `int` — Returns `len(self.degrees_of_freedom)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `QPDataSymbolic.number_equality_slack_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L312-L316`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L312-L316) (5 LOC)

```python
@property
def number_equality_slack_variables(self) -> int
```

**Explanation:** The number of slack columns introduced by the equality constraints.

**Returns:** `int` — Returns `self.equality_matrix_slack.shape[1]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_factories.py:148 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:215 (QPDataExplicitFactory.evaluate)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:347 (QPDataTwoSidedInequalityFactory.evaluate)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:331 (QPDataSymbolic.number_slack_variables)`

#### `QPDataSymbolic.number_inequality_slack_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L319-L323`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L319-L323) (5 LOC)

```python
@property
def number_inequality_slack_variables(self) -> int
```

**Explanation:** The number of slack columns introduced by the inequality constraints.

**Returns:** `int` — Returns `self.inequality_matrix_slack.shape[1]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_factories.py:139 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:216 (QPDataExplicitFactory.evaluate)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:348 (QPDataTwoSidedInequalityFactory.evaluate)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:332 (QPDataSymbolic.number_slack_variables)`

#### `QPDataSymbolic.number_slack_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L326-L333`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L326-L333) (8 LOC)

```python
@property
def number_slack_variables(self) -> int
```

**Explanation:** The total number of slack columns.

**Returns:** `int` — Returns `self.number_equality_slack_variables + self.number_inequality_slack_variables`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:340 (QPDataSymbolic.number_non_slack_variables)`

#### `QPDataSymbolic.number_non_slack_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_symbolic.py:L336-L340`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_symbolic.py#L336-L340) (5 LOC)

```python
@property
def number_non_slack_variables(self) -> int
```

**Explanation:** The number of degree-of-freedom decision variable columns, i.e. all non-slack columns.

**Returns:** `int` — Returns `self.quadratic_weights.shape[0] - self.number_slack_variables`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:241 (QPController._number_of_degree_of_freedom_variables)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:123 (QuadraticProgramDebugger.quadratic_weight_filter)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:121 (QuadraticProgramDebugger.quadratic_weight_filter)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:218 (QuadraticProgramDebugger.degree_of_freedom_names)`
