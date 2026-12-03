[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.core_logical_operators`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py) (206 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 5 classes, 2 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines core boolean AST connectives (`LogicalOperator`, `LogicalBinaryOperator`, `Not`, `AND`, `OR`) together with left-associative folding (`chained_logic`) and associative tree flattening (`flatten_operands`). Implements short-circuit evaluation and negation-as-failure semantics while propagating `OperationResult` bindings.

> **Module docstring:** This module defines the core logical operators for the Entity Query Language.

It contains implementations of basic logical operations like AND, OR, and NOT.

## Contents

- **Top-Level Functions:** [`chained_logic`](#chained_logic), [`flatten_operands`](#flatten_operands)
- **Classes:** [`LogicalOperator`](#class-logicaloperator) (1 methods), [`Not`](#class-not) (1 methods), [`LogicalBinaryOperator`](#class-logicalbinaryoperator) (1 methods), [`AND`](#class-and) (1 methods), [`OR`](#class-or) (1 methods)

## Top-Level Functions

### `chained_logic`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L167-L184`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L167-L184) (18 LOC)

```python
def chained_logic(operator: type[LogicalBinaryOperator], *conditions: ConditionType) -> SymbolicExpression
```

**Explanation:** A chain of logic operation over multiple conditions, e.g. cond1 | cond2 | cond3.

**Parameters:**
- `operator`: `type[LogicalBinaryOperator]` — The symbolic operator to apply between the conditions.
- `*conditions`: `ConditionType` — The conditions to be chained.

**Returns:** `SymbolicExpression` — Returns `prev_operation`.

**Implementation Details:**
- Key calls: `isinstance`, `Literal`, `operator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:273 (and_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:285 (or_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:163 (FilterBuilder.conditions_expression)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:373 (Match._quantifier_operands_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:117 (ConclusionSelector.insert_at)`

### `flatten_operands`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L187-L206`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L187-L206) (20 LOC)

```python
def flatten_operands(expr: SymbolicExpression, operator_type: type[BinaryExpression]) -> list
```

**Explanation:** Recursively flatten a homogeneous binary chain into a flat operand list.

`flatten_operands(AND(left=AND(left=a, right=b), right=c), AND)` yields ``[a, b,
c]``.  A node that is not an instance of *operator_type* is returned as a single-
element list.

**Parameters:**
- `expr`: `SymbolicExpression` — Root of the expression tree to flatten.
- `operator_type`: `type[BinaryExpression]` — The binary operator class whose chains to flatten (e.g. `AND`, `OR`).

**Returns:** `list` — Flat list of operand expressions.

**Implementation Details:**
- Recursive implementation.
- Key calls: `flatten_operands`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:143 (AndRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:433 (OrRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:721 (_causal_effect_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:369 (InferencePlanner._outer_conditions)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:460 (InferencePlanner._extract_root_info)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:366 (QueryPlanner._subject_restriction)` (+1 more)

## Classes

### Class `LogicalOperator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L31-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L31-L42) | **Bases:** `TruthValuedExpression`, `TruthValueOperator`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 13 prod, 2 test

A symbolic operation that can be used to combine multiple symbolic expressions using
logical constraints on their truth values.

Examples are conjunction (AND), disjunction (OR), negation (NOT), and conditional
quantification (ForALL, Exists).

#### `LogicalOperator._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L41-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L41-L42) (2 LOC)

```python
@property
def _name_(self)
```

**Explanation:** Read-only property returning `self.__class__.__name__`.

**Returns:** The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`

### Class `Not`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L46-L71`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L46-L71) | **Bases:** `LogicalOperator`, `UnaryExpression` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 33 prod, 22 test

The logical negation of a symbolic expression.

Its truth value is the opposite of its child's truth value. This is used when you
want bindings that satisfy the negated condition (i.e., that doesn't satisfy the
original condition).

#### `Not._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L55-L71`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L55-L71) (17 LOC)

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
- Key calls: `self._evaluate_child_as_condition_`, `self._build_operation_result_with_truth_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

### Class `LogicalBinaryOperator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L75-L95`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L75-L95) | **Bases:** `LogicalOperator`, `BinaryExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 9 prod, 0 test

Abstract base class for logical operators that take two operands (i.e. have two
children) only.

#### `LogicalBinaryOperator.evaluate_right`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L81-L95`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L81-L95) (15 LOC)

```python
def evaluate_right(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluate the right operand.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult to use during evaluation.

**Returns:** `Iterable[OperationResult]` — The new bindings after evaluating the right operand.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._evaluate_child_as_condition_`, `self._build_operation_result_with_truth_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.rules.conclusion_selector.Refinement.evaluate_right`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:120 (AND._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:155 (OR._evaluate__)`

### Class `AND`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L99-L125`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L99-L125) | **Bases:** `LogicalBinaryOperator` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 35 prod, 15 test

A symbolic AND operation that can be used to combine multiple symbolic expressions.

#### `AND._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L104-L125`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L104-L125) (22 LOC)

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
- Key calls: `self._build_operation_result_with_truth_`, `self._evaluate_child_as_condition_`, `self.evaluate_right`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

### Class `OR`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L129-L164`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L129-L164) | **Bases:** `LogicalBinaryOperator` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 21 prod, 6 test

A logical OR operator that evaluates the right operand only when the left operand is
False.

It is like an 'ElseIf`.

#### `OR._evaluate__`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py:L137-L164`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/core_logical_operators.py#L137-L164) (28 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluates logical disjunction (`left OR right`) with short-circuit semantics over `sources`. It streams `left_value` from `self._evaluate_child_as_condition_(child=self.left, sources=sources)`: if `left_value.is_false`, it delegates to `self.evaluate_right(sources=left_value)`; otherwise it immediately yields a `True` `OperationResult` preserving `left_value.bindings`. If the left branch yields no results at all (empty domain), it applies negation-as-failure and yields a single `False` result carrying `sources.bindings`.

**Contract (Docstring):** Evaluate the left operand, if it is False, then evaluate the right operand.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult to use for evaluation.

**Returns:** `Iterable[OperationResult]` — The new bindings after evaluating the left operand (and possibly right operand).

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._build_operation_result_with_truth_`, `self._evaluate_child_as_condition_`, `self.evaluate_right`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Overridden by: `krrood.entity_query_language.rules.conclusion_selector.Alternative._evaluate__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:431 (Alternative._evaluate_for_every_failing_binding_)`
