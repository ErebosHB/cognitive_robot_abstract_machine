[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py) (257 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 3 classes, 2 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Defines the grammar rule contract (`RenderOptions`, `RuleContext`, `PhraseRule`) and specificity dispatcher `select`, ranking candidate rules by `(mro_depth(construct), is_guarded, mro_depth(type(rule)))` via `sole_maximum` and raising `AmbiguousRuleError` on equal-specificity ties.

## Contents

- **Top-Level Functions:** [`_is_guarded`](#_is_guarded), [`select`](#select)
- **Classes:** [`RenderOptions`](#class-renderoptions) (0 methods), [`RuleContext`](#class-rulecontext) (8 methods), [`PhraseRule`](#class-phraserule) (3 methods)

## Top-Level Functions

### `_is_guarded`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L196-L208`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L196-L208) (13 LOC)

```python
def _is_guarded(rule: PhraseRule) -> bool
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.grammar.query.rules import (
...     SetOfRule, TopLevelEntityRule)
>>> _is_guarded(TopLevelEntityRule())
True
>>> _is_guarded(SetOfRule())
False

**Parameters:**
- `rule`: `PhraseRule` — A phrase rule instance.

**Returns:** `bool` — `True` when *rule* overrides `when` (a guarded rule).

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:251 (select)`

### `select`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L211-L257`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L211-L257) (47 LOC)

```python
def select(node: FoldNode, rules: Sequence[PhraseRule], context: RuleContext) -> PhraseRule | None
```

**Explanation:** Specificity-ranked rule dispatcher for the verbalization grammar. Filters `rules` to those where `isinstance(node, rule.construct)` and `rule.when(node=node, context=context)` hold, then picks the unique winner via `sole_maximum` keyed by `(mro_depth(rule.construct), _is_guarded(rule), mro_depth(type(rule)))`, raising `AmbiguousRuleError` on equal-specificity ties or returning `None` when no rule matches.

**Contract (Docstring):** Specificity key, highest wins: ``(construct MRO depth, guarded over unguarded, rule-class MRO
depth)``.

The last component lets a rule that is a *special case* of another express that by subclassing
it: when both guards hold, the more-derived rule class wins (e.g. an inference-rule entity is a
refinement of a top-level entity). This only models *subsumption* — a guard that implies
another's. Rules whose guards merely *overlap* (neither implies the other) have no is-a
relationship to express; their guards must be mutually exclusive, since an equal-specificity
tie is a collision raised as `krrood.patterns.exceptions.AmbiguousRuleError`.

The winning rule decides the phrasing: an inference-rule entity is dispatched to the
more-derived `InferenceRuleRule` (an `IF … THEN …` block) rather than the plain
top-level entity form.

>>> from krrood.entity_query_language.factories import inference
>>> fixed = variable(FixedConnection, [])
>>> verbalize_expression(entity(inference(Drawer)(
...     container=fixed.parent, handle=fixed.child))).startswith('If')
True

**Parameters:**
- `node`: `FoldNode` — The EQL expression being dispatched.
- `rules`: `Sequence[PhraseRule]` — The grammar.
- `context`: `RuleContext` — The per-node context, passed to each rule's `when`.

**Returns:** `PhraseRule | None` — The most-specific rule whose `construct` and `when` match *node*, or `None` when none apply (the caller supplies the fallback).

**Implementation Details:**
- Key calls: `sole_maximum`, `mro_depth`, `_is_guarded`, `type`, `AmbiguousRuleError`, `isinstance`, `rule.when`
- Raises: `AmbiguousRuleError` (When two rules are equally specific for *node*.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:107 (fold)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:84 (test_select_prefers_deeper_construct)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:85 (test_select_prefers_deeper_construct)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:86 (test_select_prefers_deeper_construct)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:91 (test_select_guarded_beats_unguarded_same_construct)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:99 (test_select_prefers_more_derived_rule_class_same_construct_both_guarded)` (+4 more)

## Classes

### Class `RenderOptions`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L37-L57`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L37-L57) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 0 test

The per-recursion render flags, bundled so a new one is a single field here rather than a
new positional parameter threaded through every recursion site.

Each flag is *per-fold*: it applies to the node being folded and resets for its children (so
`RuleContext.child` builds a fresh `RenderOptions` from its keyword overrides, never
inheriting the parent's).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `GrammaticalNumber` | `GrammaticalNumber.SINGULAR` | Grammatical number requested for this node.  A number-aware rule reads it to build a plural noun-phrase shape; every other rule ignores it (renders singular). |
| `inline` | `bool` | `False` | `True` when this node is being folded in chain-root position, so an `Entity` renders as an inline noun rather than a *"Find …"* / nested phrase. |
| `as_value` | `bool` | `False` | `True` when this node is being folded in *value* position (a comparator's right side, a match assignment's value), so a domain-constrained value-type `Variable` renders as its candidate set (*"one of A, B, or C"*) rather than as a subject noun (*"an int"*). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuleContext`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L61-L137`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L61-L137) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 4 test

Per-node context handed to a rule's `build`.

Bundles the recursion entry (`child`, the fold continuation) with the microplanning
services and the per-node `RenderOptions`, so a rule never recurses by hand nor reaches
for cross-cutting state directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `recurse` | `Callable[[FoldNode, RenderOptions], VerbalizationFragment]` | *(required)* | The fold continuation — given a sub-expression and its render options, returns its fragment. Rules do not call this directly; they call `child`. |
| `services` | `MicroplanningServices` | *(required)* | The owning microplanning services. |
| `options` | `RenderOptions` | `field(default_factory=RenderOptions)` | The render flags for *this* node (number / inline / value position). |

#### `RuleContext.child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L80-L102`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L80-L102) (23 LOC)

```python
def child(self, *, node: FoldNode, number: GrammaticalNumber=GrammaticalNumber.SINGULAR, inline: bool=False, as_value: bool=False) -> VerbalizationFragment
```

**Explanation:** Recurse on a sub-expression, requesting its render flags (all reset by default — they do
not inherit from this node).

>>> verbalize_expression(variable(BankTransaction, []).amount_details.amount)
'the amount of the amount_details of a BankTransaction'

**Parameters:**
- `node`: `FoldNode` — The sub-expression to fold.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — Grammatical number to build the child under.
- `inline`: `bool` = `False` — Fold the child in chain-root (inline-noun) position.
- `as_value`: `bool` = `False` — Fold the child in value position (domain variables list their candidates).

**Returns:** `VerbalizationFragment` — The child's fragment.

**Implementation Details:**
- Key calls: `self.recurse`, `RenderOptions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (76 sites) (cross-pkg: 0, intra-pkg: 76, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:59 (AggregationValueAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:104 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:39 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:107 (ChainAssembler.plural_attribute)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:129 (ChainAssembler._chain_root)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:180 (ChainAssembler._boolean_navigation)` (+70 more)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:135 (test_fold_child_re_enters_the_fold)`

#### `RuleContext.number`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L105-L107`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L105-L107) (3 LOC)

```python
@property
def number(self) -> GrammaticalNumber
```

**Explanation:** Read-only property returning `self.options.number`.

**Returns:** `GrammaticalNumber` — The grammatical number requested for this node.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 24, tests: 14)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:51 (PluralChainAttributeRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:89 (BooleanAttributeChainRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:87 (VariableRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:92 (VariableRule.build)`
- Test references: `test/krrood_test/dataset/instantiated_variable_operations.py:110 (IsEven.__call__)`, `test/krrood_test/dataset/instantiated_variable_operations.py:131 (Halved.__call__)`, `test/krrood_test/dataset/instantiated_variable_operations.py:151 (UnannotatedHalved.__call__)`, `test/krrood_test/test_eql/test_core/test_value_type_members.py:36 (test_a_method_called_with_an_attribute_of_another_variable_receives_its_value)`, `test/krrood_test/test_eql/test_core/test_value_type_members.py:50 (test_a_call_with_a_variable_argument_ranges_over_that_variables_values)` (+9 more)

#### `RuleContext.inline`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L110-L112`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L110-L112) (3 LOC)

```python
@property
def inline(self) -> bool
```

**Explanation:** Read-only property returning `self.options.inline`.

**Returns:** `bool` — Whether this node is folded in inline-noun position.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:37 (TopLevelEntityRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:77 (NestedEntityRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:140 (InlineEntityRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:173 (ResultQuantifierRule.build)`

#### `RuleContext.as_value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L115-L117`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L115-L117) (3 LOC)

```python
@property
def as_value(self) -> bool
```

**Explanation:** Read-only property returning `self.options.as_value`.

**Returns:** `bool` — Whether this node is folded in value position.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:88 (VariableRule.build)`

#### `RuleContext.refer`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L120-L122`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L120-L122) (3 LOC)

```python
@property
def refer(self) -> ReferringExpressions
```

**Explanation:** Read-only property returning `self.services.referring`.

**Returns:** `ReferringExpressions` — The referring-expression service (articles, coreference, pronouns).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:94 (VariableRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:149 (VariableRule._plural)`

#### `RuleContext.scope`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L125-L127`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L125-L127) (3 LOC)

```python
@property
def scope(self) -> BindingScope
```

**Explanation:** Read-only property returning `self.services.binding`.

**Returns:** `BindingScope` — The binding-scope service (deferred constraints + field overrides).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 50, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:75 (InstantiatedAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:79 (InstantiatedAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:80 (InstantiatedAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:948 (QueryAssembler.inline_noun)`
- Test references: `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:571 (test_every_relation_is_learned_in_the_class_scope_or_the_collection_scope)`, `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:34 (IpythonShellManager.__init__)`, `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:45 (IpythonShellManager._init_shell)`, `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:57 (IpythonShellManager.run)`, `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:58 (IpythonShellManager.run)`

#### `RuleContext.configuration`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L130-L132`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L130-L132) (3 LOC)

```python
@property
def configuration(self) -> RenderConfiguration
```

**Explanation:** Read-only property returning `self.services.configuration`.

**Returns:** `RenderConfiguration` — The render-mode flags (query depth, compact predicates).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 11, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:43 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:594 (QueryAssembler._for_each_header)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:37 (TopLevelEntityRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/rules.py:77 (NestedEntityRule.when)`
- Test references: `test/experiments_test/probabilistic_model_experiments_test/test_gaussian_mixture_speed.py:31 (test_every_query_is_measured_once_in_order)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:176 (test_enters_query_scope_wraps_build_but_not_when.ScopedRule.when)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:180 (test_enters_query_scope_wraps_build_but_not_when.ScopedRule.build)`, `test/krrood_test/test_eql/test_verbalization/test_grammar_dispatch.py:187 (test_enters_query_scope_wraps_build_but_not_when)`

#### `RuleContext.microplan`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L135-L137`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L135-L137) (3 LOC)

```python
@property
def microplan(self) -> Microplan
```

**Explanation:** Read-only property returning `self.services.microplan`.

**Returns:** `Microplan` — The plan read model (each node's plan computed once and shared).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:50 (PluralChainAttributeRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:62 (PluralChainAttributeRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:87 (BooleanAttributeChainRule.when)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:101 (BooleanAttributeChainRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/rules.py:128 (PossessiveChainRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:307 (BooleanPolarityTransform.render)` (+3 more)

### Class `PhraseRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L140-L193`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L140-L193) | **Bases:** `ABC` | **Class references:** 48 prod, 10 test

One Montague rule-to-rule clause: *for this construct, build this phrase.*

This realises the rule-to-rule mapping of Montague grammar: each construct of the source
algebra (an EQL expression) has one rule describing how it composes into the target
(English) algebra. Specificity comes primarily from `construct`; rules are otherwise flat,
except that a rule which is a *special case* of another (its guard implies the other's) may
subclass it, and `select` then prefers the more-derived class. Rules whose guards merely
overlap have no such is-a relationship and must instead keep their guards mutually exclusive.

References:

* :cite:t:`montague1970universal` — syntax algebra → semantics algebra as a homomorphism.
* :cite:t:`bach1976extension` — the rule-to-rule hypothesis (one syntactic rule ↔ one semantic rule).
* :cite:t:`janssen2021montague`, :cite:t:`szabo2022compositionality` — Montague semantics and compositionality.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `construct` | `ClassVar[type]` | *(required)* | The EQL node class this rule handles (the `isinstance` gate). |
| `enters_query_scope` | `ClassVar[bool]` | `False` | `True` on a rule whose construct is itself a query body, so an entity found anywhere within it renders as a nested noun phrase. |

#### `PhraseRule.joins_grammar`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L165-L170`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L165-L170) (6 LOC)

```python
@classproperty
def joins_grammar(cls) -> bool
```

**Explanation:** `True` when the grammar loads this rule. A rule that must stay out of it, such as
one a test defines, and its subclasses set this to `False`.

**Returns:** `bool` — Returns `True`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/registry.py:55 (PhraseRuleRegistry.loaded_rules)`

#### `PhraseRule.when`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L172-L183`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L172-L183) (12 LOC)

```python
def when(self, *, node: FoldNode, context: RuleContext) -> bool
```

**Explanation:** Extra precondition beyond `isinstance(node, construct)`.

The default accepts everything; override to express the non-`isinstance` part of the
rule's applicability (a guarded rule outranks an unguarded one on the same construct).

**Parameters:**
- `node`: `FoldNode` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` when the rule applies to *node*.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.chain.rules.PluralChainAttributeRule.when`, `krrood.entity_query_language.verbalization.grammar.chain.rules.BooleanAttributeChainRule.when`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.NotVerbalizablePredicateRule.when`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.NotComparatorRule.when`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.NotBooleanAttributeRule.when`, `krrood.entity_query_language.verbalization.grammar.inference.rules.InferenceRuleRule.when`, `krrood.entity_query_language.verbalization.grammar.instantiated.rules.InstantiatedVerbalizableRule.when`, `krrood.entity_query_language.verbalization.grammar.query.rules.TopLevelEntityRule.when` (+2 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:208 (_is_guarded)`

#### `PhraseRule.build`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py:L186-L193`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/framework/phrase_rule.py#L186-L193) (8 LOC)

```python
@abstractmethod
def build(self, *, node: FoldNode, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Build the fragment for *node*.

**Parameters:**
- `node`: `FoldNode` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.aggregation.rules.AggregatorRule.build`, `krrood.entity_query_language.verbalization.grammar.chain.rules.PluralChainAttributeRule.build`, `krrood.entity_query_language.verbalization.grammar.chain.rules.BooleanAttributeChainRule.build`, `krrood.entity_query_language.verbalization.grammar.chain.rules.PossessiveChainRule.build`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.ComparatorRule.build`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.AndRule.build`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.RangeFoldRule.build`, `krrood.entity_query_language.verbalization.grammar.conditions.rules.CoindexedFoldRule.build` (+24 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:115 (fold)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/engine.py:116 (fold)`
