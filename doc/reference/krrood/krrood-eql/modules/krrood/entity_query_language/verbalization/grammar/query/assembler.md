[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.query.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py) (954 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 35 total functions/methods (35 active, 0 test-only, 0 unreferenced)

## Overview

Central query verbalization assembler (954 LOC) implementing `QueryAssembler` for top-level `Entity`, nested `Entity`, inline chain-root `Entity`, and `SetOf` queries. Handles plain searches, `the(...)` unique queries, grouped `'For each ..., report ...'` reports, aggregate-ranked reports, `'Report, for the top N ..., their ...'` set-of reframings, subject restrictions, and canonical trailing clauses.

## Contents

- **Classes:** [`QueryAssembler`](#class-queryassembler) (35 methods)

## Classes

### Class `QueryAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L67-L954`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L67-L954) | **Bases:** `Assembler[Query, QueryPlan]` | **Class references:** 5 prod, 0 test

Realise a query / nested-entity / set-of from its query plan into the *"Find … such that …
grouped by … having … ordered by …"* block (and the nested noun-phrase form).

It dispatches on the selection shape, builds the selection and its restrictions, and combines
the trailing clauses. Coreference is resolved later: the assembler emits referring noun
phrases and subject-scope markers, and a document-order pass decides first/subsequent/pronoun
afterwards :cite:p:`reiter2000building`.

Reference: :cite:t:`gatt2009simplenlg` — surface realisation.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

#### `QueryAssembler.realize`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L88-L108`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L88-L108) (21 LOC)

```python
def realize(self, *, node: Query, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** It is the dispatch entry: it picks the handler for the plan's selection shape, which for the
plain-variable subject of the class example assembles the whole *"Find a Robot whose battery
is greater than 50"*.

**Parameters:**
- `node`: `Query` — The query being rendered.
- `plan`: `QueryPlan` — The query plan.

**Returns:** `VerbalizationFragment` — The top-level imperative form *"Find X such that …"*, dispatched on the selection shape.

**Implementation Details:**
- Key calls: `handlers[plan.kind]`, `self._assemble_grouped_report`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`

#### `QueryAssembler._realize_entity_selector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L110-L127`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L110-L127) (18 LOC)

```python
def _realize_entity_selector(self, *, node: Query, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** It handles the entity-selector shape: the selection is rendered as a noun and wrapped in the
query body, so here the whole result is just *"Find a Task"*:

>>> verbalize_expression(an(entity(an(entity(variable(Task, []))))))
'Find a Task'

**Parameters:**
- `node`: `Query`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — *"Find <a Robot where …> such that …"* — the selected variable is itself an entity.

**Implementation Details:**
- Key calls: `self._query_body`, `self._where_clause`, `self._as_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:104 (QueryAssembler.realize)`

#### `QueryAssembler._realize_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L129-L140`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L129-L140) (12 LOC)

```python
def _realize_empty(self, *, node: Query, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** > **Note:** Unreachable through the public API: `entity()` always carries a selected
    variable, so a query never plans to `SelectionKind.EMPTY`.

**Parameters:**
- `node`: `Query`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — *"Find entities such that …"* — no selected variable (the fallback form).

**Implementation Details:**
- Key calls: `self._query_body`, `FallbackNouns.ENTITY.plural_fragment`, `self._where_clause`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:105 (QueryAssembler.realize)`

#### `QueryAssembler.assemble_nested`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L142-L161`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L142-L161) (20 LOC)

```python
def assemble_nested(self, *, node: Query) -> VerbalizationFragment
```

**Explanation:** In the shown sentence it contributes only the inner noun *"a Task"*; the enclosing *"Find a
Worker whose tasks contains …"* belongs to the outer top-level query:

>>> worker = variable(Worker, [])
>>> verbalize_expression(
...     an(entity(worker).where(contains(worker.tasks, an(entity(variable(Task, []))))))
... )
'Find a Worker whose tasks contains a Task'

**Parameters:**
- `node`: `Query` — The nested entity.

**Returns:** `VerbalizationFragment` — The noun-phrase form for a nested entity (never emits *"Find …"*).

**Implementation Details:**
- Key calls: `self._as_noun`, `AggregationValueAssembler(context=self.context).realize`, `AggregationValueAssembler`, `self.plan`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:91 (NestedEntityRule.build)`

#### `QueryAssembler.assemble_set_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L163-L194`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L163-L194) (32 LOC)

```python
def assemble_set_of(self, *, node: SetOf) -> VerbalizationFragment
```

**Explanation:** Top-level dispatcher that verbalizes a `SetOf` query according to its computed `QueryPlan`. Routes ranked reports to `_assemble_ranked_report`, grouped reports to `_assemble_grouped_report`, bare aggregation reports to `_assemble_aggregation_report`, ungrouped ranked set-ofs to `_assemble_ranked_set_of`, and plain multi-variable searches to `_query_body`.

**Contract (Docstring):** It selects the set-of surface from the plan; the plain search shown has no report or ranking,
so it assembles the whole *"Find a Robot and a Task"*:

>>> verbalize_expression(an(set_of(variable(Robot, []), variable(Task, []))))
'Find a Robot and a Task'

**Parameters:**
- `node`: `SetOf` — The set-of query.

**Returns:** `VerbalizationFragment` — *"Find v1 and v2 such that …"* for a search; *"Report <columns>"* / *"For each <keys>, report <columns>"* for an aggregation report; *"Report v1 and v2 ordered by …"* (plural) for an ordered listing.

**Implementation Details:**
- Key calls: `self._query_body`, `self._set_of_selection`, `self._where_clause`, `self._set_of_header`, `self._assemble_ranked_set_of`, `self._assemble_aggregation_report`, `self._assemble_grouped_report`, `self._assemble_ranked_report`, `self.plan`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:115 (SetOfRule.build)`

#### `QueryAssembler._assemble_ranked_report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L196-L247`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L196-L247) (52 LOC)

```python
def _assemble_ranked_report(self, *, node: SetOf, plan: QueryPlan, report: ReportPlan) -> VerbalizationFragment
```

**Explanation:** Reframes a grouped or aggregated `SetOf` report ranked by an aggregate column as `'For the [cardinal] <entity(ies)> with the highest/lowest <aggregate>, report <columns>'`. Falls back to `_assemble_ranked_set_of` if the tuple lacks a single `_tuple_subject` or ranked aggregate column; otherwise introduces the singular or plural `subject_noun` with `referent_id` so subsequent columns pronominalize cleanly.

**Contract (Docstring):** *"For the <entity> with the highest <aggregate>, report <columns>"* (singular for
`limit(1)`, *"the three <entities> with the highest …"* for `n > 1`). Naming the entity
first lets the columns pronominalise to it (*"its period"*) and the aggregate, named once in
the frame, reduce to *"the sum"* in the body. A ranking by a plain attribute (or a tuple with
no single root) keeps the attribute-keyed reframe, which already names its basis.

**Parameters:**
- `node`: `SetOf`
- `plan`: `QueryPlan`
- `report`: `ReportPlan`

**Returns:** `VerbalizationFragment` — a grouped/aggregated report whose rows are ranked *by an aggregate* — framed as

**Implementation Details:**
- Key calls: `self._query_body`, `self._selections.prose`, `self._where_clause`, `PhraseFragment`, `self._sentence_initial`, `Keywords.FOR.as_fragment`, `Punctuation.COMMA.as_fragment`, `Keywords.REPORT.as_fragment`, `NounPhrase`, `RoleFragment.for_variable` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:179 (QueryAssembler.assemble_set_of)`

#### `QueryAssembler._ranked_aggregate_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L249-L260`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L249-L260) (12 LOC)

```python
def _ranked_aggregate_column(self, *, node: SetOf, ranking) -> SymbolicExpression | None
```

**Explanation:** structurally), or `None` when the order key is not an aggregate or names no column.

**Parameters:**
- `node`: `SetOf`
- `ranking`

**Returns:** `SymbolicExpression | None` — the selected aggregate column the query is ranked by (matched to the order key

**Implementation Details:**
- Key calls: `self._is_order_key`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:207 (QueryAssembler._assemble_ranked_report)`

#### `QueryAssembler._highest_aggregate_modifier`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L262-L275`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L262-L275) (14 LOC)

```python
def _highest_aggregate_modifier(self, *, aggregate: SymbolicExpression, direction: SortDirection) -> VerbalizationFragment
```

**Explanation:** aggregate's first (full) mention, which the body's repeat reduces to *"the sum"*.

**Parameters:**
- `aggregate`: `SymbolicExpression`
- `direction`: `SortDirection`

**Returns:** `VerbalizationFragment` — the post-nominal ranking modifier *"with the highest/lowest <aggregate>"* — the

**Implementation Details:**
- Key calls: `PhraseFragment`, `Prepositions.WITH.as_fragment`, `self._with_superlative`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:227 (QueryAssembler._assemble_ranked_report)`

#### `QueryAssembler._is_order_key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L277-L289`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L277-L289) (13 LOC)

```python
def _is_order_key(self, *, selection: SymbolicExpression, order_key: SymbolicExpression | None) -> bool
```

**Explanation:** structurally, not by identity, so a re-stated aggregate (`ordered_by(sum(x))` for a
selected `sum(x)`) still lines up.

**Parameters:**
- `selection`: `SymbolicExpression`
- `order_key`: `SymbolicExpression | None`

**Returns:** `bool` — whether *selection* is the column the query is ordered by — matched

**Implementation Details:**
- Key calls: `self._expression_signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:258 (QueryAssembler._ranked_aggregate_column)`

#### `QueryAssembler._expression_signature`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L291-L303`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L291-L303) (13 LOC)

```python
def _expression_signature(self, *, expression: SymbolicExpression) -> tuple
```

**Explanation:** so two distinct objects describing the same navigation/aggregate compare equal.

**Parameters:**
- `expression`: `SymbolicExpression`

**Returns:** `tuple` — a structural key for *expression* — its kind, root variable, and attribute path —

**Implementation Details:**
- Key calls: `tuple`, `isinstance`, `type`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:289 (QueryAssembler._is_order_key)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:287 (QueryAssembler._is_order_key)`

#### `QueryAssembler._with_superlative`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L305-L318`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L305-L318) (14 LOC)

