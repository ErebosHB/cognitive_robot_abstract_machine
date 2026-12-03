[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.aggregators`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py) (438 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 12 classes, 0 top-level functions, 23 total functions/methods (23 active, 0 test-only, 0 unreferenced)

## Overview

Implements EQL aggregation AST nodes (`Aggregator`, `EntityAggregator`, `Count`, `CountAll`, `CountRange`, `Sum`, `Average`, `Extreme`, `Max`, `Min`, `Mode`, `MultiMode`). Enforces non-nesting guards (`NestedAggregationError`), integrates with `GroupedBy` and bare aggregation queries, and supports interval-valued uncertainty counting via `CountRange` using lazy `krrood.random_events.interval.SimpleInterval` construction.

> **Module docstring:** This module defines aggregator functions for the Entity Query Language.

It contains classes for counting, summing, averaging, and finding
extreme values in query results.

## Contents

- **Classes:** [`Aggregator`](#class-aggregator) (7 methods), [`Count`](#class-count) (1 methods), [`CountAll`](#class-countall) (1 methods), [`CountRange`](#class-countrange) (3 methods), [`EntityAggregator`](#class-entityaggregator) (3 methods), [`Sum`](#class-sum) (2 methods), [`Average`](#class-average) (1 methods), [`Extreme`](#class-extreme) (1 methods), [`Max`](#class-max) (1 methods), [`Min`](#class-min) (1 methods), [`MultiMode`](#class-multimode) (1 methods), [`Mode`](#class-mode) (1 methods)

## Classes

### Class `Aggregator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L53-L164`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L53-L164) | **Bases:** `UnaryExpression`, `CanBehaveLikeAVariable[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 46 prod, 0 test

Base class for aggregators.

Aggregators are unary selectable expressions that take a single
expression as a child. They aggregate the results of the child
expression and evaluate to either a single value or a set of
aggregated  values for each group when `grouped_by()` is used.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_distinct_` | `bool` | `field(kw_only=True, default=False)` | Whether to consider only distinct values from the child results when applying the aggregation function. |

#### `Aggregator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L69-L73`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L69-L73) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates and initializes an `Aggregator` node by immediately raising `NestedAggregationError` if `self._child_` is itself an `Aggregator` (forbidding nested aggregates like `max(count(x))`). Then calls `super().__post_init__()` and anchors `self._var_ = self` so the aggregate behaves as a selectable column.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `super().__post_init__`, `super`, `isinstance`, `NestedAggregationError`
- Raises: `NestedAggregationError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`
- Overridden by: `krrood.entity_query_language.operators.aggregators.CountRange.__post_init__`, `krrood.entity_query_language.operators.aggregators.EntityAggregator.__post_init__`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:224 (CountRange.__post_init__)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:308 (EntityAggregator.__post_init__)`

#### `Aggregator.evaluate`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L75-L91`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L75-L91) (17 LOC)

```python
def evaluate(self, *, backend: QueryBackend | None=None, state: TermReader | None=None) -> Iterator[T]
```

**Explanation:** Wrap the aggregator in an entity and evaluate it (i.e., make a query
with this aggregator as the selected expression and evaluate it.).

**Parameters:**
- `backend`: `QueryBackend | None` = `None` — The query backend to evaluate with; forwarded to the wrapping entity.
- `state`: `TermReader | None` = `None` — Forwarded to the wrapping entity.

**Returns:** `Iterator[T]` — An iterator over the aggregator results.

**Implementation Details:**
- Key calls: `Entity(_selected_variables_=(self,)).evaluate`, `Entity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression.evaluate) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression.evaluate`

#### `Aggregator.grouped_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L93-L99`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L93-L99) (7 LOC)

```python
def grouped_by(self, *variables: Selectable) -> Entity
```

**Explanation:** Convenience method that wraps a bare `Aggregator` into a single-column `Entity(_selected_variables_=(self,))` and immediately calls `.grouped_by(*variables)` on it. Lazily imports `Entity` to avoid circular module imports while enabling fluent `count(x).grouped_by(y)` syntax.

**Contract (Docstring):** Group the results by the given variables.

**Parameters:**
- `*variables`: `Selectable`

**Returns:** `Entity`

**Implementation Details:**
- Key calls: `Entity(_selected_variables_=(self,)).grouped_by`, `Entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 10)
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:625 (Query._compile_)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:92 (test_grouping_already_grouped_by_object_attribute)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:103 (test_distinct_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:328 (test_count_variable_in_grouped_by_variables_selectnig_only_the_count)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:385 (test_max_count_grouped_by_without_explicit_entity)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:662 (test_max_count_all)` (+5 more)

#### `Aggregator._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L101-L116`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L101-L116) (16 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterator[OperationResult]
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`):** Evaluate the symbolic expression and set the operands bindings in the result
according to the evaluation logic of this expression.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterator[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `OperationResult`, `self._child_._evaluate_`, `self._apply_aggregation_function_and_get_bindings_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
- Overridden by: `krrood.entity_query_language.operators.aggregators.CountAll._evaluate__`

#### `Aggregator._apply_aggregation_function_and_get_bindings_`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L119-L128`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L119-L128) (10 LOC)

```python
@abstractmethod
def _apply_aggregation_function_and_get_bindings_(self, *, child_result: OperationResult) -> Iterator[Bindings]
```

**Explanation:** Apply the aggregation function to the results of the child.

**Parameters:**
- `child_result`: `OperationResult` — The result of the child.

**Returns:** `Iterator[Bindings]` — Bindings containing the aggregated result.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.aggregators.Count._apply_aggregation_function_and_get_bindings_`, `krrood.entity_query_language.operators.aggregators.CountRange._apply_aggregation_function_and_get_bindings_`, `krrood.entity_query_language.operators.aggregators.Sum._apply_aggregation_function_and_get_bindings_`, `krrood.entity_query_language.operators.aggregators.Extreme._apply_aggregation_function_and_get_bindings_`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:113 (Aggregator._evaluate__)`

#### `Aggregator._source_root_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L131-L143`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L131-L143) (13 LOC)

```python
@property
def _source_root_(self) -> Any | None
```

**Explanation:** Read-only property returning `root if isinstance(root, Variable) else None`.

**Returns:** `Any | None` — The root `krrood.entity_query_language.core.variable.Variable` this aggregator aggregates over (e.g. the `BankTransaction` behind `max(t.amount_details.amount)`), or `None` when the child is not rooted in a variable.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:95 (aggregation_source_root)`

#### `Aggregator._leaf_attribute_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L146-L164`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L146-L164) (19 LOC)

```python
@property
def _leaf_attribute_(self) -> Any | None
```

**Explanation:** Computes and returns the `_leaf_attribute_` value via `isinstance`.

**Returns:** `Any | None` — The leaf `krrood.entity_query_language.core.mapped_variable.Attribute` of this aggregator's child chain (e.g. the `amount` node behind `max(t.amount_details.amount)`), or `None` when the child is not an attribute chain.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/aggregation_structure.py:85 (aggregation_leaf_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:211 (ConditionAssembler.superlative_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:312 (superlative_aggregation)`, `krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_backend.py:181 (ProbabilisticBackend._resolve_average)`

### Class `Count`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L168-L179`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L168-L179) | **Bases:** `Aggregator[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 14 prod, 0 test

Count the number of child results.

#### `Count._apply_aggregation_function_and_get_bindings_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L173-L179`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L173-L179) (7 LOC)

```python
def _apply_aggregation_function_and_get_bindings_(self, *, child_result: OperationResult) -> Iterator[Bindings]
```

**Explanation (Inherited from `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`):** Apply the aggregation function to the results of the child.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `child_result`: `OperationResult` — The result of the child.

**Returns:** `Iterator[Bindings]` — Bindings containing the aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `len`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`
- Overridden by: `krrood.entity_query_language.operators.aggregators.CountRange._apply_aggregation_function_and_get_bindings_`

### Class `CountAll`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L183-L206`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L183-L206) | **Bases:** `Count[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 12 prod, 0 test

Count all results per group.

Unlike `Count`, this aggregator has no child expression. The per-group row count is
computed and injected by the enclosing
`krrood.entity_query_language.query.operations.GroupedBy` under this aggregator's
identifier, and this node merely surfaces that already-bound value. Because building a query
never has to wire a child onto it, a shared `count_all` can be embedded in several queries
without one corrupting another.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_child_` | `GroupedBy \| None` | `field(init=False, default=None)` | Always `None`; the count of all rows per group is supplied by the grouping rather than by aggregating a child expression. |

#### `CountAll._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L201-L206`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L201-L206) (6 LOC)

```python
def _evaluate__(self, *, sources: OperationResult) -> Iterator[OperationResult]
```

**Explanation:** Surface the per-group row count that the grouping already bound to this aggregator's
identifier.

**Parameters:**
- `sources`: `OperationResult` — The current OperationResult carrying bindings of variables.

**Returns:** `Iterator[OperationResult]` — An Iterator of OperationResult instances containing the bindings resulting from the evaluation of this expression.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `OperationResult`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Aggregator._evaluate__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

### Class `CountRange`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L210-L274`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L210-L274) | **Bases:** `Count[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 3 prod, 0 test

Count concrete matches and return an `int` when there is no uncertainty,
or a closed `SimpleInterval` when `...` (Ellipsis) values exist in the
variable's domain.

If the domain contains no Ellipsis values a plain `int` is
returned.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_original_child_` | `Selectable[T] \| None` | `field(init=False, default=None)` |  |

#### `CountRange.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L222-L224`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L222-L224) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Preserves the unnormalized `self._child_` expression in `self._original_child_` before invoking `super().__post_init__()`. Keeping the original child allows `_count_ellipsis_in_domain_()` to inspect the underlying variable domain for unknown (`...`) entries during evaluation.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._original_child_`
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Aggregator.__post_init__, krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Aggregator.__post_init__`, `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `CountRange._apply_aggregation_function_and_get_bindings_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L226-L258`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L226-L258) (33 LOC)

