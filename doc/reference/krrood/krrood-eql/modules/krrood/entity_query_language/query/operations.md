[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.operations`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py) (286 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 16 total functions/methods (15 active, 0 test-only, 1 unreferenced)

## Overview

Implements executable query pipeline operators compiled from builders: `Where` (row-level condition filtering), `GroupedBy` (bucketing cartesian-product rows by hashable group keys, tracking group row counts, seeding empty global groups, and injecting `CountAll` bindings), and `Having` (post-grouping filter over aggregated buckets).

> **Module docstring:** Query operations for the Entity Query Language.

This module implements core query operations such as filtering (Where/Having), grouping, and ordering over
symbolic expressions and their aggregated results.

## Contents

- **Classes:** [`Where`](#class-where) (2 methods), [`Having`](#class-having) (3 methods), [`GroupedBy`](#class-groupedby) (11 methods)

## Classes

### Class `Where`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L50-L67`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L50-L67) | **Bases:** `Filter`, `UnaryExpression` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 7 prod, 0 test

A symbolic expression that represents the `where()` statement of `QueryObjectDescriptor`. It is used to filter
ungrouped data. Is constructed through the `Where()` method of the `QueryObjectDescriptor`.

#### `Where.condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L57-L58`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L57-L58) (2 LOC)

```python
@property
def condition(self) -> SymbolicExpression
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.Filter.condition`):** The conditions expression that generates the valid bindings that satisfy the
constraints.

Read-only property returning `self._child_`.

**Returns:** `SymbolicExpression` — Returns `self._child_`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Filter.condition`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:948 (QueryAssembler.inline_noun)`

#### `Where._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L60-L67`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L60-L67) (8 LOC)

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
- Key calls: `self._evaluate_child_as_condition_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

### Class `Having`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L71-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L71-L110) | **Bases:** `Filter`, `BinaryExpression` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 5 prod, 0 test

A symbolic having expression that can be used to filter the grouped results of a query.
Is constructed through the `QueryObjectDescriptor` using the `having()` method.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `GroupedBy` | *(required)* | The grouped by expression that is used to group the results of the query. This is a child of the Having expression. As the results need to be grouped before filtering. |
| `right` | `SymbolicExpression` | *(required)* | The condition expression that is used to filter the grouped results of the query. |

#### `Having.condition`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L88-L89`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L88-L89) (2 LOC)

```python
@property
def condition(self) -> SymbolicExpression
```

**Explanation (Inherited from `krrood.entity_query_language.core.base_expressions.Filter.condition`):** The conditions expression that generates the valid bindings that satisfy the
constraints.

Read-only property returning `self.right`.

**Returns:** `SymbolicExpression` — Returns `self.right`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Filter.condition`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:107 (Having._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:203 (HavingAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:595 (QueryAssembler._for_each_header)`

#### `Having.grouped_by`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L92-L93`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L92-L93) (2 LOC)

```python
@property
def grouped_by(self) -> GroupedBy
```

**Explanation:** Typed alias property returning `self.left`, the upstream `GroupedBy` node whose grouped `OperationResult` stream is filtered by this `Having` clause.

**Returns:** `GroupedBy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:105 (Having._evaluate__)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:525 (test_having_node_hierarchy)`

#### `Having._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L95-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L95-L110) (16 LOC)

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
- Key calls: `self._build_operation_result_with_truth_`, `self.grouped_by._evaluate_`, `self._evaluate_child_as_condition_`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

### Class `GroupedBy`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L120-L286`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L120-L286) | **Bases:** `MultiArityExpressionThatPerformsACartesianProduct` | **Decorators:** `@dataclass(kw_only=True, eq=False, repr=False)` | **Class references:** 16 prod, 2 test