```python
def _with_superlative(self, *, fragment: VerbalizationFragment, direction: SortDirection) -> VerbalizationFragment
```

**Explanation:** *"the lowest …"* (ascending) — attached as the noun's pre-head so it reads *"the highest sum
of …"*.

**Parameters:**
- `fragment`: `VerbalizationFragment`
- `direction`: `SortDirection`

**Returns:** `VerbalizationFragment` — *fragment* qualified by the ranking superlative — *"the highest …"* (descending) /

**Implementation Details:**
- Key calls: `PhraseFragment`, `quality.as_fragment`, `isinstance`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:271 (QueryAssembler._highest_aggregate_modifier)`

#### `QueryAssembler._set_of_selection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L320-L337`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L320-L337) (18 LOC)

```python
def _set_of_selection(self, *, node: SetOf, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** natural Oxford-comma prose.

It produces the selection span after *"Find"*; this set-of has no report, so it picks the
coordinated prose form *"the department and salary of an Employee"*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.salary)))
'Find the department and salary of an Employee'

**Parameters:**
- `node`: `SetOf`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — the set-of's rendered selection — a plural listing for an ordered report, else

**Implementation Details:**
- Key calls: `self._selections.prose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:191 (QueryAssembler.assemble_set_of)`

#### `QueryAssembler._assemble_ranked_set_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L339-L413`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L339-L413) (75 LOC)

