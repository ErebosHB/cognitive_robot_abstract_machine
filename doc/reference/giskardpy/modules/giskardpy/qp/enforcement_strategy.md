[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.enforcement_strategy`

- **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py) (689 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 5 classes, 1 top-level functions, 40 total functions/methods (40 active, 0 test-only, 0 unreferenced)

## Overview

Defines `normalize_slack_weight` and the `EnforcementStrategy` hierarchy (`ExpressionEnforcementStrategy`, `IntegralStrategy`, `VelocityStrategy`, `SystemDynamicsStrategy`) that lower high-level `GiskardConstraint` blocks into symbolic QP matrices, diagonal slack blocks, `DirectLimits`, and bounds. `IntegralStrategy` encodes position/geometric tasks in a single horizon-integrated row with demand-compensated slack weights, `VelocityStrategy` enforces per-step Kronecker-expanded velocity rows, and `SystemDynamicsStrategy` embeds acceleration-eliminated semi-implicit Euler velocity/jerk integration constraints ending with two zero-velocity resting steps.

> **Module docstring:** Enforcement strategies that turn high-level constraints into QP matrix rows, slack
columns, and bounds (`EnforcementStrategy` and subclasses).

## Contents

- **Top-Level Functions:** [`normalize_slack_weight`](#normalize_slack_weight)
- **Classes:** [`EnforcementStrategy`](#class-enforcementstrategy) (10 methods), [`ExpressionEnforcementStrategy`](#class-expressionenforcementstrategy) (8 methods), [`IntegralStrategy`](#class-integralstrategy) (11 methods), [`VelocityStrategy`](#class-velocitystrategy) (5 methods), [`SystemDynamicsStrategy`](#class-systemdynamicsstrategy) (5 methods)

## Top-Level Functions

### `normalize_slack_weight`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L32-L43`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L32-L43) (12 LOC)

```python
def normalize_slack_weight(weight: Scalar, velocity_scale: sm.ScalarData, control_horizon: int=1) -> Scalar
```

**Explanation:** Scales a slack weight by its constraint's velocity scale, so that constraints of
different units become comparable.

The control horizon spreads the weight over the time steps a constraint is active.

**Parameters:**
- `weight`: `Scalar`
- `velocity_scale`: `sm.ScalarData`
- `control_horizon`: `int` = `1`

**Returns:** `Scalar` — Returns `weight * (1 / (sm.Scalar(velocity_scale) ** 2 * control_horizon))`.

**Implementation Details:**
- Key calls: `sm.Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:309 (IntegralStrategy.create_slack_variables)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:298 (IntegralStrategy.create_slack_variables)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:515 (VelocityStrategy.create_slack_variables)`

## Classes

### Class `EnforcementStrategy`

**Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L47-L141`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L47-L141) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 0 test

Turns a block of constraints into the QP building blocks that enforce them: the
constraint matrix over the free variables, the slack columns and their limits, the
bounds, and the row names.

Subclasses define how a constraint is mapped onto the prediction horizon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degrees_of_freedom` | `list[DegreeOfFreedom]` | *(required)* | Free variables of the robot the constraints act on. |
| `constraints` | `list[GiskardConstraint]` | *(required)* | Constraints enforced by this strategy. |
| `qp_controller_config` | `QPControllerConfig` | *(required)* | Controller configuration providing horizon length and time step. |

#### `EnforcementStrategy.create_matrix`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L72-L76`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L72-L76) (5 LOC)

```python
@abstractmethod
def create_matrix(self) -> Matrix
```

**Explanation:** Builds the constraint matrix mapping the free variables onto the constraint
rows.

**Returns:** `Matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.create_matrix`, `giskardpy.qp.enforcement_strategy.VelocityStrategy.create_matrix`, `giskardpy.qp.enforcement_strategy.SystemDynamicsStrategy.create_matrix`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:157 (QPDataSymbolic._append_slack_block)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:208 (QPDataSymbolic._assemble_equality_constraints)`

#### `EnforcementStrategy.create_slack_matrix`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L79-L82`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L79-L82) (4 LOC)

```python
@abstractmethod
def create_slack_matrix(self) -> Matrix
```

**Explanation:** Builds the matrix coupling the slack variables to the constraint rows.

