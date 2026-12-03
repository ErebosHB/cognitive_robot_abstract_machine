[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.comparator`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py) (137 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 1 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements the binary `Comparator` AST node handling equality, inequality, ordering, and membership (`operator.contains` / `not_contains`) over symbolic expressions. Includes operand-ordering optimization (`_optimize_operands_order_`) to evaluate definite subqueries safely and order-insensitive set coercion when comparing iterable collections with `==`/`!=`.

> **Module docstring:** Comparators for the Entity Query Language.

This module provides binary comparison operators that evaluate relationships between
symbolic expressions, including equality, ordering, and membership-style checks.

## Contents

- **Top-Level Functions:** [`not_contains`](#not_contains)
- **Classes:** [`Comparator`](#class-comparator) (6 methods)

## Top-Level Functions

### `not_contains`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L129-L137`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L129-L137) (9 LOC)

```python
def not_contains(container, item) -> bool
```

**Explanation:** The inverted contains operation.

**Parameters:**
- `container` — The container.
- `item` — The item to test if contained in the container.

**Returns:** `bool` — Returns `not operator.contains(container, item)`.

**Implementation Details:**
- Key calls: `operator.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:997 (<module>)`

## Classes

### Class `Comparator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L29-L126`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L29-L126) | **Bases:** `BinaryExpression`, `PerformsCartesianProduct` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 50 prod, 23 test

A symbolic equality check that can be used to compare symbolic variables using a
provided comparison operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `Selectable` | *(required)* |  |
| `right` | `Selectable` | *(required)* |  |
| `operation` | `Callable[[Any, Any], bool]` | *(required)* |  |
| `operation_name_map` | `ClassVar[dict[Any, str]]` | `{operator.eq: '==', operator.ne: '!=', operator.lt: '<', operator.le: '<=', operator.gt: '>', operator.ge: '>='}` |  |

#### `Comparator._product_operands_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L48-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L48-L49) (2 LOC)

```python
@property
def _product_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `(self.left, self.right)`.

**Returns:** `tuple[SymbolicExpression, ...]` — The operands of the cartesian product operation.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._product_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._product_operands_`

#### `Comparator._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L52-L55`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L52-L55) (4 LOC)

```python
@property
def _name_(self)
```

**Explanation:** Implementation defined in source.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 4, tests: 5)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:447 (comparator_operator)`, `krrood/krrood-planning/src/krrood/planning/exceptions.py:57 (ComparisonIsNotAnEquality.error_message)`
- Test references: `test/krrood_test/test_eql/test_explanation.py:335 (_get_satisfied_names)`, `test/krrood_test/test_eql/test_explanation.py:883 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:878 (test_query_graph_satisfaction_colors)`, `test/krrood_test/test_eql/test_explanation.py:918 (test_query_graph_faded_subtree_propagation)`, `test/krrood_test/test_eql/test_explanation.py:982 (test_explanation_condition_graph_and_visualize)`

#### `Comparator._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L57-L68`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L57-L68) (12 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Compares the left and right symbolic variables using the "operation".

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterable[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_operation_result`, `self._evaluate_product_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `Comparator.get_operation_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L70-L94`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L70-L94) (25 LOC)

```python
def get_operation_result(self, *, child_result: OperationResult) -> OperationResult
```

**Explanation:** Evaluates the binary comparison against `child_result` by extracting `left_value` and `right_value` via `_process_result_`. When `self.operation` is `operator.eq` or `operator.ne` and both values are iterables (`is_iterable`), it coerces both to sets (`make_set`) for order-insensitive collection comparison before applying `self.operation(left_value, right_value)`. Clones `child_result.bindings`, stores the boolean result under `self._id_`, and returns a new `OperationResult` linked via `previous_operation_result`.

**Contract (Docstring):** Evaluate the comparator operation and return the result.

**Parameters:**
- `child_result`: `OperationResult` — The current result that has the values for the first and second operands.

**Returns:** `OperationResult` — The result of the operation.

**Implementation Details:**
- Key calls: `OperationResult`, `copy`, `self.operation`, `is_iterable`, `make_set`, `self.left._process_result_`, `self.right._process_result_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:66 (Comparator._evaluate__)`

#### `Comparator._optimize_operands_order_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L96-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L96-L110) (15 LOC)

```python
def _optimize_operands_order_(self, *, sources: OperationResult | None) -> tuple[SymbolicExpression, SymbolicExpression]
```

**Explanation (Inherited from `krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._optimize_operands_order_`):** Should be overridden by derived classes if they can optimize the operands order.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `sources`: `OperationResult | None`

**Returns:** `tuple[SymbolicExpression, SymbolicExpression]`

**Implementation Details:**
- Key calls: `any`, `self._operand_contains_definite_query_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._optimize_operands_order_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._optimize_operands_order_`

#### `Comparator._operand_contains_definite_query_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:L113-L126`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py#L113-L126) (14 LOC)

```python
@staticmethod
def _operand_contains_definite_query_(*, operand: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `operand`: `SymbolicExpression` — A comparator operand.

**Returns:** `bool` — Whether the operand is, or contains, a definite (`the`) query, which yields a single result and is worth evaluating first.

**Implementation Details:**
- Key calls: `any`, `isinstance`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:99 (Comparator._optimize_operands_order_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:100 (Comparator._optimize_operands_order_)`
- Test references: `test/krrood_test/test_eql/test_comparator_operand_order.py:25 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_comparator_operand_order.py:26 (test_definite_query_operand_is_recognised)`, `test/krrood_test/test_eql/test_comparator_operand_order.py:27 (test_definite_query_operand_is_recognised)`
