[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rules.conclusion`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py) (122 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Defines side-effecting rule conclusion expressions (`Conclusion`, `Add`) that mutate variable bindings when their governing rule condition evaluates to `True`. Automatically attaches newly constructed conclusions to the enclosing `with` rule-context condition (or `_conditions_root_`), deduplicates via `(variable._id_, unwrapped_value)` hashing, and tracks `variables_in_concluded_value` for binding expansion.

> **Module docstring:** Conclusion rules for the Entity Query Language.

This module defines side-effecting clauses that adjust outputs or bindings (for example,
Add) during query evaluation.

## Contents

- **Classes:** [`Conclusion`](#class-conclusion) (8 methods), [`Add`](#class-add) (1 methods)

## Classes

### Class `Conclusion`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L30-L97`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L30-L97) | **Bases:** `BinaryExpression`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 7 prod, 0 test

Base for side-effecting/action clauses that adjust outputs (e.g., Set, Add).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `Selectable` | *(required)* | The variable being affected by the conclusion. |
| `right` | `Any` | *(required)* | The value added or set to the variable by the conclusion. |

#### `Conclusion.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L45-L53`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L45-L53) (9 LOC)

```python
def __post_init__(self)
```

**Explanation:** Wires a newly constructed `Conclusion` (`Add` / `Set`) into the governing rule condition node. After `super().__post_init__()`, it looks up `SymbolicExpression._current_parent_in_context_stack_()` (falling back to `self._conditions_root_` outside a `with` rule block), assigns `self._parent_ = current_parent`, and registers `self` in `self._parent_._conclusions_`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._parent_`
- Key calls: `self._parent_._conclusions_.add`, `SymbolicExpression._current_parent_in_context_stack_`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.BinaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`

#### `Conclusion.variable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L56-L57`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L56-L57) (2 LOC)

```python
@property
def variable(self) -> Selectable
```

**Explanation:** Semantic alias property returning `self.left`, the target `Selectable` variable updated when the conclusion fires.

**Returns:** `Selectable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:97 (Conclusion._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:113 (Add._evaluate__)`

#### `Conclusion.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L59-L64`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L59-L64) (6 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `Conclusion` objects by matching target variable UUID (`self.left._id_ == other.left._id_`) and value equality after unwrapping `Literal` wrappers via `unwrap_if_literal(self.right)`. Returns `NotImplemented` for non-`Conclusion` operands so conclusions deduplicate cleanly in `_conclusions_` sets.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `unwrap_if_literal`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Conclusion.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L66-L67`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L66-L67) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes the hash of a `Conclusion` from `(self.left._id_, unwrap_if_literal(self.right))`, staying consistent with `__eq__` for set deduplication inside `SymbolicExpression._conclusions_`.

**Implementation Details:**
- Key calls: `hash`, `unwrap_if_literal`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__hash__`

#### `Conclusion.value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L70-L71`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L70-L71) (2 LOC)

```python
@property
def value(self) -> Any
```

**Explanation:** Semantic alias property returning `self.right`, the concluded value expression assigned or added to `self.variable`.

**Returns:** `Any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 306, tests: 319)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:95 (Conclusion._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:93 (Conclusion._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:94 (Conclusion._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:112 (Add._evaluate__)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1159 (test_gcs_navigation_needs_a_floor_below_the_robot)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:705 (test_a_step_gives_up_after_as_many_candidates_as_the_context_allows)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:755 (test_a_step_that_runs_out_of_candidates_below_its_limit_says_it_is_empty)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1704 (test_a_failed_statement_out_of_candidates_fails_its_parallel)`, `test/coraplex_test/test_designator/test_underspecified_designator.py:1705 (test_a_failed_statement_out_of_candidates_fails_its_parallel)` (+314 more)

#### `Conclusion.variables_in_concluded_value`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L74-L83`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L74-L83) (10 LOC)

```python
@cached_property
def variables_in_concluded_value(self) -> tuple[Variable, ...]
```

**Explanation:** The variables with a domain of their own that the concluded value is built from,
such as the child a label is inferred for.

**Returns:** `tuple[Variable, ...]` — Returns `tuple(variables.values())`.

**Implementation Details:**
- Key calls: `tuple`, `variables.values`, `itertools.chain`, `isinstance`, `variables.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/core/base_expressions.py:730 (SymbolicExpression._results_with_conclusion_variables_bound_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:455 (Alternative._variables_shared_by_conclusions_)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion_selector.py:460 (Alternative._variables_shared_by_conclusions_)`

#### `Conclusion.unwrapped_value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L86-L88`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L86-L88) (3 LOC)

```python
@property
def unwrapped_value(self) -> Any
```

**Explanation:** Read-only property returning `unwrap_if_literal(self.right)`.

**Returns:** `Any` — The right-hand value with any `Literal` wrapper removed.

**Implementation Details:**
- Key calls: `unwrap_if_literal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/backward_inference.py:209 (_index_conclusions_by_value)`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:796 (test_unwrapped_value_strips_literal_wrapper)`, `test/krrood_test/test_eql/test_core/test_rules.py:816 (test_unwrapped_value_returns_non_literal_right_unchanged)`, `test/krrood_test/test_eql_rdr/test_branch_semantics.py:319 (test_a_new_selector_directs_the_path_walk_without_editing_the_traversal)`

#### `Conclusion._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L91-L97`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L91-L97) (7 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `f'{self.__class__.__name__}({self.variable._var_._name_}, {value_str})'`.

**Returns:** `str` — The name of this symbolic expression.

**Implementation Details:**
- Key calls: `isinstance`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`

### Class `Add`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L101-L116`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L101-L116) | **Bases:** `Conclusion` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 9 prod, 48 test

Add a new value to the domain of a variable.

#### `Add._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:L106-L116`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py#L106-L116) (11 LOC)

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
- Key calls: `OperationResult`, `next`, `self.value._evaluate_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Test references: `test/krrood_test/test_eql/test_core/test_rules.py:960 (test_conclusions_fire_without_an_active_evaluation_context)`