**Returns:** `Matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.create_slack_matrix`, `giskardpy.qp.enforcement_strategy.VelocityStrategy.create_slack_matrix`, `giskardpy.qp.enforcement_strategy.SystemDynamicsStrategy.create_slack_matrix`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:157 (QPDataSymbolic._append_slack_block)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:209 (QPDataSymbolic._assemble_equality_constraints)`

#### `EnforcementStrategy.create_names`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L85-L88`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L85-L88) (4 LOC)

```python
@abstractmethod
def create_names(self) -> list[str]
```

**Explanation:** Creates a debug name for every constraint row.

**Returns:** `list[str]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.create_names`, `giskardpy.qp.enforcement_strategy.VelocityStrategy.create_names`, `giskardpy.qp.enforcement_strategy.SystemDynamicsStrategy.create_names`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:155 (QPDataSymbolic._append_slack_block)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:211 (QPDataSymbolic._assemble_equality_constraints)`

#### `EnforcementStrategy.create_slack_variables`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L91-L95`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L91-L95) (5 LOC)

```python
@abstractmethod
def create_slack_variables(self) -> DirectLimits
```

**Explanation:** Creates the limits and weights of the slack variables introduced by this
strategy.

**Returns:** `DirectLimits`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.create_slack_variables`, `giskardpy.qp.enforcement_strategy.VelocityStrategy.create_slack_variables`, `giskardpy.qp.enforcement_strategy.SystemDynamicsStrategy.create_slack_variables`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:150 (QPDataSymbolic._append_slack_block)`

#### `EnforcementStrategy.number_of_free_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L98-L102`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L98-L102) (5 LOC)

```python
@property
def number_of_free_variables(self) -> int
```

**Explanation:** Number of degrees of freedom controlled by this strategy.

**Returns:** `int` — Returns `len(self.degrees_of_freedom)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (16 sites) (cross-pkg: 0, intra-pkg: 16, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:109 (EnforcementStrategy.number_of_velocity_columns)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:119 (EnforcementStrategy.number_of_jerk_columns)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:649 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:642 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:640 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:639 (SystemDynamicsStrategy.create_matrix)` (+10 more)

#### `EnforcementStrategy.number_of_velocity_columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L105-L111`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L105-L111) (7 LOC)

```python
@property
def number_of_velocity_columns(self) -> int
```

**Explanation:** Number of velocity decision variable columns across the horizon.

**Returns:** `int` — Returns `self.number_of_free_variables * (self.qp_controller_config.prediction_horizon - 2)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:614 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:647 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:646 (SystemDynamicsStrategy.create_matrix)`

#### `EnforcementStrategy.number_of_jerk_columns`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L114-L120`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L114-L120) (7 LOC)

```python
@property
def number_of_jerk_columns(self) -> int
```

**Explanation:** Number of jerk decision variable columns across the horizon.

