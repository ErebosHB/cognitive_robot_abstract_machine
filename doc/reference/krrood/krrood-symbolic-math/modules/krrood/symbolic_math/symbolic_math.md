[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-symbolic-math`)](../../../README.md)

# Module `krrood.symbolic_math.symbolic_math`

- **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py) (3017 lines)
- **Package / Subpackage:** `krrood/krrood-symbolic-math`
- **Definitions:** 17 classes, 50 top-level functions, 239 total functions/methods (213 active, 11 test-only, 15 unreferenced)

## Overview

Core symbolic computation layer built atop CasADi (`ca.SX`) providing NumPy-like symbolic `Scalar`, `FloatVariable`, `Vector`, and `Matrix` types inheriting from `SymbolicMathType` and `SerializableSymbolicMathType`. Includes zero-allocation dense/sparse compilation (`CompiledFunction`, `CompiledFunctionWithViews`, `VariableParameters`, `VariableGroup`), thread-safety locking for non-atomic CasADi refcounting (`CasadiLock`), JSON serialization via `ExpressionGraph` and `FloatVariableTracker`, symbolic differentiation (`jacobian`, `jacobian_dot`, `jacobian_ddot`, `total_derivative`, `second_order_total_derivative`, `hessian`), binary and trinary Kleene logic, branchless CasADi conditionals (`if_else`, `if_greater_zero`, `if_eq_zero`, `trinary_if_cases`), and graph-reuse memoization (`substitution_cache`). Forms the mathematical backbone of `krrood_spatial_math`, `semantic_digital_twin`, `cramph`, `giskardpy`, and `coraplex`.

> **Module docstring:** Symbolic math utilities built on top of CasADi.

This module provides small, object oriented wrappers around symbolic arrays
and functions. It aims to make operations on scalars, vectors and matrices
feel similar to NumPy, while keeping expressions symbolic so they can be
compiled and evaluated efficiently.

The public API centers around the following types:

- Scalar: symbolic scalar values
- Vector: symbolic equivalent to numpy 1d arrays
- Matrix: symbolic matrices of arbitrary 2d shape

There are helpers to create variables, to compile expressions for fast
numerical evaluation, and to perform common operations such as stacking,
logical composition, and conditional selection.

## Contents

- **Top-Level Functions:** [`_create_return_type`](#_create_return_type), [`to_sx`](#to_sx), [`array_like_to_casadi_sx`](#array_like_to_casadi_sx), [`_unary_function_wrapper`](#_unary_function_wrapper), [`_binary_function_wrapper`](#_binary_function_wrapper), [`create_float_variables`](#create_float_variables), [`diag`](#diag), [`vstack`](#vstack), [`hstack`](#hstack), [`diag_stack`](#diag_stack), [`concatenate`](#concatenate), [`max`](#max), [`min`](#min), [`limit`](#limit), [`dot`](#dot), [`sum`](#sum), [`normalize_angle_positive`](#normalize_angle_positive), [`normalize_angle`](#normalize_angle), [`shortest_angular_distance`](#shortest_angular_distance), [`safe_acos`](#safe_acos), [`solve_for`](#solve_for), [`gauss`](#gauss), [`is_constant_true`](#is_constant_true), [`is_constant_false`](#is_constant_false), [`logic_and`](#logic_and), [`logic_or`](#logic_or), [`_combine_logic`](#_combine_logic), [`logic_not`](#logic_not), [`boolean_expression_to_str`](#boolean_expression_to_str), [`_boolean_constant_to_str`](#_boolean_constant_to_str), [`logic_any`](#logic_any), [`logic_all`](#logic_all), [`trinary_logic_not`](#trinary_logic_not), [`trinary_logic_and`](#trinary_logic_and), [`trinary_logic_or`](#trinary_logic_or), [`if_else`](#if_else), [`_if_else_sx`](#_if_else_sx), [`if_greater`](#if_greater), [`if_less`](#if_less), [`if_greater_zero`](#if_greater_zero), [`if_greater_eq_zero`](#if_greater_eq_zero), [`if_greater_eq`](#if_greater_eq), [`if_less_eq`](#if_less_eq), [`if_eq_zero`](#if_eq_zero), [`if_eq`](#if_eq), [`if_eq_cases`](#if_eq_cases), [`if_cases`](#if_cases), [`trinary_if_cases`](#trinary_if_cases), [`if_less_eq_cases`](#if_less_eq_cases), [`substitution_cache`](#substitution_cache)
- **Classes:** [`CasadiLock`](#class-casadilock) (2 methods), [`VariableGroup`](#class-variablegroup) (1 methods), [`VariableParameters`](#class-variableparameters) (4 methods), [`_Layout`](#class-_layout) (3 methods), [`_DenseLayout`](#class-_denselayout) (2 methods), [`_SparseLayout`](#class-_sparselayout) (2 methods), [`CompiledFunction`](#class-compiledfunction) (10 methods), [`CompiledFunctionWithViews`](#class-compiledfunctionwithviews) (2 methods), [`SymbolicMathType`](#class-symbolicmathtype) (33 methods), [`SymbolicMathJSONKey`](#class-symbolicmathjsonkey) (0 methods), [`SerializableSymbolicMathType`](#class-serializablesymbolicmathtype) (3 methods), [`ExpressionGraph`](#class-expressiongraph) (4 methods), [`Scalar`](#class-scalar) (44 methods), [`FloatVariable`](#class-floatvariable) (8 methods), [`FloatVariableTracker`](#class-floatvariabletracker) (2 methods), [`Vector`](#class-vector) (23 methods), [`Matrix`](#class-matrix) (41 methods)

## Top-Level Functions

### `_create_return_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2030-L2047`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2030-L2047) (18 LOC)

```python
def _create_return_type(input_type: SymbolicMathType) -> type[SymbolicMathType]
```

**Explanation:** Determines the return type based on the given input type.

This function analyzes the `input_type` parameter to decide the appropriate return
type. If `input_type` is an instance of specific types such as `FloatVariable`,
`int`, `float`, `bool`, or `IntEnum`, the function returns the `Scalar` type. For
any other type, it returns the type of the given `input_type`.

**Parameters:**
- `input_type`: `SymbolicMathType` — The input symbolic math type object to determine the corresponding return type.

**Returns:** `type[SymbolicMathType]` — The determined return type, either `Scalar` for specific input types or the same type as `input_type` for others.

**Implementation Details:**
- Key calls: `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1787 (Matrix.dot)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2141 (_unary_function_wrapper.f)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2165 (_binary_function_wrapper.f)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2265 (max)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2285 (min)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2668 (if_else)` (+3 more)

### `to_sx`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2050-L2072`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2050-L2072) (23 LOC)

```python
def to_sx(data: NumericalScalar | NumericalVector | NumericalMatrix | Iterable[FloatVariable] | SymbolicMathType | SparseData) -> ca.SX
```

**Explanation:** Universal coercion entry point that converts any supported numeric, sparse, iterable, or symbolic value into a `ca.SX` matrix. Returns existing `ca.SX` instances unchanged, unwraps `.casadi_sx` on `SymbolicMathType` instances, wraps `NumericalScalar` values in `ca.SX(data)`, and delegates arrays, lists, tuples, and SciPy sparse matrices to `array_like_to_casadi_sx`. Heavily used both internally (84 same-package calls) and cross-package (22 calls, especially in `krrood_spatial_math`).

**Contract (Docstring):** Tries to turn anything into a casadi SX object.

**Parameters:**
- `data`: `NumericalScalar | NumericalVector | NumericalMatrix | Iterable[FloatVariable] | SymbolicMathType | SparseData` — input data to be converted to SX

**Returns:** `ca.SX` — casadi SX object