```python
def _apply_aggregation_function_and_get_bindings_(self, *, child_result: OperationResult) -> Iterator[Bindings]
```

**Explanation:** Computes an uncertainty-aware count from `child_result.value`. It counts `Ellipsis` (`...`) elements in `values` (falling back to `self._count_ellipsis_in_domain_()` if none passed through filters) and subtracts them from `len(values)` to get `concrete_count`. When `ellipsis_count == 0` it yields `{self._id_: concrete_count}`; otherwise it lazily imports `SimpleInterval` and `Bound` from `krrood.random_events.interval` (avoiding a global import for Windows compatibility) and yields a closed interval `[concrete_count, concrete_count + ellipsis_count]`.

**Contract (Docstring):** Count concrete matches and yield an `int` when the count is certain,
or a closed `SimpleInterval` when ellipsis values introduce
uncertainty.

**Parameters:**
- `child_result`: `OperationResult` — The result from the child expression.

**Returns:** `Iterator[Bindings]` — Bindings containing the count or the uncertainty interval.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `SimpleInterval.from_data`, `self._count_ellipsis_in_domain_`, `len`, `sum`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Count._apply_aggregation_function_and_get_bindings_`, `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`

#### `CountRange._count_ellipsis_in_domain_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L260-L274`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L260-L274) (15 LOC)

```python
def _count_ellipsis_in_domain_(self) -> int
```

**Explanation:** Count the number of ellipsis values in the original child expression's
domain.

**Returns:** `int` — The number of ellipsis values in the domain, or zero if there is no child.

**Implementation Details:**
- Key calls: `sum`, `self._original_child_._evaluate_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:241 (CountRange._apply_aggregation_function_and_get_bindings_)`

### Class `EntityAggregator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L278-L331`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L278-L331) | **Bases:** `Aggregator[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 2 prod, 0 test

Entity aggregators are aggregators where the child (the entity to be
aggregated) is a selectable expression.

Also, If given, make use of the key function to extract the value to
be aggregated from the child result.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_child_` | `Selectable[T]` | *(required)* | The child entity to be aggregated. |
| `_default_value_` | `T \| None` | `field(kw_only=True, default=None)` | The default value to be returned if the child results are empty. |
| `_key_function_` | `Callable[[Any], Any] \| None` | `field(kw_only=True, default=None)` | An optional function that extracts the value to be used in the aggregation. |

#### `EntityAggregator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L302-L308`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L302-L308) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Guards construction of an `EntityAggregator` by verifying `isinstance(self._child_, Selectable)` and raising `InvalidChildType` with `correct_child_types=[Selectable]` otherwise. It then sets `self._var_ = self` and delegates to `super().__post_init__()`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._var_`
- Key calls: `super().__post_init__`, `super`, `isinstance`, `InvalidChildType`, `type`
- Raises: `InvalidChildType`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Aggregator.__post_init__, krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Aggregator.__post_init__`, `krrood.entity_query_language.core.base_expressions.UnaryExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`, `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`

#### `EntityAggregator.get_aggregation_result_from_child_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L310-L323`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L310-L323) (14 LOC)

```python
def get_aggregation_result_from_child_result(self, *, result: OperationResult) -> Iterator
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `OperationResult` — The current operation result from the child.

**Returns:** `Iterator` — The aggregated result or the default value if the child result is empty.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.aggregation_function`, `set`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:343 (Sum._apply_aggregation_function_and_get_bindings_)`, `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:379 (Extreme._apply_aggregation_function_and_get_bindings_)`

#### `EntityAggregator.aggregation_function`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L326-L331`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L326-L331) (6 LOC)

```python
@abstractmethod
def aggregation_function(self, *, result: Collection) -> Iterator
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `result`: `Collection` — The child result to be aggregated.

**Returns:** `Iterator` — The aggregated result.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.operators.aggregators.Sum.aggregation_function`, `krrood.entity_query_language.operators.aggregators.Average.aggregation_function`, `krrood.entity_query_language.operators.aggregators.Max.aggregation_function`, `krrood.entity_query_language.operators.aggregators.Min.aggregation_function`, `krrood.entity_query_language.operators.aggregators.MultiMode.aggregation_function`, `krrood.entity_query_language.operators.aggregators.Mode.aggregation_function`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:323 (EntityAggregator.get_aggregation_result_from_child_result)`

### Class `Sum`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L335-L351`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L335-L351) | **Bases:** `EntityAggregator[numbers.Number]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 8 prod, 0 test

Calculate the sum of the child results.

#### `Sum._apply_aggregation_function_and_get_bindings_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L340-L346`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L340-L346) (7 LOC)

```python
def _apply_aggregation_function_and_get_bindings_(self, *, child_result: OperationResult) -> Iterator[dict[uuid.UUID, IntOrFloat | None]]
```

**Explanation (Inherited from `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`):** Apply the aggregation function to the results of the child.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `child_result`: `OperationResult` — The result of the child.

**Returns:** `Iterator[dict[uuid.UUID, IntOrFloat | None]]` — Bindings containing the aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_aggregation_result_from_child_result`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`

#### `Sum.aggregation_function`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L348-L351`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L348-L351) (4 LOC)

