[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.logical_quantifiers`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py) (414 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 20 total functions/methods (20 active, 0 test-only, 0 unreferenced)

## Overview

Implements first-order logical quantifiers (`QuantifiedConditional`, `ForAll`, `Exists`) along with `ExpressionOccurrence` scope analysis to identify outer-visible free variables in enclosing queries. `ForAll` intersects surviving non-universal bindings across every universal domain value (holding vacuously on empty domains), while `Exists` short-circuits on the first witness without leaking the witness binding outward.

> **Module docstring:** Logical quantifiers for the Entity Query Language.

This module provides quantified conditionals such as universal (ForAll) and existential
(Exists) operators that evaluate conditions over the values of a variable.

## Contents

- **Classes:** [`ExpressionOccurrence`](#class-expressionoccurrence) (4 methods), [`QuantifiedConditional`](#class-quantifiedconditional) (9 methods), [`ForAll`](#class-forall) (5 methods), [`Exists`](#class-exists) (2 methods)

## Classes

### Class `ExpressionOccurrence`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L38-L113`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L38-L113) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

One place an expression occurs in the enclosing query of a quantifier, as that query
is walked to find the quantifier's outer-visible variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The expression that occurs. |
| `is_inside_quantifier` | `bool` | *(required)* | Whether the occurrence is inside the quantifier whose outer-visible variables are being found. |
| `variables_of_enclosing_quantifiers` | `tuple[SymbolicExpression, ...]` | `()` | The variables of the other quantifiers this occurrence is nested in. |

#### `ExpressionOccurrence.key`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L61-L71`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L61-L71) (11 LOC)

```python
@property
def key(self) -> tuple[uuid.UUID, bool, tuple[uuid.UUID, ...]]
```

**Explanation:** What tells this occurrence apart from the other occurrences of its expression.