**Implementation Details:**
- Key calls: `array_like_to_casadi_sx`, `isinstance`, `ca.SX`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (22 sites) (cross-pkg: 22, intra-pkg: 84, dynamic: 0, tests: 12)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:301 (HomogeneousTransformationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:723 (RotationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:722 (RotationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1017 (RotationMatrix.from_rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1160 (Point3.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1201 (Point3.from_iterable)` (+16 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:147 (VariableParameters.to_casadi_parameters)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:775 (SymbolicMathType.substitute)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:776 (SymbolicMathType.substitute)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:789 (SymbolicMathType.equivalent)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:824 (SymbolicMathType.jacobian)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:910 (SymbolicMathType.total_derivative)` (+78 more)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2463 (TestConstantEntriesAreNormalised.test_pose_repairs_its_bottom_row)`, `test/krrood_spatial_math_test/test_spatial_types.py:2469 (TestConstantEntriesAreNormalised.test_rotation_matrix_repairs_its_bottom_row)`, `test/krrood_spatial_math_test/test_spatial_types.py:2475 (TestConstantEntriesAreNormalised.test_rotation_matrix_drops_any_translation)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:87 (test_to_sx)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:88 (test_to_sx)` (+7 more)

### `array_like_to_casadi_sx`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2075-L2125`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2075-L2125) (51 LOC)

```python
def array_like_to_casadi_sx(data: VectorData | SparseData) -> ca.SX
```

**Explanation:** Converts 1-D or 2-D array-like containers (lists, tuples, NumPy arrays) or SciPy sparse matrices into a `ca.SX` object. Takes a fast path for SciPy sparse inputs (`ca.SX(data)`) and purely finite numeric arrays (via `ca.SX(ca.DM(arr))`), and falls back on mixed/symbolic inputs to recursive element-wise `to_sx` conversion flattened in column-major order before `ca.reshape(stacked, x, y)` so input indexing `[i][j]` matches CasADi `(i, j)` layout.

**Contract (Docstring):** Converts a given array-like data structure into a CasADi SX matrix.

The input data can be a list, tuple, or numpy array. Based on the structure of the
input data, the function determines the dimensions of the resulting CasADi SX object
and populates it with values using the `to_sx` function.

**Parameters:**
- `data`: `VectorData | SparseData` — Input array-like data. It can be a 1D or 2D array-like structure, such as a list, tuple, or numpy array.

**Returns:** `ca.SX` — A CasADi SX object representation of the input data.

**Implementation Details:**
- Key calls: `range`, `flat.append`, `to_sx`, `ca.vertcat`, `ca.SX`, `ca.reshape`, `np.array`, `np.array(data, dtype=float).reshape`, `np.isfinite(arr).all`, `np.isfinite` (+4 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2072 (to_sx)`

### `_unary_function_wrapper`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2128-L2149`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2128-L2149) (22 LOC)

```python
def _unary_function_wrapper(operation: int, name: str) -> Callable[[GenericSymbolicType], GenericSymbolicType]
```

**Explanation:** Wraps a unary casadi operation into a function on symbolic types that returns the
type it was given.

**Parameters:**
- `operation`: `int` — The casadi operation code, one of the `ca.OP_*` constants.
- `name`: `str` — The name of the returned function.

**Returns:** `Callable[[GenericSymbolicType], GenericSymbolicType]` — The function applying the operation element-wise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2247 (<module>)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2327 (<module>)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2328 (<module>)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2329 (<module>)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2330 (<module>)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2331 (<module>)` (+7 more)

#### `_unary_function_wrapper.<locals>.f`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2140-L2143`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2140-L2143) (4 LOC)

```python
def f(x: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Closure generated by `_unary_function_wrapper` that implements element-wise unary math functions (`abs`, `floor`, `ceil`, `sign`, `exp`, `log`, `sqrt`, `cos`, `sin`, `tan`, `cosh`, `sinh`, `acos`). Converts `x` with `to_sx`, applies `ca.SX.unary(operation, ...)`, and wraps the result in `_create_return_type(x)` so scalars return `Scalar` and vectors/matrices preserve their concrete symbolic type.

**Parameters:**
- `x`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `_create_return_type(x).from_casadi_sx`, `_create_return_type`, `ca.SX.unary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_unary_function_wrapper` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_binary_function_wrapper`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2152-L2173`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2152-L2173) (22 LOC)

```python
def _binary_function_wrapper(operation: int, name: str) -> Callable[[GenericSymbolicType, GenericSymbolicType], GenericSymbolicType]
```

**Explanation:** Wraps a binary casadi operation into a function on symbolic types that returns the
type of its first argument.

**Parameters:**
- `operation`: `int` — The casadi operation code, one of the `ca.OP_*` constants.
- `name`: `str` — The name of the returned function.

**Returns:** `Callable[[GenericSymbolicType, GenericSymbolicType], GenericSymbolicType]` — The function applying the operation element-wise.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2334 (<module>)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2379 (<module>)`

#### `_binary_function_wrapper.<locals>.f`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2164-L2167`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2164-L2167) (4 LOC)

```python
def f(x: GenericSymbolicType, y: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Closure generated by `_binary_function_wrapper` that implements element-wise binary math functions (`fmod`, `atan2`). Converts both operands with `to_sx`, applies `ca.SX.binary(operation, ...)`, and constructs the result via `_create_return_type(x).from_casadi_sx`, preserving the symbolic type of the first argument.

**Parameters:**
- `x`: `GenericSymbolicType`
- `y`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `_create_return_type(x).from_casadi_sx`, `_create_return_type`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_binary_function_wrapper` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `create_float_variables`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2176-L2193`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2176-L2193) (18 LOC)

```python
def create_float_variables(names: list[str] | int) -> list[FloatVariable]
```

**Explanation:** Generates a list of symbolic objects based on the input names or an integer value.

This function takes either a list of names or an integer. If an integer is provided,
it generates symbolic objects with default names in the format `s_<index>` for
numbers up to the given integer. If a list of names is provided, it generates
symbolic objects for each name in the list.

**Parameters:**
- `names`: `list[str] | int` — A list of strings representing names of variables or an integer specifying the number of variables to generate.

**Returns:** `list[FloatVariable]` — A list of symbolic objects created based on the input.

**Implementation Details:**
- Key calls: `FloatVariable`, `isinstance`, `range`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (15 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 15)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:1113 (TestPoint3.test_symbolic_operations)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:654 (TestExpression.test_free_variables)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:663 (TestExpression.test_symbolic_expression_pins_its_free_variables)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:844 (TestSymbolicType.test_substitute)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:853 (TestSymbolicType.test_create_variables)` (+10 more)

### `diag`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2196-L2203`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2196-L2203) (8 LOC)

```python
def diag(args: VectorData | MatrixData) -> Matrix
```

**Explanation:** Places the input along the diagonal of a matrix.

**Parameters:**
- `args`: `VectorData | MatrixData` — A vector, list of scalars, or nested lists representing a matrix.

**Returns:** `Matrix` — A square matrix with the input values on its main diagonal.

**Implementation Details:**
- Key calls: `Matrix.diag`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `vstack`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2206-L2213`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2206-L2213) (8 LOC)

```python
def vstack(args: VectorData | MatrixData) -> Matrix
```

**Explanation:** Module-level functional alias for `Matrix.vstack(list_of_matrices=args)` that stacks vectors or matrices vertically by rows into a single symbolic `Matrix`. Used cross-package (6 exact calls) in QP problem assembly and statechart expression building.

**Contract (Docstring):** Stacks vectors or matrices vertically into a single matrix.

**Parameters:**
- `args`: `VectorData | MatrixData` — A sequence of vectors or matrices with matching column sizes.

**Returns:** `Matrix` — A new matrix containing the inputs stacked by rows.

**Implementation Details:**
- Key calls: `Matrix.vstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py:41 (MaxManipulability.build_artifacts)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:272 (QPDataTwoSidedInequalityFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:229 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:287 (QPDataSymbolic._stack_rows)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:156 (PiecewiseConstantCurvatureConnection.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:329 (CosseratRodConnection.add_to_world.hat_operator)`

### `hstack`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2216-L2223`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2216-L2223) (8 LOC)

```python
def hstack(args: VectorData | MatrixData) -> Matrix
```

**Explanation:** Module-level functional alias for `Matrix.hstack(list_of_matrices=args)` that concatenates vectors or matrices horizontally by columns into a single symbolic `Matrix` via `ca.horzcat`. Actively used cross-package (16 exact calls) in `giskardpy` (`IntegralStrategy`, `VelocityStrategy`, `QPDataExplicitFactory`, `QPDataTwoSidedInequalityFactory`) to assemble QP constraint blocks across prediction horizons and slack variables.

**Contract (Docstring):** Stacks vectors or matrices horizontally into a single matrix.

**Parameters:**
- `args`: `VectorData | MatrixData` — A sequence of vectors or matrices with matching row sizes.

**Returns:** `Matrix` — A new matrix containing the inputs stacked by columns.

**Implementation Details:**
- Key calls: `Matrix.hstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (16 sites) (cross-pkg: 16, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:258 (IntegralStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:476 (VelocityStrategy.create_matrix)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:133 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:143 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:262 (QPDataTwoSidedInequalityFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:252 (QPDataTwoSidedInequalityFactory.compile)` (+10 more)

### `diag_stack`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2226-L2233`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2226-L2233) (8 LOC)

```python
def diag_stack(args: VectorData | MatrixData) -> Matrix
```

**Explanation:** Module-level functional alias for `Matrix.diag_stack(list_of_matrices=args)` that arranges a sequence of matrices along the main block diagonal of a zero-padded `Matrix`. Actively used in `giskardpy.qp.qp_data_symbolic` to construct block-diagonal slack and multi-block QP matrices.

**Contract (Docstring):** Builds a block diagonal matrix from the provided inputs.

**Parameters:**
- `args`: `VectorData | MatrixData` — A sequence of vectors or matrices to place on the block diagonal.

**Returns:** `Matrix` — A block diagonal matrix.

**Implementation Details:**
- Key calls: `Matrix.diag_stack`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:230 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:295 (QPDataSymbolic._diagonally_stack)`

### `concatenate`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2236-L2243`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2236-L2243) (8 LOC)

```python
def concatenate(*vectors: Vector) -> Vector
```

**Explanation:** Concatenates an arbitrary number of `Vector` arguments sequentially into a single column `Vector` via `ca.vertcat(*[to_sx(v) for v in vectors])`. Used cross-package (6 exact calls) to combine separate symbolic feature, state, or bound vectors into flat solver vectors.

**Contract (Docstring):** Concatenates multiple vectors into a single vector.

**Parameters:**
- `*vectors`: `Vector` — The vectors to concatenate in order.

**Returns:** `Vector` — A new vector with all inputs concatenated.

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.vertcat`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:231 (QPDataSymbolic._assemble_equality_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:276 (QPDataSymbolic._store_box_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:277 (QPDataSymbolic._store_box_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:278 (QPDataSymbolic._store_box_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:279 (QPDataSymbolic._store_box_constraints)`, `giskardpy/src/giskardpy/qp/qp_data_symbolic.py:302 (QPDataSymbolic._concatenate_blocks)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1405 (TestVector.test_concatenate2)`

### `max`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2250-L2267`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2250-L2267) (18 LOC)

```python
def max(arg1: GenericSymbolicType, arg2: GenericSymbolicType | None=None) -> GenericSymbolicType
```

**Explanation:** Computes either the global maximum across all elements of `arg1` (`ca.mmax`, returning a `Scalar`) when `arg2 is None`, or the element-wise symbolic maximum (`ca.OP_FMAX`, preserving `_create_return_type(arg1)`) when two arguments are supplied. Heavily used cross-package (16 exact calls) across `krrood_spatial_math` (`AxisAngle.from_rotation_matrix`) and `giskardpy` tasks/monitors (collision buffer distances, feature goals, progress monitors).

**Contract (Docstring):** Returns the maximum element-wise value.

- With one argument, returns the maximum value across all elements.
- With two arguments, returns the element-wise maximum.

**Parameters:**
- `arg1`: `GenericSymbolicType` — The first expression.
- `arg2`: `GenericSymbolicType | None` = `None` — Optional second expression.

**Returns:** `GenericSymbolicType` — The resulting expression with maximum values.

**Implementation Details:**
- Key calls: `_create_return_type(arg1).from_casadi_sx`, `_create_return_type`, `ca.SX.binary`, `to_sx`, `Scalar.from_casadi_sx`, `ca.mmax`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (16 sites) (cross-pkg: 16, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2452 (AxisAngle.from_rotation_matrix)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:401 (AnyMonitoredTaskShortOfItsGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:442 (_ExternalCollisionAvoidanceTask._buffer_distance)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:241 (HeightGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:301 (DistanceGoal.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/feature_functions.py:384 (AngleGoal.build_artifacts)` (+10 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2301 (limit)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2648 (trinary_logic_or)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1128 (TestScalar.test_max)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1306 (TestVector.test_max)`

### `min`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2270-L2287`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2270-L2287) (18 LOC)

```python
def min(arg1: GenericSymbolicType, arg2: GenericSymbolicType | None=None) -> GenericSymbolicType
```

**Explanation:** Computes either the global minimum across all elements of `arg1` (`ca.mmin`, returning a `Scalar`) when `arg2 is None`, or the element-wise symbolic minimum (`ca.OP_FMIN`, preserving `_create_return_type(arg1)`) when two arguments are provided. Widely used cross-package (11 exact calls) in `giskardpy` bound capping (`ScalarBoundCap`, `VectorBoundCap`, `RotationBoundCap`), geometric constraint builders, and progress monitors, as well as internally by `limit` and `trinary_logic_and`.

**Contract (Docstring):** Returns the minimum element-wise value.

- With one argument, returns the minimum value across all elements.
- With two arguments, returns the element-wise minimum.

**Parameters:**
- `arg1`: `GenericSymbolicType` — The first expression.
- `arg2`: `GenericSymbolicType | None` = `None` — Optional second expression.

**Returns:** `GenericSymbolicType` — The resulting expression with minimum values.

**Implementation Details:**
- Key calls: `_create_return_type(arg1).from_casadi_sx`, `_create_return_type`, `ca.SX.binary`, `to_sx`, `Scalar.from_casadi_sx`, `ca.mmin`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (11 sites) (cross-pkg: 11, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:145 (GeometricConstraintBuilder.add_vector_goal_constraints)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:185 (NoMonitoredTaskApproachingItsGoal.build_artifacts)`, `giskardpy/src/giskardpy/qp/bound_cap.py:52 (ScalarBoundCap.kept_fraction)`, `giskardpy/src/giskardpy/qp/bound_cap.py:72 (VectorBoundCap.kept_fraction)`, `giskardpy/src/giskardpy/qp/bound_cap.py:93 (RotationBoundCap.kept_fraction)`, `giskardpy/src/giskardpy/qp/dof_limits.py:280 (DegreeOfFreedomLimitProfiler._compute_position_constrained_velocity_bounds)` (+5 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2301 (limit)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2619 (trinary_logic_and)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1133 (TestScalar.test_min)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1310 (TestVector.test_min)`

### `limit`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2290-L2301`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2290-L2301) (12 LOC)

```python
def limit(x: GenericSymbolicType, lower_limit: ScalarData, upper_limit: ScalarData) -> GenericSymbolicType
```

**Explanation:** Clamps a symbolic expression `x` into the closed interval `[lower_limit, upper_limit]` by composing `max(lower_limit, min(upper_limit, x))`. Actively used cross-package (10 exact calls) in `krrood_spatial_math` (clamping projections and dot products in `Point3.distance_to_line_segment`, `Vector3.angle_between`, `AxisAngle.from_quaternion`), `giskardpy` (collision buffer scaling, joint target clamping), and internally by `safe_acos`.

**Contract (Docstring):** Clamps values to the closed interval [lower_limit, upper_limit].

**Parameters:**
- `x`: `GenericSymbolicType` — The expression to clamp.
- `lower_limit`: `ScalarData` — The lower bound.
- `upper_limit`: `ScalarData` — The upper bound.

**Returns:** `GenericSymbolicType` — The clamped expression.

**Implementation Details:**
- Key calls: `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1351 (Point3.distance_to_line_segment)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1955 (Vector3.angle_between)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2398 (AxisAngle.from_quaternion)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:309 (BufferZoneScaling.scale_factor)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:87 (JointPositionList.apply_limits_to_target)`, `giskardpy/src/giskardpy/qp/dof_limits.py:320 (DegreeOfFreedomLimitProfiler._directional_velocity_bound)` (+4 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2369 (safe_acos)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1168 (TestScalar.test_limit)`

### `dot`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2304-L2314`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2304-L2314) (11 LOC)

```python
def dot(e1: GenericVectorOrMatrixType, e2: GenericVectorOrMatrixType) -> GenericVectorOrMatrixType
```

**Explanation:** Computes the dot product following NumPy semantics.

**Parameters:**
- `e1`: `GenericVectorOrMatrixType` — The left vector or matrix.
- `e2`: `GenericVectorOrMatrixType` — The right vector or matrix.

**Returns:** `GenericVectorOrMatrixType` — The dot product result.

**Implementation Details:**
- Key calls: `e1.dot`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `sum`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2317-L2324`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2317-L2324) (8 LOC)

```python
def sum(*expressions: ScalarData) -> Scalar
```

**Explanation:** Sums a variadic sequence of `ScalarData` expressions into a single `Scalar` by stacking them via `to_sx(expressions)` and applying `ca.sum(...)`. Used cross-package and in tests for aggregating symbolic scalar terms.

**Contract (Docstring):** Sums the provided scalar expressions.

**Parameters:**
- `*expressions`: `ScalarData` — The values to add.

**Returns:** `Scalar` — The total as a scalar expression.

**Implementation Details:**
- Key calls: `Scalar`, `ca.sum`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `cramph/src/cramph/composites.py:527 (Parallel.build_artifacts)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:972 (TestCompiledFunction.test_single_args)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:982 (TestCompiledFunction.test_single_args_with_bind)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:994 (TestCompiledFunction.test_multiple_args)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1006 (TestCompiledFunction.test_multiple_args_with_bind)`

### `normalize_angle_positive`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2338-L2342`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2338-L2342) (5 LOC)

```python
def normalize_angle_positive(angle: ScalarData) -> Scalar
```

**Explanation:** Normalizes the angle to be 0 to 2*pi It takes and returns radians.

**Parameters:**
- `angle`: `ScalarData`

**Returns:** `Scalar` — Returns `fmod(fmod(angle, 2.0 * ca.pi) + 2.0 * ca.pi, 2.0 * ca.pi)`.

**Implementation Details:**
- Key calls: `fmod`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2349 (normalize_angle)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1184 (TestScalar.test_normalize_angle_positive)`

### `normalize_angle`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2345-L2350`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2345-L2350) (6 LOC)

```python
def normalize_angle(angle: ScalarData) -> Scalar
```

**Explanation:** Normalizes the angle to be -pi to +pi It takes and returns radians.

**Parameters:**
- `angle`: `ScalarData`

**Returns:** `Scalar` — Returns `if_greater(a, ca.pi, a - 2.0 * ca.pi, a)`.

**Implementation Details:**
- Key calls: `if_greater`, `normalize_angle_positive`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2362 (shortest_angular_distance)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1194 (TestScalar.test_normalize_angle)`

### `shortest_angular_distance`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2353-L2362`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2353-L2362) (10 LOC)

```python
def shortest_angular_distance(from_angle: ScalarData, to_angle: ScalarData) -> Scalar
```

**Explanation:** Computes the signed shortest angular displacement from `from_angle` to `to_angle` (in radians) in the range `[-pi, pi]` by returning `normalize_angle(to_angle - from_angle)`. Actively used cross-package (4 exact calls) in `giskardpy` continuous joint tasks, joint monitors, drive yaw control, and `krrood_spatial_math` orientation comparisons.

**Contract (Docstring):** Given 2 angles, this returns the shortest angular difference.

The inputs and outputs are radians.

The result would always be -pi <= result <= pi. Adding the result to "from" will
always get you an equivalent angle to "to".

**Parameters:**
- `from_angle`: `ScalarData`
- `to_angle`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `normalize_angle`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/testing/orientation_comparison.py:41 (is_angle_almost_equal)`, `giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:49 (JointPositionReached.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:170 (DrivenBaseRotation.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:64 (JointPositionList.build_artifacts)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:250 (test_continuous_joint)`, `test/giskardpy_test/test_motion_statechart/test_joint_tasks.py:255 (test_continuous_joint)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:172 (TestJointGoals.test_joint_goal)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1205 (TestScalar.test_shorted_angular_distance)`

### `safe_acos`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2365-L2370`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2365-L2370) (6 LOC)

```python
def safe_acos(angle: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Computes the symbolic arc-cosine of `angle` while clamping its input to `[-1, 1]` via `limit(angle, -1, 1)` before calling `acos`. Prevents floating-point rounding overshoot (e.g., `1.0000000002` from normalized dot products) from generating `NaN` values; actively used in `krrood_spatial_math` (`Vector3.angle_between`, quaternion distance) and `giskardpy` (`GeometricConstraintBuilder.add_vector_goal_constraints`).

**Contract (Docstring):** Limits the angle between -1 and 1 to avoid acos becoming NaN.

**Parameters:**
- `angle`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `acos`, `limit`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1968 (Vector3.slerp)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2293 (Quaternion.rotational_distance)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:142 (GeometricConstraintBuilder.add_vector_goal_constraints)`

### `solve_for`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2385-L2429`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2385-L2429) (45 LOC)

```python
def solve_for(expression: SymbolicMathType, target_value: float, start_value: float=0.0001, max_tries: int=10000, eps: float=1e-10, max_step: float=1) -> float
```

**Explanation:** Numerically solves a differentiable single-variable symbolic equation `expression(x) == target_value` using damped Newton-Raphson iteration. Compiles both `expression` and its symbolic Jacobian (`expression.jacobian(variables=expression.free_variables()).compile()`), perturbs zero slopes to `±0.001` to escape stationary points, clamps step sizes to `±max_step`, and returns `x` once `|err| < eps` (or raises `ValueError('no solution found')` after `max_tries`). Currently unreferenced in production and tests.

**Contract (Docstring):** Solves for a value `x` such that the given mathematical expression, when evaluated
at `x`, is approximately equal to the target value. The solver iteratively adjusts
the value of `x` using a numerical approach based on the derivative of the
expression.

**Parameters:**
- `expression`: `SymbolicMathType` — The mathematical expression to solve. It is assumed to be differentiable.
- `target_value`: `float` — The value that the expression is expected to approximate.
- `start_value`: `float` = `0.0001` — The initial guess for the iterative solver. Defaults to 0.0001.
- `max_tries`: `int` = `10000` — The maximum number of iterations the solver will perform. Defaults to 10000.
- `eps`: `float` = `1e-10` — The maximum tolerated absolute error for the solution. If the difference between the computed value and the target value is less than `eps`, the solution is considered valid. Defaults to 1e-10.
- `max_step`: `float` = `1` — The maximum adjustment to the value of `x` at each iteration step. Defaults to 1.

**Returns:** `float` — The estimated value of `x` that solves the equation for the given expression and target value.

**Implementation Details:**
- Key calls: `ValueError`, `range`, `f`, `np.array`, `builtins.abs`, `f_dx`, `builtins.max`, `builtins.min`, `expression.compile`, `expression.jacobian(variables=expression.free_variables()).compile` (+2 more)
- Raises: `ValueError` (If no solution is found within the allowed number of steps or if convergence criteria are not met.)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `gauss`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2432-L2444`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2432-L2444) (13 LOC)

```python
def gauss(n: ScalarData) -> Scalar
```

**Explanation:** Computes the triangular-number closed form `(n**2 + n) / 2` for the sum of the first `n` natural numbers as a symbolic `Scalar`. Actively used cross-package in `giskardpy.qp.pos_in_vel_limits` when integrating discrete jerk-step velocity/position ramps across horizon steps.

**Contract (Docstring):** Calculate the sum of the first `n` natural numbers using the Gauss formula.

This function computes the sum of an arithmetic series where the first term is 1,
the last term is `n`, and the total count of the terms is `n`. The result is derived
from the formula `(n * (n + 1)) / 2`, which simplifies to `(n ** 2 + n) / 2`.

**Parameters:**
- `n`: `ScalarData` — The upper limit of the sum, representing the last natural number of the series to include.

**Returns:** `Scalar` — The sum of the first `n` natural numbers.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:441 (SlowdownProfile._acceleration_cap)`

### `is_constant_true`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2448-L2455`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2448-L2455) (8 LOC)

```python
def is_constant_true(expression: Scalar) -> bool
```

**Explanation:** Checks whether a scalar expression is the constant truth value.

**Parameters:**
- `expression`: `Scalar` — The scalar expression to test.

**Returns:** `bool` — True if the expression is exactly the constant 1, otherwise False.

**Implementation Details:**
- Key calls: `to_sx(expression).is_one`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1227 (Scalar.__or__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1229 (Scalar.__or__)`

### `is_constant_false`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2458-L2465`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2458-L2465) (8 LOC)

```python
def is_constant_false(expression: Scalar) -> bool
```

**Explanation:** Checks whether a scalar expression is the constant false value.

**Parameters:**
- `expression`: `Scalar` — The scalar expression to test.

**Returns:** `bool` — True if the expression is exactly the constant 0, otherwise False.

**Implementation Details:**
- Key calls: `to_sx(expression).is_zero`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1218 (Scalar.__and__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1220 (Scalar.__and__)`

### `logic_and`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2468-L2476`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2468-L2476) (9 LOC)

```python
def logic_and(*args: ScalarData) -> Scalar
```

**Explanation:** Computes the symbolic binary logical conjunction (AND) of one or more `ScalarData` operands by left-folding `operator.and_` through `_combine_logic` (raising `NotEnoughArgumentsError` when called with no arguments). Short-circuits constant `False` operands via `Scalar.__and__` and is one of the highest-traffic cross-package APIs (26 exact calls), driving statechart transition conditions and compiled tick graphs in `cramph`.

**Contract (Docstring):** Logical conjunction on symbolic scalars.

**Parameters:**
- `*args`: `ScalarData` — The operands.

**Returns:** `Scalar` — The symbolic result of all operands combined by AND.

**Implementation Details:**
- Key calls: `_combine_logic`
- Raises: `NotEnoughArgumentsError` (If no operand is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (26 sites) (cross-pkg: 26, intra-pkg: 0, dynamic: 0, tests: 22)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:386 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:384 (CompiledTick._create_observation)`, `cramph/src/cramph/composites.py:499 (Parallel._cannot_arrive_any_more)`, `cramph/src/cramph/composites.py:589 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:854 (StartedWhenTrue.wire_monitor)`, `cramph/src/cramph/failure_handling.py:153 (HandledOnFailure.build_artifacts)` (+20 more)
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:68 (test_trinary_transition)`, `test/cramph_test/test_statechart/test_json_parsing.py:93 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_json_parsing.py:231 (test_structure_copy_conditions_read_the_copied_nodes)`, `test/cramph_test/test_statechart/test_json_parsing.py:263 (test_start_condition)`, `test/cramph_test/test_statechart/test_json_parsing.py:335 (test_duplicate_condition)` (+17 more)

### `logic_or`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2479-L2487`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2479-L2487) (9 LOC)

```python
def logic_or(*args: ScalarData) -> Scalar
```

**Explanation:** Computes the symbolic binary logical disjunction (OR) of one or more `ScalarData` operands by left-folding `operator.or_` through `_combine_logic` (raising `NotEnoughArgumentsError` if empty). Short-circuits constant `True` operands via `Scalar.__or__` and is heavily used cross-package (28 exact calls) across `cramph` (`CompiledTick`, composites) and `coraplex` (`PlanExecutor._add_end_of_plan`).

**Contract (Docstring):** Logical disjunction on symbolic scalars.

**Parameters:**
- `*args`: `ScalarData` — The operands.

**Returns:** `Scalar` — The symbolic result of all operands combined by OR.

**Implementation Details:**
- Key calls: `_combine_logic`
- Raises: `NotEnoughArgumentsError` (If no operand is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (28 sites) (cross-pkg: 28, intra-pkg: 0, dynamic: 0, tests: 6)
- Cross-package callers: `coraplex/src/coraplex/plans/executors.py:278 (PlanExecutor._add_end_of_plan)`, `cramph/src/cramph/compiled_tick.py:321 (CompiledTick._create_pass)`, `cramph/src/cramph/compiled_tick.py:343 (CompiledTick._create_pass)`, `cramph/src/cramph/compiled_tick.py:374 (CompiledTick._create_observation)`, `cramph/src/cramph/compiled_tick.py:390 (CompiledTick._create_observation)`, `cramph/src/cramph/composites.py:475 (Parallel.inherent_fail_condition)` (+22 more)
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:70 (test_trinary_transition)`, `test/cramph_test/test_statechart/test_statechart.py:145 (test_condition_to_str)`, `test/cramph_test/test_statechart/test_statechart.py:859 (TestStatechartLogic.test_statechart)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:119 (TestBinaryLogic.test_an_operator_combines_any_number_of_arguments)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:135 (TestBinaryLogic.test_an_operator_of_one_argument_is_that_argument)` (+1 more)

### `_combine_logic`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2490-L2506`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2490-L2506) (17 LOC)

```python
def _combine_logic(logic_operator: Callable[[Scalar, ScalarData], Scalar], args: Sequence[ScalarData]) -> Scalar
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `logic_operator`: `Callable[[Scalar, ScalarData], Scalar]` — The two-argument operator to fold the operands with.
- `args`: `Sequence[ScalarData]` — The operands.

**Returns:** `Scalar` — The operands folded from the left by `logic_operator`.

**Implementation Details:**
- Key calls: `logic_operator`, `isinstance`, `Scalar`, `len`, `NotEnoughArgumentsError`
- Raises: `NotEnoughArgumentsError` (If no operand is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2476 (logic_and)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2487 (logic_or)`

### `logic_not`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2509-L2516`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2509-L2516) (8 LOC)

```python
def logic_not(expression: ScalarData) -> Scalar
```

**Explanation:** Computes the symbolic binary logical negation of a `ScalarData` expression by delegating to `~expression` (`Scalar.__invert__`, backed by CasADi `ca.OP_NOT`). Used cross-package (9 exact calls) across `cramph` and `coraplex` for negating statechart conditions and guard expressions.

**Contract (Docstring):** Logical negation on a symbolic scalar.

**Parameters:**
- `expression`: `ScalarData` — The operand to negate.

**Returns:** `Scalar` — The symbolic result of NOT expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:420 (CompiledTick._create_next_life_cycles)`, `cramph/src/cramph/composites.py:585 (RepeatUntil.expand)`, `cramph/src/cramph/composites.py:838 (PausedUntilTrue.wire_monitor)`, `cramph/src/cramph/node.py:467 (TransitionCondition._parse_ast_not)`, `cramph/src/cramph/node.py:1448 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:2943 (CompositeNode._succeed_at_its_goal)` (+3 more)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:147 (test_condition_to_str)`, `test/cramph_test/test_statechart/test_statechart.py:3442 (TestLifeCyclePredicates.test_a_negated_outcome_predicate_fires_for_an_interrupted_node)`, `test/giskardpy_test/test_ros2_stuff/test_action_server_task_goal_cancellation.py:392 (test_a_task_started_paused_sends_its_goal_only_once_it_continues)`

### `boolean_expression_to_str`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2519-L2547`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2519-L2547) (29 LOC)

```python
def boolean_expression_to_str(expression: ScalarData) -> str
```

**Explanation:** Recursively renders a strictly boolean symbolic `ScalarData` AST into a human-readable Python-syntax string using `and`, `or`, `not`, `True`, `False`, and double-quoted variable names (`"var"`). Traverses CasADi `ca.OP_AND`, `ca.OP_OR`, and `ca.OP_NOT` nodes (delegating constants to `_boolean_constant_to_str`), and raises `CannotConvertToStringError` if any non-boolean operation or non-0/1 constant is encountered. Actively used by `cramph.node.TransitionCondition` both to validate that transition conditions are purely boolean and to render them in diagnostics/inspectors.

**Contract (Docstring):** Renders a boolean expression, with every variable quoted by its name. Unlike
`Scalar.__str__`, it accepts only boolean expressions.

**Parameters:**
- `expression`: `ScalarData` — The expression to render.

**Returns:** `str` — The rendered expression, using `and`, `or`, `not`, `True` and `False`.

**Implementation Details:**
- Recursive implementation.
- Key calls: `casadi_expression.op`, `boolean_expression_to_str`, `casadi_expression.dep`, `CannotConvertToStringError`, `casadi_expression.is_constant`, `_boolean_constant_to_str`, `float`, `casadi_expression.is_symbolic`, `to_sx`
- Raises: `CannotConvertToStringError` (If `expression` contains anything but those operators, variables and the constants true and false.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `cramph/src/cramph/node.py:260 (TransitionCondition._check_is_two_valued_logic)`, `cramph/src/cramph/node.py:357 (TransitionCondition._render)`

### `_boolean_constant_to_str`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2550-L2562`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2550-L2562) (13 LOC)

```python
def _boolean_constant_to_str(expression: ScalarData, value: float) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `ScalarData` — The constant expression being rendered, reported if it is neither true nor false.
- `value`: `float` — The value of that constant.

**Returns:** `str` — `True` or `False`.

**Implementation Details:**
- Key calls: `CannotConvertToStringError`, `float`, `Scalar.const_false`, `Scalar.const_true`
- Raises: `CannotConvertToStringError` (If `value` is neither true nor false.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2534 (boolean_expression_to_str)`

### `logic_any`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2565-L2572`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2565-L2572) (8 LOC)

```python
def logic_any(args: VectorData | MatrixData) -> Scalar
```

**Explanation:** Computes the symbolic existential reduction (`ca.logic_any(to_sx(args))`) over a vector or matrix of logical scalar expressions, returning a `Scalar` that evaluates to `1` if any element is nonzero/true. Used cross-package (2 exact calls) for vectorized condition checks.

**Contract (Docstring):** Returns True if any element evaluates to True.

**Parameters:**
- `args`: `VectorData | MatrixData` — A vector or matrix of logical scalars.

**Returns:** `Scalar` — A scalar truth value.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.logic_any`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/qp/dof_limits.py:99 (VelocityBoundProfiles.is_violated_by)`, `giskardpy/src/giskardpy/qp/dof_limits.py:98 (VelocityBoundProfiles.is_violated_by)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1234 (TestVector.test_logic_any)`

### `logic_all`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2575-L2582`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2575-L2582) (8 LOC)

```python
def logic_all(args: GenericVectorOrMatrixType) -> Scalar
```

**Explanation:** Computes the symbolic universal reduction (`ca.logic_all(to_sx(args))`) over a `Vector` or `Matrix` of logical scalar expressions, returning a `Scalar` that evaluates to `1` only when every element is true. Used cross-package (3 exact calls) to collapse element-wise vector inequalities into scalar goal/completion predicates.

**Contract (Docstring):** Returns True if all elements evaluate to True.

**Parameters:**
- `args`: `GenericVectorOrMatrixType` — A vector or matrix of logical scalars.

**Returns:** `Scalar` — A scalar truth value.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.logic_all`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:301 (velocity_convergence_expression)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:121 (_CollisionAvoidanceTask._none_violated)`, `giskardpy/src/giskardpy/motion_statechart/tasks/joint_tasks.py:136 (JointVelocityLimit.build_artifacts)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1229 (TestVector.test_leq_on_array)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1241 (TestVector.test_logic_all)`

### `trinary_logic_not`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2588-L2592`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2588-L2592) (5 LOC)

```python
def trinary_logic_not(expression: FloatVariable | Scalar) -> Scalar
```

**Explanation:** Implements Kleene three-valued (trinary) logical negation over the numeric encoding `{False: 0, Unknown: 0.5, True: 1}` as `1 - expression`, mapping `True -> False`, `False -> True`, and leaving `Unknown (0.5)` invariant. Used cross-package in `cramph.composites` and internally by `Scalar.is_not_true` and `Scalar.is_not_false`.

**Contract (Docstring):** |   Not ------------------ True    |  False Unknown | Unknown False   |  True.

**Parameters:**
- `expression`: `FloatVariable | Scalar`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 1)
- Cross-package callers: `cramph/src/cramph/composites.py:522 (Parallel.build_artifacts)`, `cramph/src/cramph/composites.py:913 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1162 (Scalar.is_not_true)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1176 (Scalar.is_not_false)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:198 (TestLogic3.test_not3)`

### `trinary_logic_and`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2595-L2621`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2595-L2621) (27 LOC)

```python
def trinary_logic_and(*args: FloatVariable | Scalar) -> Scalar
```

**Explanation:** Implements Kleene three-valued (trinary) logical conjunction over `{False: 0, Unknown: 0.5, True: 1}` across one or more `Scalar`/`FloatVariable` operands (raising `NotEnoughArgumentsError` when empty). Performs compile-time constant folding—immediately returning `Scalar.const_false()` if any operand is constant false, stripping constant-true operands, and recursively combining remaining operands via `min(a, b)` so `False` dominates `Unknown` and `Unknown` dominates `True`. Actively used cross-package (7 exact calls) in `cramph` composites and `giskardpy` tasks/action servers for observation aggregation.

**Contract (Docstring):** Trinary logic and::

    AND     |  True   | Unknown | False
    --------+---------+---------+-------
    True    | True    | Unknown | False
    Unknown | Unknown | Unknown | False
    False   | False   | False   | False

**Parameters:**
- `*args`: `FloatVariable | Scalar`

**Returns:** `Scalar`

**Implementation Details:**
- Recursive implementation.
- Key calls: `len`, `min`, `trinary_logic_and`, `Scalar.const_true`, `x.is_constant_true`, `any`, `x.is_constant_false`, `Scalar.const_false`, `NotEnoughArgumentsError`
- Raises: `NotEnoughArgumentsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `cramph/src/cramph/composites.py:520 (Parallel.build_artifacts)`, `cramph/src/cramph/composites.py:675 (TryAll.build_artifacts)`, `cramph/src/cramph/composites.py:736 (TryInOrder.build_artifacts)`, `cramph/src/cramph/composites.py:912 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `giskardpy/src/giskardpy/motion_statechart/graph_node.py:299 (velocity_convergence_expression)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/action_servers.py:383 (NavigateActionServerTask.build_artifacts)` (+1 more)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:357 (TestConditions.test_a_condition_built_from_trinary_operators_is_rejected)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:161 (TestLogic3.test_and3)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:177 (TestLogic3.test_and3_of_one_argument_is_that_argument)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:185 (TestLogic3.test_and3_without_arguments)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:226 (TestTrinaryPredicates.test_and3_accepts_a_constant_comparison_result)`

### `trinary_logic_or`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2624-L2650`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2624-L2650) (27 LOC)

```python
def trinary_logic_or(*args: FloatVariable | Scalar) -> Scalar
```

**Explanation:** Implements Kleene three-valued (trinary) logical disjunction over `{False: 0, Unknown: 0.5, True: 1}` across one or more `Scalar`/`FloatVariable` operands (raising `NotEnoughArgumentsError` when empty). Performs constant folding—immediately returning `Scalar.const_true()` if any operand is constant true, filtering out constant-false operands, and recursively reducing remaining operands via `max(a, b)` so `True` dominates `Unknown` and `Unknown` dominates `False`. Used cross-package (5 exact calls) in `cramph.composites` and `giskardpy` progress monitors.

**Contract (Docstring):** Trinary logic or::

    OR      |  True   | Unknown | False
    --------+---------+---------+-------
    True    | True    | True    | True
    Unknown | True    | Unknown | Unknown
    False   | True    | Unknown | False

**Parameters:**
- `*args`: `FloatVariable | Scalar`

**Returns:** `Scalar`

**Implementation Details:**
- Recursive implementation.
- Key calls: `len`, `max`, `trinary_logic_or`, `Scalar.const_false`, `x.is_constant_false`, `any`, `x.is_constant_true`, `Scalar.const_true`, `NotEnoughArgumentsError`
- Raises: `NotEnoughArgumentsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `cramph/src/cramph/composites.py:401 (Sequence.build_artifacts)`, `cramph/src/cramph/composites.py:669 (TryAll.build_artifacts)`, `cramph/src/cramph/composites.py:730 (TryInOrder.build_artifacts)`, `cramph/src/cramph/composites.py:916 (StoppedWhenTrue._monitored_node_observing_true_or_succeeded)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:202 (NoMonitoredTaskApproachingItsGoal._not_approaching)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:170 (TestLogic3.test_or3)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:181 (TestLogic3.test_or3_of_one_argument_is_that_argument)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:191 (TestLogic3.test_or3_without_arguments)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:219 (TestTrinaryPredicates.test_or3_accepts_a_constant_comparison_result)`

### `if_else`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2656-L2670`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2656-L2670) (15 LOC)

```python
def if_else(condition: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional expression returning `if_result` when `condition` is nonzero and `else_result` when `condition` is zero. Delegates to `_if_else_sx` (which directly assembles `OP_ADD(OP_IF_ELSE_ZERO(cond, a), OP_IF_ELSE_ZERO(OP_NOT(cond), b))` to bypass CasADi's slower overload resolution) and wraps the result in `_create_return_type(if_result)`. Used cross-package (8 exact calls) and as the foundation for all `if_*` relational helpers.

**Contract (Docstring):** Creates an expression that represents:
if condition:
    return if_result
else:
    return else_result

**Parameters:**
- `condition`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `_create_return_type(if_result).from_casadi_sx`, `_create_return_type`, `_if_else_sx`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 6, dynamic: 0, tests: 1)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:320 (CompiledTick._create_pass)`, `cramph/src/cramph/compiled_tick.py:360 (CompiledTick._create_observation)`, `cramph/src/cramph/node.py:1462 (StatechartNode.create_lifecycle_transitions)`, `giskardpy/src/giskardpy/qp/dof_limits.py:449 (DegreeOfFreedomLimitProfiler._relax_jerk_on_initial_steps)`, `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:400 (SlowdownProfile._next_velocity_and_acceleration)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:135 (PiecewiseConstantCurvatureConnection.add_to_world)` (+2 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2705 (if_greater)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2723 (if_less)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2739 (if_greater_zero)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2772 (if_greater_eq)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2803 (if_eq_zero)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2821 (if_eq)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:344 (TestIfElse.test_if_one_arg)`

### `_if_else_sx`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2673-L2687`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2673-L2687) (15 LOC)

```python
def _if_else_sx(condition: ca.SX, if_result: ca.SX, else_result: ca.SX) -> ca.SX
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `condition`: `ca.SX` — The condition selecting between the results.
- `if_result`: `ca.SX` — The result while `condition` is not 0.
- `else_result`: `ca.SX` — The result while `condition` is 0.

**Returns:** `ca.SX` — The same expression as `ca.if_else`, without the cost of resolving its overloads.

**Implementation Details:**
- Key calls: `ca.SX.binary`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2669 (if_else)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2842 (if_eq_cases)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2867 (if_cases)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2909 (if_less_eq_cases)`

### `if_greater`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2690-L2705`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2690-L2705) (16 LOC)

```python
def if_greater(a: ScalarData, b: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `a > b` and `else_result` otherwise by converting `a` and `b` via `to_sx` and delegating to `if_else(ca.SX.binary(ca.OP_LT, b, a), if_result, else_result)`. Actively used cross-package (3 exact calls) for piecewise symbolic kinematics and control logic.

**Contract (Docstring):** Creates an expression that represents:
if a > b:
    return if_result
else:
    return else_result

**Parameters:**
- `a`: `ScalarData`
- `b`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_else`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:987 (RotationMatrix.from_x_axis)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2454 (AxisAngle.from_rotation_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2450 (AxisAngle.from_rotation_matrix)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2350 (normalize_angle)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:368 (TestIfElse.test_if_two_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:449 (TestIfElse.test_if_greater)`

### `if_less`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2708-L2723`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2708-L2723) (16 LOC)

```python
def if_less(a: ScalarData, b: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `a < b` and `else_result` otherwise via `if_else(ca.SX.binary(ca.OP_LT, to_sx(a), to_sx(b)), if_result, else_result)`. Actively used cross-package (8 exact calls) in spatial math and QP constraint/scaling formulas.

**Contract (Docstring):** Creates an expression that represents:
if a < b:
    return if_result
else:
    return else_result

**Parameters:**
- `a`: `ScalarData`
- `b`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_else`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1939 (Vector3.project_to_cone)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2457 (AxisAngle.from_rotation_matrix)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2758 (RigidMotionRate._first_order_coefficient)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2784 (RigidMotionRate._second_order_coefficient)`, `giskardpy/src/giskardpy/motion_statechart/constraint_builders.py:255 (GeometricConstraintBuilder._quaternion_error)`, `giskardpy/src/giskardpy/qp/dof_limits.py:328 (DegreeOfFreedomLimitProfiler._directional_velocity_bound)` (+2 more)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:370 (TestIfElse.test_if_two_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:459 (TestIfElse.test_if_less)`

### `if_greater_zero`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2726-L2739`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2726-L2739) (14 LOC)

```python
def if_greater_zero(condition: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `condition > 0` and `else_result` otherwise via `if_else(ca.SX.binary(ca.OP_LT, ca.SX(0), to_sx(condition)), if_result, else_result)`. One of the highest-traffic cross-package functions in `krrood-symbolic-math` (38 exact calls), extensively used in `krrood_spatial_math` (`RotationMatrix.rpy`, `Quaternion.slerp`) and `giskardpy` piecewise control expressions.

**Contract (Docstring):** Creates an expression that represents:
if condition > 0:
    return if_result
else:
    return else_result

**Parameters:**
- `condition`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_else`, `ca.SX.binary`, `ca.SX`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (38 sites) (cross-pkg: 38, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1056 (RotationMatrix.rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1059 (RotationMatrix.rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1062 (RotationMatrix.rpy)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2308 (Quaternion.slerp)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2309 (Quaternion.slerp)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2333 (Quaternion.slerp)` (+32 more)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:807 (TestPoint3.test_if_greater_zero)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:347 (TestIfElse.test_if_one_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:391 (TestIfElse.test_if_greater_zero)`

### `if_greater_eq_zero`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2742-L2754`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2742-L2754) (13 LOC)

```python
def if_greater_eq_zero(condition: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `condition >= 0` and `else_result` otherwise by delegating to `if_greater_eq(condition, 0, if_result, else_result)`. Used cross-package for sign/threshold branching in symbolic expressions.

**Contract (Docstring):** Creates an expression that represents:
if condition >= 0:
    return if_result
else:
    return else_result

**Parameters:**
- `condition`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_greater_eq`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2332 (Quaternion.slerp)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:346 (TestIfElse.test_if_one_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:400 (TestIfElse.test_if_greater_eq_zero)`

### `if_greater_eq`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2757-L2772`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2757-L2772) (16 LOC)

```python
def if_greater_eq(a: ScalarData, b: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `a >= b` and `else_result` otherwise via `if_else(ca.SX.binary(ca.OP_LE, to_sx(b), to_sx(a)), if_result, else_result)`. Used cross-package (2 exact calls) and internally by `if_greater_eq_zero` and `if_less_eq`.

**Contract (Docstring):** Creates an expression that represents:
if a >= b:
    return if_result
else:
    return else_result

**Parameters:**
- `a`: `ScalarData`
- `b`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_else`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1946 (Vector3.project_to_cone)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2421 (AxisAngle.from_rotation_matrix)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2754 (if_greater_eq_zero)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2788 (if_less_eq)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:369 (TestIfElse.test_if_two_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:419 (TestIfElse.test_if_greater_eq)`

### `if_less_eq`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2775-L2788`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2775-L2788) (14 LOC)

```python
def if_less_eq(a: ScalarData, b: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `a <= b` and `else_result` otherwise by delegating to `if_greater_eq(b, a, if_result, else_result)`. Used cross-package (2 exact calls) for threshold-clamped piecewise symbolic expressions.

**Contract (Docstring):** Creates an expression that represents:
if a <= b:
    return if_result
else:
    return else_result

**Parameters:**
- `a`: `ScalarData`
- `b`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_greater_eq`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2425 (AxisAngle.from_rotation_matrix)`, `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:209 (BrakingProfile.shifted_by)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:371 (TestIfElse.test_if_two_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:429 (TestIfElse.test_if_less_eq)`

### `if_eq_zero`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2791-L2803`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2791-L2803) (13 LOC)

```python
def if_eq_zero(condition: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `condition == 0` and `else_result` otherwise by inverting the branch order in `if_else(condition, else_result, if_result)` (since `if_else` takes its second branch when `condition == 0`). Actively used cross-package (10 exact calls) in `krrood_spatial_math` (`Vector3.safe_division`, `AxisAngle.from_quaternion`) and internally by `SymbolicMathType.safe_division` to guard against singularities.

**Contract (Docstring):** Creates an expression that represents:
if condition == 0:
    return if_result
else:
    return else_result

**Parameters:**
- `condition`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_else`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1864 (Vector3.safe_division)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1867 (Vector3.safe_division)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2394 (AxisAngle.from_quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2395 (AxisAngle.from_quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2400 (AxisAngle.from_quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2401 (AxisAngle.from_quaternion)` (+4 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:712 (SymbolicMathType.safe_division)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:715 (SymbolicMathType.safe_division)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:345 (TestIfElse.test_if_one_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:409 (TestIfElse.test_if_eq_zero)`

### `if_eq`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2806-L2821`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2806-L2821) (16 LOC)

```python
def if_eq(a: ScalarData, b: ScalarData, if_result: GenericSymbolicType, else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic conditional selecting `if_result` when `a == b` and `else_result` otherwise via `if_else(ca.SX.binary(ca.OP_EQ, to_sx(a), to_sx(b)), if_result, else_result)`. Used cross-package (6 exact calls) for discrete state dispatch inside compiled symbolic functions.

**Contract (Docstring):** Creates an expression that represents:
if a == b:
    return if_result
else:
    return else_result

**Parameters:**
- `a`: `ScalarData`
- `b`: `ScalarData`
- `if_result`: `GenericSymbolicType`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_else`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `cramph/src/cramph/nodes_for_testing.py:873 (NodeObservingAWrittenVariable.build_artifacts)`, `cramph/src/cramph/nodes_for_testing.py:909 (CompositeNodeObservingItsSecondChildRun.build_artifacts)`, `cramph/src/cramph/nodes_for_testing.py:963 (CompositeNodeObservingItsCancellingChildRun.build_artifacts)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1969 (Vector3.slerp)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1970 (Vector3.slerp)`, `giskardpy/src/giskardpy/qp/constraint_collection.py:142 (ConstraintCollection.link_to_motion_statechart_node)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:367 (TestIfElse.test_if_two_arg)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:439 (TestIfElse.test_if_eq)`

### `if_eq_cases`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2824-L2845`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2824-L2845) (22 LOC)

```python
def if_eq_cases(a: ScalarData, b_result_cases: Iterable[tuple[ScalarData, GenericSymbolicType]], else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic multi-way switch comparing `a` for equality against each `(b, b_result)` pair in `b_result_cases`, falling back to `else_result` if none match. Folds forward with `_if_else_sx(OP_EQ(a, b), b_result, result_sx)` (so if multiple cases match, the last matching case wins) and wraps the result in `_create_return_type(else_result)`; used in `cramph.compiled_tick` to dispatch life-cycle state transitions.

**Contract (Docstring):** Selects the result of the case whose value equals `a`.

> **Note:** If several cases equal `a`, the last of them is selected.

**Parameters:**
- `a`: `ScalarData` — The value compared against every case.
- `b_result_cases`: `Iterable[tuple[ScalarData, GenericSymbolicType]]` — The (value, result) pairs.
- `else_result`: `GenericSymbolicType` — The result while no case equals `a`.

**Returns:** `GenericSymbolicType` — The expression selecting between the results.

**Implementation Details:**
- Key calls: `_create_return_type(else_result).from_casadi_sx`, `_create_return_type`, `_if_else_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:445 (CompiledTick._create_next_life_cycle)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:480 (TestIfElse.test_if_eq_cases)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:501 (TestIfElse.test_if_eq_cases_set)`

### `if_cases`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2848-L2868`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2848-L2868) (21 LOC)

```python
def if_cases(cases: Sequence[tuple[ScalarData, GenericSymbolicType]], else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Builds a symbolic `if / elif / else` cascade from ordered `(guard, result)` pairs and a fallback `else_result`. Iterates `reversed(cases)` and folds with `_if_else_sx(guard, result, acc)` so the first nonzero guard selects its branch, wrapping the final expression in `_create_return_type(else_result)`. Note that any nonzero guard (including trinary `Unknown = 0.5`) evaluates truthy here; actively used in `cramph.node` and `cramph.compiled_tick` for binary statechart transition tables.

**Contract (Docstring):** If cases[0][0]:

return cases[0][1]
elif cases[1][0]:
    return cases[1][1]
...
else:
    return else_result

> **Warning:** Any guard that is not 0 selects its case, the trinary Unknown included.
    Use `trinary_if_cases` for guards in trinary logic.

**Parameters:**
- `cases`: `Sequence[tuple[ScalarData, GenericSymbolicType]]`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `_create_return_type(else_result).from_casadi_sx`, `_create_return_type`, `reversed`, `_if_else_sx`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:382 (CompiledTick._create_observation)`, `cramph/src/cramph/node.py:1441 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1422 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1408 (StatechartNode.create_lifecycle_transitions)`, `cramph/src/cramph/node.py:1477 (StatechartNode.create_life_cycle_forced_by_parent)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2884 (trinary_if_cases)`

### `trinary_if_cases`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2871-L2887`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2871-L2887) (17 LOC)

```python
def trinary_if_cases(cases: Sequence[tuple[ScalarData, GenericSymbolicType]], else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Trinary-safe variant of `if_cases` for guards in three-valued logic (`{False: 0, Unknown: 0.5, True: 1}`). Wraps each guard as `Scalar(guard).is_true()` before delegating to `if_cases` so a branch is taken strictly when its guard equals `True (1)` and never when `Unknown (0.5)`. Actively used cross-package (8 exact calls) across `cramph` (`composites`, `failure_handling`), `giskardpy` (`drive_tasks`), and `coraplex` (`GoalAction.build_artifacts`) to define node observation expressions.

**Contract (Docstring):** Like `if_cases`, for guards in trinary logic: a case is selected only while its
guard is True, never while it is Unknown.

**Parameters:**
- `cases`: `Sequence[tuple[ScalarData, GenericSymbolicType]]` — The (guard, result) pairs; the first guard that is True selects its result.
- `else_result`: `GenericSymbolicType` — The result while no guard is True.

**Returns:** `GenericSymbolicType` — The expression selecting between the results.

**Implementation Details:**
- Key calls: `if_cases`, `Scalar(guard).is_true`, `Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:266 (GoalAction.build_artifacts)`, `cramph/src/cramph/composites.py:398 (Sequence.build_artifacts)`, `cramph/src/cramph/composites.py:629 (RepeatUntil.build_artifacts)`, `cramph/src/cramph/composites.py:666 (TryAll.build_artifacts)`, `cramph/src/cramph/composites.py:727 (TryInOrder.build_artifacts)`, `cramph/src/cramph/composites.py:891 (StoppedWhenTrue.build_artifacts)` (+2 more)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:328 (TestIfElse.test_trinary_if_cases_selects_a_case_only_while_its_guard_is_true)`

### `if_less_eq_cases`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2890-L2912`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2890-L2912) (23 LOC)

```python
def if_less_eq_cases(a: ScalarData, b_result_cases: Sequence[tuple[ScalarData, GenericSymbolicType]], else_result: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** This only works if b_result_cases is sorted in ascending order.

if a <= b_result_cases[0][0]:
    return b_result_cases[0][1]
elif a <= b_result_cases[1][0]:
    return b_result_cases[1][1]
...
else:
    return else_result

**Parameters:**
- `a`: `ScalarData`
- `b_result_cases`: `Sequence[tuple[ScalarData, GenericSymbolicType]]`
- `else_result`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType` — Returns `_create_return_type(else_result).from_casadi_sx(casadi_sx=result_sx)`.

**Implementation Details:**
- Key calls: `_create_return_type(else_result).from_casadi_sx`, `_create_return_type`, `reversed`, `_if_else_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:523 (TestIfElse.test_if_less_eq_cases)`

### `substitution_cache`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2915-L2992`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2915-L2992) (78 LOC)

```python
def substitution_cache(method)
```

**Explanation:** Decorator that accelerates repeated construction of expensive symbolic expressions by memoizing a template CasADi graph parameterized by placeholder `FloatVariable`s (`method.__substitution_cache__`). On the first call for a given non-symbolic argument key, it invokes `method` once with placeholder `FloatVariable`s and variable-filled `Matrix` instances (`Matrix.create_filled_with_variables`); subsequent calls reuse the cached graph via `expression.substitute(...)`. Actively used cross-package (4 exact calls) in `giskardpy.qp.pos_in_vel_limits` and `krrood_spatial_math.spatial_types` to avoid rebuilding large kinematic/trajectory graphs.

**Contract (Docstring):** This decorator allows you to speed up complex symbolic math operations.

The operator computes the expression once with variables and stores it in a cache.
On subsequent calls, the cached expression is used and the args are substituted into
the variables, avoiding rebuilding of the computation graph.

**Parameters:**
- `method`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3462 (rotation_matrix_to_quaternion)`, `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:299 (SlowdownProfile._profiles)`, `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:349 (SlowdownProfile._next_velocity_and_acceleration)`, `giskardpy/src/giskardpy/qp/pos_in_vel_limits.py:417 (SlowdownProfile._acceleration_cap)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1410 (TestSubstitutionCache.test_substitution_cache_args.add_vectors)`

#### `substitution_cache.<locals>._variables_from_kwargs`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2925-L2936`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2925-L2936) (12 LOC)

```python
def _variables_from_kwargs(variable_kwargs: dict[str, SymbolicMathType]) -> list[FloatVariable | Scalar]
```

**Explanation:** Extracts the variables from SymbolicMathType kwargs.

**Parameters:**
- `variable_kwargs`: `dict[str, SymbolicMathType]`

**Returns:** `list[FloatVariable | Scalar]` — Returns `[item for arg in variable_kwargs.values() if isinstance(arg, SymbolicMathType) for item in arg.flatten()]`.

**Implementation Details:**
- Key calls: `variable_kwargs.values`, `isinstance`, `arg.flatten`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `substitution_cache` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `substitution_cache.<locals>._create_placeholder_kwargs`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2938-L2960`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2938-L2960) (23 LOC)

```python
def _create_placeholder_kwargs(bound_arguments: BoundArguments) -> dict[str, Any]
```

**Explanation:** This function creates placeholder kwargs for the given bound arguments by
replacing all SymbolicMathType variables with placeholder float variables.

**Parameters:**
- `bound_arguments`: `BoundArguments` — The bound arguments to create placeholder kwargs for.

**Returns:** `dict[str, Any]` — The placeholder kwargs.

**Implementation Details:**
- Key calls: `bound_arguments.arguments.items`, `FloatVariable`, `Matrix.create_filled_with_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `substitution_cache` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `substitution_cache.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2963-L2990`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2963-L2990) (28 LOC)

```python
@wraps(method)
def wrapper(*args, **kwargs)
```

**Explanation:** Runtime wrapper returned by `substitution_cache` that binds call arguments via `inspect.signature(method).bind`, builds a cache key from all non-`SymbolicMathType` arguments, populates the cache on miss by executing `method(**placeholder_kwargs)`, and substitutes flattened runtime symbolic arguments into the cached template expression (or generator of expressions if the wrapped function returns a `tuple`).

**Parameters:**
- `*args`
- `**kwargs`

**Implementation Details:**
- Key calls: `expression.substitute`, `isinstance`, `expr.substitute`, `_variables_from_kwargs`, `_create_placeholder_kwargs`, `method`, `tuple`, `bound_arguments.arguments.values`, `bound_arguments.apply_defaults`, `signature.bind` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `substitution_cache` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `CasadiLock`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L64-L103`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L64-L103) | **Class references:** 3 prod, 2 test

Serialises every construction and copy of a CasADi expression.

CasADi reference-counts the nodes its expressions share without atomics, so two
threads building or copying expressions that reach the same node corrupt those
counts and crash the process natively. Every code path that creates or copies an
expression from more than one thread must hold this lock.

> **Note:**
    Take it innermost. A memoized call already copies its cached expression under
    this lock, so acquiring a memoization lock while holding this one would order
    the two locks both ways round.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_lock` | `ClassVar[threading.RLock]` | `threading.RLock()` | The single lock every CasADi expression is built and copied under.  Reentrant because building an expression composes other expressions, and copying one copies the expressions it contains. |

#### `CasadiLock.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L87-L92`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L87-L92) (6 LOC)

```python
def __enter__(self) -> CasadiLock
```

**Explanation:** Waits until no other thread is inside CasADi.

**Returns:** `CasadiLock` — Returns `self`.

**Implementation Details:**
- Key calls: `self._lock.acquire`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CasadiLock.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L94-L103`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L94-L103) (10 LOC)

```python
def __exit__(self, exception_type: type[BaseException] | None, exception: BaseException | None, traceback: TracebackType | None) -> None
```

**Explanation:** Lets the next thread into CasADi.

**Parameters:**
- `exception_type`: `type[BaseException] | None`
- `exception`: `BaseException | None`
- `traceback`: `TracebackType | None`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._lock.release`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `VariableGroup`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L107-L115`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L107-L115) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A homogeneous, ordered group of variables that forms one input block.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `tuple[FloatVariable, ...]` | *(required)* |  |

#### `VariableGroup.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L114-L115`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L114-L115) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of `FloatVariable` entries in `self.variables`, representing the length of a single contiguous input block for a `CompiledFunction`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `VariableParameters`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L119-L148`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L119-L148) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 29 prod, 17 test

A collection of variable groups that define the input blocks of a compiled function.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `groups` | `tuple[VariableGroup, ...]` | *(required)* |  |

#### `VariableParameters.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L126-L127`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L126-L127) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of `VariableGroup` input blocks in `self.groups`, which equals the expected positional argument count when calling `CompiledFunction.__call__`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `VariableParameters.flatten`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L129-L130`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L129-L130) (2 LOC)

```python
def flatten(self) -> tuple[FloatVariable, ...]
```

**Explanation:** Flattens all `VariableGroup`s in `self.groups` in order into a single tuple of `FloatVariable` instances. Used by `CompiledFunction.__post_init__` and `_validate_variables` to check for missing free variables, duplicate variables, and constant-expression detection.

**Returns:** `tuple[FloatVariable, ...]`

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:317 (CompiledFunction.__post_init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:324 (CompiledFunction._validate_variables)`

#### `VariableParameters.from_lists`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L133-L141`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L133-L141) (9 LOC)

```python
@classmethod
def from_lists(cls, *args: list[FloatVariable]) -> VariableParameters
```

**Explanation:** Convenience factory wrapping one or more `list[FloatVariable]` sequences into corresponding `VariableGroup`s inside a `VariableParameters` object. Heavily used cross-package (14 prod call sites across `cramph.compiled_tick` and `giskardpy` QP/monitor/trajectory compilers) to partition compiled function inputs by data source (e.g., world state vs. auxiliary variables).

**Contract (Docstring):** Creates a new instance of VariableParameters from multiple lists.

**Parameters:**
- `*args`: `list[FloatVariable]` — A variable number of lists, where each list contains FloatVariable instances.

**Returns:** `VariableParameters` — A new instance of VariableParameters created from the provided lists.

**Implementation Details:**
- Key calls: `cls`, `tuple`, `VariableGroup`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 1, dynamic: 0, tests: 14)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:293 (CompiledTick._compile_pass)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:281 (NoMonitoredTaskApproachingItsGoal._compile_errors)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:596 (StillProgressing._error_slopes)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:412 (CartesianPositionTrajectory.compile_current_point_on_tick)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:160 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:164 (QPDataExplicitFactory.compile)` (+8 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:748 (SymbolicMathType.evaluate)`
- Test references: `test/krrood_test/test_symbolic_math/test_float_variable_data.py:122 (test_registering_an_expression_keeps_earlier_bound_functions_readable)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:610 (TestFloatVariable.test_float_variable_unique)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:938 (TestCompiledFunction.test_dense_two_params)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:961 (TestCompiledFunction.test_stacked_compiled_function_dense)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:996 (TestCompiledFunction.test_multiple_args)` (+9 more)

#### `VariableParameters.to_casadi_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L143-L148`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L143-L148) (6 LOC)

```python
def to_casadi_parameters(self) -> list[ca.SX]
```

**Explanation:** Converts each `VariableGroup` in `self.groups` into a column vector `ca.SX` via `to_sx(list(group.variables))`, returning an empty list when no groups are defined. Passed directly as the input signature list to `ca.Function` inside `_DenseLayout.compile` and `_SparseLayout.compile`.

**Returns:** `list[ca.SX]`

**Implementation Details:**
- Key calls: `len`, `to_sx`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:366 (CompiledFunction._setup_compiled_function)`

### Class `_Layout`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L152-L169`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L152-L169) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Represents an abstract base class for layout handling and compilation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `compiled` | `CompiledFunction` | *(required)* | Reference to the CompiledFunction that is being compiled. |

#### `_Layout.is_empty_result`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L162-L163`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L162-L163) (2 LOC)

```python
def is_empty_result(self) -> bool
```

**Explanation:** Checks whether `self.compiled.expression` has zero rows (`len(...) == 0`), signaling an empty symbolic expression that needs no CasADi compilation.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `_Layout.compile`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L166-L166`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L166-L166) (1 LOC)

```python
@abstractmethod
def compile(self, *, casadi_parameters: list[ca.SX]) -> None
```

**Explanation:** Abstract strategy method implemented by `_DenseLayout` and `_SparseLayout` to densify or sparsify `self.compiled.expression.casadi_sx`, instantiate `ca.Function`, and allocate its zero-copy `ca.FunctionBuffer` and evaluator.

**Parameters:**
- `casadi_parameters`: `list[ca.SX]`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.symbolic_math.symbolic_math._DenseLayout.compile`, `krrood.symbolic_math.symbolic_math._SparseLayout.compile`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:365 (CompiledFunction._setup_compiled_function)`

#### `_Layout.setup_output`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L169-L169`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L169-L169) (1 LOC)

```python
@abstractmethod
def setup_output(self) -> None
```

**Explanation:** Abstract strategy method implemented by `_DenseLayout` and `_SparseLayout` to allocate `self.compiled._out` (a Fortran-contiguous NumPy array or SciPy CSC matrix) and bind its data buffer into `_function_buffer.set_res(0, ...)`.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.symbolic_math.symbolic_math._DenseLayout.setup_output`, `krrood.symbolic_math.symbolic_math._SparseLayout.setup_output`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:316 (CompiledFunction.__post_init__)`

### Class `_DenseLayout`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L173-L196`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L173-L196) | **Bases:** `_Layout` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Strategy for dense compiled function setup.

#### `_DenseLayout.compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L178-L187`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L178-L187) (10 LOC)

```python
def compile(self, *, casadi_parameters: list[ca.SX]) -> None
```

**Explanation:** Overrides `_Layout.compile` for dense outputs: calls `ca.densify` on `self.compiled.expression.casadi_sx`, builds `ca.Function('f', casadi_parameters, [expr])`, and unpacks `(_function_buffer, _function_evaluator)` via `.buffer()` for allocation-free evaluations.

**Parameters:**
- `casadi_parameters`: `list[ca.SX]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.compiled._compiled_casadi_function.buffer`, `ca.Function`, `ca.densify`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math._Layout.compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math._Layout.compile`

#### `_DenseLayout.setup_output`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L189-L196`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L189-L196) (8 LOC)

```python
def setup_output(self) -> None
```

**Explanation:** Overrides `_Layout.setup_output` for dense outputs: allocates a Fortran-order (`order='F'`) zeroed `np.ndarray` matching CasADi's column-major layout (collapsing single-column shapes to 1-D `(rows,)`), stores it on `self.compiled._out`, and binds `memoryview(self.compiled._out)` as result slot 0 of `_function_buffer`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.compiled._function_buffer.set_res`, `memoryview`, `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math._Layout.setup_output) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math._Layout.setup_output`

### Class `_SparseLayout`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L200-L231`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L200-L231) | **Bases:** `_Layout` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Strategy for sparse compiled function setup.

#### `_SparseLayout.compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L205-L218`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L205-L218) (14 LOC)

```python
def compile(self, *, casadi_parameters: list[ca.SX]) -> None
```

**Explanation:** Overrides `_Layout.compile` for sparse outputs: calls `ca.sparsify` on `self.compiled.expression.casadi_sx`, constructs `ca.Function` and its buffer/evaluator, and pre-extracts the static Compressed Column Storage sparsity structure (`csc_indices`, `csc_indptr`) and non-zero value buffer (`np.zeros(nnz)`).

**Parameters:**
- `casadi_parameters`: `list[ca.SX]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.zeroes`
- Key calls: `np.zeros`, `self.compiled.expression.casadi_sx.nnz`, `self.compiled.expression.casadi_sx.sparsity().get_ccs`, `self.compiled.expression.casadi_sx.sparsity`, `self.compiled._compiled_casadi_function.buffer`, `ca.Function`, `ca.sparsify`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math._Layout.compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math._Layout.compile`

#### `_SparseLayout.setup_output`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L220-L231`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L220-L231) (12 LOC)

```python
def setup_output(self) -> None
```

**Explanation:** Overrides `_Layout.setup_output` for sparse outputs: wraps the preallocated non-zero value array and CCS indices into a `scipy.sparse.csc_matrix` stored on `self.compiled._out` and binds `memoryview(out.data)` directly into `_function_buffer.set_res(0, ...)` so each evaluation updates non-zeros in place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.compiled._function_buffer.set_res`, `memoryview`, `sp.csc_matrix`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math._Layout.setup_output) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math._Layout.setup_output`

### Class `CompiledFunction`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L235-L454`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L235-L454) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 24 prod, 0 test

A compiled symbolic function that can be efficiently evaluated with CasADi.

This class compiles symbolic expressions into optimized CasADi functions that can be
evaluated efficiently. It supports both sparse and dense matrices and handles
parameter substitution automatically.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicMathType` | *(required)* | The symbolic expression to compile. |
| `variable_parameters` | `VariableParameters \| None` | `None` | The input parameters for the compiled symbolic expression. |
| `sparse` | `bool` | `False` | Whether to return a sparse matrix or a dense numpy matrix. |
| `_layout` | `_Layout` | `field(init=False, repr=False)` | The layout strategy to use for the compiled function. |
| `_compiled_casadi_function` | `ca.Function` | `field(init=False, repr=False)` |  |
| `_function_buffer` | `ca.FunctionBuffer` | `field(init=False, repr=False)` |  |
| `_function_evaluator` | `partial` | `field(init=False, repr=False)` | Helpers to avoid new memory allocation during function evaluation. |
| `_out` | `np.ndarray \| sp.csc_matrix` | `field(init=False)` | The result of a function evaluation is stored in this variable. |
| `_is_constant` | `bool` | `False` | Used to memorize if the result must be recomputed every time. |
| `_call_lock` | `threading.Lock` | `field(default_factory=threading.Lock, init=False, repr=False)` | Serialises `__call__` so binding every positional argument into, and evaluating from, the shared `_function_buffer`/`_out` buffers is atomic to concurrent callers.  Does not guard `bind_args_to_memory_view` or `evaluate` when called directly: production call sites bind once during setup and then call `evaluate()` alone on every control-loop tick from a single owning thread, and that path stays lock-free to avoid adding synchronization cost to a real-time loop. |

#### `CompiledFunction.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L296-L318`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L296-L318) (23 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes and compiles a `CompiledFunction` upon construction. Defaults `variable_parameters` from `expression.free_variables()` when omitted, validates completeness and uniqueness via `_validate_variables`, short-circuits empty expressions via `_setup_empty_result`, compiles via `_DenseLayout` or `_SparseLayout` and binds the output buffer, and pre-evaluates zero-parameter constant expressions once via `_setup_constant_result`.

**Implementation Details:**
- Mutates state: `self.variable_parameters`
- Key calls: `len`, `self.variable_parameters.flatten`, `self._setup_constant_result`, `self._layout.setup_output`, `self._setup_compiled_function`, `self._setup_empty_result`, `self._validate_variables`, `self.expression.free_variables`, `VariableParameters`, `tuple` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CompiledFunction._validate_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L320-L343`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L320-L343) (24 LOC)

```python
def _validate_variables(self)
```

**Explanation:** Validates variables for both missing and duplicate issues.

**Implementation Details:**
- Key calls: `len`, `Counter`, `variable_counts.items`, `range`, `DuplicateVariablesError`, `HasFreeVariablesError`, `list`, `set(self.expression.free_variables()).difference`, `set`, `self.expression.free_variables` (+1 more)
- Raises: `DuplicateVariablesError`; `HasFreeVariablesError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:309 (CompiledFunction.__post_init__)`

#### `CompiledFunction._setup_empty_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L345-L353`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L345-L353) (9 LOC)

```python
def _setup_empty_result(self) -> None
```

**Explanation:** Setup result for empty expressions.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._is_constant`, `self._out`
- Key calls: `sp.csc_matrix`, `np.empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:312 (CompiledFunction.__post_init__)`

#### `CompiledFunction.is_result_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L355-L356`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L355-L356) (2 LOC)

```python
def is_result_empty(self) -> bool
```

**Explanation:** Returns `True` when `self._out.size == 0`, enabling cross-package callers (e.g., `giskardpy` QP matrix builders) to skip empty constraint or task blocks without querying CasADi.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:177 (TfPublisherModelCallback.compile_tf_expression)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:232 (TfPublisherModelCallback.update_tf_message)`

#### `CompiledFunction._setup_compiled_function`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L358-L367`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L358-L367) (10 LOC)

```python
def _setup_compiled_function(self) -> None
```

**Explanation:** Setup the CasADi compiled function.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._layout`
- Key calls: `self._layout.compile`, `self.variable_parameters.to_casadi_parameters`, `_SparseLayout`, `_DenseLayout`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:315 (CompiledFunction.__post_init__)`

#### `CompiledFunction._setup_constant_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L369-L377`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L369-L377) (9 LOC)

```python
def _setup_constant_result(self) -> None
```

**Explanation:** Setup result for constant expressions (no parameters).

For expressions with no free parameters, we can evaluate once and return the
constant result for all future calls.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._is_constant`
- Key calls: `self._function_evaluator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:318 (CompiledFunction.__post_init__)`

#### `CompiledFunction.bind_args_to_memory_view`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L379-L392`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L379-L392) (14 LOC)

```python
def bind_args_to_memory_view(self, *, arg_idx: int, numpy_array: np.ndarray) -> None
```

**Explanation:** Binds input block `arg_idx` of `_function_buffer` directly to `memoryview(numpy_array)` (no-op for constant functions). Allows control loops (`cramph`, `giskardpy`, `FloatVariableData`) to bind stable NumPy buffers once during setup and execute subsequent `evaluate()` calls lock-free with zero copies (7 cross-package prod call sites).

**Contract (Docstring):** Binds the arg at index arg_idx to the memoryview of a numpy_array.

If your args keep the same memory across calls, you only need to bind them once.

> **Warning:** Not synchronized with `evaluate` or `__call__`. Calling
    this directly from multiple threads on the same instance, concurrently with
    an `evaluate` call, is not protected by `_call_lock`.

**Parameters:**
- `arg_idx`: `int`
- `numpy_array`: `np.ndarray`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._function_buffer.set_arg`, `memoryview`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:299 (CompiledTick._compile_pass)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:287 (NoMonitoredTaskApproachingItsGoal._compile_errors)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:418 (CartesianPositionTrajectory.compile_current_point_on_tick)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:100 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:179 (TfPublisherModelCallback.compile_tf_expression)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:167 (CollisionDetectorModelUpdater.compile_collision_fks)` (+1 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:45 (BoundArgument.point_at)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:433 (CompiledFunction.__call__)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:984 (TestCompiledFunction.test_single_args_with_bind)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1013 (TestCompiledFunction.test_multiple_args_with_bind)`

#### `CompiledFunction.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L394-L405`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L394-L405) (12 LOC)

```python
def evaluate(self) -> np.ndarray | sp.csc_matrix
```

**Explanation:** Executes the compiled CasADi `_function_evaluator()` using whatever input memoryviews were previously bound and returns the in-place output buffer `self._out` (skipping execution when `_is_constant` is `True`). Hot-path lock-free evaluation API called every tick by `cramph.CompiledTick` and `giskardpy` tasks/monitors (10 cross-package prod sites).

**Contract (Docstring):** Evaluate the compiled function with the current args.

> **Warning:** Not synchronized with `bind_args_to_memory_view` or
    `__call__`. Calling this directly from multiple threads on the same
    instance is not protected by `_call_lock`; the intended usage is one
    owning thread binding once and then calling this repeatedly.

**Returns:** `np.ndarray | sp.csc_matrix`

**Implementation Details:**
- Key calls: `self._function_evaluator`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:307 (CompiledTick._compile_pass)`, `cramph/src/cramph/compiled_tick.py:499 (CompiledTick.settle)`, `cramph/src/cramph/compiled_tick.py:508 (CompiledTick.settle)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:335 (NoMonitoredTaskApproachingItsGoal.on_tick)`, `giskardpy/src/giskardpy/motion_statechart/tasks/cartesian_tasks.py:491 (CartesianPositionTrajectory.on_tick)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:108 (RerunModelCallback.compute)` (+4 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:434 (CompiledFunction.__call__)`
- Test references: `test/krrood_test/test_symbolic_math/test_float_variable_data.py:128 (test_registering_an_expression_keeps_earlier_bound_functions_readable)`

#### `CompiledFunction.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L407-L434`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L407-L434) (28 LOC)

```python
def __call__(self, *args: np.ndarray) -> np.ndarray | sp.csc_matrix
```

**Explanation:** Thread-safe evaluation entry point acquiring `self._call_lock` to serialize binding and evaluation across concurrent callers. Returns `self._out` immediately for constant expressions, verifies `len(args) == len(self.variable_parameters)` (raising `WrongNumberOfArgsError` on mismatch), binds each NumPy float array via `bind_args_to_memory_view`, and returns `self.evaluate()`.

**Contract (Docstring):** Efficiently evaluate the compiled function with positional arguments by directly
writing the memory of the numpy arrays to the memoryview of the compiled
function. Similarly, the result will be written to the output buffer and does
not allocate new memory on each eval.

Safe to call concurrently from multiple threads on the same instance:
`_call_lock` serialises the bind-then-evaluate sequence so one caller
cannot observe another caller's in-flight arguments or result.

**Parameters:**
- `*args`: `np.ndarray` — A numpy array for each VariableGroup in self.variable_parameters. .. warning:: Make sure the numpy array is of type float! (check is too expensive)

**Returns:** `np.ndarray | sp.csc_matrix` — The evaluated result as numpy array or sparse matrix

**Implementation Details:**
- Key calls: `len`, `WrongNumberOfArgsError`, `enumerate`, `self.bind_args_to_memory_view`, `self.evaluate`
- Raises: `WrongNumberOfArgsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CompiledFunction.call_with_kwargs`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L436-L454`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L436-L454) (19 LOC)

```python
def call_with_kwargs(self, **kwargs: float) -> np.ndarray
```

**Explanation:** Call the object instance with the provided keyword arguments.

This method retrieves the required arguments from the keyword arguments based on the defined
`variable_parameters`, compiles them into an array, and then calls the instance
with the constructed array.

**Parameters:**
- `**kwargs`: `float` — A dictionary of keyword arguments containing the parameters that match the variables defined in `variable_parameters`.

**Returns:** `np.ndarray` — A NumPy array resulting from invoking the callable object instance with the filtered arguments.

**Implementation Details:**
- Key calls: `self`, `np.array`, `args.append`, `str`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:575 (TestFloatVariable.test_arithmetic_operations)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:593 (TestFloatVariable.test_comparison_operations)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:725 (TestExpression.test_jacobian_dot)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:726 (TestExpression.test_jacobian_dot)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:767 (TestExpression.test_jacobian_ddot)` (+2 more)

### Class `CompiledFunctionWithViews`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L458-L517`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L458-L517) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 1 test

A wrapper for CompiledFunction which automatically splits the result array into
multiple views, with minimal overhead.

Useful, when many arrays must be evaluated at the same time, especially when they
depend on the same variables. __call__ returns first a list of expressions, followed
by additional_views. e.g. CompiledFunctionWithViews(expressions=[expr1, expr2],
additional_views=[(start, end)])     returns [expr1_result, expr2_result,
np.concatenate([expr1_result, expr2_result])[start:end]]

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expressions` | `list[SymbolicMathType]` | *(required)* | The list of expressions to be compiled. |
| `parameters` | `VariableParameters` | *(required)* | The input parameters for the compiled symbolic expression. |
| `additional_views` | `list[slice] \| None` | `field(default_factory=list)` | If additional views are required that don't correspond to the expressions directly. |
| `compiled_function` | `CompiledFunction` | `field(init=False)` | Reference to the compiled function. |
| `split_out_view` | `list[np.ndarray]` | `field(init=False)` | Views to the out buffer of the compiled function. |

#### `CompiledFunctionWithViews.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L495-L508`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L495-L508) (14 LOC)

```python
def __post_init__(self)
```

**Explanation:** Stacks all `self.expressions` vertically via `Matrix.vstack`, compiles them into a single dense `CompiledFunction` sharing common subexpressions, computes cumulative row offsets, and constructs zero-copy NumPy slice views (`np.split` plus any `additional_views`) over `self.compiled_function._out`.

**Implementation Details:**
- Mutates state: `self.compiled_function`, `self.split_out_view`
- Key calls: `self.split_out_view.append`, `np.split`, `slices.append`, `combined_expression.compile`, `Matrix.vstack`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CompiledFunctionWithViews.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L510-L517`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L510-L517) (8 LOC)

