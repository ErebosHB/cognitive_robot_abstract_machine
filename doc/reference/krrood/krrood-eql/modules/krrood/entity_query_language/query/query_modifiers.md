[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.query_modifiers`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py) (99 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Declares the `HasQueryModifiers` abstract interface specifying the shared fluent query-narrowing methods (`where`, `having`, `ordered_by`, `distinct`, `grouped_by`, `limit`) implemented consistently by both `Query` and `Match`.

> **Module docstring:** The modifiers that narrow and shape a query's results.

Both a `krrood.entity_query_language.query.query.Query` and a
`krrood.entity_query_language.query.match.Match` are written by narrowing them
step by step, so the verbs that do the narrowing are declared here once instead of
being a convention each class is trusted to have followed.

## Contents

- **Classes:** [`HasQueryModifiers`](#class-hasquerymodifiers) (6 methods)

## Classes

### Class `HasQueryModifiers`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L23-L99`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L23-L99) | **Bases:** `Generic[T]`, `ABC` | **Class references:** 4 prod, 3 test

Something whose results can be narrowed and shaped by the query modifiers.

Every modifier returns the receiver, so a chain stays on the object it started on.
The return type is the instance-mimicking union the rest of the language uses: the
receiver also stands for the value of type `T` it describes, so a chain may end in
that value's own attributes.

#### `HasQueryModifiers.where`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L34-L41`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L34-L41) (8 LOC)

```python
@abstractmethod
def where(self, *conditions: ConditionType) -> T | Self
```

**Explanation:** Abstract modifier contract declared on `HasQueryModifiers` (implemented by `Query`, `Match`, and result quantifiers) to attach conjunctive filtering `*conditions` and return the receiver for fluent chaining.

**Contract (Docstring):** Constrain the described object by conditions, chained using AND.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions the described object must satisfy.

**Returns:** `T | Self` — The receiver.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (43 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 148, tests: 89)
- Overridden by: `krrood.entity_query_language.query.match.Match.where`, `krrood.entity_query_language.query.query.Query.where`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/datasets.py:441 (GasSource.splits)`, `experiments/src/experiments/ormatic_experiments/reliability.py:245 (reliability_experiment)`, `experiments/src/experiments/probabilistic_circuit_experiments/gaussian_mixture_benchmark.py:93 (Dataset.load)`, `experiments/src/experiments/querying.py:287 (_q_what_did_you_do)`, `experiments/src/experiments/querying.py:303 (_q_walk_through_in_order)`, `experiments/src/experiments/querying.py:315 (_q_total_duration)` (+142 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/dependent_bits.py:85 (DependentBits.rows)`, `test/krrood_probabilistic_models_test/test_learning/test_learn_sum_product_network/test_learn_sum_product_network.py:303 (test_one_cluster_without_independence_factorizes_fully)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:357 (test_training_with_weight_decay_keeps_zero_probability_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:103 (test_log_probabilities_of_states)`, `test/krrood_probabilistic_models_test/test_tensorized/test_probability_table.py:119 (test_restricted_and_normalized)` (+84 more)

#### `HasQueryModifiers.having`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L44-L51`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L44-L51) (8 LOC)

```python
@abstractmethod
def having(self, *conditions: ConditionType) -> T | Self
```

**Explanation:** Constrain the grouped results by conditions, chained using AND.

**Parameters:**
- `*conditions`: `ConditionType` — The conditions a group must satisfy.

**Returns:** `T | Self` — The receiver.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 36)
- Overridden by: `krrood.entity_query_language.query.match.Match.having`, `krrood.entity_query_language.query.query.Query.having`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:627 (Query._compile_)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:934 (EQLTranslator._apply_clauses)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:215 (test_having_with_max)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:453 (test_average_with_condition)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:475 (test_multiple_aggregations_per_group_on_different_variables)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:494 (test_multiple_aggregations_per_group_on_same_variable)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:519 (test_having_node_hierarchy)` (+31 more)

#### `HasQueryModifiers.ordered_by`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L54-L69`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L54-L69) (16 LOC)

```python
@abstractmethod
def ordered_by(self, *, variable: Selectable[T] | Any, descending: bool=False, key: Callable | None=None) -> T | Self
```

**Explanation:** Abstract modifier contract on `HasQueryModifiers` specifying fluent result ordering by a symbolic `variable`, `descending` flag, and optional `key` extractor, returning the receiver for chaining across `Query` and `Match`.

**Contract (Docstring):** Order the results by the given expression.

**Parameters:**
- `variable`: `Selectable[T] | Any` — The expression to order by.
- `descending`: `bool` = `False` — Whether to order the results in descending order.
- `key`: `Callable | None` = `None` — A function to extract the key from the expression's value.

