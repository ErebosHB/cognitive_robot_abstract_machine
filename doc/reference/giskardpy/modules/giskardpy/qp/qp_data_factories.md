[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.qp.qp_data_factories`

- **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py) (349 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements the generic `QPDataFactory[T]` registry and concrete CasADi compilation/evaluation backends (`QPDataExplicitFactory`, `QPDataTwoSidedInequalityFactory`) that lower `QPDataSymbolic` into numeric `QPData` objects each control cycle. Each factory compiles sparse CSC constraint matrices via `Matrix.compile(..., sparse=True)` and packs all cost and bound vectors into a single `CompiledFunctionWithViews` over `(world_state_symbols, life_cycle_symbols, float_variables)` for low-overhead per-tick evaluation.

## Contents

- **Classes:** [`QPDataFactory`](#class-qpdatafactory) (5 methods), [`QPDataExplicitFactory`](#class-qpdataexplicitfactory) (2 methods), [`QPDataTwoSidedInequalityFactory`](#class-qpdatatwosidedinequalityfactory) (2 methods)

## Classes

### Class `QPDataFactory`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L34-L102`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L34-L102) | **Bases:** `Generic[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

A factory that creates a specific QPData format objects from QPDataSymbolic objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `qp_data` | `QPDataSymbolic` | *(required)* | Symbolic representation of the QP problem. |

#### `QPDataFactory.qp_data_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L45-L49`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L45-L49) (5 LOC)

```python
@classmethod
def qp_data_type(cls) -> type[T]
```

**Explanation:** The `QPData` subtype this factory produces.

**Returns:** `type[T]` — Returns `get_args(cls.__orig_bases__[0])[0]`.

**Implementation Details:**
- Key calls: `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/qp/qp_data_factories.py:59 (QPDataFactory.get_factory_from_qp_data_type)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:592 (test_qp_data_type_is_a_classmethod)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:631 (test_constraint_collection_groups_constraints_by_enforcement_strategy)`

#### `QPDataFactory.get_factory_from_qp_data_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L52-L61`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L52-L61) (10 LOC)

```python
@classmethod
def get_factory_from_qp_data_type(cls, *, qp_data_type: type[QPData]) -> type[QPDataFactory]
```

**Explanation:** Returns the factory that handles conversion for the given QPData type.

**Parameters:**
- `qp_data_type`: `type[QPData]`

**Returns:** `type[QPDataFactory]` — Returns `subclass`.

**Implementation Details:**
- Key calls: `NoFactoryForQPDataTypeError`, `cls.__subclasses__`, `subclass.qp_data_type`
- Raises: `NoFactoryForQPDataTypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:103 (QPController.__post_init__)`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:587 (test_get_factory_for_unregistered_type_raises)`

#### `QPDataFactory.compile`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L64-L80`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L64-L80) (17 LOC)

```python
@abstractmethod
def compile(self, *, world_state_symbols: list[FloatVariable], life_cycle_symbols: list[FloatVariable], float_variables: list[FloatVariable])
```

**Explanation:** Transforms the symbolic representation of the QP problem into functions that
compute the parts of QPData.

**Parameters:**
- `world_state_symbols`: `list[FloatVariable]` — list of variables representing the world state.
- `life_cycle_symbols`: `list[FloatVariable]` — list of variables representing the life cycle states of a motion statechart.
- `float_variables`: `list[FloatVariable]` — list of variables representing the additional float variables not covered by the world state and life cycle states.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.qp_data_factories.QPDataExplicitFactory.compile`, `giskardpy.qp.qp_data_factories.QPDataTwoSidedInequalityFactory.compile`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:107 (QPController.__post_init__)`

#### `QPDataFactory.evaluate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L83-L99`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L83-L99) (17 LOC)

```python
@abstractmethod
def evaluate(self, *, world_state: np.ndarray, life_cycle_state: np.ndarray, float_variables: np.ndarray) -> QPData
```

**Explanation:** Evaluates the QP problem represented by this factory using the given world
state, life cycle state, and float variables.

> **Note:** it is assumed that the input data corresponds to the input giving to `compile`.

**Parameters:**
- `world_state`: `np.ndarray` — Current state of the world.
- `life_cycle_state`: `np.ndarray` — Current state of the motion statechart.
- `float_variables`: `np.ndarray` — Additional float variables not covered by the world state and life cycle states.