```python
def __call__(self, *args: np.ndarray) -> list[np.ndarray]
```

**Explanation:** Makes instances callable as functions.

**Parameters:**
- `*args`: `np.ndarray` — A numpy array for each List[FloatVariable] in self.variable_parameters.

**Returns:** `list[np.ndarray]` — A np array for each expression, followed by arrays corresponding to the additional views. They are all views on self.compiled_function.out.

**Implementation Details:**
- Key calls: `self.compiled_function`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `SymbolicMathType`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L521-L952`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L521-L952) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 34 prod, 10 test

A wrapper around CasADi's ca.SX, with better usability.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_casadi_sx` | `ca.SX` | `field(kw_only=True, default_factory=ca.SX, repr=False)` | Reference to the casadi data structure of type casadi.SX. |
| `pinned_free_variables` | `list[FloatVariable]` | `field(kw_only=True, repr=False, default_factory=list, metadata=JSONMetadata(serialize=False).as_dict())` | Strong references to this expression's free variables, keeping them alive.  `FloatVariable._registry` holds its variables weakly, so an expression whose variables are referenced nowhere else can no longer report them. Empty means this expression pins nothing, which is the case for every expression built by `from_casadi_sx` and therefore for every result of an arithmetic operation. |

#### `SymbolicMathType.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L546-L548`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L546-L548) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-init hook invoked by concrete subclasses (`Scalar`, `Vector`, `Matrix`, and `krrood_spatial_math` spatial types — 10 cross-package call sites). Populates `self.pinned_free_variables` with `[]` if `self.is_constant()` (avoiding a CasADi graph scan) or `self.free_variables()` otherwise, keeping strong Python references so weakly registered `FloatVariable`s stay alive in `FloatVariable._registry`.

