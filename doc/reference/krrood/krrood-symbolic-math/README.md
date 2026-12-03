[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-symbolic-math` — CasADi-Backed Symbolic Mathematics

## 1. Overview & Role in CRAM

`krrood-symbolic-math` (`krrood.symbolic_math`) is CRAM's foundational symbolic mathematics, differentiation, logic, and compiled numerical evaluation engine built on top of CasADi (`casadi.SX`), NumPy, and SciPy. Across the CRAM workspace, it is imported in **63 production files** and **41 test files** and accounts for **726 exact cross-package production call hits** (plus **339 inferred production hits** and **1,181 test hits**).

It sits directly beneath four of CRAM's highest-traffic runtime layers:

- **Spatial mathematics (`krrood_spatial_math`)**: Every frame-tagged geometric type (`HomogeneousTransformationMatrix`, `Pose`, `Point3`, `Vector3`, `RotationMatrix`, `Quaternion`, `AxisAngle`, `Twist`, `ScrewAxis`) subclasses `SymbolicMathType`, inheriting CasADi-backed symbolic differentiation, `to_np()`, `is_constant()`, `ExpressionGraph` JSON serialization, and branchless conditionals (`if_greater_zero`, `if_eq_zero`, `if_less`, `limit`, `safe_acos`).
- **Kinematic chains & visualization (`semantic_digital_twin`)**: Compiles symbolic forward-kinematic expressions and marker/TF arrays via `Matrix.vstack`, `hstack`, `VariableParameters.from_lists`, and `CompiledFunction.evaluate` against live `WorldState` buffers.
- **Reactive statechart execution (`cramph`, `coraplex`)**: Expresses every node's two-valued transition conditions (`logic_and`, `logic_or`, `logic_not`, `boolean_expression_to_str`), three-valued Kleene observations (`trinary_logic_and`, `trinary_logic_or`, `trinary_logic_not`, `trinary_if_cases`, `Scalar.const_true`/`const_false`/`const_trinary_unknown`), and entire fixed-point tick engines (`CompiledTick`) as zero-copy compiled CasADi functions.
- **Whole-body QP motion control (`giskardpy`)**: Assembles differentiable kinematic Jacobians, piecewise collision-avoidance/bound-capping constraints (`min`, `max`, `limit`, `shortest_angular_distance`, `gauss`), block-diagonal/stacked QP matrices (`hstack`, `vstack`, `diag_stack`, `concatenate`), and zero-allocation dense/sparse solver evaluators (`CompiledFunction`, `CompiledFunctionWithViews`, `FloatVariableData`).

Package dependencies are intentionally minimal: `krrood-core`, `krrood-serialization`, `casadi`, `numpy`, and `scipy`.

## 2. Architecture & Subsystems

`krrood-symbolic-math` consists of **3 substantive modules** (5 files total, **3,470 LOC**, **37 classes**, **269 callables**):

1. **Core Symbolic Engine (`symbolic_math.py`, ~3,018 LOC)**:
   - **Symbolic Array Hierarchy**: `SymbolicMathType` (abstract base wrapping `ca.SX` with NumPy-like indexing, `to_np`, `to_list`, `safe_division`, `substitute`, `equivalent`, `compile`, `evaluate`, and higher-order differentiation) -> `SerializableSymbolicMathType` (adds dual constant/graph JSON serialization via `SubclassJSONSerializer`) -> `Scalar` (enforces `(1, 1)` shape, binary/trinary logic, `hessian`, numeric arithmetic), `FloatVariable` (leaf symbolic scalar with UUID identity, weak registries `_registry` / `_registry_by_id`, and optional `.resolve` callable), `Vector` (enforces `(n, 1)` column shape, `dot`/`@`, `norm`, `euclidean_distance`, `scale`), and `Matrix` (arbitrary 2-D shape with NumPy-style broadcasting in `_broadcast_like_self`, NumPy-aligned zero-division semantics in `__truediv__`/`__floordiv__`/`__mod__`, row-major `reshape`, `T`, `trace`, `det`, `inverse`, `kron`, and factories `zeros`/`ones`/`eye`/`tri`/`diag`/`vstack`/`hstack`/`diag_stack`).
   - **Zero-Allocation Compilation & Memory Views**: `VariableGroup` and `VariableParameters` partition input symbols into contiguous input blocks. `CompiledFunction` validates missing/duplicate variables, selects either `_DenseLayout` (Fortran-ordered `np.ndarray` buffer) or `_SparseLayout` (`scipy.sparse.csc_matrix` backed directly by CasADi CCS sparsity), pre-binds `ca.FunctionBuffer` result views, pre-evaluates constant/empty expressions once, and exposes both thread-safe `__call__` (protected by `_call_lock`) and lock-free hot-loop `bind_args_to_memory_view` + `evaluate`. `CompiledFunctionWithViews` vertically stacks multiple symbolic outputs into one compiled call and slices the shared `_out` buffer into zero-copy NumPy views.
   - **Automatic Differentiation**: `jacobian`, `total_derivative` (via `ca.jtimes`), `second_order_total_derivative`, `jacobian_dot`, `jacobian_ddot`, and `Scalar.hessian` support first- and second-order kinematic/dynamic derivatives.
   - **Binary Logic, Kleene Trinary Logic & Branchless Conditionals**: Binary boolean algebra (`logic_and`, `logic_or`, `logic_not`, `logic_any`, `logic_all`, `is_constant_true`, `is_constant_false`, `boolean_expression_to_str`), Kleene three-valued logic encoded over `{False: 0.0, Unknown: 0.5, True: 1.0}` (`trinary_logic_not` as `1 - x`, constant-folding `trinary_logic_and`/`trinary_logic_or` via `min`/`max`, `Scalar.is_true`/`is_false`/`is_unknown`), and low-overhead symbolic branching (`_if_else_sx`, `if_else`, `if_greater`, `if_less`, `if_greater_zero`, `if_greater_eq_zero`, `if_greater_eq`, `if_less_eq`, `if_eq_zero`, `if_eq`, `if_eq_cases`, `if_cases`, `trinary_if_cases`, `if_less_eq_cases`).
   - **Serialization, Caching & Thread Safety**: `ExpressionGraph` serializes non-constant symbolic expressions by bundling ordered `free_variables` alongside `ca.Function.serialize()`, while `FloatVariableTracker` (subclassing `DeserializedObjectTracker`) preserves variable identity across a JSON document and live process `_registry_by_id`. `CasadiLock` provides a process-wide reentrant lock (`threading.RLock`) protecting CasADi's non-atomic native refcounts during multi-threaded graph construction/copying. `@substitution_cache` memoizes expensive symbolic template graphs keyed by non-symbolic arguments and substitutes runtime inputs on cache hit.
2. **Managed Flat Variable Buffer (`float_variable_data.py`, ~174 LOC)**:
   - `FloatVariableData` packs dynamic `FloatVariable`s into a single flat `np.float64` vector (`data`) for zero-copy evaluation of compiled CasADi functions.
   - `register_expression` tags each registered expression with `__FLOAT_VARIABLE_INDEX__`, extends `data`, wires `.resolve` closures onto each free variable (so `.evaluate()` works seamlessly), and automatically re-points every registered `BoundArgument` (`bind_argument`) whenever buffer growth reallocates `data`.
   - `set_value` and `get_value` perform O(1) indexed updates/reads without touching CasADi.
3. **Structured Exceptions (`exceptions.py`, ~277 LOC)**:
   - `SymbolicMathError` (`DataclassException` base) covering dimension errors (`WrongDimensionsError`, `NotScalerError`, `NotSquareMatrixError`, `NotColumnVectorError`), variable/evaluation errors (`HasFreeVariablesError`, `NoFreeVariablesError`, `DuplicateVariablesError`, `WrongNumberOfArgsError`, `NotEnoughArgumentsError`, `ExpressionEvaluationError`), and operation/rendering errors (`UnsupportedOperationError`, `UnhashableExpressionError`, `CannotConvertToStringError`).
   - `FloatVariableDataError` hierarchy covering `FloatVariableAlreadyHasResolveError`, `SymbolicMathExpressionAlreadyRegisteredError`, and `SymbolicMathExpressionNotRegisteredError`.

```mermaid
flowchart TB
    subgraph Types["Symbolic Array Types (symbolic_math.py)"]
        SMT["SymbolicMathType (ca.SX wrapper, diff, compile, to_np)"]
        SSMT["SerializableSymbolicMathType (+ SubclassJSONSerializer)"]
        SC["Scalar (1x1, binary/trinary logic, hessian)"]
        FV["FloatVariable (UUID, weak registries, .resolve)"]
        VEC["Vector (nx1 column, norm, dot, scale)"]
        MAT["Matrix (2D, broadcasting, vstack/hstack/diag_stack)"]
        SMT --> SSMT
        SSMT --> SC
        SSMT --> VEC
        SSMT --> MAT
        SC --> FV
    end

    subgraph Ops["Functional Math, Logic & Branching"]
        COERCE["to_sx / array_like_to_casadi_sx"]
        MATH["Math & Trig (max, min, limit, safe_acos, shortest_angular_distance, gauss)"]
        LOGIC["Binary & Trinary Logic (logic_and/or/not, trinary_logic_*, boolean_expression_to_str)"]
        COND["Branchless Conditionals (_if_else_sx, if_greater_zero, if_eq_zero, if_cases, trinary_if_cases)"]
        CACHE["@substitution_cache & CasadiLock"]
    end

    subgraph Compilation["Zero-Copy Compilation & Buffers"]
        VP["VariableParameters / VariableGroup"]
        CF["CompiledFunction (ca.FunctionBuffer + _call_lock)"]
        DL["_DenseLayout (Fortran ndarray)"]
        SL["_SparseLayout (SciPy CSC)"]
        CFV["CompiledFunctionWithViews (split NumPy views)"]
        FVD["FloatVariableData & BoundArgument (float_variable_data.py)"]
        VP --> CF
        CF --> DL
        CF --> SL
        CFV --> CF
        FVD -- "bind_argument / re-point on grow" --> CF
        FVD -- "register_expression (.resolve)" --> FV
    end

    subgraph Serialization["Symbolic JSON Round-Trip"]
        EG["ExpressionGraph (free_variables + ca.Function.serialize)"]
        FVT["FloatVariableTracker (UUID dedup + _registry_by_id)"]
        SSMT --> EG
        EG --> FVT
        FVT --> FV
    end

    SMT --> CF
    Ops --> Types
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **269 total callables** across 3 substantive modules:
- **78** `ACTIVE_CROSS_PACKAGE` (**726 exact cross-package production call hits**, **339 inferred production hits**, **1,181 test hits**)
- **51** `ACTIVE_INTRA_PACKAGE` (**498 exact same-package production hits**)
- **38** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **76** `ACTIVE_FRAMEWORK_HOOK` (operator dunders `__add__`, `__sub__`, `__mul__`, `__matmul__`, `__getitem__`, `__bool__`, `_from_json`, etc.)
- **11** `TEST_ONLY`
- **15** `UNREFERENCED`

### Cross-Package Consumer Distribution

| Consumer Package | Distinct Importing Prod Files | Primary Symbolic Workflows |
|---|---:|---|
| `giskardpy` | 29 | Symbolic QP constraint matrices (`hstack`, `vstack`, `diag_stack`, `concatenate`), `QPDataExplicitFactory`/`QPDataTwoSidedInequalityFactory` compilation, `ForwardKinematicsBinding` via `FloatVariableData`, `@substitution_cache` trajectory limits (`pos_in_vel_limits`), progress/joint/drive monitors |
| `semantic_digital_twin` | 14 | Compiled forward-kinematic expressions (`Matrix.vstack`, `hstack`, `CompiledFunction.evaluate`), Rerun and ROS TF/marker renderers, `WorldState` variable binding, collision detector kinematics |
| `cramph` | 12 | `CompiledTick` fixed-point compilation (`VariableParameters.from_lists`, `CompiledFunction.evaluate`, `if_cases`, `if_eq_cases`), `TransitionCondition` validation/rendering (`free_variables`, `boolean_expression_to_str`), binary/trinary composite logic (`logic_and`, `logic_or`, `logic_not`, `trinary_logic_*`, `trinary_if_cases`), `StatechartExecutor` tick counter via `FloatVariableData` |
| `coraplex` | 3 | `PlanExecutor` end-of-plan conditions (`logic_or`), `GoalAction` / `FixateObjectAction` trinary observations (`trinary_if_cases`, `Scalar.const_true`/`const_false`), `HasVariablePoses` via `FloatVariableData` |
| `experiments` | 2 | Control-loop benchmark scenarios (`logic_and`), Sage10k demos |
| `krrood` (sibling subpackages) | 2 | `krrood-eql` (`class_diagram_lookup.py`), `krrood-probabilistic` (`feature_extractor.py`) |
| `domain_models` (`krrood_spatial_math`) | 1 (3,558 LOC) | Subclasses `SymbolicMathType` across all 12+ spatial types (`to_sx`, `from_casadi_sx`, `casadi_sx`, `shape`, `is_constant`, `if_greater_zero`, `if_eq_zero`, `if_less`, `limit`, `safe_acos`, `substitution_cache`, `to_np`) |

### Top Actively-Called Cross-Package APIs

| Callable | Exact X-Pkg Prod Hits | Inferred Prod Hits | Test Hits | Key Production Consumers |
|---|---:|---:|---:|---|
| `SymbolicMathType.to_np` | 90 | 42 | 691 | `coraplex`, `krrood_spatial_math`, `semantic_digital_twin`, `giskardpy`, `experiments` |
| `SymbolicMathType.shape` | 46 | 22 | 13 | `krrood_spatial_math` (`_verify_type` across spatial types), `giskardpy` |
| `SymbolicMathType.casadi_sx` (getter / setter) | 40 / 40 | 19 / 19 | 15 / 15 | `krrood_spatial_math` constructors & arithmetic, `semantic_digital_twin` |
| `if_greater_zero` | 38 | 0 | 3 | `krrood_spatial_math` (`RotationMatrix.rpy`, `Quaternion.slerp`), `giskardpy` |
| `logic_or` / `logic_and` | 28 / 26 | 0 / 0 | 6 / 22 | `cramph` (`CompiledTick`, `composites`), `coraplex` (`PlanExecutor`), `experiments` |
| `SymbolicMathType.evaluate` | 24 | 0 | 37 | `giskardpy` (`DebugExpression`, `QuadraticProgramDebugger`, `LocalMinimumReached`), `semantic_digital_twin` |
| `to_sx` | 22 | 0 | 12 | `krrood_spatial_math` constructors/conversions (plus 84 same-package hits) |
| `Scalar.const_true` / `Scalar.const_false` | 21 / 20 | 20 / 10 | 12 / 10 | `cramph` composites, `coraplex` actions, `giskardpy` monitors |
| `SymbolicMathType.from_casadi_sx` | 17 | 19 | 6 | `krrood_spatial_math` fast factory construction (plus 67 same-package hits) |
| `max` / `hstack` | 16 / 16 | 0 / 0 | 2 / 0 | `giskardpy` QP strategies & tasks, `semantic_digital_twin`, `krrood_spatial_math` |
| `SymbolicMathType.free_variables` / `VariableParameters.from_lists` | 14 / 14 | 4 / 0 | 40 / 14 | `cramph` (`TransitionCondition`, `CompiledTick`), `giskardpy`, `semantic_digital_twin` |
| `FloatVariableData.set_value` / `register_expression` | 13 / 11 | 0 / 0 | 10 / 18 | `giskardpy` (`ForwardKinematicsBinding`, monitors), `cramph` (`StatechartExecutor`), `coraplex` (`HasVariablePoses`) |
| `SymbolicMathType.is_constant` | 13 | 5 | 2 | `krrood_spatial_math` fast paths & hashing, `semantic_digital_twin` |
| `min` / `limit` / `if_eq_zero` / `CompiledFunction.evaluate` | 11 / 10 / 10 / 10 | 0 | 2 / 1 / 2 / 1 | `giskardpy` QP bound caps & tasks, `krrood_spatial_math`, `cramph.CompiledTick`, `semantic_digital_twin` |
| `logic_not` / `Scalar.const_trinary_unknown` / `Matrix.vstack` | 9 / 9 / 9 | 0 / 3 / 0 | 3 / 2 / 0 | `cramph`, `coraplex`, `semantic_digital_twin` (Rerun, ROS TF & markers) |

### Live Production Workflows

1. **Zero-Copy Real-Time Control & Statechart Ticks**: During setup, `cramph.CompiledTick` and `giskardpy` QP factories group symbolic inputs with `VariableParameters.from_lists`, compile expressions into dense or sparse `CompiledFunction` instances, and bind live NumPy state arrays once via `bind_args_to_memory_view` or `FloatVariableData.bind_argument`. Every tick calls lock-free `CompiledFunction.evaluate()`, writing outputs directly into preallocated Fortran arrays or CSC `.data` buffers with zero heap allocations.
2. **Dynamic Symbolic Parameters via `FloatVariableData`**: Runtime quantities that vary between ticks (such as `StatechartExecutor`'s `tick_count`, `ForwardKinematicsBinding` pose entries, or `HasVariablePoses` action parameters) are registered once with `FloatVariableData.register_expression`, updated in-place via `set_value`, and transparently kept synchronized across all already-compiled functions via `BoundArgument.point_at` when subsequent registrations grow `data`.
3. **Kleene Trinary Observation Graphs & Binary Transition Guards**: Statechart composites (`Sequence`, `Parallel`, `RepeatUntil`, `HandledOnFailure`) compose node observations with `trinary_logic_and`, `trinary_logic_or`, `trinary_logic_not`, and `trinary_if_cases` (ensuring `Unknown = 0.5` never triggers a `True` branch), while transition edges enforce strictly boolean expressions verified by `boolean_expression_to_str`.
4. **Graph-Reuse Caching & Thread-Safe Expression Building**: Repeated symbolic operations over identical shapes (`rotation_matrix_to_quaternion` in `krrood_spatial_math`, multi-step velocity/position ramp formulas in `giskardpy.qp.pos_in_vel_limits`) are decorated with `@substitution_cache` so CasADi constructs the expression DAG once and substitutes runtime expressions thereafter; multi-threaded builders guard CasADi graph mutations with `with CasadiLock():`.
5. **Symbolic Expression JSON Persistence**: `SerializableSymbolicMathType` serializes constant values as compact JSON lists and symbolic values as `ExpressionGraph` objects whose `FloatVariable`s are deduplicated across the document and live process via `FloatVariableTracker`.

### Test-Only & Unreferenced Callables

- **Test-Only (11)**:
  - `CompiledFunction.call_with_kwargs`, `create_float_variables`, `FloatVariable.create_with_resolver` — convenience constructors/invokers exercised by unit tests (production loops bind NumPy arrays positionally via `FloatVariableData` or `VariableParameters`).
  - `SymbolicMathType.pretty_str`, `SymbolicMathType.equivalent` — debugging/assertion helpers.
  - `SymbolicMathType.jacobian_dot`, `SymbolicMathType.jacobian_ddot` — higher-order time-derivative Jacobian helpers tested directly (`total_derivative` and `jacobian` are used in production).
  - `Scalar.is_constant_unknown`, `Matrix.sum_row`, `Matrix.sum_column`, `if_less_eq_cases` — specialized utility predicates/aggregators covered by unit tests.
- **Unreferenced (15)**:
  - `SymbolicMathType.flatten` — flagged by static exact-call resolution, though invoked dynamically on `SymbolicMathType` instances inside `substitution_cache._variables_from_kwargs`.
  - `_Layout.is_empty_result` — unused helper on `_Layout` (`CompiledFunction.is_result_empty` checks `self._out.size == 0` directly).
  - `Scalar.is_not_true`, `Scalar.is_not_false`, `Scalar.is_unknown` — trinary predicate complements (`Scalar.is_true` is actively called by `trinary_if_cases`).
  - `Vector.zeros`, `Vector.ones`, `Vector.concatenate`, `Matrix.ones`, `Matrix.tri`, `Matrix.remove`, `Matrix.sum`, `diag`, `dot` — NumPy-parity constructors/aliases where callers currently use `Matrix.zeros`/`eye`/`vstack`/`hstack`, `@`, or module-level `concatenate`.
  - `solve_for` — standalone damped Newton-Raphson scalar root finder currently unused in production and tests.

## 4. Key Classes & Abstractions

| Class / Symbol | Module | Role & Key Details |
|---|---|---|
| `SymbolicMathType` | `symbolic_math.py` | Abstract `ca.SX` wrapper providing NumPy-like indexing, `to_np`/`to_list`, `safe_division`, `substitute`, `jacobian`/`total_derivative`, `compile`, `evaluate`, and `pinned_free_variables` lifetime pinning. |
| `SerializableSymbolicMathType` | `symbolic_math.py` | Mixin combining `SymbolicMathType` with `SubclassJSONSerializer` to serialize constants as raw lists and symbolic values via `ExpressionGraph`. |
| `Scalar` / `FloatVariable` | `symbolic_math.py` | `(1, 1)` symbolic scalar supporting arithmetic, `hessian`, binary/trinary logic; `FloatVariable` adds UUID identity, weak registries (`_registry`, `_registry_by_id`), and `.resolve` callbacks. |
| `Vector` / `Matrix` | `symbolic_math.py` | 1-D column `(n, 1)` and arbitrary 2-D symbolic arrays supporting `@`/`dot`, `norm`, `euclidean_distance`, `scale`, broadcasting arithmetic, NumPy-consistent zero-division handling, `trace`, `det`, `inverse`, `kron`, and block stacking. |
| `VariableGroup` / `VariableParameters` | `symbolic_math.py` | Ordered input-block specification mapping groups of `FloatVariable`s to CasADi function argument slots (`from_lists`, `to_casadi_parameters`). |
| `CompiledFunction` / `CompiledFunctionWithViews` | `symbolic_math.py` | Zero-allocation dense (`_DenseLayout`) or SciPy CSC sparse (`_SparseLayout`) CasADi evaluator using `ca.FunctionBuffer` memoryviews; `CompiledFunctionWithViews` batches multiple outputs into split NumPy views. |
| `ExpressionGraph` / `FloatVariableTracker` | `symbolic_math.py` | JSON codec for non-constant expressions (`ca.Function.serialize`/`deserialize`) and per-document/process `FloatVariable` UUID deduplication. |
| `CasadiLock` / `substitution_cache` | `symbolic_math.py` | Reentrant lock serializing CasADi's non-atomic C++ refcounting across threads; decorator memoizing parameterized symbolic template graphs. |
| `FloatVariableData` / `BoundArgument` | `float_variable_data.py` | Contiguous `np.float64` backing store for dynamic `FloatVariable`s with O(1) `set_value`/`get_value`, automatic `.resolve` wiring, and automatic re-binding of compiled function arguments on buffer growth. |
| `SymbolicMathError` / `FloatVariableDataError` | `exceptions.py` | Structured `DataclassException` hierarchies for dimension mismatches, free-variable errors, duplicate parameters, and registration conflicts. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **5 Python files** and **269 functions/methods** (243 active, 11 test-only, 15 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.symbolic_math` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.symbolic_math._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.symbolic_math.exceptions`](modules/krrood/symbolic_math/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py) | 18 | 24 | 24 | 0 | 0 | Defines the `SymbolicMathError` and `FloatVariableDataError` `DataclassException` hierarchies raised across `krrood-symbolic-ma... |
| [`krrood.symbolic_math.float_variable_data`](modules/krrood/symbolic_math/float_variable_data.md) | [`float_variable_data.py`](../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/float_variable_data.py) | 2 | 6 | 6 | 0 | 0 | Implements `FloatVariableData` and `BoundArgument` to pack dynamic `FloatVariable` values into a single contiguous `np.float64`... |
| [`krrood.symbolic_math.symbolic_math`](modules/krrood/symbolic_math/symbolic_math.md) | [`symbolic_math.py`](../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/symbolic_math.py) | 17 | 239 | 213 | 11 | 15 | Core symbolic computation layer built atop CasADi (`ca.SX`) providing NumPy-like symbolic `Scalar`, `FloatVariable`, `Vector`, ... |
<!-- END_MODULE_INDEX -->