**Returns:** `QPData` — Explicit representation of the QP problem with numerical values.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `giskardpy.qp.qp_data_factories.QPDataExplicitFactory.evaluate`, `giskardpy.qp.qp_data_factories.QPDataTwoSidedInequalityFactory.evaluate`
- Intra-package callers: `giskardpy/src/giskardpy/qp/qp_controller.py:161 (QPController.compute_command)`

#### `QPDataFactory.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L101-L102`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L101-L102) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Returns `hash(id(self))` to provide identity-based hashing for `QPDataFactory` instances holding unhashable symbolic and compiled CasADi objects.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `QPDataExplicitFactory`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L106-L217`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L106-L217) | **Bases:** `QPDataFactory[QPDataExplicit]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

A factory that creates QPDataExplicit objects from QPDataSymbolic objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `equality_matrix_compiled` | `CompiledFunction` | `field(init=False)` | Compiled casadi function computing the equality constraint matrix. |
| `inequality_matrix_compiled` | `CompiledFunction` | `field(init=False)` | Compiled casadi function computing the inequality constraint matrix. |
| `combined_vector_f` | `CompiledFunctionWithViews` | `field(init=False)` | Compiled casadi function computing all vector elements of the QP problem. |

#### `QPDataExplicitFactory.compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L126-L179`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L126-L179) (54 LOC)

```python
def compile(self, *, world_state_symbols: list[FloatVariable], life_cycle_symbols: list[FloatVariable], float_variables: list[FloatVariable])
```

**Explanation:** Lowers `self.qp_data` (`QPDataSymbolic`) into compiled CasADi evaluators targeting `QPDataExplicit`. Horizontally pads the equality and inequality matrices with zero blocks across the opposing slack columns, compiles both matrices with `sparse=True`, and bundles all seven vector outputs (quadratic/linear weights, box bounds, equality bounds, and inequality lower/upper bounds) into a single `CompiledFunctionWithViews` parameterized by `(world_state_symbols, life_cycle_symbols, float_variables)`.

**Inherited Contract (`giskardpy.qp.qp_data_factories.QPDataFactory.compile`):** Transforms the symbolic representation of the QP problem into functions that
compute the parts of QPData.

**Parameters:**
- `world_state_symbols`: `list[FloatVariable]` — list of variables representing the world state.
- `life_cycle_symbols`: `list[FloatVariable]` — list of variables representing the life cycle states of a motion statechart.
- `float_variables`: `list[FloatVariable]` — list of variables representing the additional float variables not covered by the world state and life cycle states.

**Implementation Details:**
- Mutates state: `self.combined_vector_f`, `self.equality_matrix_compiled`, `self.inequality_matrix_compiled`
- Key calls: `CompiledFunctionWithViews`, `VariableParameters.from_lists`, `neq_matrix.compile`, `eq_matrix.compile`, `hstack`, `Matrix.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.qp_data_factories.QPDataFactory.compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.qp_data_factories.QPDataFactory.compile`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:508 (test_qp_data_symbolic)`

#### `QPDataExplicitFactory.evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L181-L217`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L181-L217) (37 LOC)

```python
def evaluate(self, *, world_state: np.ndarray, life_cycle_state: np.ndarray, float_variables: np.ndarray) -> QPDataExplicit
```

**Explanation:** Executes the compiled sparse matrix functions (`equality_matrix_compiled`, `inequality_matrix_compiled`) and `combined_vector_f` against the live `(world_state, life_cycle_state, float_variables)` NumPy arrays. Wraps the resulting CSC sparse matrices, bound/weight views, and slack variable counts into a fresh `QPDataExplicit` ready for filtering and solving.

**Inherited Contract (`giskardpy.qp.qp_data_factories.QPDataFactory.evaluate`):** Evaluates the QP problem represented by this factory using the given world
state, life cycle state, and float variables.

> **Note:** it is assumed that the input data corresponds to the input giving to `compile`.

**Parameters:**
- `world_state`: `np.ndarray` — Current state of the world.
- `life_cycle_state`: `np.ndarray` — Current state of the motion statechart.
- `float_variables`: `np.ndarray` — Additional float variables not covered by the world state and life cycle states.

**Returns:** `QPDataExplicit` — Explicit representation of the QP problem with numerical values.

**Implementation Details:**
- Key calls: `QPDataExplicit`, `self.combined_vector_f`, `self.inequality_matrix_compiled`, `self.equality_matrix_compiled`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.qp_data_factories.QPDataFactory.evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.qp_data_factories.QPDataFactory.evaluate`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:513 (test_qp_data_symbolic)`

### Class `QPDataTwoSidedInequalityFactory`

**Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L221-L349`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L221-L349) | **Bases:** `QPDataFactory[QPDataTwoSidedInequality]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 3 test

Builds a `QPDataTwoSidedInequality` by combining the equality and inequality
blocks into a single two-sided constraint matrix.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inequality_matrix_compiled` | `CompiledFunction` | `field(init=False)` | The compiled combined constraint matrix over all free variables. |
| `combined_vector_f` | `CompiledFunctionWithViews` | `field(init=False)` | The compiled weights and bounds, with views for the lower and upper bound vectors. |