**Implementation Details:**
- Mutates state: `self.pinned_free_variables`
- Key calls: `self.is_constant`, `self.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 3, dynamic: 0, tests: 0)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:302 (HomogeneousTransformationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:725 (RotationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1162 (Point3.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1409 (Point2.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1649 (Vector3.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2020 (Quaternion.__init__)` (+4 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1110 (Scalar.__init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1524 (Vector.__init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1680 (Matrix.__init__)`

#### `SymbolicMathType.from_casadi_sx`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L551-L556`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L551-L556) (6 LOC)

```python
@classmethod
def from_casadi_sx(cls, *, casadi_sx: ca.SX) -> Self
```

**Explanation:** Fast internal/cross-package factory (17 cross-package prod call sites across `krrood_spatial_math`, 67 intra-package) that allocates `cls.__new__(cls)`, assigns `result.casadi_sx = casadi_sx` (triggering `_verify_type`), and leaves `pinned_free_variables = []` to avoid scanning CasADi graphs on every intermediate arithmetic operation.

**Parameters:**
- `casadi_sx`: `ca.SX`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (17 sites) (cross-pkg: 17, intra-pkg: 67, dynamic: 19, tests: 6)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:617 (HomogeneousTransformationMatrix.position)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:660 (HomogeneousTransformationMatrix.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1201 (Point3.from_iterable)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1259 (Point3.__add__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1279 (Point3.__sub__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1275 (Point3.__sub__)` (+11 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:624 (SymbolicMathType.__getitem__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:626 (SymbolicMathType.__getitem__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:627 (SymbolicMathType.__getitem__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:652 (SymbolicMathType.flatten)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:805 (SymbolicMathType.__neg__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:808 (SymbolicMathType.__abs__)` (+61 more)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2462 (TestConstantEntriesAreNormalised.test_pose_repairs_its_bottom_row)`, `test/krrood_spatial_math_test/test_spatial_types.py:2468 (TestConstantEntriesAreNormalised.test_rotation_matrix_repairs_its_bottom_row)`, `test/krrood_spatial_math_test/test_spatial_types.py:2474 (TestConstantEntriesAreNormalised.test_rotation_matrix_drops_any_translation)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:878 (TestSymbolicType.test_a_scalar_hashes_as_its_casadi_expression)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:885 (TestSymbolicType.test_hashing_a_non_scalar_raises_a_type_error)` (+1 more)

#### `SymbolicMathType.casadi_sx`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L559-L560`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L559-L560) (2 LOC)

```python
@property
def casadi_sx(self) -> ca.SX
```

**Explanation:** Property returning the underlying `ca.SX` symbolic matrix wrapped by this object. Extensively accessed cross-package (40 prod sites across `krrood_spatial_math` and `giskardpy`, 77 intra-package) for low-level CasADi interoperability.

**Returns:** `ca.SX`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (40 sites) (cross-pkg: 40, intra-pkg: 77, dynamic: 19, tests: 15)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:301 (HomogeneousTransformationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:299 (HomogeneousTransformationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:575 (HomogeneousTransformationMatrix.dot)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:617 (HomogeneousTransformationMatrix.position)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:660 (HomogeneousTransformationMatrix.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:679 (HomogeneousTransformationMatrix.copy_with_new_reference_frames)` (+34 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:180 (_DenseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:179 (_DenseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:183 (_DenseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:207 (_SparseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:206 (_SparseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:210 (_SparseLayout.compile)` (+71 more)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:769 (TestPoint3.test_from_iterable_copies_a_symbolic_math_type_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:777 (TestPoint3.test_from_iterable_copies_a_raw_casadi_sx_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:778 (TestPoint3.test_from_iterable_copies_a_raw_casadi_sx_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:1163 (TestVector3.test_init)`, `test/krrood_spatial_math_test/test_spatial_types.py:1416 (TestVector3.test_from_iterable_copies_a_symbolic_math_type_input)` (+10 more)

#### `SymbolicMathType.casadi_sx[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L563-L565`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L563-L565) (3 LOC)

```python
@casadi_sx.setter
def casadi_sx(self, casadi_sx: ca.SX) -> None
```

**Explanation:** Property setter assigning `self._casadi_sx = casadi_sx` and immediately invoking the subclass's `_verify_type()` hook to enforce shape invariants (e.g., `(1, 1)` for `Scalar`, column vector for `Vector`, `(4, 4)` for `HomogeneousTransformationMatrix`).

**Parameters:**
- `casadi_sx`: `ca.SX`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._casadi_sx`
- Key calls: `self._verify_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (40 sites) (cross-pkg: 40, intra-pkg: 77, dynamic: 19, tests: 15)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:301 (HomogeneousTransformationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:299 (HomogeneousTransformationMatrix.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:575 (HomogeneousTransformationMatrix.dot)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:617 (HomogeneousTransformationMatrix.position)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:660 (HomogeneousTransformationMatrix.pose)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:679 (HomogeneousTransformationMatrix.copy_with_new_reference_frames)` (+34 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:180 (_DenseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:179 (_DenseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:183 (_DenseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:207 (_SparseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:206 (_SparseLayout.compile)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:210 (_SparseLayout.compile)` (+71 more)
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:769 (TestPoint3.test_from_iterable_copies_a_symbolic_math_type_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:777 (TestPoint3.test_from_iterable_copies_a_raw_casadi_sx_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:778 (TestPoint3.test_from_iterable_copies_a_raw_casadi_sx_input)`, `test/krrood_spatial_math_test/test_spatial_types.py:1163 (TestVector3.test_init)`, `test/krrood_spatial_math_test/test_spatial_types.py:1416 (TestVector3.test_from_iterable_copies_a_symbolic_math_type_input)` (+10 more)

#### `SymbolicMathType._verify_type`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L568-L573`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L568-L573) (6 LOC)

```python
@abstractmethod
def _verify_type(self)
```

**Explanation:** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix._verify_type`, `krrood_spatial_math.spatial_types.RotationMatrix._verify_type`, `krrood_spatial_math.spatial_types.Point3._verify_type`, `krrood_spatial_math.spatial_types.Point2._verify_type`, `krrood_spatial_math.spatial_types.Vector3._verify_type`, `krrood_spatial_math.spatial_types.Quaternion._verify_type`, `krrood_spatial_math.spatial_types.AxisAngle._verify_type`, `krrood_spatial_math.spatial_types.VectorPair._verify_type` (+5 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:565 (SymbolicMathType.casadi_sx)`

#### `SymbolicMathType.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L575-L576`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L575-L576) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Returns `str(self.casadi_sx)`, delegating textual formatting to CasADi's symbolic expression printer.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.symbolic_math.symbolic_math.FloatVariable.__str__`

#### `SymbolicMathType.__hash__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L578-L585`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L578-L585) (8 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Hashes scalar symbolic expressions via `hash(self.casadi_sx)` so `Scalar` and `FloatVariable` expressions can be used as dictionary keys and set members (4 cross-package call sites). Raises `UnhashableExpressionError` for non-scalar vectors or matrices.

**Returns:** `int` — The hash of the casadi expression.

**Implementation Details:**
- Key calls: `hash`, `self.is_scalar`, `UnhashableExpressionError`
- Raises: `UnhashableExpressionError` (If the expression is not a scalar.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.HomogeneousTransformationMatrix.__hash__`, `krrood_spatial_math.spatial_types.Point2.__hash__`, `krrood_spatial_math.spatial_types.Pose.__hash__`, `krrood_spatial_math.spatial_types.Pose2D.__hash__`, `krrood.symbolic_math.symbolic_math.FloatVariable.__hash__`
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:693 (HomogeneousTransformationMatrix.__hash__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1495 (Point2.__hash__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3269 (Pose.__hash__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3459 (Pose2D.__hash__)`

#### `SymbolicMathType.pretty_str`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L587-L603`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L587-L603) (17 LOC)

```python
def pretty_str(self) -> list[list[str]]
```

**Explanation:** Turns a symbolic type into a more or less readable string.

**Returns:** `list[list[str]]` — Returns `result_list`.

**Implementation Details:**
- Key calls: `range`, `str`, `s.split`, `reversed`, `len`, `x.split`, `result.replace`, `np.zeros(self.shape).tolist`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:671 (TestExpression.test_pretty_str)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:872 (TestSymbolicType.test_to_str)`

#### `SymbolicMathType.is_scalar`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L605-L606`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L605-L606) (2 LOC)

```python
def is_scalar(self) -> bool
```

**Explanation:** Returns `self._casadi_sx.is_scalar()`, i.e., whether the underlying CasADi expression has shape `(1, 1)`.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._casadi_sx.is_scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:583 (SymbolicMathType.__hash__)`

#### `SymbolicMathType.__array__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L608-L609`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L608-L609) (2 LOC)

```python
def __array__(self)
```

**Explanation:** NumPy array protocol hook returning `self.to_np()`, allowing constant symbolic expressions to be passed directly to NumPy functions (`np.asarray`, `np.allclose`, etc.) without manually calling `.to_np()`.

**Implementation Details:**
- Key calls: `self.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicMathType.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L611-L612`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L611-L612) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a concise debug representation `'ClassName(<casadi_inner>)'` by slicing off CasADi's `'SX('` prefix and trailing `')'` from `repr(self.casadi_sx)`.

**Implementation Details:**
- Key calls: `repr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.symbolic_math.symbolic_math.Scalar.__repr__`, `krrood.symbolic_math.symbolic_math.FloatVariable.__repr__`

#### `SymbolicMathType.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L614-L627`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L614-L627) (14 LOC)

```python
def __getitem__(self, item: np.ndarray | int | slice | tuple[int | slice, int | slice]) -> Scalar | Vector
```

**Explanation:** Gives this class the getitem behavior of numpy.

**Parameters:**
- `item`: `np.ndarray | int | slice | tuple[int | slice, int | slice]`

**Returns:** `Scalar | Vector`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `Vector.from_casadi_sx`, `Scalar.from_casadi_sx`, `isinstance`, `np.where`, `slice`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicMathType.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L629-L637`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L629-L637) (9 LOC)

```python
def __setitem__(self, key: int | slice | tuple[int | slice, int | slice], value: ScalarData | VectorData | MatrixData)
```

**Explanation:** Gives this class the setitem behavior of numpy.

**Parameters:**
- `key`: `int | slice | tuple[int | slice, int | slice]`
- `value`: `ScalarData | VectorData | MatrixData`

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicMathType.shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L640-L641`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L640-L641) (2 LOC)

```python
@property
def shape(self) -> tuple[int, int]
```

**Explanation:** Property returning the 2-D `(rows, cols)` tuple of `self.casadi_sx`. Heavily used cross-package (46 prod sites across `krrood_spatial_math`, `giskardpy`, and `semantic_digital_twin`) for dimension checks and matrix construction.

**Returns:** `tuple[int, int]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (46 sites) (cross-pkg: 46, intra-pkg: 28, dynamic: 22, tests: 13)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:307 (HomogeneousTransformationMatrix._verify_type)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:305 (HomogeneousTransformationMatrix._verify_type)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:730 (RotationMatrix._verify_type)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:728 (RotationMatrix._verify_type)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1171 (Point3._verify_type)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1169 (Point3._verify_type)` (+40 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:64 (UnhashableExpressionError.error_message)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:194 (_DenseLayout.setup_output)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:192 (_DenseLayout.setup_output)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:191 (_DenseLayout.setup_output)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:228 (_SparseLayout.setup_output)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:352 (CompiledFunction._setup_empty_result)` (+22 more)
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:66 (test_direct_limits_empty)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:67 (test_direct_limits_empty)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:68 (test_direct_limits_empty)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:69 (test_direct_limits_empty)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:251 (test_mpc_model)` (+8 more)

#### `SymbolicMathType.flatten`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L643-L652`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L643-L652) (10 LOC)

```python
def flatten(self) -> Vector
```

**Explanation:** Returns a row-major flattened Vector, matching
`numpy.ndarray.flatten(order='C')`.

**Returns:** `Vector`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.reshape`, `Vector`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicMathType.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L654-L655`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L654-L655) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of rows (`self.shape[0]`), matching NumPy's `len()` behavior along axis 0.

**Returns:** `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicMathType.free_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L657-L661`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L657-L661) (5 LOC)

```python
def free_variables(self) -> list[FloatVariable]
```

**Explanation:** Extracts all symbolic variables appearing in `self.casadi_sx` via `ca.symvar` and maps each symbol's `element_hash()` back to its live `FloatVariable` instance in `FloatVariable._registry`. Actively used cross-package (14 prod sites in `cramph.node` transition validation and `giskardpy`, plus 40 tests).

**Returns:** `list[FloatVariable]`

**Implementation Details:**
- Key calls: `symbol.element_hash`, `ca.symvar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 11, dynamic: 4, tests: 40)
- Cross-package callers: `cramph/src/cramph/node.py:243 (TransitionCondition._check_only_condition_variables)`, `cramph/src/cramph/node.py:271 (TransitionCondition._check_no_terminal_node)`, `cramph/src/cramph/node.py:290 (TransitionCondition._check_owner_not_in_start_condition)`, `cramph/src/cramph/node.py:304 (TransitionCondition.variables)`, `cramph/src/cramph/node.py:314 (TransitionCondition.was_true_at_tick)`, `cramph/src/cramph/node.py:354 (TransitionCondition._render)` (+8 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py:106 (FloatVariableData.register_expression)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:299 (CompiledFunction.__post_init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:328 (CompiledFunction._validate_variables)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:548 (SymbolicMathType.__post_init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:677 (SymbolicMathType.to_np)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:748 (SymbolicMathType.evaluate)` (+5 more)
- Test references: `test/coraplex_test/test_plan/test_plan_expansion.py:137 (test_pause_monitor_pauses_the_children_goal)`, `test/coraplex_test/test_plan/test_plan_expansion.py:161 (test_pause_until_monitor_pauses_the_children_goal)`, `test/coraplex_test/test_plan/test_plan_expansion.py:186 (test_cancel_monitor_ends_the_children_goal)`, `test/cramph_test/test_statechart/test_node_rebuild.py:242 (test_a_condition_reads_the_counterpart_of_a_node_it_reads)`, `test/cramph_test/test_statechart/test_statechart.py:567 (test_goal_populated_before_compile_matches_one_populated_by_expand)` (+35 more)

#### `SymbolicMathType.is_constant`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L663-L664`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L663-L664) (2 LOC)

```python
def is_constant(self) -> bool
```

**Explanation:** Returns `self.casadi_sx.is_constant()`, indicating whether the expression contains zero free symbolic variables and can be converted directly to numeric NumPy data. Used across 13 cross-package prod sites in `krrood_spatial_math` and `giskardpy`.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.casadi_sx.is_constant`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 8, dynamic: 5, tests: 2)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:685 (HomogeneousTransformationMatrix.__hash__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:814 (RotationMatrix.from_quaternion)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1493 (Point2.__hash__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2021 (Quaternion.__init__)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2709 (RigidMotionRate.turns_body)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2942 (ScrewAxis.is_normalized)` (+7 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:548 (SymbolicMathType.__post_init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:676 (SymbolicMathType.to_np)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1013 (SerializableSymbolicMathType._value_to_json)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1142 (Scalar.is_constant_unknown)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1196 (Scalar.__bool__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1309 (Scalar.__float__)` (+2 more)
- Test references: `test/krrood_spatial_math_test/test_point2.py:105 (TestPoint2Symbolic.test_symbolic_variable)`, `test/krrood_spatial_math_test/test_pose2d.py:193 (TestPose2DSymbolic.test_symbolic_variable)`

#### `SymbolicMathType.to_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L666-L686`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L666-L686) (21 LOC)

```python
def to_np(self) -> np.ndarray
```

**Explanation:** Most heavily used cross-package method in `krrood-symbolic-math` (90 exact cross-package prod sites across `coraplex`, `cramph`, `giskardpy`, `semantic_digital_twin`, `krrood_spatial_math`; 691 test calls). Evaluates a constant expression to a `np.ndarray` via `ca.DM(self.casadi_sx).full()`, raveling 1-row or 1-column shapes to 1-D in Fortran order, and raises `HasFreeVariablesError` if any free variables remain.

**Contract (Docstring):** Transforms the data into a numpy array.

Only works if the expression has no free variables.

> **Note:**
    This does not need to be called to do numpy operations on the expression.
    One can just pass the expression directly

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `out.ravel`, `dm.full`, `ca.DM`, `self.is_constant`, `HasFreeVariablesError`, `self.free_variables`
- Raises: `HasFreeVariablesError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (90 sites) (cross-pkg: 90, intra-pkg: 5, dynamic: 42, tests: 691)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:202 (Nudge.on_tick)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:280 (NudgeWhileClosing.nodes_to_insert)`, `coraplex/src/coraplex/locations/locations.py:149 (ReachabilityLocation.candidates)`, `coraplex/src/coraplex/querying/grasp_closeness.py:60 (GraspCloseness.from_grasp)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:516 (PouringAction._approach_direction)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:134 (ToolPath.sample)` (+84 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:609 (SymbolicMathType.__array__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:694 (SymbolicMathType.to_list)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1197 (Scalar.__bool__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1606 (Vector.__eq__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1797 (Matrix.__eq__)`
- Test references: `test/coraplex_test/conftest.py:101 (grasp_point_of)`, `test/coraplex_test/test_bowl_and_cup.py:292 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:291 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_grasping.py:101 (test_bowl_grasps_close_on_the_bowls_wall)`, `test/coraplex_test/test_bowl_grasping.py:110 (test_grasps_of_a_split_off_rim_close_on_the_bowls_wall)` (+686 more)

#### `SymbolicMathType.to_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L688-L694`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L688-L694) (7 LOC)

```python
def to_list(self) -> list
```

**Explanation:** Converts a constant symbolic expression into a nested Python list via `self.to_np().tolist()`, raising `HasFreeVariablesError` if free variables are present.

**Contract (Docstring):** Converts the symbolic expression into a nested Python list, like numpy.tolist.

The expression must be constant; otherwise a HasFreeVariablesError is raised.

**Returns:** `list`

**Implementation Details:**
- Key calls: `self.to_np().tolist`, `self.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 3, tests: 7)
- Cross-package callers: `coraplex/src/coraplex/locations/costmaps.py:391 (OccupancyCostmap.create_ray_mask_around_origin)`
- Test references: `test/coraplex_test/test_designator/test_multi_stationary_robot_action_designator.py:369 (test_place_multi)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1214 (TestVector.test_vector_to_list)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1224 (TestVector.test_to_list_raises_on_variables)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1505 (TestMatrix.test_matrix_to_list)`, `test/robokudo_test/test_utils_annotation_conversion.py:289 (TestUtilsAnnotationConversion.test_pose_2_od_converter_convert_in_world)` (+2 more)

#### `SymbolicMathType.safe_division`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L696-L715`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L696-L715) (20 LOC)

```python
def safe_division(self, *, other: GenericSymbolicType, if_nan: ScalarData | None=None) -> GenericSymbolicType
```

**Explanation:** Builds a NaN-free symbolic division expression (`self / other` returning `if_nan`, defaulting to `0`, when `other == 0`). Protects against CasADi propagating `NaN` out of untaken `if_else` branches by first substituting `1` for zero denominators (`save_denominator = if_eq_zero(other, 1, other)`) before dividing.

**Contract (Docstring):** A version of division where no sub-expression is ever NaN.

The expression would evaluate to 'if_nan', but you should probably never work
with the 'if_nan' result. However, if one sub-expressions is NaN, the whole
expression evaluates to NaN, even if it is only in a branch of an if-else, that
is not returned. This method is a workaround for such cases.

**Parameters:**
- `other`: `GenericSymbolicType`
- `if_nan`: `ScalarData | None` = `None`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `if_eq_zero`, `Scalar`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 5, tests: 1)
- Overridden by: `krrood_spatial_math.spatial_types.Vector3.safe_division`
- Cross-package callers: `giskardpy/src/giskardpy/qp/bound_cap.py:73 (VectorBoundCap.kept_fraction)`, `giskardpy/src/giskardpy/qp/enforcement_strategy.py:335 (IntegralStrategy.demand_compensation_of_constraint)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1651 (Vector.scale)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1143 (TestScalar.test_save_division)`

#### `SymbolicMathType.compile`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L717-L738`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L717-L738) (22 LOC)

```python
def compile(self, *, parameters: VariableParameters | None=None, sparse: bool=False) -> CompiledFunction
```

**Explanation:** Compiles `self` into a reusable `CompiledFunction(expression=self, variable_parameters=parameters, sparse=sparse)` for high-frequency numerical evaluation. Actively used cross-package (8 prod sites across `cramph`, `giskardpy`, and `semantic_digital_twin`).

**Contract (Docstring):** Compiles the function into a representation that can be executed efficiently.

This method allows for optional parameterization and the ability to specify
whether the compilation should consider a sparse representation.

**Parameters:**
- `parameters`: `VariableParameters | None` = `None` — A list of parameter sets, where each set contains variables that define the configuration for the compiled function. If set to None, no parameters are applied.
- `sparse`: `bool` = `False` — A boolean that determines whether the compiled function should use a sparse representation. Defaults to False.

**Returns:** `CompiledFunction` — The compiled function as an instance of CompiledFunction.

**Implementation Details:**
- Key calls: `CompiledFunction`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 4, dynamic: 0, tests: 3)
- Cross-package callers: `cramph/src/cramph/compiled_tick.py:292 (CompiledTick._compile_pass)`, `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:278 (NoMonitoredTaskApproachingItsGoal._compile_errors)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:159 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:163 (QPDataExplicitFactory.compile)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:94 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:172 (TfPublisherModelCallback.compile_tf_expression)` (+2 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:497 (CompiledFunctionWithViews.__post_init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:747 (SymbolicMathType.evaluate)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2415 (solve_for)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2416 (solve_for)`
- Test references: `test/krrood_test/test_symbolic_math/test_float_variable_data.py:122 (test_registering_an_expression_keeps_earlier_bound_functions_readable)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:119 (TestExternalCollisionExpressionManager.test_simple)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:217 (TestSelfCollisionExpressionManager.test_simple)`

#### `SymbolicMathType.evaluate`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L740-L753`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L740-L753) (14 LOC)

```python
def evaluate(self) -> np.ndarray
```

**Explanation:** One-shot convenience evaluator that compiles `self` over `self.free_variables()`, resolves every free variable's current numeric value by calling `s.resolve()`, and executes the compiled function to return a `np.ndarray`. Widely used cross-package (24 prod sites across `giskardpy` debug expressions, monitors, and QP debugging; 37 tests).

**Contract (Docstring):** Substitutes the free variables in this expression using their `resolve` method
and compute the result.

**Returns:** `np.ndarray` — The evaluated value of this expression.

**Implementation Details:**
- Key calls: `f`, `np.array`, `s.resolve`, `self.free_variables`, `self.compile`, `VariableParameters.from_lists`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (24 sites) (cross-pkg: 24, intra-pkg: 0, dynamic: 0, tests: 37)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/graph_node.py:100 (DebugExpression.evaluated)`, `giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:93 (LocalMinimumReached.on_start)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:122 (QuadraticProgramDebugger.quadratic_weight_filter)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:139 (QuadraticProgramDebugger.create_direct_limits)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:138 (QuadraticProgramDebugger.create_direct_limits)`, `giskardpy/src/giskardpy/qp/qp_debugger.py:137 (QuadraticProgramDebugger.create_direct_limits)` (+18 more)
- Test references: `test/coraplex_test/test_perception.py:1118 (test_detection_in_a_chart_corrects_a_reach_planned_before_it)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:512 (TestCartesianPositionTrajectory.compare_trajectories)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1130 (_scale_factor_at_root)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:565 (TestStallDetection.test_a_task_at_its_goal_is_not_approaching_one)`, `test/giskardpy_test/test_motion_statechart/test_progress_monitors.py:838 (TestErrorDrivesObservation.test_error_is_the_distance_to_the_goal)` (+32 more)

#### `SymbolicMathType.substitute`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L755-L779`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L755-L779) (25 LOC)

```python
def substitute(self, *, old_variables: list[FloatVariable], new_variables: list[ScalarData] | Vector) -> Self
```

**Explanation:** Returns a shallow copy of `self` whose CasADi expression has every variable in `old_variables` symbolically replaced by the corresponding entry in `new_variables` via `ca.substitute(result.casadi_sx, to_sx(old_variables), ca.densify(to_sx(new_variables)))`, leaving the original expression untouched.

**Contract (Docstring):** Replace variables in an expression with new variables or expressions.

This function substitutes variables in the given expression with the provided
new variables or expressions. It ensures that the original expression remains
unaltered and creates a new instance with the substitutions applied.

**Parameters:**
- `old_variables`: `list[FloatVariable]` — A list of variables in the expression which need to be replaced.
- `new_variables`: `list[ScalarData] | Vector` — A list of new variables or expressions which will replace the old variables. The length of this list must correspond to the `old_variables` list.

**Returns:** `Self` — A new expression with the specified variables replaced.

**Implementation Details:**
- Key calls: `ca.substitute`, `copy.copy`, `ca.densify`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 7, tests: 23)
- Cross-package callers: `cramph/src/cramph/node.py:317 (TransitionCondition.was_true_at_tick)`, `cramph/src/cramph/node.py:704 (DerivedConditionVariable.reading_counterparts)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:175 (test_a_life_cycle_predicate_expression_matches_its_truth_table)`, `test/cramph_test/test_statechart/test_monitor_templates.py:87 (observation_for)`, `test/cramph_test/test_statechart/test_statechart.py:2381 (_evaluate_in)`, `test/cramph_test/test_statechart/test_statechart.py:3646 (TestIsFailedOrInterrupted._answer)`, `test/cramph_test/test_statechart/test_statechart.py:3761 (TestObservationPredicates.test_a_predicate_is_true_only_for_the_value_it_asks_about)` (+18 more)

#### `SymbolicMathType.equivalent`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L781-L792`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L781-L792) (12 LOC)

```python
def equivalent(self, *, other: ScalarData) -> bool
```

**Explanation:** Determines whether two scalar expressions are mathematically equivalent by
simplifying and comparing them.

**Parameters:**
- `other`: `ScalarData` — Second scalar expression to compare

**Returns:** `bool` — True if the two expressions are equivalent, otherwise False

**Implementation Details:**
- Key calls: `ca.is_equal`, `ca.simplify`, `to_sx`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:657 (TestExpression.test_free_variables)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:695 (TestExpression.test_jacobian)`

#### `SymbolicMathType.__copy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L794-L802`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L794-L802) (9 LOC)

```python
def __copy__(self) -> Self
```

**Explanation:** Creates a shallow copy of this object.

**Returns:** `Self` — A copy of this expression holding a copy of its CasADi data and sharing every other attribute, such as the frames of a spatial type.

**Implementation Details:**
- Key calls: `copy.copy`, `result.__dict__.update`, `type(self).__new__`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.symbolic_math.symbolic_math.FloatVariable.__copy__`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:154 (Polytope.copy)`

#### `SymbolicMathType.__neg__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L804-L805`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L804-L805) (2 LOC)

```python
def __neg__(self) -> Self
```

**Explanation:** Unary negation operator returning a new instance of `type(self)` wrapping `ca.SX.unary(ca.OP_NEG, self.casadi_sx)`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.from_casadi_sx`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood_spatial_math.spatial_types.Point3.__neg__`, `krrood_spatial_math.spatial_types.Vector3.__neg__`, `krrood_spatial_math.spatial_types.Quaternion.__neg__`, `krrood.symbolic_math.symbolic_math.Scalar.__neg__`
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2031 (Quaternion.__neg__)`

#### `SymbolicMathType.__abs__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L807-L808`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L807-L808) (2 LOC)

```python
def __abs__(self) -> Self
```

**Explanation:** Element-wise absolute value operator returning a new instance of `type(self)` wrapping `ca.SX.unary(ca.OP_FABS, self.casadi_sx)`.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.from_casadi_sx`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SymbolicMathType.jacobian`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L810-L825`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L810-L825) (16 LOC)

```python
def jacobian(self, *, variables: Iterable[FloatVariable]) -> Matrix
```

**Explanation:** Compute the Jacobian matrix of a vector of expressions with respect to a vector
of variables.

This function calculates the Jacobian matrix, which is a matrix of all first-
order partial derivatives of a vector of functions with respect to a vector of
variables.

**Parameters:**
- `variables`: `Iterable[FloatVariable]` — The variables with respect to which the partial derivatives are taken.

**Returns:** `Matrix` — The Jacobian matrix as an SymbolicMathType.

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.jacobian`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 4, tests: 4)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:847 (SymbolicMathType.jacobian_dot)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:879 (SymbolicMathType.jacobian_ddot)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2415 (solve_for)`
- Test references: `test/krrood_spatial_math_test/test_screw_axis.py:590 (test_the_displacement_of_a_symbolic_screw_axis_is_finite_where_it_stops_turning)`, `test/krrood_spatial_math_test/test_spatial_types.py:176 (TestRotationMatrix.test_axis_angle_has_a_finite_derivative_where_its_angle_is_extreme)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:691 (TestExpression.test_jacobian)`, `test/krrood_test/test_symbolic_math/test_thread_safety.py:88 (test_concurrent_jacobians_over_shared_variables_stay_correct.build_compile_and_check)`

#### `SymbolicMathType.jacobian_dot`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L827-L853`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L827-L853) (27 LOC)

```python
def jacobian_dot(self, *, variables: Iterable[FloatVariable], variables_dot: Iterable[FloatVariable]) -> Matrix
```

**Explanation:** Computes the first time derivative of the symbolic Jacobian matrix with respect to `variables` and their velocities `variables_dot`. First computes `Jd = self.jacobian(variables=variables)` and then replaces each element `Jd[i, j]` with its `total_derivative(variables=variables, variables_dot=variables_dot)`. Currently test-only.

**Contract (Docstring):** Compute the total derivative of the Jacobian matrix.

This function calculates the time derivative of a Jacobian matrix given a set of
expressions and variables, along with their corresponding derivatives. For each
element in the Jacobian matrix, this method computes the total derivative based
on the provided variables and their time derivatives.

**Parameters:**
- `variables`: `Iterable[FloatVariable]` — Iterable containing the variables with respect to which the Jacobian is calculated.
- `variables_dot`: `Iterable[FloatVariable]` — Iterable containing the time derivatives of the corresponding variables in `variables`.

**Returns:** `Matrix` — The time derivative of the Jacobian matrix.

**Implementation Details:**
- Key calls: `range`, `Jd[i, j].total_derivative`, `self.jacobian`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:715 (TestExpression.test_jacobian_dot)`

#### `SymbolicMathType.jacobian_ddot`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L855-L887`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L855-L887) (33 LOC)

```python
def jacobian_ddot(self, *, variables: Iterable[FloatVariable], variables_dot: Iterable[FloatVariable], variables_ddot: Iterable[FloatVariable]) -> Matrix
```

**Explanation:** Computes the second time derivative of the symbolic Jacobian matrix given `variables`, `variables_dot`, and `variables_ddot`. Computes `Jdd = self.jacobian(variables=variables)` and replaces each entry with `second_order_total_derivative(...)`. Currently test-only.

**Contract (Docstring):** Compute the second-order total derivative of the Jacobian matrix.

This function computes the Jacobian matrix of the given expressions with respect
to specified variables and further calculates the second-order total derivative
for each element in the Jacobian matrix with respect to the provided variables,
their first-order derivatives, and their second-order derivatives.

**Parameters:**
- `variables`: `Iterable[FloatVariable]` — An iterable of symbolic variables representing the primary variables with respect to which the Jacobian and derivatives are calculated.
- `variables_dot`: `Iterable[FloatVariable]` — An iterable of symbolic variables representing the first- order derivatives of the primary variables.
- `variables_ddot`: `Iterable[FloatVariable]` — An iterable of symbolic variables representing the second-order derivatives of the primary variables.

**Returns:** `Matrix` — A symbolic matrix representing the second-order total derivative of the Jacobian matrix of the provided expressions.

**Implementation Details:**
- Key calls: `range`, `Jdd[i, j].second_order_total_derivative`, `self.jacobian`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:752 (TestExpression.test_jacobian_ddot)`

#### `SymbolicMathType.total_derivative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L889-L911`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L889-L911) (23 LOC)

```python
def total_derivative(self, *, variables: Iterable[FloatVariable], variables_dot: Iterable[FloatVariable]) -> Vector
```

**Explanation:** Compute the total derivative of an expression with respect to given variables
and their derivatives (dot variables).

The total derivative accounts for a dependent relationship where the specified
variables represent the variables of interest, and the dot variables represent
the time derivatives of those variables.

**Parameters:**
- `variables`: `Iterable[FloatVariable]` — Iterable of variables with respect to which the derivative is computed.
- `variables_dot`: `Iterable[FloatVariable]` — Iterable of dot variables representing the derivatives of the variables.

**Returns:** `Vector` — The expression resulting from the total derivative computation.

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.jtimes`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:850 (SymbolicMathType.jacobian_dot)`

#### `SymbolicMathType.second_order_total_derivative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L913-L952`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L913-L952) (40 LOC)

```python
def second_order_total_derivative(self, *, variables: Iterable[FloatVariable], variables_dot: Iterable[FloatVariable], variables_ddot: Iterable[FloatVariable]) -> Vector
```

**Explanation:** Computes the second-order total derivative of a scalar expression with respect to `variables`, `variables_dot`, and `variables_ddot` by forming the Hessian `ca.hessian(to_sx(self), variables)[0]`, flattening it to `(1, n^2)`, and dotting it with the vector whose diagonal entries are `variables_ddot[i]` and off-diagonal entries are `variables_dot[i] * variables_dot[j]`.

**Contract (Docstring):** Computes the second-order total derivative of an expression with respect to a
set of variables.

This function takes an expression and computes its second-order total derivative
using provided variables, their first-order derivatives, and their second-order
derivatives. The computation internally constructs a Hessian matrix of the
expression and multiplies it by a vector that combines the provided derivative
data.

**Parameters:**
- `variables`: `Iterable[FloatVariable]` — Iterable containing the variables with respect to which the derivative is calculated.
- `variables_dot`: `Iterable[FloatVariable]` — Iterable containing the first-order derivatives of the variables.
- `variables_ddot`: `Iterable[FloatVariable]` — Iterable containing the second-order derivatives of the variables.

**Returns:** `Vector` — The computed second-order total derivative, returned as an `SymbolicMathType`.

**Implementation Details:**
- Key calls: `H.dot`, `H.reshape`, `len`, `Matrix`, `ca.hessian`, `to_sx`, `Vector`, `range`, `v.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:882 (SymbolicMathType.jacobian_ddot)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:787 (TestExpression.test_total_derivative2)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:819 (TestExpression.test_total_derivative2_2)`

### Class `SymbolicMathJSONKey`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L958-L991`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L958-L991) | **Bases:** `StrEnum` | **Class references:** 16 prod, 0 test

The keys of the JSON a symbolic math value is serialized to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SerializableSymbolicMathType`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L995-L1027`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L995-L1027) | **Bases:** `SymbolicMathType`, `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 0 test

A symbolic math value that can be serialized to JSON.

A constant is serialized as its entries, a value that depends on variables as the
`ExpressionGraph` computing it.

#### `SerializableSymbolicMathType.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1003-L1006`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1003-L1006) (4 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `result.update`, `self._value_to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1079 (ExpressionGraph.to_json)`

#### `SerializableSymbolicMathType._value_to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1008-L1019`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1008-L1019) (12 LOC)

```python
def _value_to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to nested `to_json` calls.

**Returns:** `dict[str, Any]` — The JSON entries describing the value itself.

**Implementation Details:**
- Key calls: `ExpressionGraph.from_expression(expression=self).to_json`, `ExpressionGraph.from_expression`, `self.is_constant`, `ca.DM(self.casadi_sx).full().tolist`, `ca.DM(self.casadi_sx).full`, `ca.DM`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.NodeStateVariable._value_to_json`, `krrood.symbolic_math.symbolic_math.FloatVariable._value_to_json`, `semantic_digital_twin.world_description.degree_of_freedom.DegreeOfFreedomVariable._value_to_json`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1005 (SerializableSymbolicMathType.to_json)`

#### `SerializableSymbolicMathType._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1022-L1027`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1022-L1027) (6 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `ExpressionGraph.from_json(data=data[SymbolicMathJSONKey.EXPRESSION], **kwargs).to_expression`, `ExpressionGraph.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `krrood.symbolic_math.symbolic_math.FloatVariable._from_json`, `semantic_digital_twin.world_description.degree_of_freedom.DegreeOfFreedomVariable._from_json`

### Class `ExpressionGraph`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1031-L1096`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1031-L1096) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The computation of a symbolic math value from the variables it depends on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `free_variables` | `list[FloatVariable]` | *(required)* | The variables the value depends on, in the order `casadi_function` takes them. |
| `casadi_function` | `ca.Function` | *(required)* | Computes the value from the stacked `free_variables`. |

#### `ExpressionGraph.from_expression`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1047-L1058`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1047-L1058) (12 LOC)

```python
@classmethod
def from_expression(cls, *, expression: SymbolicMathType) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicMathType` — The value to capture the computation of.

**Returns:** `Self` — The computation of `expression` from its free variables.

**Implementation Details:**
- Key calls: `cls`, `ca.Function`, `ca.vertcat`, `ca.densify`, `expression.free_variables`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1016 (SerializableSymbolicMathType._value_to_json)`

#### `ExpressionGraph.to_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1060-L1074`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1060-L1074) (15 LOC)

```python
def to_expression(self, *, expression_type: type[GenericSymbolicType]) -> GenericSymbolicType
```

**Explanation:** Reconstructs a live symbolic expression of class `expression_type` from a deserialized `ExpressionGraph`. Stacks `self.free_variables` with `ca.vertcat`, invokes `self.casadi_function(arguments)` to rebuild the `ca.SX` DAG, wraps it via `expression_type.from_casadi_sx`, and pins `self.free_variables` onto `result.pinned_free_variables`.

**Parameters:**
- `expression_type`: `type[GenericSymbolicType]` — The type of the value this graph computes.

**Returns:** `GenericSymbolicType` — The value this graph computes, depending on `free_variables`.

**Implementation Details:**
- Key calls: `list`, `expression_type.from_casadi_sx`, `self.casadi_function`, `ca.vertcat`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:153 (SpatialType._from_json)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1024 (SerializableSymbolicMathType._from_json)`

#### `ExpressionGraph.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1076-L1082`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1076-L1082) (7 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.casadi_function.serialize`, `variable.to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1016 (SerializableSymbolicMathType._value_to_json)`

#### `ExpressionGraph._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1085-L1096`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1085-L1096) (12 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `FloatVariable.from_json`, `ca.Function.deserialize`, `FloatVariableTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `Scalar`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1103-L1383`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1103-L1383) | **Bases:** `SerializableSymbolicMathType` | **Decorators:** `@dataclass(kw_only=True, eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

A symbolic type representing a scalar value.

#### `Scalar.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1108-L1110`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1108-L1110) (3 LOC)

```python
def __init__(self, data: ScalarData=0)
```

**Explanation:** Constructs a `Scalar` by converting `data` (default `0`) to a CasADi `SX` via `to_sx(data)`, assigning `self.casadi_sx` (which validates `(1, 1)` shape via `_verify_type`), and invoking `super().__post_init__()` to pin any free variables.

**Parameters:**
- `data`: `ScalarData` = `0`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`
- Key calls: `super().__post_init__`, `super`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `cramph.node.NodeStateVariable.__init__`, `cramph.node.LifeCyclePredicateVariable.__init__`, `cramph.node.ObservationPredicateVariable.__init__`, `krrood.symbolic_math.symbolic_math.FloatVariable.__init__`, `semantic_digital_twin.world_description.degree_of_freedom.DegreeOfFreedomVariable.__init__`

#### `Scalar._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1112-L1114`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1112-L1114) (3 LOC)

```python
def _verify_type(self)
```

**Explanation (Inherited from `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`):** Called after the casadi_sx is set.

Checks that the casadi_sx has the correct properties for this subclass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Key calls: `NotScalerError`
- Raises: `NotScalerError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Scalar.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1116-L1117`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1116-L1117) (2 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Returns `f'{self.__class__.__name__}({str(self)})'`, providing a compact scalar representation distinct from the generic `SymbolicMathType.__repr__`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__repr__`
- Overridden by: `krrood.symbolic_math.symbolic_math.FloatVariable.__repr__`

#### `Scalar.const_false`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1121-L1122`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1121-L1122) (2 LOC)

```python
@classmethod
def const_false(cls) -> Self
```

**Explanation:** Classmethod returning a constant symbolic `Scalar(False)` (`0`). Heavily used cross-package (20 prod sites across `coraplex` actions and `cramph` composites) for initial/default guard expressions and constant folding.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (20 sites) (cross-pkg: 20, intra-pkg: 3, dynamic: 10, tests: 10)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:269 (GoalAction.build_artifacts)`, `coraplex/src/coraplex/robot_plans/actions/core/pick_up.py:311 (FixateObjectAction.inherent_success_condition)`, `cramph/src/cramph/composites.py:404 (Sequence.build_artifacts)`, `cramph/src/cramph/composites.py:496 (Parallel._cannot_arrive_any_more)`, `cramph/src/cramph/composites.py:632 (RepeatUntil.build_artifacts)`, `cramph/src/cramph/composites.py:681 (TryAll.build_artifacts)` (+14 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2560 (_boolean_constant_to_str)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2611 (trinary_logic_and)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2644 (trinary_logic_or)`
- Test references: `test/cramph_test/test_statechart/test_failure_handling.py:282 (test_a_requested_reset_of_a_node_not_started_changes_nothing)`, `test/cramph_test/test_statechart/test_json_parsing.py:543 (test_constant_condition_survives_json_round_trip)`, `test/cramph_test/test_statechart/test_node_run_times.py:40 (test_a_node_that_has_not_started_has_no_run_times)`, `test/cramph_test/test_statechart/test_state_history_observers.py:306 (chart_cancelled_with_nodes_in_every_state)`, `test/cramph_test/test_statechart/test_statechart.py:2408 (TestLifeCycleForcedByParent.test_a_child_reaches_its_transitions_without_its_own_ones)` (+5 more)

#### `Scalar.const_trinary_unknown`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1125-L1126`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1125-L1126) (2 LOC)

```python
@classmethod
def const_trinary_unknown(cls) -> Self
```

**Explanation:** Classmethod returning the Kleene trinary logic sentinel `Scalar(0.5)` representing `Unknown` between `False` (`0`) and `True` (`1`). Used across 9 cross-package prod sites in `cramph` and `giskardpy` monitor conditions.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 3, tests: 2)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:271 (GoalAction.build_artifacts)`, `cramph/src/cramph/composites.py:408 (Sequence.build_artifacts)`, `cramph/src/cramph/composites.py:634 (RepeatUntil.build_artifacts)`, `cramph/src/cramph/composites.py:684 (TryAll.build_artifacts)`, `cramph/src/cramph/composites.py:745 (TryInOrder.build_artifacts)`, `cramph/src/cramph/composites.py:899 (StoppedWhenTrue.build_artifacts)` (+3 more)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:340 (TestConditions.test_an_unknown_constant_condition_is_rejected)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:313 (TestIfElse.test_trinary_if_cases_selects_a_case_only_while_its_guard_is_true)`

#### `Scalar.const_true`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1129-L1130`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1129-L1130) (2 LOC)

```python
@classmethod
def const_true(cls) -> Self
```

**Explanation:** Classmethod returning a constant symbolic `Scalar(True)` (`1`). Heavily used cross-package (21 prod sites across `coraplex` actions and `cramph` composites) for unconditionally true transition guards and logical identities.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (21 sites) (cross-pkg: 21, intra-pkg: 3, dynamic: 20, tests: 12)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/base.py:268 (GoalAction.build_artifacts)`, `cramph/src/cramph/composites.py:347 (ControlStructureNodeRunningItsChildrenInTurn._wire_children)`, `cramph/src/cramph/composites.py:406 (Sequence.build_artifacts)`, `cramph/src/cramph/composites.py:494 (Parallel._cannot_arrive_any_more)`, `cramph/src/cramph/composites.py:631 (RepeatUntil.build_artifacts)`, `cramph/src/cramph/composites.py:672 (TryAll.build_artifacts)` (+15 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2558 (_boolean_constant_to_str)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2615 (trinary_logic_and)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2640 (trinary_logic_or)`
- Test references: `test/cramph_test/test_statechart/test_data_types.py:74 (test_an_observation_state_is_found_by_the_number_it_stands_for)`, `test/cramph_test/test_statechart/test_run_start_positions.py:49 (SetsTheSliderOnStart.build_artifacts)`, `test/cramph_test/test_statechart/test_settling_within_a_tick.py:486 (TestLifeCycleCallbacks.test_a_node_starting_while_its_pause_condition_holds_starts_paused)`, `test/cramph_test/test_statechart/test_state_history_observers.py:303 (chart_cancelled_with_nodes_in_every_state)`, `test/cramph_test/test_statechart/test_statechart.py:461 (_BuildCountingNode.build_artifacts)` (+7 more)

#### `Scalar.is_constant_true`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1132-L1136`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1132-L1136) (5 LOC)

```python
def is_constant_true(self) -> bool
```

**Explanation:** Returns `self.casadi_sx.is_one()`, checking whether this scalar is structurally the constant `1` (`True`) without evaluating a CasADi function.

**Contract (Docstring):** Determine whether the scalar is constantly true.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.casadi_sx.is_one`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 3, tests: 7)
- Cross-package callers: `cramph/src/cramph/node.py:316 (TransitionCondition.was_true_at_tick)`, `cramph/src/cramph/node.py:356 (TransitionCondition._render)`
- Test references: `test/cramph_test/test_statechart/test_node_rebuild.py:263 (test_a_condition_reads_a_node_without_counterpart_as_it_is_now)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:239 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:240 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:244 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:245 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)` (+2 more)

#### `Scalar.is_constant_unknown`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1138-L1142`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1138-L1142) (5 LOC)

```python
def is_constant_unknown(self) -> bool
```

**Explanation:** Determine whether the scalar is constantly unknown.

**Returns:** `bool` — Returns `self.is_constant() and bool(self == 0.5)`.

**Implementation Details:**
- Key calls: `self.is_constant`, `bool`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:249 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:250 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:251 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:252 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:259 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)` (+1 more)

#### `Scalar.is_constant_false`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1144-L1148`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1144-L1148) (5 LOC)

```python
def is_constant_false(self) -> bool
```

**Explanation:** Returns `self.casadi_sx.is_zero()`, checking whether this scalar is structurally the constant `0` (`False`) without compiling.

**Contract (Docstring):** Determine whether the scalar is constantly false.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.casadi_sx.is_zero`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 3, tests: 8)
- Cross-package callers: `cramph/src/cramph/node.py:2022 (StatechartNode.can_fail_on_its_own)`, `cramph/src/cramph/node.py:2040 (StatechartNode.decides_its_own_success)`
- Test references: `test/cramph_test/test_statechart/test_node_rebuild.py:264 (test_a_condition_reads_a_node_without_counterpart_as_it_is_now)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:619 (test_cancel_node_without_tasks_never_starts)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:241 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:242 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:246 (TestTrinaryPredicates.test_predicate_return_types_are_primitive_bool)` (+3 more)

#### `Scalar.is_true`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1150-L1156`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1150-L1156) (7 LOC)

