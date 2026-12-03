[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.query.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py) (430 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 10 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Implements `QueryPlanner` and its structured plan dataclasses (`SelectionKind`, `ReportKind`, `SortDirection`, `RankingKeyRelation`, `RankingPlan`, `RestrictionPlan`, `AggregationData`, `ReportPlan`, `QueryPlan`). Analyzes a built `Query` once into a cached plan consumed by both `QueryAssembler` and `DiscourseModel`.

## Contents

- **Classes:** [`SelectionKind`](#class-selectionkind) (0 methods), [`ReportKind`](#class-reportkind) (0 methods), [`SortDirection`](#class-sortdirection) (0 methods), [`RankingKeyRelation`](#class-rankingkeyrelation) (0 methods), [`RankingPlan`](#class-rankingplan) (0 methods), [`RestrictionPlan`](#class-restrictionplan) (0 methods), [`AggregationData`](#class-aggregationdata) (0 methods), [`ReportPlan`](#class-reportplan) (1 methods), [`QueryPlan`](#class-queryplan) (0 methods), [`QueryPlanner`](#class-queryplanner) (18 methods)

## Classes

### Class `SelectionKind`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L35-L45`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L35-L45) | **Bases:** `Enum` | **Class references:** 12 prod, 2 test

The structural shape of a query's selection.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReportKind`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L48-L58`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L48-L58) | **Bases:** `Enum` | **Class references:** 11 prod, 0 test

What makes a query a report (a presentation of results) rather than a search.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SortDirection`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L61-L69`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L61-L69) | **Bases:** `Enum` | **Class references:** 17 prod, 5 test

The direction a sort runs in — shared by a `limit` ranking and an ORDER BY clause.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RankingKeyRelation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L72-L80`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L72-L80) | **Bases:** `Enum` | **Class references:** 15 prod, 4 test

How the order key relates to the selected variable — it changes the surface form.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RankingPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L84-L100`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L84-L100) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 2 test

The *what to say* decomposition of a query's `limit` (with optional ordering): how many,
in which direction, and how the order key relates to the selection. Present only when the query
has a `limit`; the surface form is the ranking registry's concern at render time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `limit_number` | `int` | *(required)* | The limit (always `>= 1`). |
| `direction` | `SortDirection` | *(required)* | The ordering direction, or `NONE` for a bare `limit`. |
| `relation` | `RankingKeyRelation` | *(required)* | How the order key relates to the selection (`SELF` when there is no ordering). |
| `order_key` | `SymbolicExpression \| None` | *(required)* | The `ordered_by` key expression, or `None` for a bare `limit`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RestrictionPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L104-L113`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L104-L113) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

A subject's WHERE condition decomposed into its conjuncts — the *content* of the restriction.

Everything downstream of the raw conjuncts (range-folding a bound pair, choosing each conjunct's
surface form and slot) is the placement registry's concern at render time, so the plan carries
only the flattened conjuncts, neither folded nor placed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `conditions` | `list[SymbolicExpression]` | `field(default_factory=list)` | The subject's WHERE conjuncts (an `AND` flattened to a list, not range-folded). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AggregationData`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L117-L130`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L117-L130) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

A collapsed aggregation subquery (*"the maximum amount among …"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aggregator` | `Aggregator \| None` | *(required)* | The selected aggregator. |
| `leaf` | `MappedVariable \| None` | *(required)* | The leaf attribute of the aggregator chain, or `None`. |
| `is_constrained_or_grouped` | `bool` | *(required)* | `True` when the aggregation is constrained by a WHERE/HAVING clause. |
| `source` | `Variable \| None` | *(required)* | The chain-root source variable aggregated over, or `None`. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReportPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L134-L160`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L134-L160) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 0 test

A query that *presents* its results — a report/listing — rather than *searching* for a match.

Report-ness and conditions are orthogonal: a report may still be filtered (it just presents the
filtered results). The opening verb is *"Report"* rather than *"Find"*; `kind` selects the
body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `ReportKind` | *(required)* | Why the query is a report — it drives the body (aggregate columns vs. an ordered listing). |
| `group_keys` | `list[SymbolicExpression]` | `field(default_factory=list)` | The GROUP BY keys, rendered as the *"for each <key>"* frame (`AGGREGATION` only). |
| `columns` | `list[SymbolicExpression]` | `field(default_factory=list)` | The reported aggregate selections, group keys removed (`AGGREGATION` only). |

#### `ReportPlan.is_grouped`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L152-L160`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L152-L160) (9 LOC)