#### `QPDataTwoSidedInequalityFactory.compile`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L237-L314`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L237-L314) (78 LOC)

```python
def compile(self, *, world_state_symbols: list[FloatVariable], life_cycle_symbols: list[FloatVariable], float_variables: list[FloatVariable])
```

**Explanation:** Compiles `self.qp_data` (`QPDataSymbolic`) into a single unified two-sided constraint matrix and combined bound-view function for solvers consuming `QPDataTwoSidedInequality`. Pads and vertically stacks equality and inequality blocks (handling the zero-inequality fast path), compiles the combined matrix sparsely, and configures `CompiledFunctionWithViews` with `additional_views` slicing contiguous `(box_lb, eq_b, ineq_lb)` and `(box_ub, eq_b, ineq_ub)` ranges without runtime concatenation.

**Inherited Contract (`giskardpy.qp.qp_data_factories.QPDataFactory.compile`):** Transforms the symbolic representation of the QP problem into functions that
compute the parts of QPData.

**Parameters:**
- `world_state_symbols`: `list[FloatVariable]` — list of variables representing the world state.
- `life_cycle_symbols`: `list[FloatVariable]` — list of variables representing the life cycle states of a motion statechart.
- `float_variables`: `list[FloatVariable]` — list of variables representing the additional float variables not covered by the world state and life cycle states.

**Implementation Details:**
- Mutates state: `self.combined_vector_f`, `self.inequality_matrix_compiled`
- Key calls: `constraint_matrix.compile`, `VariableParameters.from_lists`, `CompiledFunctionWithViews`, `slice`, `len`, `hstack`, `Matrix.zeros`, `vstack`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.qp_data_factories.QPDataFactory.compile) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `giskardpy.qp.qp_data_factories.QPDataFactory.compile`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:562 (test_two_sided_factory_evaluate_returns_fresh_object)`

#### `QPDataTwoSidedInequalityFactory.evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/qp/qp_data_factories.py:L316-L349`](../../../../../../giskardpy/src/giskardpy/qp/qp_data_factories.py#L316-L349) (34 LOC)

```python
def evaluate(self, *, world_state: np.ndarray, life_cycle_state: np.ndarray, float_variables: np.ndarray) -> QPDataTwoSidedInequality
```

**Explanation:** Evaluates `inequality_matrix_compiled` and `combined_vector_f` using the live `(world_state, life_cycle_state, float_variables)` arrays and unpacks the pre-sliced contiguous lower/upper combined bound views. Returns a `QPDataTwoSidedInequality` populated with zero-copy vector views and slack counts.

**Inherited Contract (`giskardpy.qp.qp_data_factories.QPDataFactory.evaluate`):** Evaluates the QP problem represented by this factory using the given world
state, life cycle state, and float variables.

> **Note:** it is assumed that the input data corresponds to the input giving to `compile`.

**Parameters:**
- `world_state`: `np.ndarray` — Current state of the world.
- `life_cycle_state`: `np.ndarray` — Current state of the motion statechart.
- `float_variables`: `np.ndarray` — Additional float variables not covered by the world state and life cycle states.

**Returns:** `QPDataTwoSidedInequality` — Explicit representation of the QP problem with numerical values.

**Implementation Details:**
- Key calls: `QPDataTwoSidedInequality`, `self.combined_vector_f`, `self.inequality_matrix_compiled`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.qp.qp_data_factories.QPDataFactory.evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `giskardpy.qp.qp_data_factories.QPDataFactory.evaluate`
- Test references: `test/giskardpy_test/test_qp/test_qp_adapter.py:567 (test_two_sided_factory_evaluate_returns_fresh_object)`, `test/giskardpy_test/test_qp/test_qp_adapter.py:572 (test_two_sided_factory_evaluate_returns_fresh_object)`
