[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.concatenation`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py) (62 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Defines the `Concatenation` selectable operator (`EvaluatesChildrenInSequence`), merging result streams from multiple `Selectable` child expressions sequentially into a single unified domain stream. Used for multi-source variable ranges and meta-EQL traversals.

> **Module docstring:** Concatenation utilities for the Entity Query Language.

This module defines the Concatenation operator that merges values from multiple
selectable expressions.

## Contents

- **Classes:** [`Concatenation`](#class-concatenation) (3 methods)

## Classes

### Class `Concatenation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:L26-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py#L26-L62) | **Bases:** `EvaluatesChildrenInSequence`, `CanBehaveLikeAVariable[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 4 prod, 0 test

Concatenation of two or more variables.

Selects the value each child selected, rather than claiming a truth about it, so a
falsy value is concatenated like any other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_operation_children_` | `tuple[Selectable, ...]` | `field(default_factory=tuple)` | The children of the concatenate operation.  They must be selectables. |

#### `Concatenation.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:L41-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py#L41-L49) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates that every operand in `self._operation_children_` is a `Selectable` instance (raising `ValueError` otherwise), invokes `super().__post_init__()` to link all children in the expression DAG, and anchors `self._var_ = self` so the concatenated union stream can be selected or queried over.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `super().__post_init__`, `super`, `all`, `isinstance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.base_expressions.Selectable.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `Concatenation._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:L51-L55`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py#L51-L55) (5 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`):** Evaluate the symbolic expression and set the operands bindings in the result
according to the evaluation logic of this expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Delegates partially to `super()`.
- Key calls: `result.update`, `super()._evaluate__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.set_operations.EvaluatesChildrenInSequence._evaluate__, krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.set_operations.EvaluatesChildrenInSequence._evaluate__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `Concatenation._variables_`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:L58-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py#L58-L62) (5 LOC)

```python
@property
def _variables_(self) -> tuple[Selectable[T], ...]
```

**Explanation:** The variables to concatenate.

**Returns:** `tuple[Selectable[T], ...]` — Returns `self._operation_children_`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
