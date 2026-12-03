[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.clauses.planner`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py) (90 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GroupPlan` and `GroupedByPlanner`, inspecting a `Query`'s `_grouped_by_builder_` to extract grouping keys, aggregated selections, and whether aggregated columns should be woven into the `grouped by` clause.

## Contents

- **Classes:** [`GroupPlan`](#class-groupplan) (1 methods), [`GroupedByPlanner`](#class-groupedbyplanner) (2 methods)

## Classes

### Class `GroupPlan`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:L13-L46`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py#L13-L46) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 0 test

The GROUP BY keys and the expressions aggregated over them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keys` | `list[SymbolicExpression]` | *(required)* | The group-by key expressions (empty ⇒ a bare *"grouped"* / no clause). |
| `aggregated` | `list[SymbolicExpression]` | *(required)* | Selected expressions aggregated (not group keys) — rendered plural; empty when the query selects no aggregations. |
| `weaves_aggregated` | `bool` | `False` | `True` when the query weaves its aggregated selections into the clause (*"and the <aggregated> are grouped by …"*) — an entity query.  A set-of renders its selections in the tuple, so it does not. This is the *what to say* decision the assembler used to take by reading the query type (`isinstance(node, SetOf)`) at render time. |

#### `GroupPlan.has_keys`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:L40-L46`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py#L40-L46) (7 LOC)

```python
@property
def has_keys(self) -> bool
```

**Explanation:** >>> GroupPlan(keys=[], aggregated=[]).has_keys
False

**Returns:** `bool` — `True` when the query carries at least one group-by key.

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/assembler.py:111 (GroupedByAssembler.clause)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2318 (test_grouped_by_planner_extracts_keys_without_rendering)`

### Class `GroupedByPlanner`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:L50-L90`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py#L50-L90) | **Bases:** `Planner[Query, GroupPlan]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Decompose a query's GROUP BY into a `GroupPlan`.

The query-algebra facts — which keys group the results and which selections are aggregated over
them — are owned by the EQL expressions (`GroupedBy.group_key_root_ids` and
`Query.aggregated_selections`); this planner only packages them into the verbalization plan.

Reference: :cite:t:`reiter2000building` — content/structure determination (microplanning).

>>> employee = variable(Employee, [])
>>> GroupedByPlanner(
...     node=a(set_of(employee.department, sum(employee.salary)).grouped_by(employee.department))
... ).plan().has_keys
True

#### `GroupedByPlanner.plan`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:L67-L82`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py#L67-L82) (16 LOC)

```python
def plan(self) -> GroupPlan
```

**Explanation:** >>> GroupedByPlanner(node=an(entity(variable(Employee, [])))).plan().has_keys
False

**Returns:** `GroupPlan` — The group plan: the group-by keys and the expressions aggregated over them.

**Implementation Details:**
- Key calls: `GroupPlan`, `list`, `self.node.aggregated_selections`, `isinstance`, `self._grouped_by`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.planner.Planner.plan`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2317 (test_grouped_by_planner_extracts_keys_without_rendering)`

#### `GroupedByPlanner._grouped_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:L84-L90`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py#L84-L90) (7 LOC)

```python
def _grouped_by(self) -> GroupedBy | None
```

**Explanation:** >>> GroupedByPlanner(node=an(entity(variable(Employee, []))))._grouped_by() is None
True

**Returns:** `GroupedBy | None` — The query's grouped-by expression (`None` when the query is ungrouped).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/clauses/planner.py:73 (GroupedByPlanner.plan)`