```python
@property
def is_grouped(self) -> bool
```

**Explanation:** >>> ReportPlan(kind=ReportKind.AGGREGATION).is_grouped
False
>>> ReportPlan(kind=ReportKind.AGGREGATION, group_keys=['department']).is_grouped
True

**Returns:** `bool` — `True` when the report has a GROUP BY (the *"for each …"* frame applies).

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:502 (QueryAssembler._assemble_aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:900 (QueryAssembler._trailing_clauses)`

### Class `QueryPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L164-L202`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L164-L202) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 32 prod, 0 test

Complete *what to say* decomposition of a query (the plan).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kind` | `SelectionKind` | *(required)* | The structural shape of the selection. |
| `is_the` | `bool` | *(required)* | `True` when the query is uniqueness-quantified (*"the"* rather than *"a"*). |
| `selected_type` | `str` | *(required)* | Display name of the selected type (e.g. `"Robot"`). |
| `subject` | `Variable \| None` | *(required)* | The variable the WHERE restricts, or `None` when there is no groupable subject. |
| `subject_restriction` | `RestrictionPlan \| None` | *(required)* | The subject's WHERE, range-folded into conjuncts for the assembler to place, or `None`. |
| `where_condition` | `SymbolicExpression \| None` | *(required)* | The query's raw WHERE condition, or `None`. |
| `is_aggregation_subquery` | `bool` | *(required)* | `True` when the query is an aggregation value-subquery. |
| `aggregation_data` | `AggregationData \| None` | *(required)* | The collapsed aggregation details when this is an aggregation subquery, else `None`. |
| `ranking` | `RankingPlan \| None` | *(required)* | The `limit` (+ ordering) decomposition, or `None` when the query has no `limit`. |
| `discourse_root` | `uuid.UUID \| None` | *(required)* | The single variable every chain in this query's scope roots at, or `None` when the roots are not unique. Used as the pronominalisation focus (*"its …"*) for a query that has no restriction subject (e.g. a `set_of`); kept separate from `subject` so it never triggers *"whose"*-folding. |
| `report` | `ReportPlan \| None` | *(required)* | The report decomposition when the set-of selection computes aggregates, else `None` (a plain *"Find …"* search). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `QueryPlanner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L206-L430`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L206-L430) | **Bases:** `Planner[Query, QueryPlan]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 2 test

Decompose an entity or set-of query into a `QueryPlan` (the *what to say* decisions): the
selection shape, the definiteness (`is_the`), the restriction subject and its WHERE
partition (grouped *"whose …"* predicates vs. residual *"such that …"*), and whether the
entity is an aggregation value-subquery.

Reference: :cite:t:`reiter2000building` — content/structure determination (microplanning).

>>> QueryPlanner(node=entity(variable(Robot, []))).plan().selected_type
'Robot'

#### `QueryPlanner.plan`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L219-L239`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L219-L239) (21 LOC)

```python
def plan(self) -> QueryPlan
```

**Explanation:** >>> QueryPlanner(node=entity(variable(Robot, []))).plan().kind.name
'SUBJECT'

**Returns:** `QueryPlan` — The plan: selection shape, definiteness, restriction partition, aggregation.

**Implementation Details:**
- Key calls: `QueryPlan`, `self._kind`, `self._is_the`, `self._selected_type`, `self._subject`, `self._subject_restriction`, `self._where_condition`, `is_aggregation_subquery`, `self._aggregation_data`, `self._discourse_root` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2262 (test_query_planner_collects_subject_restriction_without_placing)`

#### `QueryPlanner._report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L241-L261`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L241-L261) (21 LOC)

```python
def _report(self, *, ranking: RankingPlan | None) -> ReportPlan | None
```

**Explanation:** — a set-of computing aggregates, any grouped query, or any query with an `ordered_by`
listing — else `None`.

Grouping and aggregation make a query a report independently of a `limit`: a grouped or
aggregated query stays a report even when ranked (the ranking then ranks its rows). Only a
ranked query that is *neither* grouped nor aggregated keeps the *"Find the top three …"*
ranked-subject form, so the ranking guard sits after those checks.

**Parameters:**
- `ranking`: `RankingPlan | None`

**Returns:** `ReportPlan | None` — The report decomposition when the query *presents* results rather than searching

**Implementation Details:**
- Key calls: `ReportPlan`, `self._grouping_report`, `self._aggregation_report`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:238 (QueryPlanner.plan)`

