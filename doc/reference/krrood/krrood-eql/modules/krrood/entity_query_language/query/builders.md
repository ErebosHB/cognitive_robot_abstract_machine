[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.builders`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py) (416 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 7 classes, 0 top-level functions, 20 total functions/methods (19 active, 0 test-only, 1 unreferenced)

## Overview

Implements the staged query-clause builders attached to `Query` specifications (`ExpressionBuilder`, `FilterBuilder`, `WhereBuilder`, `HavingBuilder`, `GroupedByBuilder`, `QuantifierBuilder`, `OrderedByBuilder`). Validates SQL-like grouping and filtering invariants (forbidding raw aggregators in `WHERE`, checking selected columns against `GROUP BY` keys) and compiles clauses into executable operator nodes.

> **Module docstring:** Query builders for the Entity Query Language.

This module defines builder classes that collect metadata and produce symbolic
expressions for filtering,  grouping, ordering, and quantifying query results.

## Contents

- **Classes:** [`ExpressionBuilder`](#class-expressionbuilder) (3 methods), [`FilterBuilder`](#class-filterbuilder) (4 methods), [`WhereBuilder`](#class-wherebuilder) (2 methods), [`HavingBuilder`](#class-havingbuilder) (1 methods), [`GroupedByBuilder`](#class-groupedbybuilder) (9 methods), [`QuantifierBuilder`](#class-quantifierbuilder) (0 methods), [`OrderedByBuilder`](#class-orderedbybuilder) (0 methods)

## Classes

### Class `ExpressionBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L57-L89`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L57-L89) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Base class for builder classes of symbolic expressions.

This class collects meta-data about expressions to finally build the expression.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `query` | `Query` | *(required)* | The query that the expression is being built for. |
| `_built_expression` | `SymbolicExpression \| None` | `field(init=False, default=None)` | The expression that is built from the metadata. |

#### `ExpressionBuilder.expression`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L74-L81`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L74-L81) (8 LOC)

```python
@property
def expression(self) -> SymbolicExpression
```

**Explanation:** Computes and returns the `expression` value via `self.build`.

**Returns:** `SymbolicExpression` — The expression that is built from the metadata.

**Implementation Details:**
- Mutates state: `self._built_expression`
- Key calls: `self.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 94, tests: 36)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:689 (Query._data_source_chain_head_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:688 (Query._data_source_chain_head_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:691 (Query._data_source_chain_head_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:693 (Query._data_source_chain_head_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:846 (Query._where_expression_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:853 (Query._having_expression_)` (+1 more)
- Test references: `test/cramph_test/test_statechart/test_statechart.py:292 (TestConditions.test_trinary_condition_default_expression_is_scalar)`, `test/cramph_test/test_statechart/test_statechart.py:1609 (TestEndStatechart.test_when_true_reads_the_outcome_as_well_as_the_observation)`, `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:203 (test_outcome_settled_outright_costs_nothing_to_require)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:83 (test_named_intermediates_are_resolved_into_the_returned_condition)`, `test/experiments_test/test_task_condition_survey/test_condition_extraction.py:102 (test_guard_clause_returning_false_states_a_conjunction)` (+31 more)

#### `ExpressionBuilder.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L83-L86`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L83-L86) (4 LOC)

```python
def build(self) -> SymbolicExpression
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `SymbolicExpression` — The expression that is built from the metadata.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.builders.WhereBuilder.build`, `krrood.entity_query_language.query.builders.HavingBuilder.build`, `krrood.entity_query_language.query.builders.GroupedByBuilder.build`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:80 (ExpressionBuilder.expression)`

#### `ExpressionBuilder.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L88-L89`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L88-L89) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes the hash of an `ExpressionBuilder` from `(self.__class__, self.query)`, allowing builder instances attached to a `Query` to be deduplicated or stored in hash-based structures.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `FilterBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L93-L163`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L93-L163) | **Bases:** `ExpressionBuilder`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 0 test

Metadata for Filter subclasses.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditions` | `tuple[ConditionType, ...]` | *(required)* | The conditions that must be satisfied. |