```python
def _assemble_ranked_set_of(self, *, node: SetOf, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** Reframes an ordered+limited `SetOf` whose columns share a single `_tuple_subject` onto that entity (`'Report, for the top three Employees by salary, their departments and their names'`). Computes `ranking_surface` for the subject noun, renders non-redundant columns individually so each pronominalizes to the introduced subject, or falls back to a parenthesised tuple when no single subject root exists.

**Contract (Docstring):** top three Employees by salary, their department and name"* — so the tuple reads as a
possessive listing instead of a code-like *"(a, b)"*. The ranking attaches to the subject
noun (its order key named when it is an attribute of the subject), and the columns
pronominalise to it. A set-of whose columns share no single root keeps the bracketed tuple.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.name).ordered_by(
...     variable=employee.salary, descending=True).limit(n=3)))
'Report, for the top three Employees by salary, their departments and their names'

**Parameters:**
- `node`: `SetOf`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — a ranked set-of reframed onto the entity its columns describe — *"Report, for the

**Implementation Details:**
- Key calls: `self._query_body`, `self._where_clause`, `oxford_comma`, `self.context.child`, `Conjunctions.AND.as_fragment`, `PhraseFragment`, `self._sentence_initial`, `Keywords.REPORT.as_fragment`, `Punctuation.COMMA.as_fragment`, `Keywords.FOR.as_fragment` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:187 (QueryAssembler.assemble_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:209 (QueryAssembler._assemble_ranked_report)`

#### `QueryAssembler._tuple_subject`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L415-L434`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L415-L434) (20 LOC)

```python
def _tuple_subject(self, *, node: SetOf, plan: QueryPlan) -> Variable | None
```

**Explanation:** ranking reframes onto), or `None` when the columns share no single root.

Here it returns the shared Employee root; that is the entity the ranking reframes onto, which
is why the surface fronts *"the top three Employees"* and the columns pronominalise to
*"their"*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.name).ordered_by(
...     variable=employee.salary, descending=True).limit(n=3)))
'Report, for the top three Employees by salary, their departments and their names'

**Parameters:**
- `node`: `SetOf`
- `plan`: `QueryPlan`