This operation groups the results of a query by specific variables. This is useful for aggregating results
separately for each group.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aggregators` | `tuple[Aggregator, ...]` | `field(default_factory=tuple)` | The aggregators to apply to the grouped results. |
| `variables_to_group_by` | `tuple[Selectable, ...]` | `()` | The variables to group the results by their values. |

#### `GroupedBy._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L135-L161`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L135-L161) (27 LOC)

```python
def _evaluate__(self, *, sources: OperationResult | None=None) -> Iterator[OperationResult]
```

**Explanation:** Executes a `GROUP BY` operation over incoming `sources`. First validates that any aggregator applied directly to a grouped-by variable is a `Count` (raising `UnsupportedAggregationOfAGroupedByVariable` otherwise), collects group buckets and row counts via `get_groups_and_group_key_count`, injects counts for `count_occurrences_of_group_keys` and every `CountAll` aggregator into each group's bindings, and yields each group's `OperationResult`.

**Contract (Docstring):** Generate results grouped by the specified variables in the grouped_by clause.

**Parameters:**
- `sources`: `OperationResult | None` = `None` — The current bindings.

**Returns:** `Iterator[OperationResult]` — An iterator of OperationResult objects, each representing a group of child results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `groups.values`, `groups.items`, `self.get_groups_and_group_key_count`, `any`, `isinstance`, `UnsupportedAggregationOfAGroupedByVariable`
- Raises: `UnsupportedAggregationOfAGroupedByVariable`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`

#### `GroupedBy.get_groups_and_group_key_count`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L163-L199`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L163-L199) (37 LOC)

```python
def get_groups_and_group_key_count(self, *, sources: OperationResult | None) -> tuple[GroupBindings, dict[GroupKey, int]]
```

**Explanation:** Partitions the cartesian-product stream `self._evaluate_product_(sources=sources)` into buckets keyed by the hashable tuple of `variables_to_group_by` values (`ensure_hashable`). Increments `group_key_count[group_key]`, accumulates bindings per bucket via `update_group_from_bindings`, and when no rows match, synthesizes a single empty group keyed by `()` with `[]` seeded for each non-`CountAll` aggregator's child so bare global aggregations (e.g., `count(x) == 0`) still produce one row.

**Contract (Docstring):** Create a dictionary of groups and a dictionary of group keys to their corresponding counts starting from the
initial bindings, then applying the constraints in the where expression then grouping by the variables in the
grouped_by clause.

**Parameters:**
- `sources`: `OperationResult | None` — The initial bindings.

**Returns:** `tuple[GroupBindings, dict[GroupKey, int]]` — A tuple containing the dictionary of groups and the dictionary of group keys to their corresponding counts.

**Implementation Details:**
- Key calls: `len`, `isinstance`, `self._evaluate_product_`, `tuple`, `ensure_hashable`, `self.update_group_from_bindings`, `defaultdict`, `OperationResult`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:151 (GroupedBy._evaluate__)`

#### `GroupedBy.get_group_key`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L202-L207`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L202-L207) (6 LOC)

```python
@lru_cache
def get_group_key(self, *, result_values: frozenset[uuid.UUID]) -> GroupKey
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result_values`: `frozenset[uuid.UUID]` — The values of the variables to group by in the current result.

**Returns:** `GroupKey` — A tuple of the values of the variables to group by representing a group key.

**Implementation Details:**
- Key calls: `tuple`, `ensure_hashable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GroupedBy.update_group_from_bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L209-L224`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L209-L224) (16 LOC)

```python
def update_group_from_bindings(self, *, group: OperationResult, results: Bindings)
```

**Explanation:** Updates the group with the given results.

**Parameters:**
- `group`: `OperationResult` — The group to be updated.
- `results`: `Bindings` — The results to be added to the group.

**Implementation Details:**
- Key calls: `results.items`, `self.is_already_grouped`, `is_iterable`, `group[id_].append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:186 (GroupedBy.get_groups_and_group_key_count)`

#### `GroupedBy.is_already_grouped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L227-L233`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L227-L233) (7 LOC)

```python
@memoize
def is_already_grouped(self, *, var_id: uuid.UUID) -> bool
```

**Explanation:** Checks whether the expression identified by `var_id` is functionally determined by a single grouping key—specifically when `len(self.variables_to_group_by) == 1` and the resolved expression is a `MappedVariable` whose direct `_child_` is that grouping variable. Prevents wrapping already-single-valued attributes of a grouped object in redundant lists.