#### `FilterBuilder.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L103-L104`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L103-L104) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates newly constructed `FilterBuilder` instances immediately upon creation by invoking `self.assert_correct_conditions()`, ensuring filter predicates satisfy structural requirements (such as forbidding raw aggregates in `where` clauses).

**Implementation Details:**
- Key calls: `self.assert_correct_conditions`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FilterBuilder.assert_correct_conditions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L106-L122`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L106-L122) (17 LOC)

```python
def assert_correct_conditions(self)
```

**Explanation:** Implementation defined in source.

**Implementation Details:**
- Key calls: `LiteralConditionError`, `isinstance`, `len`, `NoConditionsProvided`
- Raises: `LiteralConditionError` (If any of the conditions is a literal expression.); `NoConditionsProvided` (If no conditions are provided.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.builders.WhereBuilder.assert_correct_conditions`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:104 (FilterBuilder.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:179 (WhereBuilder.assert_correct_conditions)`

#### `FilterBuilder.aggregators_and_non_aggregators_in_conditions`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L125-L156`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L125-L156) (32 LOC)

```python
@cached_property
def aggregators_and_non_aggregators_in_conditions(self) -> tuple[tuple[Aggregator, ...], tuple[Selectable, ...]]
```

**Explanation:** Cached property that walks every condition AST in `self.conditions` via a nested `walk` helper and partitions referenced expressions into `(tuple[Aggregator, ...], tuple[Selectable, ...])`. Stops descending inside `Aggregator`, `Literal`, and nested `Query` nodes so inner subquery or aggregate internals do not bleed into outer `HAVING`/`WHERE` validation.

**Returns:** `tuple[tuple[Aggregator, ...], tuple[Selectable, ...]]` — A tuple containing the aggregators and non-aggregators in the conditions.

**Implementation Details:**
- Key calls: `tuple`, `walk`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:181 (WhereBuilder.assert_correct_conditions)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:206 (HavingBuilder.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:328 (GroupedByBuilder.aggregators_and_non_aggregators)`

##### `FilterBuilder.aggregators_and_non_aggregators_in_conditions.<locals>.walk`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L135-L151`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L135-L151) (17 LOC)

```python
def walk(expr: SymbolicExpression)
```

**Explanation:** Recursive AST walker nested inside `aggregators_and_non_aggregators_in_conditions` that collects `Aggregator` nodes (stopping recursion at their boundary), collects non-`Literal`/non-`Query` `Selectable` nodes, halts at `Literal` and subquery `Query` boundaries, and otherwise recurses into `expr._children_`.

**Parameters:**
- `expr`: `SymbolicExpression`

**Implementation Details:**
- Recursive implementation.
- Key calls: `walk`, `isinstance`, `aggregators.append`, `non_aggregators.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `aggregators_and_non_aggregators_in_conditions` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FilterBuilder.conditions_expression`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L159-L163`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L159-L163) (5 LOC)

```python
@cached_property
def conditions_expression(self) -> SymbolicExpression
```

**Explanation:** Cached property returning `chained_logic(AND, *self.conditions)`.

**Returns:** `SymbolicExpression` — The expression representing the conditions of the Filter.

**Implementation Details:**
- Key calls: `chained_logic`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:189 (WhereBuilder.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:215 (HavingBuilder.build)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:931 (EQLTranslator._apply_clauses)`

### Class `WhereBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L167-L189`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L167-L189) | **Bases:** `FilterBuilder` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Metadata for the `Where` Filter.

#### `WhereBuilder.assert_correct_conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L172-L186`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L172-L186) (15 LOC)

```python
def assert_correct_conditions(self)
```