**Returns:** `tuple[uuid.UUID, bool, tuple[uuid.UUID, ...]]` — Returns `(self.expression._id_, self.is_inside_quantifier, tuple((variable._id_ for variable in self.variables_of_enclosing_quantifiers)))`.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:240 (QuantifiedConditional._occurrences_in_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:238 (QuantifiedConditional._occurrences_in_)`

#### `ExpressionOccurrence.depends_on_an_enclosing_quantifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L73-L81`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L73-L81) (9 LOC)

```python
def depends_on_an_enclosing_quantifier(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the expression contains the variable of another quantifier it is nested in, which binds that variable itself.

**Implementation Details:**
- Key calls: `any`, `self.expression._contains_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:216 (QuantifiedConditional._compute_outer_visible_variables_)`

#### `ExpressionOccurrence.occurrence_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L83-L99`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L83-L99) (17 LOC)

```python
def occurrence_of(self, *, expression: SymbolicExpression, is_inside_quantifier: bool) -> ExpressionOccurrence
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — An expression nested directly in this occurrence.
- `is_inside_quantifier`: `bool` — Whether it is inside the quantifier being looked at.

**Returns:** `ExpressionOccurrence` — The occurrence of *expression* there.

**Implementation Details:**
- Key calls: `ExpressionOccurrence`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:109 (ExpressionOccurrence.child_occurrences)`

#### `ExpressionOccurrence.child_occurrences`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L101-L113`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L101-L113) (13 LOC)

```python
def child_occurrences(self) -> list[ExpressionOccurrence]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ExpressionOccurrence]` — The occurrences of the children of the expression, in order. A nested query is a scope of its own, so it has none.

**Implementation Details:**
- Key calls: `self.occurrence_of`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:252 (QuantifiedConditional._occurrences_in_)`

### Class `QuantifiedConditional`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L120-L273`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L120-L273) | **Bases:** `LogicalBinaryOperator`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 14 prod, 0 test

This is the super class of the universal, and existential conditional operators.

It is a binary logical operator that has a quantified variable and a condition on
the values of that variable.

A variable of the quantifier that also occurs elsewhere in the enclosing query,
whether selected or used by another condition, is outer-visible: the quantifier is
evaluated once per binding of the outer-visible variables. A variable that occurs
only inside the quantifier, including inside the quantified variable's own domain
expression, is local to it and is quantified together with the quantified variable.

#### `QuantifiedConditional.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L134-L144`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L134-L144) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Read the quantified operand as the variable and condition it quantifies with
(see :meth:`~krrood.entity_query_language.core.base_expressions.Operand._quantif
ier_operands_`).

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__post_init__`, `super`, `isinstance`, `self.left._quantifier_operands_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__, krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__`

#### `QuantifiedConditional.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L147-L148`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L147-L148) (2 LOC)

```python
@property
def variable(self)
```

**Explanation:** Semantic alias property returning `self.left`, the quantified variable expression whose domain is bound by a `ForAll` or `Exists` quantifier.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 11, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:248 (QuantifiedConditional._occurrences_in_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:302 (ForAll._evaluate_for_outer_binding_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:365 (ForAll._invert_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:387 (Exists._evaluate_for_outer_binding_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:383 (Exists._evaluate_for_outer_binding_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:635 (ForAllRule.build)` (+2 more)

#### `QuantifiedConditional.condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L151-L152`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L151-L152) (2 LOC)

```python
@property
def condition(self)
```

**Explanation:** Semantic alias property returning `self.right`, the symbolic condition evaluated under bindings of the quantified variable.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:248 (QuantifiedConditional._occurrences_in_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:290 (ForAll.condition_unique_variable_ids)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:345 (ForAll.get_all_candidate_solutions)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:359 (ForAll.evaluate_condition)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:365 (ForAll._invert_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:412 (Exists._condition_holds_for_)` (+3 more)

#### `QuantifiedConditional._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L154-L172`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L154-L172) (19 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluate the quantifier once per binding of its outer-visible variables.

**Parameters:**
- `sources`: `OperationResult` — The current bindings.

**Returns:** `Iterable[OperationResult]` — The results of the quantifier for every outer binding.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `cartesian_product_while_passing_the_bindings_around`, `self._evaluate_for_outer_binding_`, `self._outer_visible_variables_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `QuantifiedConditional._evaluate_for_outer_binding_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L175-L183`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L175-L183) (9 LOC)

```python
@abstractmethod
def _evaluate_for_outer_binding_(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluate the quantifier under one binding of its outer-visible variables.

**Parameters:**
- `sources`: `OperationResult` — The bindings, with every outer-visible variable bound.

**Returns:** `Iterable[OperationResult]` — The results of the quantifier under these bindings.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.logical_quantifiers.ForAll._evaluate_for_outer_binding_`, `krrood.entity_query_language.operators.logical_quantifiers.Exists._evaluate_for_outer_binding_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:167 (QuantifiedConditional._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:172 (QuantifiedConditional._evaluate__)`

#### `QuantifiedConditional._outer_visible_variables_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L185-L200`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L185-L200) (16 LOC)

```python
def _outer_visible_variables_(self) -> tuple[Selectable, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[Selectable, ...]` — The outer-visible variables of this quantifier in the query being evaluated. The quantified variable is one of them when it also occurs elsewhere.

**Implementation Details:**
- Key calls: `tuple`, `reference`, `weakref.ref`, `self._compute_outer_visible_variables_`, `get_evaluation_context`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:165 (QuantifiedConditional._evaluate__)`

#### `QuantifiedConditional._compute_outer_visible_variables_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L202-L223`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L202-L223) (22 LOC)

```python
def _compute_outer_visible_variables_(self) -> tuple[Selectable, ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[Selectable, ...]` — The variables of this quantifier that also occur in its enclosing query outside this quantifier.

**Implementation Details:**
- Key calls: `tuple`, `inside_this_quantifier.items`, `isinstance`, `self._occurrences_in_`, `inside_this_quantifier.setdefault`, `occurrence.depends_on_an_enclosing_quantifier`, `ids_outside_this_quantifier.add`, `set`, `self._enclosing_query_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:193 (QuantifiedConditional._outer_visible_variables_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:198 (QuantifiedConditional._outer_visible_variables_)`

#### `QuantifiedConditional._occurrences_in_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L225-L252`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L225-L252) (28 LOC)

```python
def _occurrences_in_(self, *, scope: Query) -> Iterator[ExpressionOccurrence]
```

**Explanation:** Performs an iterative depth-first traversal of all `ExpressionOccurrence` instances within an enclosing `Query` `scope`, tracking whether each occurrence appears inside or outside this quantifier. Uses a `visited_keys` set to handle DAG sharing safely; when encountering `self._id_`, it pushes `self.condition` and `self.variable` with `is_inside_quantifier=True` without yielding the quantifier node itself, allowing quantifier scoping checks to distinguish free outer variables from locally bound ones.

**Parameters:**
- `scope`: `Query` — The query enclosing this quantifier.

**Returns:** `Iterator[ExpressionOccurrence]` — Every occurrence of an expression in *scope*, depth first, apart from this quantifier itself, whose condition and variable are inside it.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `stack.pop`, `visited_keys.add`, `stack.extend`, `ExpressionOccurrence`, `reversed`, `occurrence.child_occurrences`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:212 (QuantifiedConditional._compute_outer_visible_variables_)`

#### `QuantifiedConditional._enclosing_query_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L254-L273`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L254-L273) (20 LOC)

```python
def _enclosing_query_(self) -> Query | None
```

**Explanation:** Implementation defined in source.

**Returns:** `Query | None` — The innermost query containing this quantifier within the query being evaluated, or within this quantifier's tree outside an evaluation. None when this quantifier is not inside a query.

**Implementation Details:**
- Key calls: `stack.pop`, `visited_ids.add`, `isinstance`, `stack.extend`, `reversed`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:207 (QuantifiedConditional._compute_outer_visible_variables_)`

### Class `ForAll`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L277-L365`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L277-L365) | **Bases:** `QuantifiedConditional` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 8 prod, 5 test

This operator is the universal conditional operator.

It returns bindings that satisfy the condition for all the values of the quantified
variable. It is efficient as it ignores the bindings that don't satisfy the
condition.

#### `ForAll.condition_unique_variable_ids`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L287-L293`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L287-L293) (7 LOC)

```python
@cached_property
def condition_unique_variable_ids(self) -> list[uuid.UUID]
```

**Explanation:** Cached property returning the list of `uuid.UUID` identifiers for all variables appearing in `self.condition._unique_variables_` that are not part of the universally quantified `self.left._unique_variables_`. Identifies the non-universal witness bindings that must remain consistent across every universal assignment.

**Returns:** `list[uuid.UUID]`

**Implementation Details:**
- Key calls: `self.condition._unique_variables_.difference`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:352 (ForAll.get_all_candidate_solutions)`

#### `ForAll._evaluate_for_outer_binding_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L295-L339`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L295-L339) (45 LOC)

```python
def _evaluate_for_outer_binding_(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluates a universal quantifier for a single outer binding frame `sources` via progressive intersection over `self.variable._evaluate_(sources=sources)`. On the first universal value, it populates `solution_set` via `get_all_candidate_solutions`; for each subsequent value, it filters `solution_set` down to bindings still satisfying `evaluate_condition` and breaks early if `solution_set` becomes empty. Yields vacuous `True` if `self.variable` has no values (`solution_set is None`), `False` (negation as failure) if no candidate survived, or one `True` `OperationResult` per surviving solution merged with `sources.bindings`.

**Inherited Contract (`krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional._evaluate_for_outer_binding_`):** Evaluate the quantifier under one binding of its outer-visible variables.

**Parameters:**
- `sources`: `OperationResult` — The bindings, with every outer-visible variable bound.

**Returns:** `Iterable[OperationResult]` — The results of the quantifier under these bindings.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._build_operation_result_with_truth_`, `self.variable._evaluate_`, `self.get_all_candidate_solutions`, `self.evaluate_condition`, `OperationResult`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional._evaluate_for_outer_binding_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional._evaluate_for_outer_binding_`

#### `ForAll.get_all_candidate_solutions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L341-L355`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L341-L355) (15 LOC)

```python
def get_all_candidate_solutions(self, *, variable_result: OperationResult)
```

**Explanation:** Evaluates `self.condition` under the first universal binding `variable_result` via `_evaluate_child_as_condition_` and collects all truth-satisfying binding subsets restricted to `self.condition_unique_variable_ids`. Seeds the candidate intersection set used by `ForAll._evaluate_for_outer_binding_`.

**Parameters:**
- `variable_result`: `OperationResult`

**Implementation Details:**
- Key calls: `self._evaluate_child_as_condition_`, `condition_result.bindings.items`, `values_that_satisfy_condition.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:304 (ForAll._evaluate_for_outer_binding_)`

#### `ForAll.evaluate_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L357-L362`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L357-L362) (6 LOC)

```python
def evaluate_condition(self, *, sources: OperationResult) -> bool
```

**Explanation:** Checks whether `self.condition` holds for a concrete combined binding frame `sources` by pulling the first `OperationResult` from `self._evaluate_child_as_condition_(child=self.condition, sources=sources)` and returning `condition_result.is_true` (or `False` if the iterator is empty).

**Parameters:**
- `sources`: `OperationResult`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._evaluate_child_as_condition_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:311 (ForAll._evaluate_for_outer_binding_)`

#### `ForAll._invert_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L364-L365`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L364-L365) (2 LOC)

```python
def _invert_(self)
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._invert_`):** Invert the symbolic expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** Returns `Exists(left=self.variable, right=self.condition._invert_())`.

**Implementation Details:**
- Key calls: `Exists`, `self.condition._invert_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._invert_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:294 (not_)`

### Class `Exists`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L369-L414`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L369-L414) | **Bases:** `QuantifiedConditional` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 12 prod, 4 test

An existential checker that checks if a condition holds for any value of the
variable given, the benefit of this is that it returns True if the condition holds
for any value without getting all the condition values that hold for one specific
value of the variable.

#### `Exists._evaluate_for_outer_binding_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L377-L402`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L377-L402) (26 LOC)

```python
def _evaluate_for_outer_binding_(self, *, sources: OperationResult) -> Iterable[OperationResult]
```

**Explanation:** Evaluates an existential quantifier (`Exists`) for an outer binding frame `sources` with short-circuit witness search. It iterates over `self._evaluate_child_as_condition_(child=self.variable, sources=sources)`, skips false or unbound frames, merges `sources.bindings`, and tests `self._condition_holds_for_(variable_result=...)`. Upon finding the first witness, it yields a single `True` result keeping only `sources.bindings` (so the local witness does not leak outward) and returns; if no witness succeeds, it yields `False` via negation as failure.

**Inherited Contract (`krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional._evaluate_for_outer_binding_`):** Evaluate the quantifier under one binding of its outer-visible variables.

**Parameters:**
- `sources`: `OperationResult` — The bindings, with every outer-visible variable bound.

**Returns:** `Iterable[OperationResult]` — The results of the quantifier under these bindings.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._build_operation_result_with_truth_`, `self._evaluate_child_as_condition_`, `variable_result.update`, `self._condition_holds_for_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional._evaluate_for_outer_binding_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.logical_quantifiers.QuantifiedConditional._evaluate_for_outer_binding_`

#### `Exists._condition_holds_for_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:L404-L414`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py#L404-L414) (11 LOC)

```python
def _condition_holds_for_(self, *, variable_result: OperationResult) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variable_result`: `OperationResult` — A binding for this quantifier's variable.

**Returns:** `bool` — Whether the condition is true for any evaluation under *variable_result*.

**Implementation Details:**
- Key calls: `any`, `self._evaluate_child_as_condition_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/logical_quantifiers.py:391 (Exists._evaluate_for_outer_binding_)`