**Returns:** `Variable | None` — the single root variable every selected column navigates from (the entity the

**Implementation Details:**
- Key calls: `walk_chain`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:206 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:353 (QueryAssembler._assemble_ranked_set_of)`

#### `QueryAssembler._key_relation_to`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L436-L456`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L436-L456) (21 LOC)

```python
def _key_relation_to(self, *, subject: Variable, order_key: SymbolicExpression | None) -> RankingKeyRelation
```

**Explanation:** (a chain on it, so the ranking reads *"by <attribute>"*), or `OTHER` (a different root, e.g.
an aggregate — the key is then left to the visible column).

This is the decision that shapes the ranking phrase: here *salary* is a chain on the Employee
subject, so it returns `ATTRIBUTE` and the surface names the key as *"by salary"*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.name).ordered_by(
...     variable=employee.salary, descending=True).limit(n=3)))
'Report, for the top three Employees by salary, their departments and their names'

**Parameters:**
- `subject`: `Variable`
- `order_key`: `SymbolicExpression | None`

**Returns:** `RankingKeyRelation` — how *order_key* relates to *subject* — `SELF` (it is the subject), `ATTRIBUTE`

**Implementation Details:**
- Key calls: `isinstance`, `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:366 (QueryAssembler._assemble_ranked_set_of)`

#### `QueryAssembler._ranked_columns`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L458-L474`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L458-L474) (17 LOC)

```python
def _ranked_columns(self, *, node: SetOf, ranking) -> list[SymbolicExpression]
```

**Explanation:** ranking already names it (*"by salary"*), so it is not listed twice.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, employee.name, employee.salary
...     ).ordered_by(variable=employee.salary, descending=True).limit(n=3)))
'Report, for the top three Employees by salary, their departments and their names'

**Parameters:**
- `node`: `SetOf`
- `ranking`

**Returns:** `list[SymbolicExpression]` — the reported columns — the selected tuple, with the order key removed when the

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:381 (QueryAssembler._assemble_ranked_set_of)`

#### `QueryAssembler._selections`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L477-L486`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L477-L486) (10 LOC)

```python
@property
def _selections(self) -> SelectionAssembler
```

**Explanation:** It adds no words of its own: it merely supplies the collaborator that renders the selection
*"a Robot and a Task"* shown after *"Find"*:

>>> verbalize_expression(an(set_of(variable(Robot, []), variable(Task, []))))
'Find a Robot and a Task'

**Returns:** `SelectionAssembler` — The selection-rendering collaborator for this node's context.

**Implementation Details:**
- Key calls: `SelectionAssembler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:244 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:334 (QueryAssembler._set_of_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:337 (QueryAssembler._set_of_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:358 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:508 (QueryAssembler._assemble_aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:538 (QueryAssembler._assemble_grouped_report)` (+1 more)

#### `QueryAssembler._assemble_aggregation_report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L488-L511`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L488-L511) (24 LOC)

```python
def _assemble_aggregation_report(self, *, node: SetOf, plan: QueryPlan, report: ReportPlan) -> VerbalizationFragment
```

**Explanation:** <columns>"* when grouped (the grouping stated first, so it frames the whole report and the
trailing *"grouped by"* clause is dropped as redundant).

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, sum(employee.salary)).grouped_by(
...     employee.department)))
'For each department, report the sum of salaries of Employees'

**Parameters:**
- `node`: `SetOf`
- `plan`: `QueryPlan`
- `report`: `ReportPlan`

**Returns:** `VerbalizationFragment` — a calculation/report — *"Report <columns>"*, or *"For each <keys>, report

**Implementation Details:**
- Key calls: `self._query_body`, `self._selections.prose`, `self._where_clause`, `self._for_each_header`, `self._sentence_initial`, `Keywords.REPORT.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:183 (QueryAssembler.assemble_set_of)`

#### `QueryAssembler._assemble_grouped_report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L513-L549`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L513-L549) (37 LOC)

```python
def _assemble_grouped_report(self, *, node: Query, plan: QueryPlan, report: ReportPlan) -> VerbalizationFragment
```

**Explanation:** Assembles a grouped query that has no aggregators: when `report.columns` is empty (selecting only the grouping keys), emits `'Report the distinct <keys>'`; otherwise emits `'For each <keys>, report all <plural columns>'` via `_for_each_header`, omitting the redundant trailing `'grouped by'` clause.

**Contract (Docstring):** (the columns listed as per-group populations), or *"Report the distinct <keys>"* when the
selection is exactly the group key (so there is nothing left to report but the keys
themselves). The trailing *"grouped by"* clause is dropped as redundant.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department).grouped_by(employee.department)))
'Report the distinct departments'

**Parameters:**
- `node`: `Query`
- `plan`: `QueryPlan`
- `report`: `ReportPlan`

