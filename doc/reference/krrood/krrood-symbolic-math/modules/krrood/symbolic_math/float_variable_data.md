[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-symbolic-math`)](../../../README.md)

# Module `krrood.symbolic_math.float_variable_data`

- **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py) (173 lines)
- **Package / Subpackage:** `krrood/krrood-symbolic-math`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FloatVariableData` and `BoundArgument` to pack dynamic `FloatVariable` values into a single contiguous `np.float64` buffer for zero-copy evaluation of compiled CasADi functions. Supports expression registration (`register_expression`, tagging each expression with `__FLOAT_VARIABLE_INDEX__` and wiring per-variable `resolve` closures), live updates (`set_value`, `get_value`, `mapping`), and automatic re-binding of compiled function memoryviews (`bind_argument`) whenever new registrations grow and reallocate `self.data`. Heavily used cross-package by `cramph`, `giskardpy`, and `coraplex` control loops.

## Contents

- **Classes:** [`BoundArgument`](#class-boundargument) (1 methods), [`FloatVariableData`](#class-floatvariabledata) (5 methods)

## Classes

### Class `BoundArgument`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L24-L47`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L24-L47) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

One argument of a compiled function that reads a managed value array.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function` | `CompiledFunction` | *(required)* | The function reading the values. |
| `argument_index` | `int` | *(required)* | Index of the argument holding the values. |

#### `BoundArgument.point_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L39-L47`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L39-L47) (9 LOC)

```python
def point_at(self, *, data: npt.NDArray) -> None
```

**Explanation:** Make the argument read `data` from now on.

**Parameters:**
- `data`: `npt.NDArray` — The array holding the values.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.function.bind_args_to_memory_view`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:94 (FloatVariableData.bind_argument)`

### Class `FloatVariableData`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L51-L173`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L51-L173) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 18 test

Stores float variables and their values in a single flat numpy array.

The purpose of this class is to store data in a single numpy array for efficient
evaluation of compiled casadi functions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[FloatVariable]` | `field(default_factory=list)` | All FloatVariables managed by this data object. |
| `data` | `npt.NDArray` | `field(default_factory=lambda: np.array([], dtype=np.float64))` | Flat array of values for all `variables`.  > **Warning:** Registering an expression replaces this array. Read it through     `bind_argument` instead of holding on to it, or the values read go stale. |
| `_bound_arguments` | `list[BoundArgument]` | `field(default_factory=list, init=False, repr=False)` | Compiled function arguments that read `data` and are re-pointed at it when it grows. |

#### `FloatVariableData.bind_argument`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L79-L94`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L79-L94) (16 LOC)

```python
def bind_argument(self, *, compiled_function: CompiledFunction, argument_index: int) -> None
```

**Explanation:** Binds input block `argument_index` of `compiled_function` directly to `self.data`'s memoryview via a tracked `BoundArgument` instance. Appending the `BoundArgument` to `self._bound_arguments` guarantees that if later `register_expression` calls reallocate `self.data`, the compiled function's CasADi input buffer is automatically re-pointed to the new array. Used cross-package by `cramph` and `giskardpy` during tick/QP compilation.

**Contract (Docstring):** Let one argument of a compiled function read the managed values.

The argument keeps reading them for the lifetime of this data object, including
across later registrations.

**Parameters:**
- `compiled_function`: `CompiledFunction` — The function reading the values.
- `argument_index`: `int` — Index of the argument holding the managed values.

**Returns:** `None`