**Explanation:** Assert that the where conditions are correct.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `AggregatorInWhereConditionsError`, `super().assert_correct_conditions`, `super`
- Raises: `AggregatorInWhereConditionsError` (If the where conditions contain any aggregators.); `LiteralConditionError` (If any of the conditions is a literal expression.); `NoConditionsProvided` (If no conditions are provided.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.builders.FilterBuilder.assert_correct_conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.builders.FilterBuilder.assert_correct_conditions`

#### `WhereBuilder.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L188-L189`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L188-L189) (2 LOC)

```python
def build(self) -> Where
```

**Explanation:** Implementation defined in source.

**Returns:** `Where` — The expression that is built from the metadata.

**Implementation Details:**
- Key calls: `Where`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.builders.ExpressionBuilder.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.builders.ExpressionBuilder.build`

### Class `HavingBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L193-L215`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L193-L215) | **Bases:** `FilterBuilder` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 0 test

Metadata for the `Having` Filter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grouped_by` | `GroupedBy` | `field(kw_only=True, default=None)` | The GroupedBy expression associated with the having Filter, as the having conditions are applied on the aggregations of grouped results. |

#### `HavingBuilder.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L204-L215`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L204-L215) (12 LOC)

```python
def build(self) -> Having
```

**Explanation:** Implementation defined in source.

**Returns:** `Having` — The expression that is built from the metadata.

**Implementation Details:**
- Key calls: `Having`, `any`, `NonAggregatorInHavingConditionsError`
- Raises: `NonAggregatorInHavingConditionsError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.builders.ExpressionBuilder.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.builders.ExpressionBuilder.build`

### Class `GroupedByBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L219-L375`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L219-L375) | **Bases:** `ExpressionBuilder` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 0 test

Metadata for the GroupedBy operation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables_to_group_by` | `tuple[Selectable, ...]` | `()` | The variables to group the results by their values. |

#### `GroupedByBuilder.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L229-L230`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L229-L230) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Post-initialization guard on `GroupedByBuilder` that immediately calls `self.assert_correct_selected_variables()` to verify that every non-aggregated selected variable is accounted for in the grouping keys.

**Implementation Details:**
- Key calls: `self.assert_correct_selected_variables`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GroupedByBuilder.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L232-L244`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L232-L244) (13 LOC)

```python
def build(self) -> GroupedBy
```

**Explanation:** Implementation defined in source.

**Returns:** `GroupedBy` — The expression that is built from the metadata.

**Implementation Details:**
- Key calls: `GroupedBy`, `tuple`, `children.update`, `children.add`, `OrderedSet`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.builders.ExpressionBuilder.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.builders.ExpressionBuilder.build`

#### `GroupedByBuilder.assert_correct_selected_variables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L247-L265`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L247-L265) (19 LOC)

```python
@memoize
def assert_correct_selected_variables(self)
```

**Explanation:** Assert that the selected variables are correct.

**Implementation Details:**
- Key calls: `all`, `self.variable_is_in_or_derived_from_a_grouped_by_variable`, `NonAggregatedSelectedVariablesError`
- Raises: `NonAggregatedSelectedVariablesError`; `UsageError` (If the selected variables are not valid.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:230 (GroupedByBuilder.__post_init__)`

#### `GroupedByBuilder.variable_is_in_or_derived_from_a_grouped_by_variable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L268-L286`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L268-L286) (19 LOC)

```python
@memoize
def variable_is_in_or_derived_from_a_grouped_by_variable(self, *, variable: SymbolicExpression) -> bool
```

**Explanation:** Check if the variable is in or derived from a grouped by variable.

**Parameters:**
- `variable`: `SymbolicExpression` — The variable to check.

**Returns:** `bool`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `any`, `self.variable_is_in_or_derived_from_a_grouped_by_variable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:257 (GroupedByBuilder.assert_correct_selected_variables)`

#### `GroupedByBuilder.ids_of_aggregated_variables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L289-L297`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L289-L297) (9 LOC)

```python
@cached_property
def ids_of_aggregated_variables(self) -> tuple[uuid.UUID, ...]
```

**Explanation:** Cached property returning `tuple((v._child_._id_ for v in self.aggregators_in_selected_variables if v._child_ is not None))`.

**Returns:** `tuple[uuid.UUID, ...]` — A tuple of ids of aggregated variables.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:278 (GroupedByBuilder.variable_is_in_or_derived_from_a_grouped_by_variable)`

#### `GroupedByBuilder.ids_of_variables_to_group_by`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L300-L304`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L300-L304) (5 LOC)

```python
@cached_property
def ids_of_variables_to_group_by(self) -> tuple[uuid.UUID, ...]
```

**Explanation:** Cached property returning `tuple((var._id_ for var in self.variables_to_group_by))`.

**Returns:** `tuple[uuid.UUID, ...]` — A tuple of the binding IDs of the variables to group by.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:276 (GroupedByBuilder.variable_is_in_or_derived_from_a_grouped_by_variable)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:84 (test_group_key_root_ids_are_the_keys_chain_roots)`

#### `GroupedByBuilder.aggregators_and_non_aggregators`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L307-L348`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L307-L348) (42 LOC)

```python
@cached_property
def aggregators_and_non_aggregators(self) -> tuple[list[Aggregator], list[Selectable]]
```

**Explanation:** Cached property aggregating every `Aggregator` and non-aggregator `Selectable` needed to execute a grouped query across four sources: the query's selection (`_aggregators_and_non_aggregators_in_selection_`), its `HAVING` builder (`_having_builder_`), its `ORDER BY` builder (`_ordered_by_builder_`), and the child operands of every non-`CountAll` aggregator. Returns deduplicated `list` pairs via `OrderedSet` so the grouping pipeline projects and retains every column required downstream.

**Returns:** `tuple[list[Aggregator], list[Selectable]]` — A tuple of lists of aggregator and non-aggregator variables used in the query.

**Implementation Details:**
- Key calls: `list`, `all_non_aggregators.update`, `isinstance`, `all_aggregators.add`, `all_non_aggregators.add`, `all_aggregators.update`, `OrderedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:233 (GroupedByBuilder.build)`

#### `GroupedByBuilder.aggregators_and_non_aggregators_in_ordered_by`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L351-L364`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L351-L364) (14 LOC)

```python
@cached_property
def aggregators_and_non_aggregators_in_ordered_by(self) -> tuple[list[Aggregator], list[Selectable]]
```

**Explanation:** Unreferenced cached property that splits a query's `_ordered_by_builder_.variable` into `(aggregators, non_aggregators)`, returning `([variable], [variable._child_])` for an `Aggregator` or `([], [variable])` for a regular selectable (and `([], [])` when unordered). Currently superseded by the inline handling inside `GroupedByBuilder.aggregators_and_non_aggregators`.

**Returns:** `tuple[list[Aggregator], list[Selectable]]`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GroupedByBuilder.aggregators_in_selected_variables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L367-L375`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L367-L375) (9 LOC)

```python
@cached_property
def aggregators_in_selected_variables(self) -> tuple[Aggregator, ...]
```

**Explanation:** Cached property returning `tuple((var for var in self.query._selected_variables_ if isinstance(var, Aggregator)))`.

**Returns:** `tuple[Aggregator, ...]` — A tuple of aggregators in the selected variables of the query.

**Implementation Details:**
- Key calls: `tuple`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:295 (GroupedByBuilder.ids_of_aggregated_variables)`

### Class `QuantifierBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L379-L393`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L379-L393) | **Bases:** `ExpressionBuilder` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 4 prod, 0 test

Holds the result-quantifier specification (kind `An`/`The` and an optional constraint) that
the query's quantification pipeline stage enforces.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type` | `builtins.type[ResultQuantifier]` | `An` | The kind of quantifier requested. |
| `quantification_constraint` | `ResultQuantificationConstraint \| None` | `None` | The quantification constraint that must be satisfied, if any. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OrderedByBuilder`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:L397-L416`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py#L397-L416) | **Bases:** `ExpressionBuilder` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 6 prod, 0 test

Holds the ordering specification (variable, direction, key) that the query's ordering pipeline
stage applies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Selectable` | *(required)* | The variable to order by. |
| `descending` | `bool` | `False` | Whether to order the results in descending order. |
| `key` | `Callable \| None` | `None` | A function to extract the key from the variable value. |

*No methods defined directly on this class (pure data/enum/marker class).*