```python
def is_true(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — An expression that is True wherever this one is the trinary True.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `ca.SX`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1162 (Scalar.is_not_true)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2885 (trinary_if_cases)`

#### `Scalar.is_not_true`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1158-L1162`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1158-L1162) (5 LOC)

```python
def is_not_true(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — maps True -> False, UNKNOW/False -> True

**Implementation Details:**
- Key calls: `trinary_logic_not`, `self.is_true`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.is_false`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1164-L1170`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1164-L1170) (7 LOC)

```python
def is_false(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — An expression that is True wherever this one is the trinary False.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `ca.SX`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1176 (Scalar.is_not_false)`

#### `Scalar.is_not_false`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1172-L1176`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1172-L1176) (5 LOC)

```python
def is_not_false(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — maps False -> True, UNKNOW/True -> False

**Implementation Details:**
- Key calls: `trinary_logic_not`, `self.is_false`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.is_unknown`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1178-L1184`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1178-L1184) (7 LOC)

```python
def is_unknown(self) -> Scalar
```

**Explanation:** Implementation defined in source.

**Returns:** `Scalar` — An expression that is True wherever this one is the trinary Unknown.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `ca.SX`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__bool__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1186-L1209`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1186-L1209) (24 LOC)

```python
def __bool__(self) -> bool
```

