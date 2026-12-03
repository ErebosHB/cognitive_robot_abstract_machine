[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.arithmetic`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py) (140 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines value-producing symbolic arithmetic AST nodes (`ArithmeticOperation` for binary ops and `UnaryArithmeticOperation` for unary negation) that behave as `CanBehaveLikeAVariable` selectables. Evaluates operand cartesian products lazily and delegates scalar math execution to `MathOperator` specifications.

> **Module docstring:** Arithmetic operators for the Entity Query Language.

These nodes let a query contain arithmetic such as `revenue - expenses` or `amount * 12`. Unlike
`krrood.entity_query_language.operators.comparator.Comparator`, which yields a boolean, an
arithmetic node yields a *value* and is itself a
`krrood.entity_query_language.core.mapped_variable.CanBehaveLikeAVariable`, so its result can be
compared, aggregated, or used as an operand of further arithmetic.

Each node carries a `krrood.entity_query_language.operators.math_operations.MathOperator`, which
owns the Python callable that computes the operation over the resolved operand values.

## Contents

- **Classes:** [`ArithmeticOperation`](#class-arithmeticoperation) (5 methods), [`UnaryArithmeticOperation`](#class-unaryarithmeticoperation) (4 methods)

## Classes

### Class `ArithmeticOperation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L36-L94`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L36-L94) | **Bases:** `BinaryExpression`, `PerformsCartesianProduct`, `CanBehaveLikeAVariable[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 20 prod, 2 test

A symbolic binary arithmetic operation (for example `revenue - expenses`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `Selectable` | *(required)* | The left operand. |
| `right` | `Selectable` | *(required)* | The right operand. |
| `math_operator` | `MathOperator` | *(required)* | The operator applied to the operands. |

#### `ArithmeticOperation.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L58-L60`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L58-L60) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Post-initialization hook for binary `ArithmeticOperation` expressions that runs `super().__post_init__()` to normalize and wire `left`/`right` operands and sets `self._var_ = self` so arithmetic results can be selected, compared, or chained further.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.base_expressions.Selectable.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `ArithmeticOperation._product_operands_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L63-L64`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L63-L64) (2 LOC)

```python
@property
def _product_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(self.left, self.right)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The operands of the cartesian product operation.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._product_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._product_operands_`

#### `ArithmeticOperation._name_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L67-L68`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L67-L68) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `f'({self.left._name_} {self.math_operator.symbol} {self.right._name_})'`.

**Returns:** `str` — The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_, krrood.entity_query_language.core.base_expressions.Selectable._name_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`

#### `ArithmeticOperation._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L70-L77`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L70-L77) (8 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Apply the operator to every combination of the operands' values.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._operation_result_`, `self._evaluate_product_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `ArithmeticOperation._operation_result_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L79-L94`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L79-L94) (16 LOC)

```python
def _operation_result_(self, *, child_result: OperationResult) -> OperationResult
```

**Explanation:** Compute the operation for one product result and bind its value.

**Parameters:**
- `child_result`: `OperationResult` — The result carrying the values of both operands.

**Returns:** `OperationResult` — The result with this operation's value bound under its own id.

**Implementation Details:**
- Key calls: `self._build_operation_result_`, `self.math_operator.function`, `self.left._process_result_`, `self.right._process_result_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:75 (ArithmeticOperation._evaluate__)`

### Class `UnaryArithmeticOperation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L98-L140`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L98-L140) | **Bases:** `UnaryExpression`, `CanBehaveLikeAVariable[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 0 test

A symbolic unary arithmetic operation (for example negation, `-amount`).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_child_` | `CanBehaveLikeAVariable[T]` | *(required)* | The operand the operator is applied to. |
| `math_operator` | `MathOperator` | *(required)* | The operator applied to the operand. |

#### `UnaryArithmeticOperation.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L113-L115`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L113-L115) (3 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes a unary arithmetic AST node (such as negation) by anchoring `self._var_ = self` and invoking `super().__post_init__()` to normalize `self._child_` into a `SymbolicExpression` and attach parent-child DAG edges.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.base_expressions.Selectable.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `UnaryArithmeticOperation._name_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L118-L119`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L118-L119) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `f'({self.math_operator.symbol}{self._child_._name_})'`.

**Returns:** `str` — The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.UnaryExpression._name_, krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_, krrood.entity_query_language.core.base_expressions.Selectable._name_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`, `krrood.entity_query_language.core.base_expressions.Selectable._name_`

#### `UnaryArithmeticOperation._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L121-L132`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L121-L132) (12 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Apply the operator to every value produced by the child expression.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._build_operation_result_`, `self._operation_value_`, `self._child_._evaluate_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `UnaryArithmeticOperation._operation_value_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:L134-L140`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py#L134-L140) (7 LOC)

```python
def _operation_value_(self, *, child_result: OperationResult) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_result`: `OperationResult` — The result carrying the child's value.

**Returns:** `Any` — The operator applied to the child's value.

**Implementation Details:**
- Key calls: `self.math_operator.function`, `self._child_._process_result_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:128 (UnaryArithmeticOperation._evaluate__)`