#### `QueryPlanner._selections`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L263-L269`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L263-L269) (7 LOC)

```python
def _selections(self) -> list[SymbolicExpression]
```

**Explanation:** single selected variable (empty when there is none).

**Returns:** `list[SymbolicExpression]` — the query's selected expressions — the tuple members of a set-of, else the

**Implementation Details:**
- Key calls: `isinstance`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:282 (QueryPlanner._columns_without_keys)`

#### `QueryPlanner._group_keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L271-L274`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L271-L274) (4 LOC)

```python
def _group_keys(self) -> list[SymbolicExpression]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[SymbolicExpression]` — the query's GROUP BY key expressions (empty when it is not grouped).

**Implementation Details:**
- Key calls: `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:291 (QueryPlanner._aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:302 (QueryPlanner._grouping_report)`

#### `QueryPlanner._columns_without_keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L276-L282`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L276-L282) (7 LOC)

```python
def _columns_without_keys(self, *, keys: list[SymbolicExpression]) -> list[SymbolicExpression]
```

**Explanation:** the *"For each …"* frame, not restated as a reported column).

**Parameters:**
- `keys`: `list[SymbolicExpression]`

**Returns:** `list[SymbolicExpression]` — the selected expressions with the group keys removed (so a key is named once, in

**Implementation Details:**
- Key calls: `self._selections`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:295 (QueryPlanner._aggregation_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:308 (QueryPlanner._grouping_report)`

#### `QueryPlanner._aggregation_report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L284-L296`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L284-L296) (13 LOC)

```python
def _aggregation_report(self) -> ReportPlan | None
```

**Explanation:** GROUP BY keys split out of the reported columns), else `None`.

**Returns:** `ReportPlan | None` — The `AGGREGATION` report for a set-of selecting at least one aggregate (its

**Implementation Details:**
- Key calls: `ReportPlan`, `self._columns_without_keys`, `self._group_keys`, `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:251 (QueryPlanner._report)`

#### `QueryPlanner._grouping_report`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L298-L309`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L298-L309) (12 LOC)

```python
def _grouping_report(self) -> ReportPlan | None
```

**Explanation:** the selection minus the keys (empty when the selection is exactly the key), else `None`.

**Returns:** `ReportPlan | None` — The `GROUPING` report for a grouped query with no aggregates — its columns are

**Implementation Details:**
- Key calls: `ReportPlan`, `self._columns_without_keys`, `self._group_keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:254 (QueryPlanner._report)`

#### `QueryPlanner._selected`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L314-L315`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L314-L315) (2 LOC)

```python
@property
def _selected(self) -> SymbolicExpression | None
```

**Explanation:** Internal helper property returning `self.node.selected_variable` for `Entity` queries or `None` for multi-variable `SetOf` queries without throwing an `AttributeError`.

**Returns:** `SymbolicExpression | None`

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:268 (QueryPlanner._selections)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:325 (QueryPlanner._kind)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:349 (QueryPlanner._selected_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:356 (QueryPlanner._subject)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:417 (QueryPlanner._key_relation)`

#### `QueryPlanner._kind`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L317-L330`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L317-L330) (14 LOC)

```python
def _kind(self) -> SelectionKind
```

**Explanation:** >>> QueryPlanner(node=entity(variable(Robot, []))).plan().kind
<SelectionKind.SUBJECT: 3>

**Returns:** `SelectionKind` — The selection kind — `SET_OF`, `ENTITY_SELECTOR`, `EMPTY` or `SUBJECT`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:228 (QueryPlanner.plan)`

#### `QueryPlanner._is_the`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L332-L341`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L332-L341) (10 LOC)

```python
def _is_the(self) -> bool
```

**Explanation:** >>> QueryPlanner(node=the(entity(variable(Robot, [])))).plan().is_the
True
>>> QueryPlanner(node=entity(variable(Robot, []))).plan().is_the
False