```python
def aggregation_function(self, *, result: Collection[IntOrFloat]) -> Iterator[IntOrFloat]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Collection[IntOrFloat]` — The child result to be aggregated.

**Returns:** `Iterator[IntOrFloat]` — The aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function`
- Overridden by: `krrood.entity_query_language.operators.aggregators.Average.aggregation_function`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:363 (Average.aggregation_function)`

### Class `Average`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L355-L364`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L355-L364) | **Bases:** `Sum` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 11 prod, 0 test

Calculate the average of the child results.

#### `Average.aggregation_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L360-L364`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L360-L364) (5 LOC)

```python
def aggregation_function(self, *, result: Collection[IntOrFloat]) -> Iterator[IntOrFloat]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Collection[IntOrFloat]` — The child result to be aggregated.

**Returns:** `Iterator[IntOrFloat]` — The aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Delegates partially to `super()`.
- Key calls: `super().aggregation_function`, `super`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Sum.aggregation_function, krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Sum.aggregation_function`, `krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function`

### Class `Extreme`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L368-L384`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L368-L384) | **Bases:** `EntityAggregator[T]`, `ABC` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 6 prod, 0 test

Find and return the extreme value among the child results.

If given, make use of the key function to extract the value to be
compared.

#### `Extreme._apply_aggregation_function_and_get_bindings_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L376-L384`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L376-L384) (9 LOC)