**Explanation:** Evaluates the object as a boolean value, implementing the `__bool__` special
method.

If the expression is scalar and constant, it is evaluated as a python bool. This
allows comparisons to work as expected, e.g. `if x > 0:` If the expression is
scaler, non-constant and an ==, we use casadi's equivalent.     This allows
`2*FloatVariable("a") == FloatVariable("a")*2` to work as expected.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `HasFreeVariablesError`, `self.free_variables`, `self.is_constant`, `bool`, `self.to_np`, `self.casadi_sx.op`, `self.casadi_sx.dep`, `ca.is_equal`, `ca.simplify`
- Raises: `HasFreeVariablesError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__neg__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1211-L1212`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1211-L1212) (2 LOC)

```python
def __neg__(self) -> Scalar
```

**Explanation:** Returns a `Scalar` wrapping `ca.SX.unary(ca.OP_NEG, self.casadi_sx)` so negating a `FloatVariable` yields a plain `Scalar` rather than attempting to instantiate a `FloatVariable`.

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__neg__`
- Polymorphic/dynamic production references: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2031 (Quaternion.__neg__)`

#### `Scalar.__invert__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1214-L1215`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1214-L1215) (2 LOC)

```python
def __invert__(self) -> Scalar
```

**Explanation:** Logical NOT operator (`~scalar`) returning a `Scalar` wrapping `ca.SX.unary(ca.OP_NOT, self.casadi_sx)`.

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.unary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__and__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1217-L1224`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1217-L1224) (8 LOC)

```python
def __and__(self, other: Scalar | FloatVariable) -> Scalar
```

**Explanation:** Binary symbolic logical AND operator (`a & b`) with short-circuit constant folding: returns whichever operand is `is_constant_false` directly, otherwise constructs `ca.SX.binary(ca.OP_AND, to_sx(self), to_sx(other))`.

**Parameters:**
- `other`: `Scalar | FloatVariable`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `to_sx`, `is_constant_false`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__or__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1226-L1233`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1226-L1233) (8 LOC)

```python
def __or__(self, other: Scalar | FloatVariable) -> Scalar
```

**Explanation:** Binary symbolic logical OR operator (`a | b`) with short-circuit constant folding: returns whichever operand is `is_constant_true` directly, otherwise constructs `ca.SX.binary(ca.OP_OR, to_sx(self), to_sx(other))`.

**Parameters:**
- `other`: `Scalar | FloatVariable`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `to_sx`, `is_constant_true`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar._compare`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1236-L1247`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1236-L1247) (12 LOC)

```python
def _compare(self, *, other: ScalarData, op_f: Callable) -> Scalar
```

**Explanation:** Compare this scalar with another value using the given operator function.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.
- `op_f`: `Callable` — Operator function to apply.

