[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.aggregation.assembler`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py) (130 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `AggregationValueAssembler`, converting aggregation value subqueries into definite noun phrases (`'the maximum amount'`) optionally scoped with `'among <plural population> [whose ...] [such that ...] [having ...]'` via `_among_population` and `ClauseComposer`.

## Contents

- **Classes:** [`AggregationValueAssembler`](#class-aggregationvalueassembler) (2 methods)

## Classes

### Class `AggregationValueAssembler`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:L33-L130`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py#L33-L130) | **Bases:** `Assembler[Query, QueryPlan]` | **Class references:** 2 prod, 0 test

Realise an aggregation value-subquery from its query plan — an aggregation used as a
*value* (*"the maximum amount"*, or *"the sum of amounts among BankTransactions
whose …"*).  The aggregate noun is composed with an optional *"among <plural source>
[whose/such that] [having]"* scope.

>>> verbalize_expression(an(entity(max(variable(BankTransaction, []).amount_details.amount))))
'Find the maximum of the amount of the amount_details of a BankTransaction'

Reference: :cite:t:`reiter2000building` — aggregation; :cite:t:`gatt2009simplenlg` — realisation.

#### `AggregationValueAssembler.realize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:L48-L78`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py#L48-L78) (31 LOC)

```python
def realize(self, *, node: Query, plan: QueryPlan) -> VerbalizationFragment
```

**Explanation:** Assembles a verbalization fragment for an aggregation value subquery (`Query` with `plan.aggregation_data`). Falls back to `self.context.child(node=aggregation_data.aggregator)` if no leaf attribute exists; otherwise constructs a definite `NounPhrase` (`'the <aggregation> <leaf>'`) using `Aggregations.for_aggregator` and `RoleFragment.for_attribute`, returning it directly when unconstrained or wrapping it with `_among_population` when constrained or grouped.

**Contract (Docstring):** The unconstrained aggregate value — *"the <aggregation> <leaf>"*; a constrained
one adds an *"among <population> …"* scope (see `_among_population`).

**Parameters:**
- `node`: `Query` — The aggregation value-subquery.
- `plan`: `QueryPlan` — The query plan.

**Returns:** `VerbalizationFragment` — *"the <aggregation> <leaf>"*, optionally scoped *"among <source> …"*.

**Implementation Details:**
- Key calls: `self._among_population`, `NounPhrase`, `aggregation_kind.as_fragment`, `aggregation_kind.compact_complement`, `RoleFragment.for_attribute`, `Aggregations.for_aggregator`, `type`, `self.context.child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.assembler.Assembler.realize`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:158 (QueryAssembler.assemble_nested)`

#### `AggregationValueAssembler._among_population`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:L80-L130`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py#L80-L130) (51 LOC)

```python
def _among_population(self, *, node: Query, plan: QueryPlan, aggregate: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Extends an `aggregate` noun phrase with an inline `'among <plural source> [inline_modifiers] [whose ...] [such that ...] [having ...]'` population scope. Renders `plan.aggregation_data.source` in plural (falling back to `FallbackNouns.ENTITY.plural_fragment()`) and uses `ClauseComposer` to render the restriction and `HAVING` clauses inline without adding a separate scope marker (relying on the engine's provenance stamp for coreference).

**Contract (Docstring):** Build the *"among <population> …"* scope of a constrained aggregation — the source
population followed by its restriction and any HAVING clause. The clauses are rendered by
the shared `ClauseComposer`; this method only places them inline. (Whether chains
rooted at the population pronominalise is the coreference pass's concern, read from this
query's provenance.)

>>> t1 = variable(BankTransaction, domain=None)
>>> t2 = variable(BankTransaction, domain=None)
>>> verbalize_expression(the(entity(t1).where(
...     t1.amount_details.amount == an(entity(max(t2.amount_details.amount)).where(
...         t2.booking_date < datetime.datetime(2024, 1, 1))))))
'Find the unique BankTransaction such that the amount of its amount_details is equal to the maximum amount among BankTransactions whose booking_date is before January 1, 2024'

**Parameters:**
- `node`: `Query` — The aggregation value-subquery.
- `plan`: `QueryPlan` — The query plan.
- `aggregate`: `VerbalizationFragment` — The already-built aggregate noun phrase.

**Returns:** `VerbalizationFragment` — *"<aggregate> among <source> [whose …] [such that …] [having …]"*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `parts.append`, `composer.having`, `parts.extend`, `Keywords.SUCH_THAT.as_fragment`, `composer.restriction`, `ClauseComposer`, `Prepositions.AMONG.as_fragment`, `self.context.child`, `FallbackNouns.ENTITY.plural_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:78 (AggregationValueAssembler.realize)`