```python
def _apply_aggregation_function_and_get_bindings_(self, *, child_result: OperationResult) -> Iterator[Bindings]
```

**Explanation (Inherited from `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`):** Apply the aggregation function to the results of the child.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `child_result`: `OperationResult` — The result of the child.

**Returns:** `Iterator[Bindings]` — Bindings containing the aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_aggregation_result_from_child_result`, `child_result.bindings.copy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.Aggregator._apply_aggregation_function_and_get_bindings_`

### Class `Max`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L388-L397`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L388-L397) | **Bases:** `Extreme[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 7 prod, 0 test

Find and return the maximum value among the child results.

If given, make use of the key function to extract the value to be
compared.

#### `Max.aggregation_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L396-L397`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L396-L397) (2 LOC)

```python
def aggregation_function(self, *, result: Iterable) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Iterable` — The child result to be aggregated.

**Returns:** `Iterator[T]` — The aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function`

### Class `Min`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L401-L410`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L401-L410) | **Bases:** `Extreme[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 7 prod, 0 test

Find and return the minimum value among the child results.

If given, make use of the key function to extract the value to be
compared.

#### `Min.aggregation_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L409-L410`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L409-L410) (2 LOC)

```python
def aggregation_function(self, *, result: Iterable) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Iterable` — The child result to be aggregated.

**Returns:** `Iterator[T]` — The aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `min`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function`

### Class `MultiMode`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L414-L425`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L414-L425) | **Bases:** `Extreme[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 5 prod, 0 test

Find and return all the equivalent mode values among the child results.

Similar to `statistics.multimode`, see
its documentation for more details: https://docs.python.org/3/library/statistics.html#statistics.multimode.

#### `MultiMode.aggregation_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L422-L425`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L422-L425) (4 LOC)

```python
def aggregation_function(self, *, result: Iterable) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Iterable` — The child result to be aggregated.

**Returns:** `Iterator[T]` — The aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `counter.items`, `max`, `counter.values`, `Counter`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function`

### Class `Mode`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L429-L438`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L429-L438) | **Bases:** `Extreme[T]` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 5 prod, 0 test

Find and return the mode value among the child results.

Same as {py:class}`MultiMode`, but only returns the first mode value
found.

#### `Mode.aggregation_function`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py:L437-L438`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/aggregators.py#L437-L438) (2 LOC)

```python
def aggregation_function(self, *, result: Iterable) -> Iterator[T]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Iterable` — The child result to be aggregated.

**Returns:** `Iterator[T]` — The aggregated result.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `statistics.mode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.operators.aggregators.EntityAggregator.aggregation_function`