**Parameters:**
- `var_id`: `uuid.UUID`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `len`, `isinstance`, `self._get_expression_by_id_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:219 (GroupedBy.update_group_from_bindings)`

#### `GroupedBy.count_occurrences_of_group_keys`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L236-L247`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L236-L247) (12 LOC)

```python
@cached_property
def count_occurrences_of_group_keys(self) -> Count | None
```

**Explanation:** Cached property returning `next((agg for agg in self.aggregators_of_grouped_by_variables if isinstance(agg, Count)), None)`.

**Returns:** `Count | None` — The first Count aggregator that is counting occurrences of group keys, if any.

**Implementation Details:**
- Key calls: `next`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:155 (GroupedBy._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:154 (GroupedBy._evaluate__)`

#### `GroupedBy._aggregators_of_type_count_all_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L250-L254`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L250-L254) (5 LOC)

```python
@cached_property
def _aggregators_of_type_count_all_(self) -> tuple[CountAll, ...]
```

**Explanation:** Cached property returning `tuple((agg for agg in self.aggregators if isinstance(agg, CountAll)))`.

**Returns:** `tuple[CountAll, ...]` — The aggregators that count all rows per group.

**Implementation Details:**
- Key calls: `tuple`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:158 (GroupedBy._evaluate__)`

#### `GroupedBy.aggregators_of_grouped_by_variables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L257-L267`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L257-L267) (11 LOC)

```python
@cached_property
def aggregators_of_grouped_by_variables(self)
```

**Explanation:** Cached property returning `[var for var in self.aggregators if var._child_ is not None and var._child_._id_ in self.ids_of_variables_to_group_by]`.

**Returns:** A list of the aggregators that are aggregating over expressions having variables that are in the grouped_by clause.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:507 (UnsupportedAggregationOfAGroupedByVariable.error_message)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:147 (GroupedBy._evaluate__)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:243 (GroupedBy.count_occurrences_of_group_keys)`

#### `GroupedBy.ids_of_variables_to_group_by`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L270-L274`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L270-L274) (5 LOC)

```python
@cached_property
def ids_of_variables_to_group_by(self) -> tuple[uuid.UUID, ...]
```

**Explanation:** Cached property returning `tuple((var._id_ for var in self.variables_to_group_by))`.

**Returns:** `tuple[uuid.UUID, ...]` — A tuple of the binding IDs of the variables to group by.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/builders.py:209 (HavingBuilder.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:217 (GroupedBy.update_group_from_bindings)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:232 (GroupedBy.is_already_grouped)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:266 (GroupedBy.aggregators_of_grouped_by_variables)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:84 (test_group_key_root_ids_are_the_keys_chain_roots)`

#### `GroupedBy.group_key_root_ids`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L277-L282`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L277-L282) (6 LOC)

```python
@cached_property
def group_key_root_ids(self) -> set[uuid.UUID]
```

**Explanation:** Cached property returning `root_variable_ids(self.variables_to_group_by)`.

**Returns:** `set[uuid.UUID]` — The ids of the distinct `Variable` chain-roots of the group-by keys (e.g. for a key `employee.department` the root is the `employee` variable).

**Implementation Details:**
- Key calls: `root_variable_ids`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:79 (GroupedByPlanner.plan)`
- Test references: `test/krrood_test/test_eql/test_expression_structure.py:83 (test_group_key_root_ids_are_the_keys_chain_roots)`, `test/krrood_test/test_eql/test_expression_structure.py:96 (test_aggregated_selections_excludes_group_keys)`

#### `GroupedBy._name_`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py:L285-L286`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/operations.py#L285-L286) (2 LOC)

```python
@property
def _name_(self) -> str
```

**Explanation:** Read-only property returning `f"{self.__class__.__name__}({', '.join([var._name_ for var in self.variables_to_group_by])})"`.

**Returns:** `str` — The name of this symbolic expression.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `krrood.entity_query_language.core.base_expressions.MultiArityExpression._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/exceptions.py:418 (UnselectedQueryVariable.suggest_correction)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:1098 (Query._name_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:215 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:200 (QueryGraph.get_expression_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/query_graph.py:198 (QueryGraph.get_expression_name)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:526 (test_having_node_hierarchy)`
