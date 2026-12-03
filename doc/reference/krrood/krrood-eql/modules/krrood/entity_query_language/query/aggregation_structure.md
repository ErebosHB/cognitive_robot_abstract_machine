[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.aggregation_structure`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py) (95 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 7 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Provides pure structural predicates and extractors for aggregation queries (`unwrap_result_quantifiers`, `selected_aggregator`, `is_aggregation_subquery`, `is_calculation_value`, `is_collapsible_aggregation_subquery`, `aggregation_leaf_attribute`, `aggregation_source_root`) used by query planners and verbalization without mutating or building expressions.

> **Module docstring:** Pure structural queries about aggregation subqueries and result quantifiers.

These helpers answer questions about an expression's aggregation *shape* — does it
select an aggregator, what does it aggregate over, is it a collapsible calculation —
without building anything or touching any rendering concern. They live at the query
layer (next to `Entity` and the aggregators they inspect) because the facts they
expose are query-algebra knowledge usable by any consumer (evaluation, optimization,
verbalization, …), not a verbalization-only concern.

## Contents

- **Top-Level Functions:** [`unwrap_result_quantifiers`](#unwrap_result_quantifiers), [`selected_aggregator`](#selected_aggregator), [`is_aggregation_subquery`](#is_aggregation_subquery), [`is_calculation_value`](#is_calculation_value), [`is_collapsible_aggregation_subquery`](#is_collapsible_aggregation_subquery), [`aggregation_leaf_attribute`](#aggregation_leaf_attribute), [`aggregation_source_root`](#aggregation_source_root)

## Top-Level Functions

### `unwrap_result_quantifiers`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L23-L33`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L23-L33) (11 LOC)

```python
def unwrap_result_quantifiers(expression: SymbolicExpression) -> SymbolicExpression
```

**Explanation:** Strip every enclosing result-quantifier wrapper (`An` / `The` / …).

**Parameters:**
- `expression`: `SymbolicExpression` — Any EQL expression.

**Returns:** `SymbolicExpression` — The first non-quantifier descendant (or *expression* itself).

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:59 (is_calculation_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:308 (superlative_aggregation)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:427 (InferencePlanner._condition_left_owner_id)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:439 (InferencePlanner._find_root)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:26 (test_unwrap_result_quantifiers_strips_the_wrapper)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:31 (test_unwrap_result_quantifiers_is_identity_on_a_bare_expression)`

### `selected_aggregator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L36-L42`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L36-L42) (7 LOC)

```python
def selected_aggregator(entity: SymbolicExpression) -> Aggregator | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `SymbolicExpression` — Candidate expression.

**Returns:** `Aggregator | None` — The aggregator selected by *entity*, or `None` when *entity* is not an entity selecting one.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:50 (is_aggregation_subquery)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:84 (aggregation_leaf_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:94 (aggregation_source_root)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:311 (superlative_aggregation)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:380 (QueryPlanner._aggregation_data)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:594 (ReferringExpressions._aggregation_source_ids)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:36 (test_selected_aggregator_present_only_for_an_aggregation_entity)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:37 (test_selected_aggregator_present_only_for_an_aggregation_entity)`

### `is_aggregation_subquery`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L45-L50`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L45-L50) (6 LOC)

```python
def is_aggregation_subquery(entity: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `SymbolicExpression` — Candidate expression.

**Returns:** `bool` — `True` when *entity* is an entity whose selected variable is an aggregator.

**Implementation Details:**
- Key calls: `selected_aggregator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:63 (is_calculation_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:74 (is_collapsible_aggregation_subquery)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:234 (QueryPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:377 (QueryPlanner._aggregation_data)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:42 (test_is_aggregation_subquery_distinguishes_aggregation_from_plain)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:43 (test_is_aggregation_subquery_distinguishes_aggregation_from_plain)`

### `is_calculation_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L53-L64`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L53-L64) (12 LOC)

```python
def is_calculation_value(expression: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `expression`: `SymbolicExpression` — Candidate operand expression.

**Returns:** `bool` — `True` when *expression* denotes a *calculation* — an aggregator or an aggregation sub-query (an entity selecting one), possibly wrapped in result quantifiers.

**Implementation Details:**
- Key calls: `isinstance`, `is_aggregation_subquery`, `unwrap_result_quantifiers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:437 (comparator_operator)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:48 (test_is_calculation_value_sees_through_result_quantifiers)`, `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:49 (test_is_calculation_value_sees_through_result_quantifiers)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2705 (test_is_calculation_value_predicate)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2707 (test_is_calculation_value_predicate)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2712 (test_is_calculation_value_predicate)`

### `is_collapsible_aggregation_subquery`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L67-L74`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L67-L74) (8 LOC)

```python
def is_collapsible_aggregation_subquery(entity: SymbolicExpression) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `SymbolicExpression` — Candidate expression.

**Returns:** `bool` — `True` when *entity* is an unconstrained aggregation subquery — one that may be collapsed to a compact aggregate noun phrase because it adds no filtering beyond the aggregation itself.

**Implementation Details:**
- Key calls: `is_aggregation_subquery`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:309 (superlative_aggregation)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:54 (test_unconstrained_aggregation_subquery_is_collapsible)`

### `aggregation_leaf_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L77-L85`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L77-L85) (9 LOC)

```python
def aggregation_leaf_attribute(entity: SymbolicExpression) -> Attribute | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `SymbolicExpression` — Candidate expression.

**Returns:** `Attribute | None` — The leaf attribute of the aggregator's child chain (e.g. the `amount` node behind `max(t.amount_details.amount)`), or `None` when the aggregator's child is not an attribute chain (e.g. `max(x)` over a bare variable).

**Implementation Details:**
- Key calls: `selected_aggregator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:381 (QueryPlanner._aggregation_data)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/discourse.py:225 (DiscourseModel.from_expression)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:61 (test_aggregation_source_root_and_leaf_attribute_of_a_chain_aggregate)`

### `aggregation_source_root`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:L88-L95`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py#L88-L95) (8 LOC)

```python
def aggregation_source_root(entity: SymbolicExpression) -> Variable | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `SymbolicExpression` — Candidate expression.

**Returns:** `Variable | None` — The root variable that an aggregation subquery aggregates over (e.g. the `BankTransaction` variable behind `max(t.amount_details.amount)`), or `None`.

**Implementation Details:**
- Key calls: `selected_aggregator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:315 (superlative_aggregation)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:119 (AggregationSourceSubjectRule.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/subject.py:133 (AggregationSourceSubjectRule.subject)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:383 (QueryPlanner._aggregation_data)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:595 (ReferringExpressions._aggregation_source_ids)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregation_structure.py:60 (test_aggregation_source_root_and_leaf_attribute_of_a_chain_aggregate)`