**Returns:** `T | Self` — The receiver.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (10 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 11, tests: 15)
- Overridden by: `krrood.entity_query_language.query.match.Match.ordered_by`, `krrood.entity_query_language.query.query.Query.ordered_by`
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:286 (_q_what_did_you_do)`, `experiments/src/experiments/querying.py:302 (_q_walk_through_in_order)`, `experiments/src/experiments/querying.py:329 (_q_duration_per_step)`, `experiments/src/experiments/querying.py:397 (_q_longest_step)`, `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `experiments/src/experiments/sage_10k/demos.py:300 (Sage10kTVStudioDemo.book_to_pick)` (+5 more)
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:603 (test_order_by_aggregation)`, `test/krrood_test/test_eql/test_core/test_queries.py:1070 (test_distinct_with_order_by)`, `test/krrood_test/test_eql/test_match.py:511 (test_ordered_by_a_forwarded_attribute_orders_the_results)`, `test/krrood_test/test_eql/test_match.py:529 (test_every_query_modifier_returns_the_match)`, `test/krrood_test/test_eql/test_typing/quantifier_overloads_fixture.py:78 (<module>)` (+10 more)

#### `HasQueryModifiers.distinct`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L72-L79`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L72-L79) (8 LOC)

```python
@abstractmethod
def distinct(self, *on: Selectable | Any) -> T | Self
```

**Explanation:** Abstract modifier contract on `HasQueryModifiers` requiring subclasses to deduplicate results across the given `*on` expressions (or the default selection when omitted) and return the receiver.

**Contract (Docstring):** Keep only results that differ in the given expressions.

**Parameters:**
- `*on`: `Selectable | Any` — The expressions the results must differ in; the selection by default.

**Returns:** `T | Self` — The receiver.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 2)
- Overridden by: `krrood.entity_query_language.query.match.Match.distinct`, `krrood.entity_query_language.query.query.Query.distinct`
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:945 (Sage10kPreprocessingRun._discover_shelves_and_rooms)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:852 (distinct)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:636 (Query._compile_)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:956 (EQLTranslator._apply_clauses)`
- Test references: `test/krrood_test/test_eql/test_match.py:535 (test_every_query_modifier_returns_the_match)`, `test/krrood_test/test_ormatic/test_eql.py:488 (test_translate_distinct)`

#### `HasQueryModifiers.grouped_by`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L82-L89`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L82-L89) (8 LOC)

```python
@abstractmethod
def grouped_by(self, *variables_to_group_by: Selectable | Any) -> T | Self
```

**Explanation:** Abstract modifier contract on `HasQueryModifiers` requiring subclasses to partition result rows by `*variables_to_group_by` and return the receiver.

**Contract (Docstring):** Group the results by the given expressions.

**Parameters:**
- `*variables_to_group_by`: `Selectable | Any` — The expressions to group the results by.

**Returns:** `T | Self` — The receiver.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 10)
- Overridden by: `krrood.entity_query_language.query.match.Match.grouped_by`, `krrood.entity_query_language.query.query.Query.grouped_by`
- Polymorphic/dynamic production references: `experiments/src/experiments/querying.py:411 (_q_status_breakdown)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:625 (Query._compile_)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:92 (test_grouping_already_grouped_by_object_attribute)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:103 (test_distinct_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:328 (test_count_variable_in_grouped_by_variables_selectnig_only_the_count)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:385 (test_max_count_grouped_by_without_explicit_entity)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:662 (test_max_count_all)` (+5 more)

#### `HasQueryModifiers.limit`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py:L92-L99`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/query_modifiers.py#L92-L99) (8 LOC)

```python
@abstractmethod
def limit(self, *, n: int) -> T | Self
```

**Explanation:** Abstract modifier contract on `HasQueryModifiers` requiring subclasses to cap yielded results to at most `n` items and return the receiver.

**Contract (Docstring):** Return at most `n` results.

**Parameters:**
- `n`: `int` — The maximum number of results to return.

**Returns:** `T | Self` — The receiver.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 30)
- Overridden by: `krrood.entity_query_language.query.match.Match.limit`, `krrood.entity_query_language.query.query.Query.limit`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/training_environments/training_environment.py:234 (MoveToReachTrainingEnvironment.setup_episode)`, `experiments/src/experiments/confidence_aware_eql/data_generation.py:57 (MassDistribution.generate_objects)`, `experiments/src/experiments/ormatic_experiments/reliability.py:98 (_random_navigate_action)`, `experiments/src/experiments/querying.py:397 (_q_longest_step)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:638 (Query._compile_)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:953 (EQLTranslator._apply_clauses)`
- Test references: `test/coraplex_test/test_designator/test_underspecified_designator.py:724 (test_a_step_keeps_its_own_limit_over_the_contexts)`, `test/cramph_test/test_statechart/test_statement_node.py:186 (test_the_limit_of_a_statement_outranks_the_default_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:982 (test_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:983 (test_limit)`, `test/krrood_test/test_eql/test_core/test_queries.py:984 (test_limit)` (+25 more)
