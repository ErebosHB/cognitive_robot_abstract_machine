[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.clauses.composer`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py) (100 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ClauseComposer`, the unified facade used by query and aggregation assemblers to render subject `restriction`, `grouped_by`, `having`, and `ordered_by` clauses consistently.

## Contents

- **Classes:** [`ClauseComposer`](#class-clausecomposer) (4 methods)

## Classes

### Class `ClauseComposer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:L29-L100`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py#L29-L100) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

The single place that knows *which* assembler renders a query/aggregation body's
clauses — the subject restriction, GROUP BY, HAVING, ORDER BY — and *how* to call
them.

A body assembler asks the composer for a clause (a plan fact it legitimately knows
it has) and decides its *placement* (selection modifier, block item, inline part) —
its own structural form. It never names or constructs the per-clause assemblers
itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `RuleContext` | *(required)* | The per-node context (recursion entry and microplanning services) the clause assemblers are built with. |

#### `ClauseComposer.restriction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:L47-L65`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py#L47-L65) (19 LOC)

```python
def restriction(self, *, plan: QueryPlan, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> RestrictionFragments | None
```

**Explanation:** `None` when the query has no groupable subject restriction. The predicate agrees with
*number* — a plural subject gives *"whose salaries are …"*.

Within the shown sentence this routes to and supplies only the trailing restriction span
*"whose battery is greater than 50"*; the leading *"Find a Robot"* comes from the assembler:

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `plan`: `QueryPlan`
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `RestrictionFragments | None` — The placed subject-restriction pieces (superlatives / whose / residual), or

**Implementation Details:**
- Key calls: `as_subject_restrictions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:115 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:800 (QueryAssembler._apply_subject_restrictions)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:849 (QueryAssembler._as_noun)`

#### `ClauseComposer.grouped_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:L67-L79`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py#L67-L79) (13 LOC)

```python
def grouped_by(self, *, node: Query) -> VerbalizationFragment | None
```

**Explanation:** It routes to the grouped-by assembler for the grouping span; in this fronted report that span
surfaces as the leading *"For each department, report"* frame:

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     a(set_of(employee.department, sum(employee.salary)).grouped_by(employee.department))
... )
'For each department, report the sum of salaries of Employees'

**Parameters:**
- `node`: `Query`

**Returns:** `VerbalizationFragment | None` — The *"grouped by …"* clause, or `None` when the query has no GROUP BY.

**Implementation Details:**
- Key calls: `GroupedByAssembler(context=self.context).clause`, `GroupedByAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 10)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:902 (QueryAssembler._trailing_clauses)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:92 (test_grouping_already_grouped_by_object_attribute)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:103 (test_distinct_sum)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:328 (test_count_variable_in_grouped_by_variables_selectnig_only_the_count)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:385 (test_max_count_grouped_by_without_explicit_entity)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:662 (test_max_count_all)` (+5 more)

#### `ClauseComposer.having`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:L81-L88`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py#L81-L88) (8 LOC)

```python
def having(self, *, node: Query) -> VerbalizationFragment | None
```

**Explanation:** It routes to the having assembler for the trailing *"where the sum is greater than 30000"*
span. A grouped report fronts its HAVING onto the group key instead (*"For each department
whose …"*), so this trailing form is used for a constrained aggregation scope.

**Parameters:**
- `node`: `Query`

**Returns:** `VerbalizationFragment | None` — The trailing *"where …"* HAVING clause, or `None` when the query has no HAVING.

**Implementation Details:**
- Key calls: `HavingAssembler(context=self.context).clause`, `HavingAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 36)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:124 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:905 (QueryAssembler._trailing_clauses)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:215 (test_having_with_max)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:453 (test_average_with_condition)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:475 (test_multiple_aggregations_per_group_on_different_variables)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:494 (test_multiple_aggregations_per_group_on_same_variable)`, `test/krrood_test/test_eql/test_core/test_aggregations.py:519 (test_having_node_hierarchy)` (+31 more)

#### `ClauseComposer.ordered_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:L90-L100`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py#L90-L100) (11 LOC)

```python
def ordered_by(self, *, node: Query) -> VerbalizationFragment | None
```

**Explanation:** It routes to the ordered-by assembler, which contributes only the trailing *"ordered by their
salaries from lowest to highest"* span after the *"Report Employees"* selection:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).ordered_by(variable=employee.salary)))
'Report Employees ordered by their salaries from lowest to highest'

**Parameters:**
- `node`: `Query`

**Returns:** `VerbalizationFragment | None` — The *"ordered by …"* clause, or `None` when the query has no ORDER BY.

**Implementation Details:**
- Key calls: `OrderedByAssembler(context=self.context).clause`, `OrderedByAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 11, tests: 15)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:906 (QueryAssembler._trailing_clauses)`
- Test references: `test/krrood_test/test_eql/test_core/test_aggregations.py:603 (test_order_by_aggregation)`, `test/krrood_test/test_eql/test_core/test_queries.py:1070 (test_distinct_with_order_by)`, `test/krrood_test/test_eql/test_match.py:511 (test_ordered_by_a_forwarded_attribute_orders_the_results)`, `test/krrood_test/test_eql/test_match.py:529 (test_every_query_modifier_returns_the_match)`, `test/krrood_test/test_eql/test_typing/quantifier_overloads_fixture.py:78 (<module>)` (+10 more)
