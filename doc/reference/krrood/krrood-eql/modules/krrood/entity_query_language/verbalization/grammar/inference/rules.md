[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.inference.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py) (58 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `InferenceRuleRule(TopLevelEntityRule)`, a more-derived guarded `PhraseRule` outranking plain `TopLevelEntityRule` whenever `InferencePlanner.can_handle` recognizes an inference rule entity, dispatching it to `InferenceAssembler`.

## Contents

- **Classes:** [`InferenceRuleRule`](#class-inferencerulerule) (2 methods)

## Classes

### Class `InferenceRuleRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py:L21-L58`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py#L21-L58) | **Bases:** `TopLevelEntityRule` | **Class references:** 0 prod, 0 test

Top-level inference-rule Entity → `IF … THEN …` block.

A refinement of `TopLevelEntityRule`: it applies exactly when that rule does
*and* the entity is an inference rule, so `select` prefers it (more-derived class)
over the plain top-level form without any tiebreak. Unlike the plain form it does
not enter query scope.

#### `InferenceRuleRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py:L33-L45`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py#L33-L45) (13 LOC)

```python
def when(self, *, node: Entity, context: RuleContext) -> bool
```

**Explanation:** variable (an inference rule).

>>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer)).startswith("If")
True

**Parameters:**
- `node`: `Entity`
- `context`: `RuleContext`

**Returns:** `bool` — `True` for a top-level entity whose selected variable is an instantiated

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().when`, `super`, `InferencePlanner.can_handle`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.query.rules.TopLevelEntityRule.when, krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.rules.TopLevelEntityRule.when`, `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `InferenceRuleRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py:L47-L58`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/rules.py#L47-L58) (12 LOC)

```python
def build(self, *, node: Entity, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** >>> from krrood.entity_query_language.factories import inference
>>> connection = variable(FixedConnection, [])
>>> drawer = inference(Drawer)(container=connection.parent, handle=connection.child)
>>> verbalize_expression(entity(drawer).where(
...     connection.parent == variable(Container, []))).startswith(
...     "If there's a FixedConnection")
True

**Parameters:**
- `node`: `Entity`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — the `IF … THEN …` block built by the inference assembler.

**Implementation Details:**
- Key calls: `InferenceAssembler(context=context).assemble`, `InferenceAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.query.rules.TopLevelEntityRule.build`, `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
