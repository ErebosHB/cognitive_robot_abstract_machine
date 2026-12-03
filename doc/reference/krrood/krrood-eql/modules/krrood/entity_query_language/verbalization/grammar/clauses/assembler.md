[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.clauses.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py) (214 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements clause-level assemblers for SQL-style query modifiers: `GroupedByAssembler` (`'grouped by <keys>'` or woven `'and the <aggregated> are grouped by <keys>'`), `OrderedByAssembler` (`'ordered by ... from highest/lowest to ...'`), and `HavingAssembler` (`'having ...'`).

## Contents

- **Classes:** [`GroupedByAssembler`](#class-groupedbyassembler) (3 methods), [`OrderedByAssembler`](#class-orderedbyassembler) (2 methods), [`HavingAssembler`](#class-havingassembler) (2 methods)

## Classes

### Class `GroupedByAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L43-L133`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L43-L133) | **Bases:** `Assembler[Query, GroupPlan]` | **Class references:** 2 prod, 0 test

*"grouped by <keys>"* — or *"and the <aggregated> are grouped by <keys>"* in a query.

Reference: :cite:t:`reiter2000building` — aggregation / clause structuring; :cite:t:`gatt2009simplenlg`,
SimpleNLG — surface realisation.

A grouped set-of *report* fronts its grouping as *"For each <key>, report …"* in the query
assembler, so this clause is used for the in-query weave (*"and the <aggregated> are grouped by
…"*).

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     a(set_of(employee.department, sum(employee.salary)).grouped_by(employee.department))
... )
'For each department, report the sum of salaries of Employees'

#### `GroupedByAssembler.realize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L63-L93`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L63-L93) (31 LOC)

```python
def realize(self, *, node: Query, plan: GroupPlan) -> VerbalizationFragment
```

**Explanation:** Realizes the `GROUP BY` clause of a query from a `GroupPlan`. Formats grouping keys via `self._keys_phrase(variables=plan.keys)`; when `plan.aggregated` is non-empty and `plan.weaves_aggregated` is `True`, produces `'and the <plural aggregated> are grouped by <keys>'` using `oxford_comma`, otherwise emits `'grouped by <keys>'`.

**Contract (Docstring):** It renders the grouping key (*"department"*) that the report is grouped on. For the grouped
set-of report in the class example, the query assembler fronts that key as the leading *"For
each department, report"* frame and drops this trailing clause as redundant.

**Parameters:**
- `node`: `Query` — The query being rendered.
- `plan`: `GroupPlan` — The group plan (always carries keys — `clause` gates on their presence).

**Returns:** `VerbalizationFragment` — *"grouped by <keys>"* — or *"and the <aggregated> are grouped by <keys>"* when the query also selects aggregations.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.GROUPED_BY.as_fragment`, `oxford_comma`, `self.context.child`, `Conjunctions.AND.as_fragment`, `Articles.THE.as_fragment`, `Copulas.ARE.as_fragment`, `self._keys_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:111 (GroupedByAssembler.clause)`

#### `GroupedByAssembler.clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L95-L111`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L95-L111) (17 LOC)

```python
def clause(self, *, node: Query) -> VerbalizationFragment | None
```

**Explanation:** It is the in-query grouped-by gate: it renders the clause only when group keys are present.
For the grouped report shown the keys surface as the fronted *"For each department, report"*
in the query assembler, so this trailing clause is suppressed there:

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     an(entity(employee).grouped_by(employee.department))
... )
'For each department, report all Employees'

**Parameters:**
- `node`: `Query` — The query being rendered.

**Returns:** `VerbalizationFragment | None` — The in-query GROUP BY clause, or `None` when there are no group keys.

**Implementation Details:**
- Key calls: `self.realize`, `self.plan`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:79 (ClauseComposer.grouped_by)`

#### `GroupedByAssembler._keys_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L113-L133`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L113-L133) (21 LOC)

```python
def _keys_phrase(self, *, variables: list[SymbolicExpression]) -> VerbalizationFragment
```

**Explanation:** It assembles the list of grouping keys (*"department"*, *"name"*). For the fronted report
shown those same keys are coordinated as *"For each department and name, report"* by the
query assembler:

>>> employee = variable(Employee, [])
>>> verbalize_expression(
...     a(set_of(employee.department, employee.name, sum(employee.salary)).grouped_by(employee.department, employee.name))
... )
'For each department and name, report the sum of salaries of Employees'

**Parameters:**
- `variables`: `list[SymbolicExpression]` — The group-by key expressions.

**Returns:** `VerbalizationFragment` — The comma-joined group keys *"<key1>, <key2>, …"*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:74 (GroupedByAssembler.realize)`

### Class `OrderedByAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L136-L182`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L136-L182) | **Bases:** `Assembler[OrderedByBuilder, None]` | **Class references:** 2 prod, 0 test

*"ordered by <variable> from lowest to highest / from highest to lowest"*. Realisation-only
(no plan).

>>> employee = variable(Employee, [])
>>> verbalize_expression(a(set_of(employee).ordered_by(variable=employee.salary, descending=True)))
'Report Employees ordered by their salaries from highest to lowest'

#### `OrderedByAssembler.realize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L145-L167`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L145-L167) (23 LOC)

```python
def realize(self, *, node: OrderedByBuilder, plan: None=None) -> VerbalizationFragment
```

**Explanation:** It emits only the trailing ordering span — here *"ordered by their salaries from highest to
lowest"* — and chooses the descending direction word; *"Report Employees"* is supplied by the
query.

**Parameters:**
- `node`: `OrderedByBuilder` — The ordered-by builder (exposing `.variable` and `.descending`).
- `plan`: `None` = `None` — Unused (this assembler has no plan).

**Returns:** `VerbalizationFragment` — The clause *"ordered by <variable> from lowest to highest"* (ascending) or *"… from highest to lowest"* (descending).

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.ORDERED_BY.as_fragment`, `self.context.child`, `_ORDERING_RANGE_WORDS[direction].as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:182 (OrderedByAssembler.clause)`

#### `OrderedByAssembler.clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L169-L182`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L169-L182) (14 LOC)

```python
def clause(self, *, query: Query) -> VerbalizationFragment | None
```

**Explanation:** It is the in-query ordering gate: present an order builder and it renders the trailing
*"ordered by their salaries from lowest to highest"* span, otherwise nothing:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).ordered_by(variable=employee.salary)))
'Report Employees ordered by their salaries from lowest to highest'