**Returns:** `bool` — `True` when the query is quantified by `the` (a uniqueness claim).

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:229 (QueryPlanner.plan)`

#### `QueryPlanner._selected_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L343-L349`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L343-L349) (7 LOC)

```python
def _selected_type(self) -> str
```

**Explanation:** >>> QueryPlanner(node=entity(variable(Robot, []))).plan().selected_type
'Robot'

**Returns:** `str` — The display name of the selected entity's type (*"Robot"*).

**Implementation Details:**
- Key calls: `FallbackNouns.ENTITY.name_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:230 (QueryPlanner.plan)`

#### `QueryPlanner._subject`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L353-L356`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L353-L356) (4 LOC)

```python
def _subject(self) -> Variable | None
```

**Explanation:** Determines the restriction subject `Variable` of an `Entity` query by calling `restriction_subject(self.node, self._selected)`, returning `None` for non-`Entity` queries.

**Returns:** `Variable | None`

**Implementation Details:**
- Key calls: `restriction_subject`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:231 (QueryPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:363 (QueryPlanner._subject_restriction)`

#### `QueryPlanner._subject_restriction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L358-L366`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L358-L366) (9 LOC)

```python
def _subject_restriction(self) -> RestrictionPlan | None
```

**Explanation:** registry's concern), or `None` when there is no groupable subject or no WHERE.

**Returns:** `RestrictionPlan | None` — The subject's WHERE flattened into conjuncts (folding and placement are the

**Implementation Details:**
- Key calls: `RestrictionPlan`, `flatten_operands`, `self._subject`, `self._where_condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:232 (QueryPlanner.plan)`

#### `QueryPlanner._where_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L370-L372`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L370-L372) (3 LOC)

```python
def _where_condition(self) -> SymbolicExpression | None
```

**Explanation:** Extracts the condition AST from `self.node._where_expression_.condition` when a `WHERE` clause exists on the query, or returns `None` otherwise.

**Returns:** `SymbolicExpression | None`

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:233 (QueryPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:362 (QueryPlanner._subject_restriction)`

#### `QueryPlanner._aggregation_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L376-L384`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L376-L384) (9 LOC)

```python
def _aggregation_data(self) -> AggregationData | None
```

**Explanation:** Populates an `AggregationData` record (`aggregator`, `leaf`, `is_constrained_or_grouped`, `source`) whenever `is_aggregation_subquery(self.node)` is `True`, returning `None` for non-aggregation queries.

**Returns:** `AggregationData | None`

**Implementation Details:**
- Key calls: `AggregationData`, `selected_aggregator`, `aggregation_leaf_attribute`, `aggregation_source_root`, `is_aggregation_subquery`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:235 (QueryPlanner.plan)`

#### `QueryPlanner._ranking`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L388-L411`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L388-L411) (24 LOC)

```python
def _ranking(self) -> RankingPlan | None
```

**Explanation:** `limit` (ordering without a limit keeps the standalone *"ordered by …"* clause).

**Returns:** `RankingPlan | None` — The `limit` (+ ordering) decomposition, or `None` when the query has no

**Implementation Details:**
- Key calls: `RankingPlan`, `self._key_relation`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:226 (QueryPlanner.plan)`

#### `QueryPlanner._key_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L413-L420`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L413-L420) (8 LOC)

```python
def _key_relation(self, *, order_key: SymbolicExpression) -> RankingKeyRelation
```

**Explanation:** selection), `ATTRIBUTE` (a chain on it), or `OTHER` (a different root).

**Parameters:**
- `order_key`: `SymbolicExpression`

**Returns:** `RankingKeyRelation` — How *order_key* relates to the selected variable — `SELF` (the key is the

**Implementation Details:**
- Key calls: `walk_chain`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:409 (QueryPlanner._ranking)`

#### `QueryPlanner._discourse_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:L424-L430`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py#L424-L430) (7 LOC)

```python
def _discourse_root(self) -> uuid.UUID | None
```

**Explanation:** roots are not unique — the pronominalisation focus for a query with no restriction subject
(e.g. a `set_of`), so its chains read *"its …"* instead of restating the full root.

**Returns:** `uuid.UUID | None` — The single variable every chain in this query roots at, or `None` when the

**Implementation Details:**
- Key calls: `len`, `next`, `iter`, `root_variable_ids`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:237 (QueryPlanner.plan)`