**Returns:** `VerbalizationFragment` — a grouped report with no aggregates — *"For each <keys>, report all <columns>"*

**Implementation Details:**
- Key calls: `self._query_body`, `self._where_clause`, `self._for_each_header`, `PhraseFragment`, `GroupingPhrases.ALL.as_fragment`, `self._selections.prose`, `self._distinct_keys`, `self._sentence_initial`, `Keywords.REPORT.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:100 (QueryAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:181 (QueryAssembler.assemble_set_of)`

#### `QueryAssembler._distinct_keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L551-L574`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L551-L574) (24 LOC)

```python
def _distinct_keys(self, *, keys: list[SymbolicExpression]) -> VerbalizationFragment
```

**Explanation:** grouped query that reports nothing but its keys.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department).grouped_by(employee.department)))
'Report the distinct departments'

**Parameters:**
- `keys`: `list[SymbolicExpression]`

**Returns:** `VerbalizationFragment` — *"the distinct <keys>"* — the group keys as a plural population listing, for a

**Implementation Details:**
- Key calls: `PhraseFragment`, `Articles.THE.as_fragment`, `GroupingPhrases.DISTINCT.as_fragment`, `oxford_comma`, `self._group_label`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:529 (QueryAssembler._assemble_grouped_report)`

#### `QueryAssembler._for_each_header`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L576-L606`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L576-L606) (31 LOC)

```python
def _for_each_header(self, *, keys: list[SymbolicExpression], node: Query) -> VerbalizationFragment
```

**Explanation:** Builds the fronted `'For each <keys> [whose <having>], report'` header for grouped reports. Formats group keys with `_group_label` and `oxford_comma`; if `node._having_expression_` is present, renders `having.condition` inside `possessive_aggregate_scope()` and weaves it onto the key phrase with `'whose'`.

**Contract (Docstring):** dimension of the result), the keys as bare singular labels, then the lowercase verb. A HAVING
filter is woven onto the key as a *"whose <aggregate> is …"* group restriction.

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, sum(employee.salary)).grouped_by(
...     employee.department)))
'For each department, report the sum of salaries of Employees'

**Parameters:**
- `keys`: `list[SymbolicExpression]`
- `node`: `Query`

**Returns:** `VerbalizationFragment` — the fronted *"For each <key>, report"* frame — the grouping first (it is the row

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.FOR_EACH.as_fragment`, `Punctuation.COMMA.as_fragment`, `Keywords.REPORT.as_fragment`, `self.context.configuration.possessive_aggregate_scope`, `self.context.child`, `Keywords.WHOSE.as_fragment`, `oxford_comma`, `self._group_label`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:501 (QueryAssembler._assemble_aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:548 (QueryAssembler._assemble_grouped_report)`

#### `QueryAssembler._group_label`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L608-L629`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L608-L629) (22 LOC)

```python
def _group_label(self, *, key: SymbolicExpression, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** attribute key, the type name for a variable key — naming the group itself rather than one
member's navigation (*"the department of an Employee"*).

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee.department, sum(employee.salary)).grouped_by(
...     employee.department)))
'For each department, report the sum of salaries of Employees'

**Parameters:**
- `key`: `SymbolicExpression`
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `VerbalizationFragment` — a group key as a bare label in *number* — *"department"* / *"departments"* for an

**Implementation Details:**
- Key calls: `RoleFragment.for_type`, `isinstance`, `RoleFragment.for_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:563 (QueryAssembler._distinct_keys)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:589 (QueryAssembler._for_each_header)`

#### `QueryAssembler._sentence_initial`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L632-L640`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L632-L640) (9 LOC)

```python
@staticmethod
def _sentence_initial(*, fragment: RoleFragment) -> VerbalizationFragment
```

**Explanation:** (lowercase) form, capitalised here when it opens the sentence (*"report"* → *"Report"*).

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(sum(employee.salary))))
'Report the sum of salaries of Employees'

**Parameters:**
- `fragment`: `RoleFragment`

**Returns:** `VerbalizationFragment` — *fragment* with its first letter capitalised — a keyword carries its mid-sentence