**Returns:** `int` — Returns `self.number_of_free_variables * self.qp_controller_config.prediction_horizon`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:262 (IntegralStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:480 (VelocityStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:614 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:613 (SystemDynamicsStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:658 (SystemDynamicsStrategy.create_slack_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:680 (SystemDynamicsStrategy.create_equality_bounds)`

#### `EnforcementStrategy.position_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L123-L127`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L123-L127) (5 LOC)

```python
@property
def position_variables(self) -> Vector
```

**Explanation:** Symbolic position variables of the degrees of freedom.

**Returns:** `Vector` — Returns `Vector([dof.variables.position for dof in self.degrees_of_freedom])`.

**Implementation Details:**
- Key calls: `Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:254 (IntegralStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:466 (VelocityStrategy.create_matrix)`

#### `EnforcementStrategy.velocity_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L130-L134`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L130-L134) (5 LOC)

```python
@property
def velocity_variables(self) -> Vector
```

**Explanation:** Symbolic velocity variables of the degrees of freedom.

**Returns:** `Vector` — Returns `Vector([dof.variables.velocity for dof in self.degrees_of_freedom])`.

**Implementation Details:**
- Key calls: `Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:682 (SystemDynamicsStrategy.create_equality_bounds)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:687 (SystemDynamicsStrategy.create_equality_bounds)`

#### `EnforcementStrategy.acceleration_variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L137-L141`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L137-L141) (5 LOC)

```python
@property
def acceleration_variables(self) -> Vector
```

**Explanation:** Symbolic acceleration variables of the degrees of freedom.

**Returns:** `Vector` — Returns `Vector([dof.variables.acceleration for dof in self.degrees_of_freedom])`.

**Implementation Details:**
- Key calls: `Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:683 (SystemDynamicsStrategy.create_equality_bounds)`

### Class `ExpressionEnforcementStrategy`

**Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L145-L217`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L145-L217) | **Bases:** `EnforcementStrategy`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Base for strategies that map per-constraint expressions onto QP rows and read their
bounds through a getter.

Provides the inequality and equality bound builders shared by the expression-based
strategies.

#### `ExpressionEnforcementStrategy.create_bounds`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L155-L159`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L155-L159) (5 LOC)

```python
@abstractmethod
def create_bounds(self, *, bounds_getter: Callable[..., Scalar]) -> Vector
```

**Explanation:** Builds the constraint bounds, reading the relevant bound of each constraint via
the getter.

**Parameters:**
- `bounds_getter`: `Callable[..., Scalar]`

**Returns:** `Vector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.create_bounds`, `giskardpy.qp.enforcement_strategy.VelocityStrategy.create_bounds`
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:190 (ExpressionEnforcementStrategy.create_lower_bounds)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:197 (ExpressionEnforcementStrategy.create_upper_bounds)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:204 (ExpressionEnforcementStrategy.create_equality_bounds)`

#### `ExpressionEnforcementStrategy.lower_bound_of_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L161-L167`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L161-L167) (7 LOC)

```python
def lower_bound_of_constraint(self, *, constraint: GiskardInequalityConstraint) -> Scalar
```

**Explanation:** The lower bound this strategy enforces for an inequality constraint.

**Parameters:**
- `constraint`: `GiskardInequalityConstraint`

**Returns:** `Scalar` — Returns `constraint.lower_bound`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.lower_bound_of_constraint`
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:190 (ExpressionEnforcementStrategy.create_lower_bounds)`

#### `ExpressionEnforcementStrategy.upper_bound_of_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L169-L175`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L169-L175) (7 LOC)

```python
def upper_bound_of_constraint(self, *, constraint: GiskardInequalityConstraint) -> Scalar
```

**Explanation:** The upper bound this strategy enforces for an inequality constraint.

**Parameters:**
- `constraint`: `GiskardInequalityConstraint`

**Returns:** `Scalar` — Returns `constraint.upper_bound`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.upper_bound_of_constraint`
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:197 (ExpressionEnforcementStrategy.create_upper_bounds)`

#### `ExpressionEnforcementStrategy.equality_bound_of_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L177-L183`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L177-L183) (7 LOC)

```python
def equality_bound_of_constraint(self, *, constraint: GiskardEqualityConstraint) -> Scalar
```

**Explanation:** The bound this strategy enforces for an equality constraint.

**Parameters:**
- `constraint`: `GiskardEqualityConstraint`

**Returns:** `Scalar` — Returns `constraint.bound`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.enforcement_strategy.IntegralStrategy.equality_bound_of_constraint`
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:204 (ExpressionEnforcementStrategy.create_equality_bounds)`

#### `ExpressionEnforcementStrategy.create_lower_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L185-L190`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L185-L190) (6 LOC)

```python
def create_lower_bounds(self) -> Vector
```

**Explanation:** Builds the lower bounds of the inequality constraints.

**Returns:** `Vector` — Returns `self.create_bounds(bounds_getter=self.lower_bound_of_constraint)`.

**Implementation Details:**
- Key calls: `self.create_bounds`, `self._require_constraint_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:260 (QPDataSymbolic._assemble_inequality_constraints)`
- Test references: `test/giskardpy_test/test_qp/test_integral_bound_caps.py:337 (pull_of_a_violated_lower_bound)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:317 (test_integral_strategy_with_inequality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:372 (test_integral_strategy_caps_what_an_inequality_demands)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:388 (test_integral_strategy_keeps_what_an_inequality_permits)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:420 (test_velocity_strategy_builds_inequality_blocks)` (+1 more)

#### `ExpressionEnforcementStrategy.create_upper_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L192-L197`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L192-L197) (6 LOC)

```python
def create_upper_bounds(self) -> Vector
```

**Explanation:** Builds the upper bounds of the inequality constraints.

**Returns:** `Vector` — Returns `self.create_bounds(bounds_getter=self.upper_bound_of_constraint)`.

**Implementation Details:**
- Key calls: `self.create_bounds`, `self._require_constraint_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:261 (QPDataSymbolic._assemble_inequality_constraints)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:318 (test_integral_strategy_with_inequality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:373 (test_integral_strategy_caps_what_an_inequality_demands)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:389 (test_integral_strategy_keeps_what_an_inequality_permits)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:421 (test_velocity_strategy_builds_inequality_blocks)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:447 (test_inequality_bounds_on_equality_strategy_raise)`

#### `ExpressionEnforcementStrategy.create_equality_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L199-L204`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L199-L204) (6 LOC)

```python
def create_equality_bounds(self) -> Vector
```

**Explanation:** Builds the bounds of the equality constraints.

**Returns:** `Vector` — Returns `self.create_bounds(bounds_getter=self.equality_bound_of_constraint)`.

**Implementation Details:**
- Key calls: `self.create_bounds`, `self._require_constraint_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:210 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:227 (QPDataSymbolic._assemble_equality_constraints)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:48 (capped_equality_bounds)`, `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:303 (enforced_goal)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:280 (test_integral_strategy_with_equality_constraints)`

#### `ExpressionEnforcementStrategy._require_constraint_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L206-L217`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L206-L217) (12 LOC)

```python
def _require_constraint_type(self, *, expected: type[GiskardConstraint]) -> None
```

**Explanation:** Ensures every constraint handled by this strategy is of the expected type.

**Parameters:**
- `expected`: `type[GiskardConstraint]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `ConstraintTypeMismatchError`, `type`
- Raises: `ConstraintTypeMismatchError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:189 (ExpressionEnforcementStrategy.create_lower_bounds)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:196 (ExpressionEnforcementStrategy.create_upper_bounds)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:203 (ExpressionEnforcementStrategy.create_equality_bounds)`

### Class `IntegralStrategy`

**Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L221-L420`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L221-L420) | **Bases:** `ExpressionEnforcementStrategy` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 16 test

Enforces a constraint on the integral of an expression's derivative over the prediction
horizon, so a single row covers the whole horizon.

Equality constraints have the form:
.. math::
    f(q) = b

where

.. math::

    target - f = \Delta t \  \sum_{k=0}^{N-3} J_{f} + \Delta t \epsilon

::

    |   k1   |   k2   |   k1   |   k2   |   k1   |   k2   | prediction horizon
    |v1 v2 v3|v1 v2 v3|j1 j2 j3|j1 j2 j3|   eps  |   eps  | free variables / slack
    |--------+--------+--------+--------+--------+--------|
    |  J1*dt |  J1*dt |  J3*dt | J3*dt  |   dt   |   dt   |
    |-----------------------------------------------------|

#### `IntegralStrategy.create_matrix`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L245-L265`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L245-L265) (21 LOC)

```python
def create_matrix(self) -> Matrix
```

**Explanation:** Builds the constraint matrix by repeating the expression jacobian across the
velocity horizon and padding the jerk columns with zeros.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `sm.hstack`, `range`, `sm.Matrix.zeros`, `sm.Vector([c.expression for c in self.constraints]).jacobian`, `sm.Vector`, `self.qp_controller_config.control_time_step.total_seconds`, `len`, `sm.Matrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_matrix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_matrix`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:277 (test_integral_strategy_with_equality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:313 (test_integral_strategy_with_inequality_constraints)`

#### `IntegralStrategy.create_slack_matrix`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L267-L278`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L267-L278) (12 LOC)

```python
def create_slack_matrix(self) -> Matrix
```

**Explanation:** Builds the diagonal slack matrix with one slack variable per constraint.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `sm.Matrix.diag`, `self.qp_controller_config.control_time_step.total_seconds`, `len`, `sm.Matrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_matrix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_matrix`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:289 (test_integral_strategy_with_equality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:328 (test_integral_strategy_with_inequality_constraints)`

#### `IntegralStrategy.create_slack_variables`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L280-L318`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L280-L318) (39 LOC)

```python
def create_slack_variables(self) -> DirectLimits
```

**Explanation:** Constructs a `DirectLimits` bundle containing one slack variable per constraint in `self.constraints`, bounded by `lower_slack_limit` and `upper_slack_limit` and named after each constraint. Normalizes both quadratic and linear slack weights via `normalize_slack_weight(..., velocity_scale, control_horizon)` and multiplies each quadratic weight by `demand_compensation_of_constraint()` so competing constraints pull strictly according to their configured weights rather than their cruise velocities.

**Contract (Docstring):** Creates one slack variable per constraint, bounded by the constraint's slack
limits, with normalized weights.

A quadratic weight is also scaled by `demand_compensation_of_constraint`,
so that only the weight decides how hard a constraint pulls against others, not
its cruise velocity.

**Returns:** `DirectLimits`

**Implementation Details:**
- Key calls: `DirectLimits`, `Vector`, `normalize_slack_weight`, `self.demand_compensation_of_constraint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_variables) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_variables`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:302 (enforced_goal)`, `test/giskardpy_test/test_qp/test_integral_bound_caps.py:336 (pull_of_a_violated_lower_bound)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:281 (test_integral_strategy_with_equality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:319 (test_integral_strategy_with_inequality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:658 (test_integral_strategy_bounds_slack_by_the_slack_limits_of_the_constraint)`

#### `IntegralStrategy.demand_compensation_of_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L320-L344`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L320-L344) (25 LOC)

```python
def demand_compensation_of_constraint(self, *, constraint: GiskardConstraint) -> Scalar
```

**Explanation:** Computes a dimensionless symbolic multiplier equal to `kept_fraction(velocity_scale * horizon_time) / kept_fraction(reachable_change)` (defaulting to `1` via `safe_division` on `0/0`). Because `IntegralStrategy` caps demands at `cruise_velocity`, a slower cruise velocity would otherwise shrink the slack residual and weaken the constraint's quadratic pull against competing tasks; this factor scales the quadratic weight up for slower constraints and down for faster ones while evaluating to `1` once the error lies within reach.

**Contract (Docstring):** The factor that makes a demand capped by the constraint's cruise velocity pull
as hard as the same demand capped by its velocity scale sustained over the
control horizon would.

It is 1 for a demand within reach of the cruise velocity. Beyond it, a slower
constraint demands less motion and its weight is raised by as much, and a faster
one's lowered.

**Parameters:**
- `constraint`: `GiskardConstraint`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `constraint.kept_fraction_of_demand(reachable_change=change_at_velocity_scale).safe_division`, `constraint.kept_fraction_of_demand`, `self.reachable_change_of_constraint`, `self.change_within_control_horizon`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:303 (IntegralStrategy.create_slack_variables)`

#### `IntegralStrategy.reachable_change_of_constraint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L346-L359`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L346-L359) (14 LOC)

```python
def reachable_change_of_constraint(self, *, constraint: GiskardConstraint) -> Scalar
```

**Explanation:** The largest change of a constraint's expression that may be demanded within the
control horizon: the change the robot executes at the constraint's cruise
velocity, see `QPControllerConfig.executed_to_mean_velocity_ratio`.

**Parameters:**
- `constraint`: `GiskardConstraint`

**Returns:** `Scalar` — Returns `self.change_within_control_horizon(velocity=constraint.cruise_velocity) / self.qp_controller_config.executed_to_mean_velocity_ratio`.

**Implementation Details:**
- Key calls: `self.change_within_control_horizon`, `MissingCruiseVelocityError`
- Raises: `MissingCruiseVelocityError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:339 (IntegralStrategy.demand_compensation_of_constraint)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:382 (IntegralStrategy.lower_bound_of_constraint)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:395 (IntegralStrategy.upper_bound_of_constraint)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:407 (IntegralStrategy.equality_bound_of_constraint)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_constraint_builders.py:44 (capped_equality_bounds)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:282 (test_integral_strategy_with_equality_constraints)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:368 (test_integral_strategy_caps_what_an_inequality_demands)`

#### `IntegralStrategy.change_within_control_horizon`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L361-L370`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L361-L370) (10 LOC)

```python
def change_within_control_horizon(self, *, velocity: sm.ScalarData) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `velocity`: `sm.ScalarData`

**Returns:** `Scalar` — How far an expression changes within the control horizon at the given velocity.

**Implementation Details:**
- Key calls: `sm.Scalar`, `self.qp_controller_config.control_time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:332 (IntegralStrategy.demand_compensation_of_constraint)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:357 (IntegralStrategy.reachable_change_of_constraint)`

#### `IntegralStrategy.lower_bound_of_constraint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L372-L383`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L372-L383) (12 LOC)

```python
def lower_bound_of_constraint(self, *, constraint: GiskardInequalityConstraint) -> Scalar
```

**Explanation:** A positive lower bound demands motion, so it is capped to the reachable change.

A negative one only permits motion and is kept, however far away it is.

**Parameters:**
- `constraint`: `GiskardInequalityConstraint`

**Returns:** `Scalar` — Returns `sm.min(constraint.lower_bound, self.reachable_change_of_constraint(constraint=constraint))`.

**Implementation Details:**
- Key calls: `sm.min`, `self.reachable_change_of_constraint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.lower_bound_of_constraint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.lower_bound_of_constraint`

#### `IntegralStrategy.upper_bound_of_constraint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L385-L396`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L385-L396) (12 LOC)

```python
def upper_bound_of_constraint(self, *, constraint: GiskardInequalityConstraint) -> Scalar
```

**Explanation:** A negative upper bound demands motion, so it is capped to the reachable change.

A positive one only permits motion and is kept, however far away it is.

**Parameters:**
- `constraint`: `GiskardInequalityConstraint`

**Returns:** `Scalar` — Returns `sm.max(constraint.upper_bound, -self.reachable_change_of_constraint(constraint=constraint))`.

**Implementation Details:**
- Key calls: `sm.max`, `self.reachable_change_of_constraint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.upper_bound_of_constraint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.upper_bound_of_constraint`

#### `IntegralStrategy.equality_bound_of_constraint`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L398-L408`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L398-L408) (11 LOC)

```python
def equality_bound_of_constraint(self, *, constraint: GiskardEqualityConstraint) -> Scalar
```

**Explanation:** An equality bound always demands motion, so it is capped to the reachable change
by the constraint's own bound cap.

**Parameters:**
- `constraint`: `GiskardEqualityConstraint`

**Returns:** `Scalar` — Returns `constraint.bound_cap.cap_bound(bound=constraint.bound, reachable_change=self.reachable_change_of_constraint(constraint=constraint))`.

**Implementation Details:**
- Key calls: `constraint.bound_cap.cap_bound`, `self.reachable_change_of_constraint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.equality_bound_of_constraint) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.equality_bound_of_constraint`

#### `IntegralStrategy.create_bounds`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L410-L414`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L410-L414) (5 LOC)

```python
def create_bounds(self, *, bounds_getter: Callable[..., Scalar]) -> Vector
```

**Explanation:** Builds the bounds, one per constraint.

**Parameters:**
- `bounds_getter`: `Callable[..., Scalar]`

**Returns:** `Vector` — Returns `Vector([bounds_getter(constraint=c) for c in self.constraints])`.

**Implementation Details:**
- Key calls: `Vector`, `bounds_getter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.create_bounds) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.create_bounds`

#### `IntegralStrategy.create_names`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L416-L420`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L416-L420) (5 LOC)

```python
def create_names(self) -> list[str]
```

**Explanation:** Returns the constraint names, one row per constraint.

**Returns:** `list[str]` — Returns `[c.name for c in self.constraints]`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_names`

### Class `VelocityStrategy`

**Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L424-L550`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L424-L550) | **Bases:** `ExpressionEnforcementStrategy` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

The constraint will be applied to the derivative of the expression.
Position constraints are implemented by constraining the integral of the expressions' derivative over a prediction horizon.
All other constraints are applied directly to that derivative of the expression.
As a result, position constraints are cheaper, as they only require a single constraint.

Equality constraints have the form:
.. math::
    f(q) = b

where

.. math::

    target - f = \Delta t \ \sum_{k=0}^{N-1} J_{f}

::

    |   t1   |   t2   |   t3   |   t1   |   t2   |   t3   |   t1   |   t2   |   t3   | prediction horizon
    |v1 v2 v3|v1 v2 v3|v1 v2 v3|a1 a2 a3|a1 a2 a3|a1 a2 a3|j1 j2 j3|j1 j2 j3|j1 j2 j3| free variables
    |--------------------------------------------------------------------------------|
    |  Jv*dt |        |        |  Ja*dt |        |        |  Jj*dt |        |        |
    |  Jv*dt |        |        |  Ja*dt |        |        |  Jj*dt |        |        |
    |--------------------------------------------------------------------------------|
    |        |  Jv*dt |        |        |  Ja*dt |        |        |  Jj*dt |        |
    |        |  Jv*dt |        |        |  Ja*dt |        |        |  Jj*dt |        |
    |--------------------------------------------------------------------------------|

#### `VelocityStrategy.create_matrix`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L454-L483`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L454-L483) (30 LOC)

```python
def create_matrix(self) -> Matrix
```

**Explanation:** Builds the symbolic constraint matrix applying the constraint expression Jacobian independently at each velocity step of the control horizon (`prediction_horizon - 2`). Computes `J * dt` over `position_variables`, forms a block-diagonal replication across velocity steps via Kronecker product (`eye.kron(other=jacobian)`), and horizontally pads the trailing `number_of_jerk_columns` with zeros; returns an empty `sm.Matrix()` if no velocity rows exist.

**Contract (Docstring):** Builds the constraint matrix applying the expression jacobian at each velocity
step of the horizon, padding the jerk columns with zeros.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `sm.hstack`, `sm.Matrix.zeros`, `eye.kron`, `sm.Matrix.eye`, `sm.Vector([c.expression for c in self.constraints]).jacobian`, `sm.Vector`, `self.qp_controller_config.control_time_step.total_seconds`, `sm.Matrix`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_matrix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_matrix`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:417 (test_velocity_strategy_builds_inequality_blocks)`

#### `VelocityStrategy.create_slack_matrix`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L485-L498`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L485-L498) (14 LOC)

```python
def create_slack_matrix(self) -> Matrix
```

**Explanation:** Builds the diagonal slack matrix with one slack variable per constraint and
velocity step.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `sm.Matrix.eye`, `self.qp_controller_config.control_time_step.total_seconds`, `sum`, `len`, `sm.Matrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_matrix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_matrix`

#### `VelocityStrategy.create_slack_variables`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L500-L527`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L500-L527) (28 LOC)

```python
def create_slack_variables(self) -> DirectLimits
```

**Explanation:** Iterates over every `(step, constraint)` pair across `range(control_horizon)` and creates one slack variable per row with bounds `[lower_slack_limit, upper_slack_limit]`, normalized quadratic weight `normalize_slack_weight(quadratic_weight, velocity_scale)` (with `control_horizon=1` since each step has its own row), raw `linear_weight`, and step-prefixed debug name `t{step:03}/{constraint.name}`.

**Contract (Docstring):** Creates one slack variable per constraint and velocity step with normalized
weights.

**Returns:** `DirectLimits`

**Implementation Details:**
- Key calls: `DirectLimits`, `sm.Vector`, `range`, `lower_slack.append`, `upper_slack.append`, `quadratic_weights.append`, `normalize_slack_weight`, `linear_weights.append`, `names.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_variables) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_variables`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:418 (test_velocity_strategy_builds_inequality_blocks)`

#### `VelocityStrategy.create_bounds`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L529-L540`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L529-L540) (12 LOC)

```python
def create_bounds(self, *, bounds_getter: Callable[..., Scalar]) -> Vector
```

**Explanation:** Builds the bounds, one per constraint and control step.

**Parameters:**
- `bounds_getter`: `Callable[..., Scalar]`

**Returns:** `Vector` — Returns `Vector(bounds)`.

**Implementation Details:**
- Key calls: `Vector`, `range`, `bounds.append`, `bounds_getter`, `self.qp_controller_config.control_time_step.total_seconds`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.create_bounds) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.ExpressionEnforcementStrategy.create_bounds`

#### `VelocityStrategy.create_names`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L542-L550`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L542-L550) (9 LOC)

```python
def create_names(self) -> list[str]
```

**Explanation:** Creates a name per constraint and control step, prefixed with the time step.

**Returns:** `list[str]` — Returns `names`.

**Implementation Details:**
- Key calls: `range`, `names.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_names`

### Class `SystemDynamicsStrategy`

**Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L554-L689`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L554-L689) | **Bases:** `EnforcementStrategy` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

The constraints produced by this class describe the discrete-time relationships between variables
in the prediction horizon :math:`N` using a semi-implicit euler integration method:

.. math::

    v_k = v_{k-1} + a_{k} \, \Delta t

    a_k = a_{k-1} + j_{k} \, \Delta t

Where v, a and j are velocity, acceleration and jerk, respectively, and k is the time step.
Acceleration variables are removed using substitution.
The first two rows links the MPC to the current state:

.. math::

    -v_{c} - a_{c} \, \Delta t = -v_0 + j_0 \, \Delta t^2

    v_{c} = - v_1 + 2 v_0 + j_1 \, \Delta t^2

Rows from 2 until k-2 have this form:

.. math::

    0 = - v_k + 2 v_{k-1} - v_{k-2} + j_k \, \Delta t^2

The final two rows have this form:

.. math::

    0 = 2 v_{k-1} - v_{k-2} + j_k \, \Delta t^2

    0 = - v_{k-2} + j_k \, \Delta t^2

For a prediction horizon of 5 with 1 degree of freedom, the matrix looks like this:

::

    |  equality_bounds |   |           equality constraint matrix          |   |    v_0    |
    |------------------|   |-----------------------------------------------|   |    v_1    |
    | - v_c - a_c * dt |   | -1  |     |     |  1  |     |     |     |     |   |    v_2    |
    |       v_c        |   |  2  | -1  |     |     |  1  |     |     |     |   | j_0*dt**2 |
    |        0         | = | -1  |  2  | -1  |     |     |  1  |     |     | @ | j_1*dt**2 |
    |        0         |   |     | -1  |  2  |     |     |     |  1  |     |   | j_2*dt**2 |
    |        0         |   |     |     | -1  |     |     |     |     |  1  |   | j_3*dt**2 |
    |------------------|   |-----------------------------------------------|   | j_4*dt**2 |

This means that the QP does not optimize jerk, but jerk :math:`*\Delta t^2`, this improves the conditioning of the
constraint matrix, which helps some solvers.

#### `SystemDynamicsStrategy.create_matrix`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L606-L652`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L606-L652) (47 LOC)

```python
def create_matrix(self) -> Matrix
```

**Explanation:** Constructs the constant equality constraint matrix linking velocity decision variables (`v_0..v_{N-3}`) and scaled jerk decision variables (`j_0*dt^2..j_{N-1}*dt^2`) across `prediction_horizon` steps under acceleration-eliminated semi-implicit Euler integration. Populates block-Toeplitz diagonal stencils (`-I` at `k`, `+2I` at `k-1`, `-I` at `k-2`) across the velocity columns and an identity block `+I` across the jerk columns, implicitly enforcing zero velocity on the final two resting steps (`k = N-2, N-1`).

**Contract (Docstring):** Builds the equality matrix encoding the velocity, acceleration, and jerk
integration over the horizon.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `sm.Matrix`, `range`, `np.eye`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_matrix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_matrix`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:206 (test_mpc_model)`

#### `SystemDynamicsStrategy.create_slack_matrix`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L654-L658`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L654-L658) (5 LOC)

```python
def create_slack_matrix(self) -> Matrix
```

**Explanation:** Returns an empty slack matrix, as the system dynamics need no slack variables.

**Returns:** `Matrix` — Returns `sm.Matrix.zeros(rows=self.number_of_jerk_columns, columns=0)`.

**Implementation Details:**
- Key calls: `sm.Matrix.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_matrix) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_matrix`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:251 (test_mpc_model)`

#### `SystemDynamicsStrategy.create_slack_variables`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L660-L664`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L660-L664) (5 LOC)