**Implementation Details:**
- Key calls: `bound_argument.point_at`, `self._bound_arguments.append`, `BoundArgument`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:290 (NoMonitoredTaskApproachingItsGoal._compile_errors)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:421 (CartesianPositionTrajectory.compile_current_point_on_tick)`
- Test references: `test/krrood_test/test_symbolic_math/test_float_variable_data.py:123 (test_registering_an_expression_keeps_earlier_bound_functions_readable)`

#### `FloatVariableData.register_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L96-L133`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L96-L133) (38 LOC)

```python
def register_expression(self, *, expression: SymbolicMathType)
```

**Explanation:** Registers all free variables of `expression` into `self.variables` and appends zero-initialized slots to `self.data`, re-pointing every `BoundArgument` to the newly concatenated array. Validates that `expression` has free variables (`NoFreeVariablesError`), is not already tagged with `__FLOAT_VARIABLE_INDEX__` (`SymbolicMathExpressionAlreadyRegisteredError`), and that none of its variables already own a `resolve` callback (`FloatVariableAlreadyHasResolveError`, preventing accidental takeover of world DOF variables), then installs index-reading `resolve` closures on each variable. Heavily used cross-package (11 prod calls across `cramph`, `giskardpy`, `coraplex`; 18 tests).

**Contract (Docstring):** Add an expression to the data.

Adds a `hidden_index_name` attribute to the expression to keep track of its index in the data array.
> **Warning:** You can only use expressions with free variables that have no resolve function defined.
    This is a safeguard to prevent accidentally registering, e.g., degree of freedom variables.
> **Warning:** this class is not thread-safe.

**Parameters:**
- `expression`: `SymbolicMathType` — The expression to be tracked.

**Implementation Details:**
- Mutates state: `self.data`
- Key calls: `enumerate`, `bound_argument.point_at`, `np.concatenate`, `np.zeros`, `len`, `self.variables.extend`, `setattr`, `FloatVariableAlreadyHasResolveError`, `hasattr`, `SymbolicMathExpressionAlreadyRegisteredError` (+2 more)
- Raises: `FloatVariableAlreadyHasResolveError`; `NoFreeVariablesError`; `SymbolicMathExpressionAlreadyRegisteredError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 0, dynamic: 0, tests: 18)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:696 (HasVariablePoses.set_up)`, `cramph/src/cramph/executor.py:443 (StatechartExecutor._create_tick_variable)`, `cramph/src/cramph/nodes_for_testing.py:842 (NodeWritingAVariableOnStart.set_up)`, `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:78 (ForwardKinematicsBinding.__post_init__)`, `giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:104 (LocalMinimumReached.set_up)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:270 (NoMonitoredTaskApproachingItsGoal._registered_variables)` (+5 more)
- Test references: `test/cramph_test/test_statechart/test_node_rebuild.py:280 (test_a_node_built_anew_observes_its_variables_at_the_values_its_statechart_held)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:22 (test_add_variable)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:23 (test_add_variable)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:36 (test_add_variable_twice)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:38 (test_add_variable_twice)` (+13 more)

#### `FloatVariableData.set_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L135-L152`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L135-L152) (18 LOC)

```python
def set_value(self, *, expression: SymbolicMathType, value: float | list[float] | npt.NDArray)
```

**Explanation:** Writes a scalar or array `value` into the slice of `self.data` reserved for a previously registered `expression`, raising `SymbolicMathExpressionNotRegisteredError` if `__FLOAT_VARIABLE_INDEX__` is missing. Mutates `self.data` in place so any `CompiledFunction` bound via `bind_argument` sees updated values on the next lock-free `evaluate()` tick without memory reallocation. Heavily called cross-package (13 prod sites across `coraplex`, `cramph`, `giskardpy`).

**Contract (Docstring):** Set the managed values of free variables in an expression.

Only works if the expression was registered before.

**Parameters:**
- `expression`: `SymbolicMathType` — The expression to set the values for.
- `value`: `float | list[float] | npt.NDArray` — The new value(s) for the expression's free variables.

**Implementation Details:**
- Key calls: `isinstance`, `len`, `getattr`, `hasattr`, `SymbolicMathExpressionNotRegisteredError`
- Raises: `SymbolicMathExpressionNotRegisteredError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 0, dynamic: 0, tests: 10)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/mixins.py:704 (HasVariablePoses.set_variable_pose)`, `cramph/src/cramph/executor.py:463 (StatechartExecutor.tick_count)`, `cramph/src/cramph/nodes_for_testing.py:848 (NodeWritingAVariableOnStart.on_start)`, `giskardpy/src/giskardpy/motion_statechart/forward_kinematics_binding.py:126 (ForwardKinematicsBinding._set_root_T_tip)`, `giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:91 (LocalMinimumReached.on_start)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:368 (NoMonitoredTaskApproachingItsGoal._store_progress)` (+7 more)
- Test references: `test/cramph_test/test_statechart/test_node_rebuild.py:281 (test_a_node_built_anew_observes_its_variables_at_the_values_its_statechart_held)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:25 (test_add_variable)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:28 (test_add_variable)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:40 (test_add_variable_twice)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:58 (test_add_vector)` (+5 more)

#### `FloatVariableData.get_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L154-L166`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L154-L166) (13 LOC)

```python
def get_value(self, *, variable: FloatVariable) -> float
```

**Explanation:** Reads the current scalar float stored in `self.data` for a registered `FloatVariable` directly by its `__FLOAT_VARIABLE_INDEX__` offset, avoiding the overhead of compiling and evaluating a symbolic expression. Raises `SymbolicMathExpressionNotRegisteredError` if `variable` was not registered on a `FloatVariableData` instance.

**Contract (Docstring):** Read the managed value of a single free variable.

Unlike `SymbolicMathType.evaluate`, this reads the stored value directly
instead of compiling and evaluating the expression.

**Parameters:**
- `variable`: `FloatVariable` — The variable to read the value of.

**Returns:** `float` — The value currently stored for the variable.

**Implementation Details:**
- Key calls: `getattr`, `hasattr`, `SymbolicMathExpressionNotRegisteredError`
- Raises: `SymbolicMathExpressionNotRegisteredError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `cramph/src/cramph/context.py:146 (StatechartContext.tick_count)`
- Test references: `test/krrood_test/test_symbolic_math/test_float_variable_data.py:95 (test_read_value_of_registered_variable)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:96 (test_read_value_of_registered_variable)`, `test/krrood_test/test_symbolic_math/test_float_variable_data.py:104 (test_read_value_of_unregistered_variable)`

#### `FloatVariableData.mapping`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:L169-L173`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py#L169-L173) (5 LOC)

```python
@property
def mapping(self) -> dict[FloatVariable, float]
```

**Explanation:** Property returning a dictionary mapping each managed `FloatVariable` in `self.variables` to its current float value from `self.data`. Used cross-package for debugging, logging, and state inspection.

**Returns:** `dict[FloatVariable, float]` — Mapping from variables to their values.

**Implementation Details:**
- Key calls: `zip`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 0)
- Cross-package callers: `cramph/src/cramph/node.py:2412 (StatechartNode.replace_statechart_variables)`