**Implementation Details:**
- Key calls: `replace`, `fragment.text[:1].upper`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:235 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:388 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:394 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:503 (QueryAssembler._assemble_aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:531 (QueryAssembler._assemble_grouped_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:682 (QueryAssembler._verb)`

#### `QueryAssembler._set_of_header`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L642-L666`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L642-L666) (25 LOC)

```python
def _set_of_header(self, *, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** Produces the leading header verb for a `SetOf` query: delegates to `self._verb(plan=plan)` (`'Find'`/`'Report'`) when unranked, or builds `'Find the <top/bottom N>'` using `ranking_surface` when a `limit`-based ranking applies to a tuple selection.

**Contract (Docstring):** (the order key is suppressed; it is a visible tuple element), else the plain verb
(*"Find"* / *"Report"*). The literal *"sets of"* is intentionally dropped — the selection
carries the set shape.

It emits only the leading *"Find the bottom three"* header; the parenthesised tuple after it
is the separately rendered selection:

>>> employee = variable(Employee, [])
>>> department = variable(Department, [])
>>> verbalize_expression(a(set_of(employee.salary, department.name).ordered_by(
...     variable=employee.salary).limit(n=3)))
'Find the bottom three (the salary of an Employee, the name of a Department)'

**Parameters:**
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — The set-of header — *"Find the <top three>"* when a `limit` ranks the tuples

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.FIND.as_fragment`, `Articles.THE.as_fragment`, `ranking_surface`, `RankingRequest`, `self._verb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:193 (QueryAssembler.assemble_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:362 (QueryAssembler._assemble_ranked_set_of)`

#### `QueryAssembler._verb`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L668-L686`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L668-L686) (19 LOC)

```python
def _verb(self, *, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** groups, or orders the results — the three `ReportKind` variants, all of which present
a summary rather than search for individual matches), a backend-chosen *"Generate"* /
*"Find"* when a performative override is set, else *"Find"* (a search).

It emits only the leading word of the shown output: this ordered query presents results, so
it produces *"Report"* rather than *"Find"*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).ordered_by(variable=employee.salary)))
'Report Employees ordered by their salaries from lowest to highest'

**Parameters:**
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — the opening verb — *"Report"* when the query is a report (its plan aggregates,

**Implementation Details:**
- Key calls: `Keywords.FIND.as_fragment`, `override.as_fragment`, `self._sentence_initial`, `Keywords.REPORT.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:658 (QueryAssembler._set_of_header)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:871 (QueryAssembler._query_body)`

#### `QueryAssembler._subject_number`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L688-L707`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L688-L707) (20 LOC)

```python
def _subject_number(self, *, plan: QueryPlan) -> GrammaticalNumber
```

**Explanation:** (*"the top three Employees"*) or an ordered report (*"Report Employees"*), else singular. The
subject's restriction and possessives agree with it (*"whose salaries are …"*).

Here this ordered report yields `PLURAL`, which is why the subject surfaces as *"Employees"*
and its possessive as *"their salaries"* rather than the singular forms:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).ordered_by(variable=employee.salary)))
'Report Employees ordered by their salaries from lowest to highest'

**Parameters:**
- `plan`: `QueryPlan`

**Returns:** `GrammaticalNumber` — the grammatical number of the rendered subject — plural for a ranking of several

**Implementation Details:**
- Key calls: `ranking_surface`, `RankingRequest`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:750 (QueryAssembler._build_selection)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:801 (QueryAssembler._apply_subject_restrictions)`

#### `QueryAssembler._assemble_subject`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L711-L730`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L711-L730) (20 LOC)

