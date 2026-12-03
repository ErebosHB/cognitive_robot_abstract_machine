[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.probabilistic_query_rules`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py) (135 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Registers EQL English verbalization `PhraseRule` subclasses (`DistributionRule` and `ProbabilityRule`) for `Distribution` and `Probability` queries. Once `krrood.parametrization` is imported, `PhraseRuleRegistry.loaded_rules` automatically discovers these rules to render human-readable descriptions of probabilistic queries.

> **Module docstring:** Grammar rules for the probabilistic query constructs:
`krrood.parametrization.probabilistic_queries.Distribution` and
`krrood.parametrization.probabilistic_queries.Probability`.

`krrood.entity_query_language.verbalization.grammar.framework.registry.PhraseRuleRegistry.loaded_rules`
includes them once this module is loaded, which loading `krrood.parametrization` does.

## Contents

- **Classes:** [`DistributionRule`](#class-distributionrule) (1 methods), [`ProbabilityRule`](#class-probabilityrule) (1 methods)

## Classes

### Class `DistributionRule`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:L43-L102`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py#L43-L102) | **Bases:** `PhraseRule` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Realise `distribution_of(match)` as *"The distribution over <match subject>,
given that …, where …"*, naming the `marginalize_for` variables in the subject.

Example::

    >>> from krrood.entity_query_language.factories import a
    >>> from krrood.entity_query_language.factories import distribution_of
    >>> match = a(Robot)(name="R2", battery=...)
    >>> verbalize_expression(distribution_of(match))
    "The distribution over a Robot given that its name is 'R2'"
    >>> verbalize_expression(distribution_of(match, marginalize_for=(match.battery,)))
    "The distribution over the battery of a Robot given that its name is 'R2'"

#### `DistributionRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:L61-L102`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py#L61-L102) (42 LOC)

```python
def build(self, *, node: Distribution, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Constructs the English `BlockFragment` verbalization for a `distribution_of(match, marginalize_for=...)` query within EQL's grammar framework. Sets `performative_override` to `Directive.DISTRIBUTION_OVER`, plans the inner match via `MatchAssembler`, formats any `marginalize_for` attributes as an Oxford-comma list of `RoleFragment`s ('the <attrs> of <subject>'), and appends optional `given that` and `where` clause blocks.

**Inherited Contract (`krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`):** Build the fragment for *node*.

**Parameters:**
- `node`: `Distribution` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `BlockFragment`, `node.match._get_expression_`, `items.append`, `assembler._where_block`, `assembler._given_that_block`, `PhraseFragment`, `Directive.DISTRIBUTION_OVER.as_fragment`, `oxford_comma`, `RoleFragment.for_attribute`, `Conjunctions.AND.as_fragment` (+5 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `ProbabilityRule`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:L106-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py#L106-L135) | **Bases:** `PhraseRule` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Realise `probability_of(condition, evidence=evidence)` as *"the probability that
<condition> given that <evidence>"*, reading condition and evidence as they would
inside a `where` clause.

Example::

    >>> from krrood.entity_query_language.factories import variable
    >>> from krrood.entity_query_language.factories import probability_of
    >>> robot = variable(Robot, [])
    >>> verbalize_expression(probability_of(robot.battery > 50))
    'the probability that the battery of a Robot is greater than 50'

#### `ProbabilityRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py:L123-L135`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/probabilistic_query_rules.py#L123-L135) (13 LOC)

```python
def build(self, *, node: Probability, context: RuleContext) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`):** Build the fragment for *node*.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `node`: `Probability` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.GIVEN_THAT.as_fragment`, `context.child`, `Keywords.THE_PROBABILITY_THAT.as_fragment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
