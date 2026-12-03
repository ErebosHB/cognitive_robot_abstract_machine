[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.aggregation.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py) (59 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AggregatorRule`, the `PhraseRule` that maps `Aggregator` AST nodes to either bare words (for childless `CountAll`), bare possessive phrases (inside `'whose <aggregate>'` group filters), or definite referring `NounPhrase`s tagged with `referent_id` for coreference reduction.

## Contents

- **Classes:** [`AggregatorRule`](#class-aggregatorrule) (1 methods)

## Classes

### Class `AggregatorRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:L16-L59`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py#L16-L59) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

*"the <aggregation> <plural child>"* (or *"the <aggregation> of <child>"*).

>>> verbalize_expression(max(variable(Robot, []).battery))
'the maximum of the battery of a Robot'

#### `AggregatorRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:L26-L59`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py#L26-L59) (34 LOC)

```python
def build(self, *, node: Aggregator, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Grammar rule building the `VerbalizationFragment` for an `Aggregator` node. Looks up `Aggregations.for_aggregator(type(node))`, returning the bare fragment for childless aggregates like `CountAll`; otherwise renders `node._child_` in `kind.child_number` and builds either a bare `NounPhrase` without `referent_id` when `possessive_aggregate` is active (`'whose sum of salaries'`) or a definite `NounPhrase` tagged with `referent_id=node._id_` so later `HAVING`/`ORDER BY` mentions reduce via coreference.

**Contract (Docstring):** bare aggregation word for a childless aggregate.

>>> verbalize_expression(max(variable(BankTransaction, []).amount_details.amount))
'the maximum of the amount of the amount_details of a BankTransaction'

**Parameters:**
- `node`: `Aggregator` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — the definite noun phrase for *node* — *"the <aggregation> of <child>"* — or the

**Implementation Details:**
- Key calls: `NounPhrase`, `kind.as_fragment`, `kind.complement`, `context.child`, `Aggregations.for_aggregator`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