**Returns:** `Scalar` — A scalar expression representing the result of the comparison.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `op_f`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1256 (Scalar.__eq__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1265 (Scalar.__ne__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1274 (Scalar.__le__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1283 (Scalar.__lt__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1292 (Scalar.__ge__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1303 (Scalar.__gt__)`

#### `Scalar.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1249-L1256`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1249-L1256) (8 LOC)

```python
def __eq__(self, other: ScalarData) -> Scalar
```

**Explanation:** Compare for equality.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.

**Returns:** `Scalar` — A scalar representing the equality comparison.

**Implementation Details:**
- Key calls: `self._compare`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__ne__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1258-L1265`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1258-L1265) (8 LOC)

```python
def __ne__(self, other: ScalarData) -> Scalar
```

**Explanation:** Compare for inequality.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.

**Returns:** `Scalar` — A scalar representing the inequality comparison.

**Implementation Details:**
- Key calls: `self._compare`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__le__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1267-L1274`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1267-L1274) (8 LOC)

```python
def __le__(self, other: ScalarData) -> Scalar
```

**Explanation:** Compare for less than or equal to.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.

**Returns:** `Scalar` — A scalar representing the comparison result.

**Implementation Details:**
- Key calls: `self._compare`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1276-L1283`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1276-L1283) (8 LOC)

```python
def __lt__(self, other: ScalarData) -> Scalar
```

**Explanation:** Compare for less than.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.

**Returns:** `Scalar` — A scalar representing the comparison result.

**Implementation Details:**
- Key calls: `self._compare`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__ge__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1285-L1294`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1285-L1294) (10 LOC)

```python
def __ge__(self, other: ScalarData) -> Scalar
```

**Explanation:** Compare for greater than or equal to.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.

**Returns:** `Scalar` — A scalar representing the comparison result.

**Implementation Details:**
- Key calls: `self._compare`, `ca.SX.binary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__gt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1296-L1305`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1296-L1305) (10 LOC)

```python
def __gt__(self, other: ScalarData) -> Scalar
```

**Explanation:** Compare for greater than.

**Parameters:**
- `other`: `ScalarData` — Value to compare with.

**Returns:** `Scalar` — A scalar representing the comparison result.

**Implementation Details:**
- Key calls: `self._compare`, `ca.SX.binary`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__float__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1308-L1311`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1308-L1311) (4 LOC)

```python
def __float__(self)
```

**Explanation:** Converts a constant `Scalar` to a native Python `float(self._casadi_sx)`, raising `HasFreeVariablesError` if the expression contains any free symbolic variables.

**Implementation Details:**
- Key calls: `float`, `self.is_constant`, `HasFreeVariablesError`, `self.free_variables`
- Raises: `HasFreeVariablesError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.hessian`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1313-L1327`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1313-L1327) (15 LOC)

```python
def hessian(self, *, variables: Iterable[FloatVariable]) -> Matrix
```

**Explanation:** Calculate the Hessian matrix of a given expression with respect to specified
variables.

The function computes the second-order partial derivatives (Hessian matrix) for
a provided mathematical expression using the specified variables. It utilizes a
symbolic library for the internal operations to generate the Hessian.

**Parameters:**
- `variables`: `Iterable[FloatVariable]` — An iterable containing the variables with respect to which the derivatives are calculated.

**Returns:** `Matrix` — The resulting Hessian matrix as an expression.

**Implementation Details:**
- Key calls: `Matrix`, `ca.hessian`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:950 (SymbolicMathType.second_order_total_derivative)`

#### `Scalar._binary`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1329-L1334`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1329-L1334) (6 LOC)

```python
def _binary(self, *, other, op: Callable[[ca.SX, ca.SX], ca.SX])
```

**Explanation:** Shared helper for forward binary arithmetic operators on `Scalar`: returns `NotImplemented` if `other` is not a `ScalarData` (letting vector/matrix reflected operators take over), otherwise converts both operands via `to_sx` and wraps `op(a, b)` in a `Scalar`.

**Parameters:**
- `other`
- `op`: `Callable[[ca.SX, ca.SX], ca.SX]`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `op`, `to_sx`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1344 (Scalar.__add__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1350 (Scalar.__sub__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1356 (Scalar.__mul__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1362 (Scalar.__truediv__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1368 (Scalar.__pow__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1374 (Scalar.__floordiv__)` (+1 more)

#### `Scalar._rbinary`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1336-L1341`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1336-L1341) (6 LOC)

```python
def _rbinary(self, *, other, op: Callable[[ca.SX, ca.SX], ca.SX])
```

**Explanation:** Shared helper for reflected binary arithmetic operators (`__radd__`, `__rsub__`, etc.) on `Scalar`: returns `NotImplemented` for non-`ScalarData` operands, otherwise converts `other` as left operand and `self` as right operand via `to_sx` and returns `Scalar.from_casadi_sx(op(a, b))`.

**Parameters:**
- `other`
- `op`: `Callable[[ca.SX, ca.SX], ca.SX]`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `op`, `to_sx`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1347 (Scalar.__radd__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1353 (Scalar.__rsub__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1359 (Scalar.__rmul__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1365 (Scalar.__rtruediv__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1371 (Scalar.__rpow__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1377 (Scalar.__rfloordiv__)` (+1 more)

#### `Scalar.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1343-L1344`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1343-L1344) (2 LOC)

```python
def __add__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar addition (`self + other`) delegating to `_binary` with `ca.OP_ADD`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__radd__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1346-L1347`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1346-L1347) (2 LOC)

```python
def __radd__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar addition (`other + self`) delegating to `_rbinary` with `ca.OP_ADD`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1349-L1350`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1349-L1350) (2 LOC)

```python
def __sub__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar subtraction (`self - other`) delegating to `_binary` with `ca.OP_SUB`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__rsub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1352-L1353`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1352-L1353) (2 LOC)

```python
def __rsub__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar subtraction (`other - self`) delegating to `_rbinary` with `ca.OP_SUB`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__mul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1355-L1356`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1355-L1356) (2 LOC)

```python
def __mul__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar multiplication (`self * other`) delegating to `_binary` with `ca.OP_MUL`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__rmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1358-L1359`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1358-L1359) (2 LOC)

```python
def __rmul__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar multiplication (`other * self`) delegating to `_rbinary` with `ca.OP_MUL`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__truediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1361-L1362`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1361-L1362) (2 LOC)

```python
def __truediv__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar division (`self / other`) delegating to `_binary` with `ca.OP_DIV`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__rtruediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1364-L1365`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1364-L1365) (2 LOC)

```python
def __rtruediv__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar division (`other / self`) delegating to `_rbinary` with `ca.OP_DIV`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__pow__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1367-L1368`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1367-L1368) (2 LOC)

```python
def __pow__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar exponentiation (`self ** other`) delegating to `_binary` with `ca.OP_POW`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__rpow__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1370-L1371`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1370-L1371) (2 LOC)

```python
def __rpow__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar exponentiation (`other ** self`) delegating to `_rbinary` with `ca.OP_POW`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__floordiv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1373-L1374`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1373-L1374) (2 LOC)

```python
def __floordiv__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar floor division (`self // other`) delegating to `_binary` via `ca.floor(to_sx(a) / to_sx(b))`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `ca.floor`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__rfloordiv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1376-L1377`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1376-L1377) (2 LOC)

```python
def __rfloordiv__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar floor division (`other // self`) delegating to `_rbinary` via `ca.floor(to_sx(a) / to_sx(b))`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `ca.floor`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__mod__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1379-L1380`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1379-L1380) (2 LOC)

```python
def __mod__(self, other: ScalarData) -> Scalar
```

**Explanation:** Symbolic scalar floating-point remainder (`self % other`) delegating to `_binary` with `ca.OP_FMOD`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._binary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Scalar.__rmod__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1382-L1383`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1382-L1383) (2 LOC)

```python
def __rmod__(self, other: ScalarData) -> Scalar
```

**Explanation:** Reflected symbolic scalar remainder (`other % self`) delegating to `_rbinary` with `ca.OP_FMOD`.

**Parameters:**
- `other`: `ScalarData`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `self._rbinary`, `partial`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `FloatVariable`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1387-L1490`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1387-L1490) | **Bases:** `Scalar` | **Decorators:** `@dataclass(kw_only=True, eq=False, init=False, repr=False)` | **Class references:** 50 prod, 50 test

A symbolic expression representing a single float variable.

Applying any operation on a FloatVariable results in a Scalar.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `field(kw_only=True)` |  |
| `id` | `UUID` | `field(kw_only=True, default_factory=uuid4)` | Identifies this variable in serialized expressions, unlike `name`, which several variables may share. |
| `_registry` | `ClassVar[weakref.WeakValueDictionary[int, FloatVariable]]` | `weakref.WeakValueDictionary()` | The living FloatVariable instances, by the hash of their casadi symbol.  Needed to recreate the FloatVariables from a casadi expression. > **Warning:** Does not ensure that two FloatVariable instances are identical. |
| `_registry_by_id` | `ClassVar[weakref.WeakValueDictionary[UUID, FloatVariable]]` | `weakref.WeakValueDictionary()` | The living FloatVariable instances, by their `id`. |
| `resolve` | `Callable[[], float] \| None` | `field(default=None, init=False)` | This is called by SymbolicType.evaluate().  Subclasses should set it to return the current float value for this variable. |

#### `FloatVariable.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1426-L1437`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1426-L1437) (12 LOC)

```python
def __init__(self, name: str, id: UUID | None=None)
```

**Explanation:** Creates a named symbolic scalar variable backed by `ca.SX.sym(name)` with a unique `UUID` (`id` or `uuid4()`). Registers `self` in both `WeakValueDictionary` registries (`_registry` keyed by CasADi `element_hash()` for `free_variables()` recovery and `_registry_by_id` keyed by `UUID` for JSON deserialization identity) and pins `[self]` on `self.pinned_free_variables`.

**Parameters:**
- `name`: `str` — The name of the variable.
- `id`: `UUID | None` = `None` — The id of the variable, a new one if None.

**Implementation Details:**
- Mutates state: `self.casadi_sx`, `self.id`, `self.name`, `self.pinned_free_variables`
- Key calls: `casadi_sx.element_hash`, `ca.SX.sym`, `uuid4`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.Scalar.__init__`
- Overridden by: `cramph.node.NodeStateVariable.__init__`, `cramph.node.LifeCyclePredicateVariable.__init__`, `cramph.node.ObservationPredicateVariable.__init__`, `semantic_digital_twin.world_description.degree_of_freedom.DegreeOfFreedomVariable.__init__`
- Cross-package callers: `cramph/src/cramph/node.py:510 (NodeStateVariable.__init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:59 (DegreeOfFreedomVariable.__init__)`

#### `FloatVariable._value_to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1439-L1443`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1439-L1443) (5 LOC)

```python
def _value_to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to nested `to_json` calls.

**Returns:** `dict[str, Any]` — The JSON entries describing the value itself.

**Implementation Details:**
- Key calls: `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._value_to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._value_to_json`
- Overridden by: `cramph.node.NodeStateVariable._value_to_json`, `semantic_digital_twin.world_description.degree_of_freedom.DegreeOfFreedomVariable._value_to_json`

#### `FloatVariable._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1446-L1457`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1446-L1457) (12 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The variable with the serialized id, if one was already deserialized from this document or is alive in this process, else a new one.

**Implementation Details:**
- Key calls: `tracker.add`, `cls`, `tracker.has`, `tracker.get`, `from_json`, `FloatVariableTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SerializableSymbolicMathType._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `semantic_digital_twin.world_description.degree_of_freedom.DegreeOfFreedomVariable._from_json`

#### `FloatVariable.__copy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1459-L1467`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1459-L1467) (9 LOC)

```python
def __copy__(self) -> Scalar
```

**Explanation:** A variable cannot be copied as a variable: a copy that is then changed is no
longer that variable. Copying yields a plain expression over the same symbol,
which is what every other operation on a variable returns.

**Returns:** `Scalar` — An expression over the same symbol.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `copy.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__copy__`
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:154 (Polytope.copy)`

#### `FloatVariable.create_with_resolver`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1470-L1481`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1470-L1481) (12 LOC)

```python
@classmethod
def create_with_resolver(cls, *, name: str, resolver: Callable[[], float]) -> Self
```

**Explanation:** Creates a FloatVariable with a resolver function that is called when the
variable is evaluated.

**Parameters:**
- `name`: `str` — name of the variable
- `resolver`: `Callable[[], float]` — callable that returns the value of the variable

**Returns:** `Self` — the FloatVariable

**Implementation Details:**
- Mutates state: `self.resolve`
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:550 (TestFloatVariable.test_create_with_resolver)`

#### `FloatVariable.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1483-L1484`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1483-L1484) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Returns `str(self.name)`, displaying the variable's human-readable identifier rather than CasADi's raw representation.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__str__`

#### `FloatVariable.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1486-L1487`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1486-L1487) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Returns `f'Variable({self})'`, distinguishing leaf symbolic variables from derived `Scalar` expressions during debugging.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.Scalar.__repr__`, `krrood.symbolic_math.symbolic_math.SymbolicMathType.__repr__`

#### `FloatVariable.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1489-L1490`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1489-L1490) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash value so instances can be stored in sets and dictionary keys.

**Returns:** The hash of the casadi expression.

**Implementation Details:**
- Key calls: `hash`
- Raises: `UnhashableExpressionError` (If the expression is not a scalar.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType.__hash__`

### Class `FloatVariableTracker`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1494-L1506`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1494-L1506) | **Bases:** `DeserializedObjectTracker[UUID, FloatVariable]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 1 test

The float variables deserialized from one JSON document, by their id.

A variable the document did not create is looked up among the variables alive in
this process.

#### `FloatVariableTracker._has_untracked`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1502-L1503`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1502-L1503) (2 LOC)

```python
def _has_untracked(self, *, key: UUID) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `UUID` — A key no object was added for.

**Returns:** `bool` — Whether `_get_untracked` finds an object for the key.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._has_untracked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._has_untracked`

#### `FloatVariableTracker._get_untracked`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1505-L1506`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1505-L1506) (2 LOC)

```python
def _get_untracked(self, *, key: UUID, name: Any=None) -> FloatVariable
```

**Explanation (Inherited from `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked`):** Finds an object that was not deserialized from the document, for trackers that
know another source of objects.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `key`: `UUID` — A key no object was added for.
- `name`: `Any` = `None` — The name the reference to the object went by.

**Returns:** `FloatVariable` — The object for the key.

**Implementation Details:**
- Raises: `UntrackedObjectError` (If there is no such object.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked`

### Class `Vector`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1510-L1662`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1510-L1662) | **Bases:** `SerializableSymbolicMathType` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 50 test

A vector of symbolic expressions.

Should behave like a numpy array with one dimension.

#### `Vector.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1517-L1524`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1517-L1524) (8 LOC)

```python
def __init__(self, data: VectorData | None=None)
```

**Explanation:** Constructs a 1-D symbolic column `Vector` from `data` (defaulting `None` to `[]`), converting via `to_sx(data)`, enforcing column shape `(n, 1)` or `(0, 0)` (transposing `(1, n)` row vectors automatically in `_verify_type`), and pinning free variables via `super().__post_init__()`.

**Parameters:**
- `data`: `VectorData | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`
- Key calls: `super().__post_init__`, `super`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1526-L1535`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1526-L1535) (10 LOC)

```python
def _verify_type(self)
```

**Explanation:** In numpy a 1d array acts like a matrix with a single column.

Since casadi is always 2d, we reshape the vector to be a single column matrix.

**Implementation Details:**
- Mutates state: `self._casadi_sx`
- Key calls: `NotColumnVectorError`
- Raises: `NotColumnVectorError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Vector.zeros`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1538-L1539`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1538-L1539) (2 LOC)

```python
@classmethod
def zeros(cls, *, size: int) -> Self
```

**Explanation:** Classmethod creating a constant zero `Vector` of length `size` via `cls(np.zeros(size))`.

**Parameters:**
- `size`: `int`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `np.zeros`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.ones`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1542-L1543`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1542-L1543) (2 LOC)

```python
@classmethod
def ones(cls, *, size: int) -> Self
```

**Explanation:** Classmethod creating a constant ones `Vector` of length `size` via `cls(np.ones(size))`.

**Parameters:**
- `size`: `int`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `np.ones`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1545-L1553`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1545-L1553) (9 LOC)

```python
def __iter__(self)
```

**Explanation:** Iterate over the elements of the vector, yielding Scalar objects.

This mirrors NumPy's behavior for 1D arrays where iteration returns individual
scalar elements in order of the first axis.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `range`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1555-L1558`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1555-L1558) (4 LOC)

```python
def __add__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Element-wise symbolic vector addition supporting `ScalarData` and `VectorData` via `ca.SX.binary(ca.OP_ADD, to_sx(self), to_sx(other))`.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1560-L1563`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1560-L1563) (4 LOC)

```python
def __sub__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Element-wise symbolic vector subtraction supporting `ScalarData` and `VectorData` via `ca.SX.binary(ca.OP_SUB, to_sx(self), to_sx(other))`.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__mul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1565-L1568`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1565-L1568) (4 LOC)

```python
def __mul__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Element-wise symbolic vector multiplication supporting `ScalarData` and `VectorData` via `ca.SX.binary(ca.OP_MUL, to_sx(self), to_sx(other))`.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__truediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1570-L1573`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1570-L1573) (4 LOC)

```python
def __truediv__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Performs element-wise symbolic vector division (`self / other`) against a `ScalarData` or `VectorData` divisor by converting both operands with `to_sx` and emitting `ca.SX.binary(ca.OP_DIV, ...)` wrapped via `Vector.from_casadi_sx`. Unlike `Matrix.__truediv__`, this operator does not wrap zero denominators in symbolic `if_else` guards; callers needing NaN-free division inside conditional branches should use `SymbolicMathType.safe_division`.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__pow__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1575-L1578`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1575-L1578) (4 LOC)

```python
def __pow__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Performs element-wise symbolic exponentiation (`self ** other`) on a `Vector` with a `ScalarData` or `VectorData` exponent using `ca.SX.binary(ca.OP_POW, to_sx(self), to_sx(other))`. Returns a new `Vector` constructed via `Vector.from_casadi_sx`, allowing scalar exponents to broadcast across all vector entries in CasADi expressions.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__floordiv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1580-L1581`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1580-L1581) (2 LOC)

```python
def __floordiv__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Computes element-wise symbolic floor division (`self // other`) for a `Vector` and a `ScalarData` or `VectorData` divisor by applying `ca.floor(to_sx(self) / to_sx(other))`. Wraps the resulting CasADi expression as a `Vector` through `Vector.from_casadi_sx`.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.floor`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__mod__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1583-L1584`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1583-L1584) (2 LOC)

```python
def __mod__(self, other: ScalarData | VectorData) -> Self
```

**Explanation:** Computes element-wise symbolic floating-point modulo (`self % other`) on a `Vector` by delegating directly to the module-level `fmod(self, other)` helper (backed by CasADi's `ca.OP_FMOD`). Preserves the `Vector` return type via `_create_return_type` while accepting either scalar or vector divisors.

**Parameters:**
- `other`: `ScalarData | VectorData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `fmod`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1586-L1598`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1586-L1598) (13 LOC)

```python
def dot(self, *, other: GenericSymbolicType) -> Scalar | Vector
```

**Explanation:** Same as numpy dot.

**Parameters:**
- `other`: `GenericSymbolicType`

**Returns:** `Scalar | Vector`

**Implementation Details:**
- Key calls: `UnsupportedOperationError`, `isinstance`, `Scalar.from_casadi_sx`, `ca.mtimes`, `to_sx`, `Vector.from_casadi_sx`
- Raises: `UnsupportedOperationError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1601 (Vector.__matmul__)`

#### `Vector.__matmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1600-L1601`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1600-L1601) (2 LOC)

```python
def __matmul__(self, other: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Implements the `@` matrix/vector multiplication operator on `Vector` by delegating directly to `self.dot(other=other)`. Following NumPy 1-D vector rules in `Vector.dot`, multiplying a `Vector` by a `Matrix` returns a `Vector` (`v^T M`), multiplying two `Vector`s returns their scalar inner product (`Scalar`), and any other right-hand operand raises `UnsupportedOperationError`.

**Parameters:**
- `other`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `self.dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1604-L1609`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1604-L1609) (6 LOC)

```python
def __eq__(self, other: Vector) -> Vector | bool
```

**Explanation:** Implements element-wise equality (`self == other`) between two `Vector` instances. When both operands are constant (`is_constant()`), it evaluates `self.to_np() == other.to_np()` eagerly to return a NumPy boolean comparison; otherwise it returns a symbolic `Vector` constructed from `ca.SX.binary(ca.OP_EQ, to_sx(self), to_sx(other))`.

**Parameters:**
- `other`: `Vector`

**Returns:** `Vector | bool`

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.SX.binary`, `to_sx`, `self.is_constant`, `other.is_constant`, `self.to_np`, `other.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__le__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1611-L1614`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1611-L1614) (4 LOC)

```python
def __le__(self, other: Vector) -> Self
```

**Explanation:** Implements element-wise less-than-or-equal comparison (`self <= other`) between `Vector` operands using `ca.SX.binary(ca.OP_LE, to_sx(self), to_sx(other))`. Wraps the resulting symbolic boolean vector via `self.from_casadi_sx`, preserving subclass typing for downstream reductions such as `logic_all` or `logic_any`.

**Parameters:**
- `other`: `Vector`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1616-L1619`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1616-L1619) (4 LOC)

```python
def __lt__(self, other: Vector) -> Self
```

**Explanation:** Implements element-wise strict less-than comparison (`self < other`) between `Vector` operands via `ca.SX.binary(ca.OP_LT, to_sx(self), to_sx(other))`. Returns a symbolic vector of 0/1 predicate expressions wrapped via `self.from_casadi_sx`.

**Parameters:**
- `other`: `Vector`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__ge__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1621-L1624`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1621-L1624) (4 LOC)

```python
def __ge__(self, other: Vector) -> Self
```

**Explanation:** Implements element-wise greater-than-or-equal comparison (`self >= other`) between `Vector` operands by reversing operand order into CasADi's canonical `ca.OP_LE` (`to_sx(other) <= to_sx(self)`). Wraps the resulting `ca.SX` vector using `self.from_casadi_sx`.

**Parameters:**
- `other`: `Vector`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.__gt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1626-L1629`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1626-L1629) (4 LOC)

```python
def __gt__(self, other: Vector) -> Self
```

**Explanation:** Implements element-wise strict greater-than comparison (`self > other`) between `Vector` operands by reversing operand order into CasADi's canonical `ca.OP_LT` (`to_sx(other) < to_sx(self)`). Returns a symbolic vector expression wrapped via `self.from_casadi_sx`.

**Parameters:**
- `other`: `Vector`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Vector.euclidean_distance`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1631-L1634`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1631-L1634) (4 LOC)

```python
def euclidean_distance(self, *, other: Self) -> Scalar
```

**Explanation:** Computes the symbolic Euclidean (L2) distance between `self` and another vector `other` by forming `difference = self - other` and returning `difference.norm()` as a `Scalar`. Used across downstream CRAM packages for differentiable spatial proximity and goal-distance formulations.

**Parameters:**
- `other`: `Self`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `difference.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 16, tests: 0)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1381 (Point3.euclidean_distance)`

#### `Vector.norm`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1636-L1642`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1636-L1642) (7 LOC)

```python
def norm(self) -> Scalar
```

**Explanation:** Computes the symbolic Euclidean 2-norm of a `Vector` using CasADi's `ca.norm_2(to_sx(self))` and wraps the result as a `Scalar`. Actively invoked across packages (as well as by `Vector.euclidean_distance`, `Vector.scale`, and `krrood_spatial_math` vector types) to build differentiable length constraints and normalization expressions.

**Contract (Docstring):** Computes the 2-norm (Euclidean norm) of the current object.

**Returns:** `Scalar` — The 2-norm of the object, represented as a `Scalar` type.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.norm_2`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 1, dynamic: 35, tests: 47)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:2243 (Quaternion.normalize)`, `giskardpy/src/giskardpy/qp/bound_cap.py:73 (VectorBoundCap.kept_fraction)`, `giskardpy/src/giskardpy/qp/bound_cap.py:90 (RotationBoundCap.kept_fraction)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1651 (Vector.scale)`
- Test references: `test/coraplex_test/test_costmaps.py:552 (_stand_off_distances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:535 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:803 (test_facing)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:826 (test_transport)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:930 (test_gcs_navigation_arrives_at_each_waypoint_facing_the_next_one)` (+42 more)

#### `Vector.scale`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1644-L1651`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1644-L1651) (8 LOC)

```python
def scale(self, *, a: ScalarData) -> Vector
```

**Explanation:** Rescales the vector to a target magnitude `a` along its unit direction via `self.safe_division(other=self.norm()) * a`, returning a new `Vector`. Delegating normalization to `SymbolicMathType.safe_division` avoids `0/0` NaN poisoning inside CasADi expression graphs when the vector has zero length, producing a zero vector instead.

**Contract (Docstring):** Scales the current vector proportionally based on the provided scalar value.

**Parameters:**
- `a`: `ScalarData` — A scalar value used to scale the vector

**Returns:** `Vector` — A new vector resulting from the scaling operation

**Implementation Details:**
- Key calls: `self.safe_division`, `self.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (16 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 16, tests: 11)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/actions/core/misc.py:204 (MoveToReach.standing_pose)`, `cramph/src/cramph/plotters/statechart_inspector.py:63 (SvgGrahpicsView.wheelEvent)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1077 (RotationMatrix.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1078 (RotationMatrix.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1079 (RotationMatrix.normalize)`, `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:1537 (LineSegment3.direction)` (+10 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:589 (TestFeatureFunctions.test_distance_height_angle_perpendicular_combined)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:593 (TestFeatureFunctions.test_distance_height_angle_perpendicular_combined)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:794 (test_pointing_cone)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:804 (test_pointing_cone)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:855 (test_align_planes)` (+6 more)

#### `Vector.concatenate`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1653-L1662`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1653-L1662) (10 LOC)

```python
def concatenate(self, *, other: Vector) -> Vector
```

**Explanation:** Concatenates the calling vector object with another vector, resulting in a
single unified vector.

**Parameters:**
- `other`: `Vector` — The vector to concatenate with the current vector.

**Returns:** `Vector` — A new vector object representing the combined result of the two vectors.

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.vertcat`, `to_sx`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Matrix`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1666-L2027`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1666-L2027) | **Bases:** `SerializableSymbolicMathType` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 50 test

A matrix of symbolic expressions.

Should behave like a 2d numpy array.

#### `Matrix.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1673-L1680`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1673-L1680) (8 LOC)

```python
def __init__(self, data: VectorData | MatrixData | None=None)
```

**Explanation:** Constructs a 2-D symbolic `Matrix` from `data` (`VectorData | MatrixData | None`, defaulting `None` to `[]`). Converts `data` via `to_sx(data)`, assigns `self.casadi_sx` (which triggers `_verify_type`, accepting any 2-D shape for `Matrix`), and invokes `super().__post_init__()` to pin free `FloatVariable` instances referenced in the expression.

**Parameters:**
- `data`: `VectorData | MatrixData | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.casadi_sx`
- Key calls: `super().__post_init__`, `super`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:254 (WorldEntityWithID._from_json)`

#### `Matrix.create_filled_with_variables`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1683-L1690`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1683-L1690) (8 LOC)

```python
@classmethod
def create_filled_with_variables(cls, *, shape: tuple[int, int], name: str) -> Self
```

**Explanation:** Classmethod factory that creates a `Matrix` of shape `(rows, cols)` where entry `(row, col)` is a new `FloatVariable(f'{name}_{row}_{col}')`. Used internally by `substitution_cache` (`_create_placeholder_kwargs`) to synthesize symbolic template inputs matching runtime matrix dimensions when building cached expression graphs.

**Parameters:**
- `shape`: `tuple[int, int]`
- `name`: `str`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `range`, `row_data.append`, `FloatVariable`, `data.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2954 (substitution_cache._create_placeholder_kwargs)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1470 (TestMatrix.test_create_filled_with_variables)`

#### `Matrix._verify_type`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1692-L1695`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1692-L1695) (4 LOC)

```python
def _verify_type(self)
```

