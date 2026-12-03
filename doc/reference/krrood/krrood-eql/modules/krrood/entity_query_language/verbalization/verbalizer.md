[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.verbalizer`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py) (106 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `EQLVerbalizer`, the top-level programmatic builder orchestrating `MicroplanningServices` setup, `MatchAssembler` vs `fold` grammar dispatch, `DiscourseModel` projection, and `realize_tree` lowering to produce realized `VerbalizationFragment` trees.

> **Module docstring:** The verbalizer that turns an entity query into English text.

## Contents

- **Classes:** [`EQLVerbalizer`](#class-eqlverbalizer) (2 methods)

## Classes

### Class `EQLVerbalizer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:L39-L106`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py#L39-L106) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 30 test

Builds the natural-language fragment tree that represents an EQL expression.

#### `EQLVerbalizer.build`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:L44-L97`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py#L44-L97) (54 LOC)

```python
def build(self, *, expression: SymbolicExpression, services: MicroplanningServices | None=None, performative: Directive | None=None) -> VerbalizationFragment
```

**Explanation:** Main programmatic entry point converting any EQL `expression` (`Query`, `Match`, `SymbolicExpression`, or probabilistic wrapper implementing `HasExpression`) into a fully realized `VerbalizationFragment` tree. Extracts `scan_target = expression._get_expression_()`, initializes or reuses `MicroplanningServices`, snapshots `previously_introduced_referents` before folding, routes `Match` to `MatchAssembler` or folds all other nodes via `fold(..., PhraseRuleRegistry.loaded_rules())`, builds `DiscourseModel`, and lowers everything through `realize_tree`.

**Contract (Docstring):** Translate *expression* into its natural-language fragment tree.

A fresh services bundle is created when *services* is `None`; pass a shared one across
calls so repeated mentions corefer (a Robot … the Robot).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> flatten_fragment_to_plain_text(EQLVerbalizer().build(expression=a(entity(variable(Robot, [])))))
'Find a Robot'

**Parameters:**
- `expression`: `SymbolicExpression` — Any EQL symbolic expression.
- `services`: `MicroplanningServices | None` = `None` — Shared verbalization state; created automatically when omitted.
- `performative`: `Directive | None` = `None` — Explicit opening directive (Find / Generate) — usually resolved from the evaluating backend. When omitted the verb is derived from the query type.

**Returns:** `VerbalizationFragment` — Root of the fragment tree representing *expression* in natural language.

**Implementation Details:**
- Key calls: `realize_tree`, `DiscourseModel.from_expression`, `isinstance`, `MatchAssembler(context=self._match_context(services=services)).assemble`, `MatchAssembler`, `self._match_context`, `fold`, `PhraseRuleRegistry.loaded_rules`, `set`, `MicroplanningServices.from_expression` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 29)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/explanation/explanation.py:261 (ConditionAndBindings.__repr__)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:148 (VerbalizationPipeline.verbalize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/pipeline.py:188 (VerbalizationPipeline.display)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_fragments_and_roles.py:112 (test_constraint_fragment_preserves_variable_role)`, `test/krrood_test/test_eql/test_verbalization/test_fragments_and_roles.py:137 (test_constraint_fragment_preserves_attribute_role)`, `test/krrood_test/test_eql/test_verbalization/test_fragments_and_roles.py:191 (test_where_keyword_has_keyword_role)`, `test/krrood_test/test_eql/test_verbalization/test_fragments_and_roles.py:210 (test_such_that_keyword_has_keyword_role)`, `test/krrood_test/test_eql/test_verbalization/test_fragments_and_roles.py:235 (test_grouped_by_vars_are_role_fragments)` (+24 more)

#### `EQLVerbalizer._match_context`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:L100-L106`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py#L100-L106) (7 LOC)

```python
@staticmethod
def _match_context(*, services: MicroplanningServices) -> RuleContext
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `services`: `MicroplanningServices` — The pass-wide microplanning services.

**Returns:** `RuleContext` — A root context whose `child` is the fold continuation, so the match assembler recurses its selection / values / conditions through the standard grammar.

**Implementation Details:**
- Key calls: `root_context`, `PhraseRuleRegistry.loaded_rules`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/verbalizer.py:83 (EQLVerbalizer.build)`
