[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.set_operations`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py) (129 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Provides core multi-arity evaluation mixins: `EvaluatesChildrenInSequence`, `Union` (disjunctive truth-valued union across branches), `PerformsCartesianProduct` (evaluating operands through `cartesian_product_while_passing_the_bindings_around` with optional operand ordering), and `MultiArityExpressionThatPerformsACartesianProduct`.

> **Module docstring:** Set operations and cartesian-product execution for the Entity Query Language.

This module includes multi-arity union and abstract helpers to evaluate expressions via
nested cartesian products.

## Contents

- **Classes:** [`EvaluatesChildrenInSequence`](#class-evaluateschildreninsequence) (2 methods), [`Union`](#class-union) (0 methods), [`PerformsCartesianProduct`](#class-performscartesianproduct) (3 methods), [`MultiArityExpressionThatPerformsACartesianProduct`](#class-multiarityexpressionthatperformsacartesianproduct) (1 methods)

## Classes

### Class `EvaluatesChildrenInSequence`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L29-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L29-L62) | **Bases:** `MultiArityExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 0 test

An expression that yields the results of each of its children in turn.

A result it yields is its own, and a result's truth is read from the binding of the
expression that produced it, so each child result's truth is recorded under this
expression's identifier before the result is passed on. A subclass that selects a
value overwrites that binding with the value.

#### `EvaluatesChildrenInSequence._evaluate__`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L39-L53`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L39-L53) (15 LOC)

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
- Key calls: `self._build_operation_result_with_truth_`, `itertools.chain`, `var._evaluate_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Overridden by: `krrood.entity_query_language.operators.concatenation.Concatenation._evaluate__`, `krrood.entity_query_language.rules.conclusion_selector.Next._evaluate__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/concatenation.py:54 (Concatenation._evaluate__)`

#### `EvaluatesChildrenInSequence.add_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L55-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L55-L62) (8 LOC)

```python
def add_child(self, *, child: SymbolicExpression) -> None
```

**Explanation:** Appends a new `SymbolicExpression` `child` to `self._operation_children_` (constructing a new tuple) and links `child._parent_ = self`. Used to extend sequential multi-child operators incrementally.

**Contract (Docstring):** Adds a child operand to this expression.

**Parameters:**
- `child`: `SymbolicExpression` — The child operand to add.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._operation_children_`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:554 (Next._create_between_two_expressions)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/pybullet_collision_detector.py:266 (create_compound_shape)`
- Test references: `test/robokudo_test/test_yolo/_black_wall_scene.py:82 (BlackWallScene.place_in_pipeline)`

### Class `Union`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L66-L73`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L66-L73) | **Bases:** `TruthValuedExpression`, `EvaluatesChildrenInSequence` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 2 test

A symbolic union operation that can be used to evaluate multiple symbolic
expressions in a sequence.

Keeps the truth its base records, so its binding is always the truth of the child
result it yields and never a value a caller selects.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PerformsCartesianProduct`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L77-L115`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L77-L115) | **Bases:** `SymbolicExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 5 prod, 0 test

A symbolic operation that evaluates its children in nested sequence, passing
bindings from one to the next such that each binding has a value from each child
expression.

It represents a cartesian product of all child expressions.

#### `PerformsCartesianProduct._product_operands_`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L88-L92`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L88-L92) (5 LOC)

```python
@property
@abstractmethod
def _product_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `tuple[SymbolicExpression, ...]` — The operands of the cartesian product operation.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.arithmetic.ArithmeticOperation._product_operands_`, `krrood.entity_query_language.operators.comparator.Comparator._product_operands_`, `krrood.entity_query_language.operators.set_operations.MultiArityExpressionThatPerformsACartesianProduct._product_operands_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:115 (PerformsCartesianProduct._optimize_operands_order_)`

#### `PerformsCartesianProduct._evaluate_product_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L94-L107`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L94-L107) (14 LOC)

```python
def _evaluate_product_(self, *, sources: OperationResult | None) -> Iterator[OperationResult]
```

**Explanation:** Evaluate the symbolic expressions by generating combinations of values from
their evaluation generators.

**Parameters:**
- `sources`: `OperationResult | None` — The current OperationResult carrying bindings, or None.

**Returns:** `Iterator[OperationResult]` — An Iterable of Bindings for each combination of values.

**Implementation Details:**
- Key calls: `cartesian_product_while_passing_the_bindings_around`, `self._optimize_operands_order_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/variable.py:518 (InstantiatedVariable._instantiate_using_child_variables_and_yield_results_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/arithmetic.py:76 (ArithmeticOperation._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/comparator.py:67 (Comparator._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:178 (GroupedBy.get_groups_and_group_key_count)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:769 (Query._produce_results_)`
- Test references: `test/krrood_test/test_eql/test_subquery_scoping_characterization.py:80 (test_constant_subquery_is_computed_once_per_evaluation)`

#### `PerformsCartesianProduct._optimize_operands_order_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L109-L115`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L109-L115) (7 LOC)

```python
def _optimize_operands_order_(self, *, sources: OperationResult | None) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Should be overridden by derived classes if they can optimize the operands order.

**Parameters:**
- `sources`: `OperationResult | None`

**Returns:** `tuple[SymbolicExpression, ...]` — Returns `self._product_operands_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.comparator.Comparator._optimize_operands_order_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:104 (PerformsCartesianProduct._evaluate_product_)`

### Class `MultiArityExpressionThatPerformsACartesianProduct`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L119-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L119-L129) | **Bases:** `MultiArityExpression`, `PerformsCartesianProduct`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 9 prod, 0 test

An abstract superclass of expressions that have multiple operands and performs a
cartesian product on them.

#### `MultiArityExpressionThatPerformsACartesianProduct._product_operands_`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py:L128-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/set_operations.py#L128-L129) (2 LOC)

```python
@property
def _product_operands_(self) -> tuple[SymbolicExpression, ...]
```

**Explanation:** Read-only property returning `self._operation_children_`.

**Returns:** `tuple[SymbolicExpression, ...]` — The operands of the cartesian product operation.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._product_operands_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.set_operations.PerformsCartesianProduct._product_operands_`