**Explanation:** Any shape is fine for a matrix.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.symbolic_math.symbolic_math.SymbolicMathType._verify_type`

#### `Matrix.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1697-L1705`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1697-L1705) (9 LOC)

```python
def __iter__(self)
```

**Explanation:** Iterate over the first axis of the matrix, yielding Vector rows.

This mirrors NumPy's behavior for 2D arrays where iteration returns one Vector
per row, in order, along axis 0.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `range`, `Vector.from_casadi_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__add__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1707-L1711`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1707-L1711) (5 LOC)

```python
def __add__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise symbolic matrix addition (`self + other`) for scalar, `Vector`, or `Matrix` operands. Calls `_broadcast_like_self(other=other)` to align shapes (allowing scalars, identical shapes, or row-broadcasted `Vector`s via `ca.repmat`, and raising `WrongDimensionsError` on mismatch) before constructing `ca.SX.binary(ca.OP_ADD, self.casadi_sx, other_sx)` as a `Matrix`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__radd__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1713-L1717`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1713-L1717) (5 LOC)

```python
def __radd__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Reflected element-wise matrix addition (`other + self`) triggered when the left operand does not implement addition with `Matrix` (such as Python scalars or NumPy arrays). Broadcasts `other` to `self.shape` via `_broadcast_like_self` and returns a `Matrix` wrapping `ca.SX.binary(ca.OP_ADD, self.casadi_sx, other_sx)`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__sub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1719-L1723`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1719-L1723) (5 LOC)

```python
def __sub__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise symbolic matrix subtraction (`self - other`) with shape validation and NumPy-style broadcasting through `_broadcast_like_self(other=other)`. Emits `ca.SX.binary(ca.OP_SUB, self.casadi_sx, other_sx)` wrapped in a `Matrix` and raises `WrongDimensionsError` on incompatible dimensions.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__rsub__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1725-L1729`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1725-L1729) (5 LOC)

```python
def __rsub__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Reflected element-wise matrix subtraction (`other - self`) for left-hand operands that delegate subtraction to `Matrix`. Broadcasts `other` via `_broadcast_like_self` and constructs `ca.SX.binary(ca.OP_SUB, self.casadi_sx, other_sx)` wrapped as a `Matrix`; note that the current operand order passes `(self.casadi_sx, other_sx)` rather than `(other_sx, self.casadi_sx)`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__mul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1731-L1735`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1731-L1735) (5 LOC)

```python
def __mul__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise (Hadamard) symbolic multiplication (`self * other`) on a `Matrix`, distinct from matrix multiplication (`@` / `dot`). Broadcasts `other` to `self.shape` via `_broadcast_like_self` and returns a `Matrix` built from `ca.SX.binary(ca.OP_MUL, self.casadi_sx, other_sx)`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__rmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1737-L1741`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1737-L1741) (5 LOC)

```python
def __rmul__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Reflected element-wise (Hadamard) multiplication (`other * self`) enabling scalar or array-like left operands to scale a `Matrix`. Broadcasts `other` via `_broadcast_like_self` and returns `Matrix.from_casadi_sx` over `ca.SX.binary(ca.OP_MUL, self.casadi_sx, other_sx)`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__truediv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1743-L1756`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1743-L1756) (14 LOC)

```python
def __truediv__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise symbolic matrix division (`self / other`) with NumPy-consistent zero-denominator semantics. After broadcasting `other` via `_broadcast_like_self`, it wraps `num / den` in nested `ca.if_else` nodes so entries with `den == 0` evaluate to `np.nan` when `num == 0` and signed infinity (`ca.sign(num) * np.inf`) when `num != 0`, returning a `Matrix`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.if_else`, `ca.SX`, `ca.sign`, `ca.eq`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__pow__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1758-L1762`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1758-L1762) (5 LOC)

```python
def __pow__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise symbolic exponentiation (`self ** other`) on a `Matrix`. Broadcasts `other` to match `self.shape` through `_broadcast_like_self` (raising `WrongDimensionsError` on incompatible dimensions) and wraps `ca.SX.binary(ca.OP_POW, self.casadi_sx, other_sx)` in a `Matrix`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__floordiv__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1764-L1772`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1764-L1772) (9 LOC)

```python
def __floordiv__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise floor division (`self // other`) on a `Matrix` mirroring NumPy's zero-division value semantics. Broadcasts `other` via `_broadcast_like_self`, computes `ca.floor(num / den)`, and replaces entries where `den == 0` with `0` via `ca.if_else(ca.eq(den, 0), ca.SX.zeros(*self.shape), div)` before returning a `Matrix`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.if_else`, `ca.SX.zeros`, `ca.floor`, `ca.eq`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__mod__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1774-L1781`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1774-L1781) (8 LOC)

```python
def __mod__(self, other: ScalarData | Vector | Matrix) -> Self
```

**Explanation:** Implements element-wise floating-point remainder (`self % other`) on a `Matrix` with zero-divisor protection. Broadcasts `other` via `_broadcast_like_self`, computes `ca.fmod(num, den)`, and uses `ca.if_else` to return `0` wherever the divisor is zero, wrapping the result as a `Matrix`.

**Parameters:**
- `other`: `ScalarData | Vector | Matrix`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.if_else`, `ca.SX.zeros`, `ca.fmod`, `ca.eq`, `self._broadcast_like_self`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1783-L1789`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1783-L1789) (7 LOC)

```python
def dot(self, *, other: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Same as numpy dot.

**Parameters:**
- `other`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType` — Returns `_create_return_type(other).from_casadi_sx(casadi_sx=ca.mtimes(to_sx(self), to_sx(other)))`.

**Implementation Details:**
- Key calls: `_create_return_type(other).from_casadi_sx`, `_create_return_type`, `ca.mtimes`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:952 (SymbolicMathType.second_order_total_derivative)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1792 (Matrix.__matmul__)`

#### `Matrix.__matmul__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1791-L1792`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1791-L1792) (2 LOC)

```python
def __matmul__(self, other: GenericSymbolicType) -> GenericSymbolicType
```

**Explanation:** Implements the `@` matrix multiplication operator on `Matrix` by forwarding directly to `self.dot(other=other)`. Delegates to `ca.mtimes(to_sx(self), to_sx(other))` and constructs the output using `_create_return_type(other)`, preserving downstream spatial or vector types.

**Parameters:**
- `other`: `GenericSymbolicType`

**Returns:** `GenericSymbolicType`

**Implementation Details:**
- Key calls: `self.dot`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1795-L1800`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1795-L1800) (6 LOC)

```python
def __eq__(self, other: Matrix) -> Self | bool
```

**Explanation:** Implements element-wise equality (`self == other`) between two `Matrix` instances. Evaluates `self.to_np() == other.to_np()` eagerly when both matrices are constant (`is_constant()`), and otherwise builds a symbolic `Matrix` of equality predicates via `ca.SX.binary(ca.OP_EQ, self.casadi_sx, other.casadi_sx)`.

**Parameters:**
- `other`: `Matrix`

**Returns:** `Self | bool`

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.SX.binary`, `self.is_constant`, `other.is_constant`, `self.to_np`, `other.to_np`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__le__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1802-L1805`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1802-L1805) (4 LOC)

```python
def __le__(self, other: ScalarData | FloatVariable) -> Scalar
```

**Explanation:** Implements less-than-or-equal comparison (`self <= other`) against a `ScalarData | FloatVariable` operand using `ca.SX.binary(ca.OP_LE, self.casadi_sx, to_sx(other))`. Wraps the output via `Scalar.from_casadi_sx`, which enforces `(1, 1)` scalar shape via `Scalar._verify_type` (raising `NotScalerError` for non-scalar matrices).

**Parameters:**
- `other`: `ScalarData | FloatVariable`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__lt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1807-L1810`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1807-L1810) (4 LOC)

```python
def __lt__(self, other: ScalarData | FloatVariable) -> Scalar
```

**Explanation:** Implements strict less-than comparison (`self < other`) against a `ScalarData | FloatVariable` operand using `ca.SX.binary(ca.OP_LT, self.casadi_sx, to_sx(other))`. Wraps the result with `Scalar.from_casadi_sx`, requiring a `(1, 1)` matrix shape under `Scalar._verify_type`.

**Parameters:**
- `other`: `ScalarData | FloatVariable`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__ge__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1812-L1815`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1812-L1815) (4 LOC)

```python
def __ge__(self, other: ScalarData | FloatVariable) -> Scalar
```

**Explanation:** Implements greater-than-or-equal comparison (`self >= other`) against a `ScalarData | FloatVariable` by reversing operands into CasADi's `ca.OP_LE` (`to_sx(other) <= self.casadi_sx`). Wraps the output with `Scalar.from_casadi_sx`, enforcing scalar `(1, 1)` shape via `Scalar._verify_type`.

**Parameters:**
- `other`: `ScalarData | FloatVariable`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.__gt__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1817-L1820`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1817-L1820) (4 LOC)

```python
def __gt__(self, other: ScalarData | FloatVariable) -> Scalar
```

**Explanation:** Implements strict greater-than comparison (`self > other`) against a `ScalarData | FloatVariable` by reversing operands into CasADi's `ca.OP_LT` (`to_sx(other) < self.casadi_sx`). Wraps the output with `Scalar.from_casadi_sx`, enforcing scalar `(1, 1)` shape via `Scalar._verify_type`.

**Parameters:**
- `other`: `ScalarData | FloatVariable`

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.SX.binary`, `to_sx`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix._broadcast_like_self`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1822-L1845`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1822-L1845) (24 LOC)

```python
def _broadcast_like_self(self, *, other: SymbolicMathType) -> ca.SX
```

**Explanation:** Broadcast the other operand to match this matrix's shape for element-wise
operations.

Rules:
- Scalar: allowed without change.
- Vector: broadcast across rows, mirroring numpy behavior.
- Matrix with identical shape: allowed.
Otherwise, raise WrongDimensionsError.

**Parameters:**
- `other`: `SymbolicMathType`

**Returns:** `ca.SX`

**Implementation Details:**
- Key calls: `WrongDimensionsError`, `isinstance`, `ca.repmat`, `other_sx.is_scalar`, `to_sx`
- Raises: `WrongDimensionsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1708 (Matrix.__add__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1714 (Matrix.__radd__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1720 (Matrix.__sub__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1726 (Matrix.__rsub__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1732 (Matrix.__mul__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1738 (Matrix.__rmul__)` (+4 more)

#### `Matrix.zeros`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1848-L1852`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1848-L1852) (5 LOC)

```python
@classmethod
def zeros(cls, *, rows: int, columns: int) -> Self
```

**Explanation:** Classmethod factory creating a constant zero `Matrix` of shape `(rows, columns)` via `cls.from_casadi_sx(casadi_sx=ca.SX.zeros(rows, columns))`. Actively used cross-package (and internally by `Matrix.diag_stack`) to preallocate zero blocks in QP constraint matrices and kinematic Jacobians.

**Contract (Docstring):** See numpy.zeros.

**Parameters:**
- `rows`: `int`
- `columns`: `int`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `ca.SX.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/qp/qp_data_factories.py:137 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:146 (QPDataExplicitFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:265 (QPDataTwoSidedInequalityFactory.compile)`, `giskardpy/src/giskardpy/qp/qp_data_factories.py:256 (QPDataTwoSidedInequalityFactory.compile)`
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1923 (Matrix.diag_stack)`

#### `Matrix.ones`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1855-L1859`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1855-L1859) (5 LOC)

```python
@classmethod
def ones(cls, *, x: int, y: int) -> Self
```

**Explanation:** See numpy.ones.

**Parameters:**
- `x`: `int`
- `y`: `int`

**Returns:** `Self` — Returns `cls.from_casadi_sx(casadi_sx=ca.SX.ones(x, y))`.

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `ca.SX.ones`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.tri`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1862-L1866`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1862-L1866) (5 LOC)

```python
@classmethod
def tri(cls, *, dimension: int) -> Self
```

**Explanation:** See numpy.tri.

**Parameters:**
- `dimension`: `int`

**Returns:** `Self` — Returns `cls(data=np.tri(dimension))`.

**Implementation Details:**
- Key calls: `cls`, `np.tri`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.eye`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1869-L1873`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1869-L1873) (5 LOC)

```python
@classmethod
def eye(cls, *, size: int) -> Self
```

**Explanation:** Classmethod factory creating a `size x size` symbolic identity matrix via `cls.from_casadi_sx(casadi_sx=ca.SX.eye(size))`. Used cross-package for constructing identity transforms, weighting blocks, and reference frames.

**Contract (Docstring):** See numpy.eye.

**Parameters:**
- `size`: `int`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `ca.SX.eye`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:722 (RotationMatrix.__init__)`

#### `Matrix.diag`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1876-L1880`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1876-L1880) (5 LOC)

```python
@classmethod
def diag(cls, *, args: VectorData) -> Self
```

**Explanation:** See numpy.diag.

**Parameters:**
- `args`: `VectorData`

**Returns:** `Self` — Returns `cls.from_casadi_sx(casadi_sx=ca.diag(to_sx(args)))`.

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `ca.diag`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 5)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2203 (diag)`
- Test references: `test/krrood_probabilistic_models_test/test_distributions/test_multivariate_gaussian.py:146 (TestCovariance.test_the_variances_are_the_diagonal)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_counted_parameters.py:229 (test_latent_states_that_copy_the_values_give_the_empirical_distribution)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_mutual_information.py:271 (test_every_estimate_is_symmetric_with_a_zero_diagonal)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1756 (TestMatrix.test_diag)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1757 (TestMatrix.test_diag)`

#### `Matrix.vstack`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1883-L1895`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1883-L1895) (13 LOC)

```python
@classmethod
def vstack(cls, *, list_of_matrices: VectorData | MatrixData) -> Self
```

**Explanation:** Classmethod that vertically stacks a sequence of vectors or matrices (`list_of_matrices`) along rows using `ca.vertcat(*[to_sx(x) for x in list_of_matrices])`, returning an empty `cls(data=[])` if the sequence is empty. Heavily used cross-package (9 exact cross-package calls, plus module-level `vstack`) to assemble multi-row QP constraint matrices and stacked kinematic Jacobians in `giskardpy`.

**Contract (Docstring):** See numpy.vstack.

**Parameters:**
- `list_of_matrices`: `VectorData | MatrixData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `ca.vertcat`, `to_sx`, `len`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:93 (RerunModelCallback._compile_body_fks)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:169 (TfPublisherModelCallback.compile_tf_expression)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:326 (PoseLikeMarkerRenderer.rendered_expression)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:330 (PoseLikeMarkerRenderer.rendered_expression)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_marker_renderer.py:335 (PoseLikeMarkerRenderer.rendered_expression)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:231 (CompiledSpatialTypeVisualizations.__post_init__)` (+3 more)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:496 (CompiledFunctionWithViews.__post_init__)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2213 (vstack)`

#### `Matrix.hstack`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1898-L1910`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1898-L1910) (13 LOC)

```python
@classmethod
def hstack(cls, *, list_of_matrices: VectorData | MatrixData) -> Self
```

**Explanation:** See numpy.hstack.

**Parameters:**
- `list_of_matrices`: `VectorData | MatrixData`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls.from_casadi_sx`, `ca.horzcat`, `to_sx`, `len`, `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2223 (hstack)`

#### `Matrix.diag_stack`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1913-L1933`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1913-L1933) (21 LOC)

```python
@classmethod
def diag_stack(cls, *, list_of_matrices: VectorData | MatrixData) -> Self
```

**Explanation:** See numpy.diag_stack.

**Parameters:**
- `list_of_matrices`: `VectorData | MatrixData`

**Returns:** `Self` — Returns `combined_matrix`.

**Implementation Details:**
- Key calls: `Matrix.zeros`, `int`, `math.fsum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2233 (diag_stack)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1607 (TestMatrix.test_diag_stack)`

#### `Matrix.remove`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1935-L1942`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1935-L1942) (8 LOC)

```python
def remove(self, *, rows: list[int], columns: list[int])
```

**Explanation:** Removes the specified rows and columns from the matrix.

**Parameters:**
- `rows`: `list[int]` — Row ids to be removed
- `columns`: `list[int]` — Column ids to be removed

**Implementation Details:**
- Key calls: `self.casadi_sx.remove`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.sum`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1944-L1948`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1944-L1948) (5 LOC)

```python
def sum(self) -> Scalar
```

**Explanation:** The equivalent to _np.sum(matrix)

**Returns:** `Scalar` — Returns `Scalar.from_casadi_sx(casadi_sx=ca.sum1(ca.sum2(self.casadi_sx)))`.

**Implementation Details:**
- Key calls: `Scalar.from_casadi_sx`, `ca.sum1`, `ca.sum2`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Matrix.sum_row`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1950-L1954`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1950-L1954) (5 LOC)

```python
def sum_row(self) -> Self
```

**Explanation:** The equivalent to _np.sum(matrix, axis=0)

**Returns:** `Self` — Returns `Vector.from_casadi_sx(casadi_sx=ca.sum1(self.casadi_sx))`.

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.sum1`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1552 (TestMatrix.test_sum_row)`

#### `Matrix.sum_column`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1956-L1960`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1956-L1960) (5 LOC)

```python
def sum_column(self) -> Self
```

**Explanation:** The equivalent to _np.sum(matrix, axis=1)

**Returns:** `Self` — Returns `Vector.from_casadi_sx(casadi_sx=ca.sum2(self.casadi_sx))`.

**Implementation Details:**
- Key calls: `Vector.from_casadi_sx`, `ca.sum2`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1559 (TestMatrix.test_sum_column)`

#### `Matrix.trace`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1962-L1971`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1962-L1971) (10 LOC)

```python
def trace(self) -> Scalar
```

**Explanation:** Computes the symbolic trace (sum of main-diagonal entries) of a square `Matrix` as a `Scalar`. Verifies squareness via `self.is_square()`, raising `NotSquareMatrixError` for non-square matrices, and sums `self.casadi_sx[i, i]` across all diagonal indices; used cross-package in rotation matrix conversions (e.g., extracting axis-angle or quaternion invariants).

**Contract (Docstring):** See numpy.trace.

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar`, `range`, `self.is_square`, `NotSquareMatrixError`
- Raises: `NotSquareMatrixError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 1, tests: 4)
- Cross-package callers: `domain_models/krrood_spatial_math/src/krrood_spatial_math/spatial_types.py:3476 (rotation_matrix_to_quaternion)`
- Test references: `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:789 (assert_kept_its_heading)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1535 (TestMatrix.test_trace)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1537 (TestMatrix.test_trace)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1541 (TestMatrix.test_trace)`

#### `Matrix.det`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1973-L1979`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1973-L1979) (7 LOC)

```python
def det(self) -> Scalar
```

**Explanation:** Computes the symbolic determinant of a square `Matrix` via `ca.det(self.casadi_sx)` and returns it as a `Scalar`. Validates `self.is_square()` up front and raises `NotSquareMatrixError` on non-square inputs.

**Contract (Docstring):** See numpy.linalg.det.

**Returns:** `Scalar`

**Implementation Details:**
- Key calls: `Scalar`, `ca.det`, `self.is_square`, `NotSquareMatrixError`
- Raises: `NotSquareMatrixError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 6)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/tasks/weight_scaling_goals.py:44 (MaxManipulability.build_artifacts)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:135 (PrincipalAxes.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/inertial_properties.py:248 (InertiaTensor.to_principal_moments_and_axes)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:298 (TestRotationMatrix.test_from_x_axis)`, `test/krrood_spatial_math_test/test_spatial_types.py:437 (TestRotationMatrix.test_orthogonality_properties)`, `test/krrood_spatial_math_test/test_spatial_types.py:489 (TestRotationMatrix.test_composition)`, `test/krrood_spatial_math_test/test_spatial_types.py:595 (TestRotationMatrix.test_small_angle_approximation)`, `test/krrood_spatial_math_test/test_spatial_types.py:628 (TestRotationMatrix.test_compilation)` (+1 more)

#### `Matrix.is_square`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1981-L1982`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1981-L1982) (2 LOC)

```python
def is_square(self) -> bool
```

**Explanation:** Returns `True` if `self.casadi_sx.shape[0] == self.casadi_sx.shape[1]`, and `False` otherwise. Used as the guard predicate by `Matrix.trace`, `Matrix.det`, and `Matrix.inverse` before invoking square-matrix operations.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1966 (Matrix.trace)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:1977 (Matrix.det)`, `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:2007 (Matrix.inverse)`

#### `Matrix.T`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1985-L1989`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1985-L1989) (5 LOC)

```python
@property
def T(self) -> Self
```

**Explanation:** Property returning the symbolic transpose of the matrix as a new `Matrix` via `Matrix.from_casadi_sx(casadi_sx=self.casadi_sx.T)`. Used cross-package and extensively in tests for orthogonal rotation transposes, Jacobian transposes, and matrix-vector algebra.

**Returns:** `Self` — the Transpose of the matrix.

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 53, tests: 19)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1193 (Connection._as_position_quaternion)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2299 (test_an_arm_with_nothing_below_its_tool_frame_is_not_parked)`, `test/coraplex_test/test_plan/test_robot_specific_plan_transformations.py:789 (assert_kept_its_heading)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:940 (test_keep_held_body_upright_holding_nothing_keeps_the_tool_frame_as_it_is)`, `test/krrood_probabilistic_models_test/circuit_building.py:135 (correlated_gaussian_samples)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:95 (DependentBits.every_assignment)` (+14 more)

#### `Matrix.reshape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L1991-L1999`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L1991-L1999) (9 LOC)

```python
def reshape(self, *, new_shape: tuple[int, int]) -> Self
```

**Explanation:** See numpy.reshape.

**Parameters:**
- `new_shape`: `tuple[int, int]`

**Returns:** `Self` — Returns `Matrix.from_casadi_sx(casadi_sx=reshaped)`.

**Implementation Details:**
- Key calls: `Matrix.from_casadi_sx`, `ca.reshape`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:951 (SymbolicMathType.second_order_total_derivative)`

#### `Matrix.inverse`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2001-L2009`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2001-L2009) (9 LOC)

```python
def inverse(self) -> Matrix
```

**Explanation:** Computes the symbolic matrix inverse via `Matrix(ca.inv(self.casadi_sx))`. Checks `self.is_square()` first and raises `NotSquareMatrixError` when called on a non-square matrix.

**Contract (Docstring):** Computes the matrix inverse.

Only works if the expression is square.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `Matrix`, `ca.inv`, `self.is_square`, `NotSquareMatrixError`
- Raises: `NotSquareMatrixError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 6)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:504 (GazeboParser.parse_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/gazebo.py:765 (GazeboParser.parse_joint)`, `semantic_digital_twin/src/semantic_digital_twin/spatial_computations/forward_kinematics.py:162 (ForwardKinematicsManager.compose_expression)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:164 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2637 (World._manually_compute_entity_a_T_entity_b)`
- Test references: `test/krrood_spatial_math_test/test_spatial_types.py:2158 (TestTransformationMatrix.test_robot_kinematics)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1530 (TestMatrix.test_inverse_of_non_square_matrix)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:529 (TestFactories.test_door_mounts_on_a_hinge_opposite_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1553 (test_a_door_on_a_horizontal_hinge_swings_about_the_edge_opposite_its_handle)`, `test/semantic_digital_twin_test/test_specifications.py:1401 (test_child_swings_about_its_connection_frame_not_its_own_origin)` (+1 more)

#### `Matrix.kron`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py:L2011-L2027`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py#L2011-L2027) (17 LOC)

```python
def kron(self, *, other: Matrix) -> Self
```

**Explanation:** Computes the symbolic Kronecker (block direct) product of `self` and `other` via `Matrix(ca.kron(to_sx(self), to_sx(other)))`. Produces an `(m*p, n*q)` symbolic `Matrix` combining each element of `self` with the full block `other`.

**Contract (Docstring):** Compute the Kronecker product of two given matrices.

The Kronecker product is a block matrix construction, derived from the direct
product of two matrices. It combines the entries of the first matrix (`m1`) with
each entry of the second matrix (`m2`) by a rule of scalar multiplication. This
operation extends to any two matrices of compatible shapes.

**Parameters:**
- `other`: `Matrix` — The second matrix to be used in calculating the Kronecker product. Supports symbolic or numerical matrix types.

**Returns:** `Self` — An SymbolicMathType representing the resulting Kronecker product as a symbolic or numerical matrix of appropriate size.

**Implementation Details:**
- Key calls: `Matrix`, `ca.kron`, `to_sx`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/enforcement_strategy.py:474 (VelocityStrategy.create_matrix)`
- Test references: `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1749 (TestMatrix.test_kron)`, `test/krrood_test/test_symbolic_math/test_symbolic_math.py:1750 (TestMatrix.test_kron)`