**Parameters:**
- `query`: `Query` — The query being rendered.

**Returns:** `VerbalizationFragment | None` — The in-query ORDER BY clause, or `None` when the query is unordered.

**Implementation Details:**
- Key calls: `self.realize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:100 (ClauseComposer.ordered_by)`

### Class `HavingAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L185-L214`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L185-L214) | **Bases:** `Assembler[Query, None]` | **Class references:** 2 prod, 0 test

*"where <condition>"* — a HAVING filter as a full trailing clause.

Realisation-only (no plan).     A *grouped report* fronts its HAVING onto the group
key instead (*"For each department whose     <aggregate> is …"*, in the query
assembler), so this trailing form serves the non-fronted scope —     a constrained
aggregation value (*"the sum … among <population> … where …"*).

#### `HavingAssembler.realize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L195-L204`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L195-L204) (10 LOC)

```python
def realize(self, *, node: Query, plan: None=None) -> VerbalizationFragment
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `Query` — The query whose HAVING condition to render.
- `plan`: `None` = `None` — Unused (this assembler has no plan).

**Returns:** `VerbalizationFragment` — *"where <condition>"* — the filter as a full clause keeping its copula (*"where the sum is greater than 30000"*), rather than a bare *"having …"* participle that misparses as modifying the population.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.WHERE.as_fragment`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:213 (HavingAssembler.clause)`

#### `HavingAssembler.clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:L206-L214`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py#L206-L214) (9 LOC)

```python
def clause(self, *, query: Query) -> VerbalizationFragment | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `Query` — The query being rendered.

**Returns:** `VerbalizationFragment | None` — The trailing *"where <condition>"* HAVING clause, or `None` when there is no HAVING.

**Implementation Details:**
- Key calls: `self.realize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/composer.py:88 (ClauseComposer.having)`