```python
def create_slack_variables(self) -> DirectLimits
```

**Explanation:** Returns empty limits, as the system dynamics introduce no slack variables.

**Returns:** `DirectLimits` — Returns `DirectLimits.empty()`.

**Implementation Details:**
- Key calls: `DirectLimits.empty`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_variables) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_slack_variables`

#### `SystemDynamicsStrategy.create_names`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L666-L674`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L666-L674) (9 LOC)

```python
def create_names(self) -> list[str]
```

**Explanation:** Creates a name for every velocity/jerk integration row.

**Returns:** `list[str]` — Returns `names`.

**Implementation Details:**
- Key calls: `range`, `names.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_names) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.enforcement_strategy.EnforcementStrategy.create_names`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:187 (test_mpc_model)`

#### `SystemDynamicsStrategy.create_equality_bounds`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/enforcement_strategy.py:L676-L689`](../../../../../../giskardpy/src/giskardpy/qp/enforcement_strategy.py#L676-L689) (14 LOC)

```python
def create_equality_bounds(self) -> Vector
```

**Explanation:** Builds the equality bounds linking the first horizon steps to the current state.

**Returns:** `Vector` — Returns `res`.

**Implementation Details:**
- Key calls: `self.qp_controller_config.control_time_step.total_seconds`, `sm.Vector.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:210 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:227 (QPDataSymbolic._assemble_equality_constraints)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:186 (test_mpc_model)`