```python
def _assemble_subject(self, *, node: Query, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** plain-variable selection with its WHERE woven in.

It assembles the whole sentence for the plain-variable (SUBJECT) shape: the selection
*"a Robot"* with its restriction folded in as *"whose battery is greater than 50"*, as in the
class example.

**Parameters:**
- `node`: `Query`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — *"Find a Robot whose battery is high, such that … [clauses]"* — the

**Implementation Details:**
- Key calls: `self._query_body`, `self._apply_subject_restrictions`, `self._build_selection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:106 (QueryAssembler.realize)`

#### `QueryAssembler._build_selection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L732-L763`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L732-L763) (32 LOC)

```python
def _build_selection(self, *, node: Query, variable: SymbolicExpression, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** Constructs the primary selection `NounPhrase` for an `Entity` query based on `plan`. Delegates ranked queries to `_build_ranking_selection`, renders ordered-report selections in plural (`self._selections.one`), emits `Definiteness.UNIQUE` (`'the unique <Type>'`) with `referent_id` for `the(...)` queries, and otherwise delegates to `self.context.child(node=variable)`.

**Contract (Docstring):** three Robots"*), else *"the unique Robot"* (`eql.the`) / *"a Robot"*.

It produces only the selection noun after *"Find"*; with no ranking, report, or `eql.the`
here it falls to the plain indefinite *"an Employee"*:

>>> verbalize_expression(an(entity(variable(Employee, []))))
'Find an Employee'

**Parameters:**
- `node`: `Query`
- `variable`: `SymbolicExpression`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — the selection's referring noun phrase — a `limit` ranking phrase (*"the top

**Implementation Details:**
- Key calls: `self.context.child`, `NounPhrase`, `RoleFragment.for_variable`, `subject_referent_id`, `self._selections.one`, `self._subject_number`, `self._build_ranking_selection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:722 (QueryAssembler._assemble_subject)`

#### `QueryAssembler._build_ranking_selection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L765-L787`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L765-L787) (23 LOC)

```python
def _build_ranking_selection(self, *, variable: SymbolicExpression, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** salary"* / *"the Employee with the highest salary"*. A ranking is inherently definite
(*"the"*), so it ignores `is_the`; it stays a referring noun phrase so a repeat mention
reduces to *"the Robot"* and a WHERE pronominalises (*"its"* / *"their"*).

>>> employee = variable(Employee, [])
>>> verbalize_expression(entity(employee).ordered_by(variable=employee.salary, descending=True).limit(n=3))
'Find the top three Employees by salary'

**Parameters:**
- `variable`: `SymbolicExpression`
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment` — The ranking selection — *"the first two Robots"* / *"the top three Employees by

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_variable`, `subject_referent_id`, `ranking_surface`, `RankingRequest`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:745 (QueryAssembler._build_selection)`

#### `QueryAssembler._apply_subject_restrictions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L789-L817`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L789-L817) (29 LOC)

```python
def _apply_subject_restrictions(self, *, plan: QueryPlan, selected: VerbalizationFragment) -> tuple[VerbalizationFragment, list[VerbalizationFragment | None]]
```

**Explanation:** Applies planned `WHERE` subject restrictions to a `selected` noun phrase using `ClauseComposer.restriction`. Appends `inline_modifiers` and Oxford-comma-joined `relative_clauses` directly onto `selected`, wraps any `residual` with `'such that'`, and returns `(selected, [rendered.whose, residual])` for `_query_body`.

**Contract (Docstring):** clause items — the *"whose"* group (a sub-list of points in hierarchical) then a separate
*"such that <residual>"* clause (each `None` when absent).

In the class example it contributes the single *"whose battery is greater than 50"* clause
item (no superlative modifier and no *"such that"* residual), which the body appends to the
selection.

**Parameters:**
- `plan`: `QueryPlan`
- `selected`: `VerbalizationFragment`

**Returns:** `tuple[VerbalizationFragment, list[VerbalizationFragment | None]]` — The selection with its inline superlative modifiers attached, and the WHERE's

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.SUCH_THAT.as_fragment`, `post_noun.append`, `oxford_comma`, `Conjunctions.AND.as_fragment`, `list`, `ClauseComposer(context=self.context).restriction`, `ClauseComposer`, `self._subject_number`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:723 (QueryAssembler._assemble_subject)`

#### `QueryAssembler._as_noun`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L821-L850`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L821-L850) (30 LOC)

```python
def _as_noun(self, *, entity: Query) -> VerbalizationFragment
```

**Explanation:** Verbalizes a nested `Entity` subquery appearing in argument/object position as a referring noun phrase (`'a/the unique <Type> whose ...'`). Selects `Definiteness.UNIQUE` vs `INDEFINITE` from `plan.is_the` and delegates to `referring_noun_with_restrictions` with restrictions rendered by `ClauseComposer`.

**Contract (Docstring):** A referring noun phrase — *"a/the unique <type>"* with the restrictions as appositive
modifiers.

It emits the entity as a referring noun with its WHERE folded in as an appositive *"whose"*
modifier — the *"a Worker whose tasks contains a Task"* span carried after the verb:

>>> worker = variable(Worker, [])
>>> verbalize_expression(
...     an(entity(worker).where(contains(worker.tasks, an(entity(variable(Task, []))))))
... )
'Find a Worker whose tasks contains a Task'

**Parameters:**
- `entity`: `Query` — The nested entity selector.

**Returns:** `VerbalizationFragment` — The standalone-noun form *"a Robot where …"*.

**Implementation Details:**
- Key calls: `referring_noun_with_restrictions`, `ClauseComposer(context=self.context).restriction`, `ClauseComposer`, `self.plan`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:121 (QueryAssembler._realize_entity_selector)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:161 (QueryAssembler.assemble_nested)`

#### `QueryAssembler._query_body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L854-L878`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L854-L878) (25 LOC)

```python
def _query_body(self, *, node: Query, plan: QueryPlan, selection: VerbalizationFragment, where_items: list[VerbalizationFragment | None], find_header: VerbalizationFragment | None=None) -> VerbalizationFragment
```

**Explanation:** Assembles the top-level `BlockFragment` of a query by pairing `find_header` (defaulting to `self._verb(plan=plan)`) with `selection` as the block header and filtering out `None` entries across `where_items` and `self._trailing_clauses(node=node, plan=plan)` as the block items.

**Contract (Docstring):** / *"such that"*, then *grouped by … having … ordered by …*) as block items — absent
clauses (`None`) are simply skipped.

It joins the pieces into the final block: in the class example the *"Find a Robot"* header
with the single *"whose battery is greater than 50"* clause item appended.

**Parameters:**
- `node`: `Query`
- `plan`: `QueryPlan`
- `selection`: `VerbalizationFragment`
- `where_items`: `list[VerbalizationFragment | None]`
- `find_header`: `VerbalizationFragment | None` = `None`

**Returns:** `VerbalizationFragment` — *"Find <selection>"* + the present clauses (the subject restriction's *"whose"*

**Implementation Details:**
- Key calls: `BlockFragment`, `self._trailing_clauses`, `PhraseFragment`, `self._verb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:122 (QueryAssembler._realize_entity_selector)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:135 (QueryAssembler._realize_empty)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:188 (QueryAssembler.assemble_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:241 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:355 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:383 (QueryAssembler._assemble_ranked_set_of)` (+5 more)

#### `QueryAssembler._trailing_clauses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L880-L907`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L880-L907) (28 LOC)

```python
def _trailing_clauses(self, *, node: Query, plan: QueryPlan) -> list[VerbalizationFragment | None]
```

**Explanation:** Produces the post-selection clauses (`grouped_by`, `having`, `ordered_by`) in canonical reading order using `ClauseComposer`, suppressing clauses already fronted into the header. Omits `grouped_by` and `having` when `plan.report.is_grouped` fronts them into `'For each ...'`, and omits `ordered_by` when a `limit` ranking already expressed the ordering.

**Contract (Docstring):** The standalone *"ordered by …"* clause is suppressed when a ranking selection already
conveys the ordering — i.e. a `limit` on a plain-variable (SUBJECT) selection. Ordering
without a `limit` keeps the clause; a limited set-of keeps it too (no ranking selection).

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).ordered_by(variable=employee.salary)))
'Report Employees ordered by their salaries from lowest to highest'

**Parameters:**
- `node`: `Query`
- `plan`: `QueryPlan`

**Returns:** `list[VerbalizationFragment | None]` — The post-selection clauses, in canonical reading order (`None` when absent).

**Implementation Details:**
- Key calls: `composer.grouped_by`, `composer.having`, `composer.ordered_by`, `ClauseComposer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:875 (QueryAssembler._query_body)`

#### `QueryAssembler._where_clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L909-L926`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L909-L926) (18 LOC)

```python
def _where_clause(self, *, plan: QueryPlan) -> VerbalizationFragment | None
```

**Explanation:** It emits only the trailing *"such that the battery of the Robot is greater than 50"* span; the
*"Find a Robot and a Task"* before it comes from the selection:

>>> robot = variable(Robot, [])
>>> verbalize_expression(a(set_of(robot, variable(Task, [])).where(robot.battery > 50)))
'Find a Robot and a Task such that the battery of the Robot is greater than 50'

**Parameters:**
- `plan`: `QueryPlan`

**Returns:** `VerbalizationFragment | None` — *"such that <condition>"*, or `None` when the query has no WHERE.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.SUCH_THAT.as_fragment`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:126 (QueryAssembler._realize_entity_selector)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:139 (QueryAssembler._realize_empty)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:192 (QueryAssembler.assemble_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:245 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:361 (QueryAssembler._assemble_ranked_set_of)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:387 (QueryAssembler._assemble_ranked_set_of)` (+4 more)

#### `QueryAssembler.inline_noun`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:L928-L954`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py#L928-L954) (27 LOC)

```python
def inline_noun(self, *, entity: Query) -> VerbalizationFragment
```

**Explanation:** Renders an `Entity` used as an attribute-chain root inside an `InstantiatedVariable` as a bare referring `NounPhrase` (`'a <Type>'`). Calls `entity.build()` and defers any `entity._where_expression_.condition` into `self.context.scope.defer_constraint(...)` so it surfaces as a trailing `'such that ...'` clause after binding overrides are installed.

**Contract (Docstring):** The entity's WHERE condition is deferred to the binding scope so it can be
emitted as a *"such that …"* clause after all binding overrides are registered.

It contributes only the chain-root noun *"a Robot"*; the surrounding *"the name of"* is
supplied by the enclosing attribute chain:

>>> verbalize_expression(an(entity(variable(Robot, []))).name)
'the name of a Robot'

**Parameters:**
- `entity`: `Query` — The entity used as a chain root inside an instantiated variable.

**Returns:** `VerbalizationFragment` — The inline-noun form for *entity*.

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_variable`, `subject_referent_id`, `self.context.scope.defer_constraint`, `FallbackNouns.ENTITY.name_of`, `entity.build`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:151 (InlineEntityRule.build)`
