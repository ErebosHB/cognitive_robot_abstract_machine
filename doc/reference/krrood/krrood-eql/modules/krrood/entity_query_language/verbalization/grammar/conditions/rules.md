[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.rules`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py) (809 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 15 classes, 3 top-level functions, 25 total functions/methods (25 active, 0 test-only, 0 unreferenced)

## Overview

Defines 15 `PhraseRule` implementations covering comparisons, logical operators, folded coordination artifacts, quantifiers, filters, and causal effects (`ComparatorRule`, `AndRule`, `OrRule`, `NotRule`, `NotVerbalizablePredicateRule`, `NotComparatorRule`, `NotBooleanAttributeRule`, `RangeFoldRule`, `CoindexedFoldRule`, `SharedSubjectComparisonsRule`, `SharedSubjectConjunctionRule`, `ForAllRule`, `ExistsRule`, `FilterRule`, `CausesEffectRule`).

> **Module docstring:** The grammar rules for conditions: comparisons, logical operators and causal effects.

## Contents

- **Top-Level Functions:** [`_negation_wrap`](#_negation_wrap), [`_causal_effect_clause`](#_causal_effect_clause), [`_boolean_causal_effect_clause`](#_boolean_causal_effect_clause)
- **Classes:** [`ComparatorRule`](#class-comparatorrule) (1 methods), [`AndRule`](#class-andrule) (1 methods), [`RangeFoldRule`](#class-rangefoldrule) (1 methods), [`CoindexedFoldRule`](#class-coindexedfoldrule) (2 methods), [`SharedSubjectComparisonsRule`](#class-sharedsubjectcomparisonsrule) (2 methods), [`SharedSubjectConjunctionRule`](#class-sharedsubjectconjunctionrule) (3 methods), [`OrRule`](#class-orrule) (1 methods), [`NotRule`](#class-notrule) (1 methods), [`NotVerbalizablePredicateRule`](#class-notverbalizablepredicaterule) (2 methods), [`NotComparatorRule`](#class-notcomparatorrule) (2 methods), [`NotBooleanAttributeRule`](#class-notbooleanattributerule) (2 methods), [`ForAllRule`](#class-forallrule) (1 methods), [`ExistsRule`](#class-existsrule) (1 methods), [`FilterRule`](#class-filterrule) (1 methods), [`CausesEffectRule`](#class-causeseffectrule) (1 methods)

## Top-Level Functions

### `_negation_wrap`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L473-L484`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L473-L484) (12 LOC)

```python
def _negation_wrap(child_fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** that cannot be negated in place. The parens glue to the child via the orthography pass.

**Parameters:**
- `child_fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — *child_fragment* wrapped as *"not (<child>)"* — the fallback negation for a clause

**Implementation Details:**
- Key calls: `PhraseFragment`, `Logicals.NOT.as_fragment`, `Punctuation.OPEN_PAREN.as_fragment`, `Punctuation.CLOSE_PAREN.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:470 (NotRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:530 (NotVerbalizablePredicateRule.build)`

### `_causal_effect_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L705-L732`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L705-L732) (28 LOC)

```python
def _causal_effect_clause(condition: SymbolicExpression, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Formats the effect side of a `CausesEffect` node into infinitival English clauses for `CausesEffectRule`. Recursively flattens `AND` conjunctions and joins them with `oxford_comma(..., pair_comma=True)`, routes boolean-attribute equalities to `_boolean_causal_effect_clause` (`'to [not] be grasped'`), and renders standard equalities as `'<left> to be <right>'`.

**Contract (Docstring):** Render *condition* as one or more effect clauses, joined with an Oxford comma for a
conjunction, for `CausesEffectRule` to prefix with the cause.

*condition* is an equality comparator, or an AND of them -- the only shapes
`krrood.entity_query_language.operators.causal.CausesEffect.__post_init__`
allows. A boolean-attribute equality reads as *"<navigation> to [not] be grasped"*
(see `_boolean_causal_effect_clause`); every other equality reads as the
generic *"<attribute> to be <value>"*.

**Parameters:**
- `condition`: `SymbolicExpression`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Recursive implementation.
- Key calls: `PhraseFragment`, `context.child`, `Keywords.TO_BE.as_fragment`, `is_boolean_attribute_chain`, `_boolean_causal_effect_clause`, `isinstance`, `_causal_effect_clause`, `flatten_operands`, `oxford_comma`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:795 (CausesEffectRule.build)`

### `_boolean_causal_effect_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L735-L764`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L735-L764) (30 LOC)

```python
def _boolean_causal_effect_clause(condition: Comparator, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Formats a boolean-attribute equality comparator inside `CausesEffect` as `'<navigation> to [not] <bare_head> [predicate_object]'` (e.g., `'the Pick to be grasped'`, `'the Animal to not have milk'`). Resolves the field's `BooleanPredicate` via `resolve_boolean_predicate`, uses `predicate.bare_head()` for grammatical infinitive form, and avoids broken double clauses like `'is grasped to be True'`.

**Contract (Docstring):** Render a boolean-attribute equality as *"<navigation> to [not] <predicate>"* --
*"the Pick to be grasped"*, *"the Animal to not have milk"*, *"a Cow to produce
milk"* -- instead of forcing the generic *"<attribute> to be <value>"* template
onto it, which reads as a broken double clause (*"a Pick is grasped to be True"*:
the attribute's own predicative reading, *"is grasped"*, left stranded before *"to
be True"*).

*<navigation>* is the chain up to (not including) the boolean attribute itself.
*<predicate>* is the field's own declared
`krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate`,
in its bare infinitive form -- whichever surface form (adjectival/possessive/verbal)
the field declares, so the clause reads naturally regardless of which one it is.

**Parameters:**
- `condition`: `Comparator`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `PhraseFragment`, `parts.append`, `predicate.predicate_object`, `predicate.bare_head`, `Logicals.NOT.as_fragment`, `context.child`, `Prepositions.TO.as_fragment`, `resolve_boolean_predicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:725 (_causal_effect_clause)`

## Classes

### Class `ComparatorRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L90-L111`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L90-L111) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

`<left> <operator> <right>` — e.g. *"is greater than 50"*.

>>> verbalize_expression(variable(Robot, []).battery > 50)
'the battery of a Robot is greater than 50'

#### `ComparatorRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L100-L111`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L100-L111) (12 LOC)

```python
def build(self, *, node: Comparator, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the comparator as a standalone predicate.

Delegating to the predicate assembler is what produces the whole *the battery of a Robot is
greater than 50* sentence; this rule contributes the dispatch from a `Comparator` node
to that predicate form.

>>> verbalize_expression(variable(Robot, []).battery > 50)
'the battery of a Robot is greater than 50'

**Parameters:**
- `node`: `Comparator` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `ConditionAssembler(context=context).predicate`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `AndRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L114-L151`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L114-L151) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Conjunction *"a, b, and c"* (Oxford comma); flattens nested ANDs. A complementary low/high
pair on one chain folds into *"… is between low and high"* — handled by the shared conjunct
rendering, so there is no separate range rule.

>>> robot = variable(Robot, [])
>>> verbalize_expression(and_(robot.battery > 50, robot.name == 'x'))
"the battery of a Robot is greater than 50, and the name of the Robot is 'x'"
>>> verbalize_expression(and_(robot.battery > 10, robot.battery < 90))
'the battery of a Robot is between 10 and 90'
>>> x = variable(int, [])
>>> verbalize_expression(and_(x > 1, x < 10, x != 5))
'an Integer is between 1 and 10 and not 5'

#### `AndRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L131-L151`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L131-L151) (21 LOC)

```python
def build(self, *, node: AND, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the flattened conjuncts, comma-joined with a trailing *"and"*.

It owns the *, and* coordination between the two conjuncts of the example; the conjunct
clauses themselves come from the shared statement assembler. When every conjunct is a value
comparison on one bare variable, it factors to the *"<subject> is …"* shared-subject main
clause via the `SharedSubjectConjunction` fold.

>>> robot = variable(Robot, [])
>>> verbalize_expression(and_(robot.battery > 50, robot.name == 'x'))
"the battery of a Robot is greater than 50, and the name of the Robot is 'x'"

**Parameters:**
- `node`: `AND` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `oxford_comma`, `Conjunctions.AND.as_fragment`, `len`, `ConditionAssembler(context=context).as_statements`, `ConditionAssembler`, `context.child`, `fold_shared_subject_conjunction`, `flatten_operands`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `RangeFoldRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L154-L184`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L154-L184) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

A folded lower/upper bound pair → *"<chain> is between low and high"*.

A `RangeFold` is the coordination microplanning artifact produced when two complementary
bounds on one chain are reduced (by the conjunct reducer). Making it a first-class verbalizable
means any caller that has reduced its conjuncts renders the result through the normal recursion
(`context.child`) — it never has to know a folding helper exists.

>>> robot = variable(Robot, [])
>>> verbalize_expression(and_(robot.battery > 10, robot.battery < 90))
'the battery of a Robot is between 10 and 90'

#### `RangeFoldRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L169-L184`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L169-L184) (16 LOC)

```python
def build(self, *, node: RangeFold, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the folded pair as *"<chain> is between low and high"*.

It owns the *is between 10 and 90* span, emitting the *between … and …* frame over the fold's
two bounds — which is why the reduced pair reads as one clause rather than two comparisons.

>>> robot = variable(Robot, [])
>>> verbalize_expression(and_(robot.battery > 10, robot.battery < 90))
'the battery of a Robot is between 10 and 90'

**Parameters:**
- `node`: `RangeFold` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `build_between`, `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `CoindexedFoldRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L187-L268`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L187-L268) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

A group of co-indexed comparators (`p.begin.X == p.end.X` for several `X`)
reduced by `fold_coindexed_groups` → one factored clause that says the shared
structure once.

Two surface forms, chosen here (recognition stays pure):

* **natural** — a pure-equality fold over *sibling* prefixes (`p.begin` / `p.end`) reads
  *"the begin and end of its period have the same month and year"*;
* **faithful** — every other foldable case (a non-equality operator, or prefixes that are not
  siblings) reads *"the month and year of the begin of its period are equal to those of the
  end of its period"*.

#### `CoindexedFoldRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L204-L252`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L204-L252) (49 LOC)

```python
def build(self, *, node: CoindexedFold, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Realizes a `CoindexedFold` representing multiple comparisons sharing left and right navigation prefixes. Checks `coindexed_natural_parts(node)`: for sibling hops under a shared prefix (e.g., `pair.bird_1.name == pair.bird_2.name`), renders `'the <hop1> and <hop2> of <prefix> have the same <terminals>'`; otherwise renders the faithful form `'the <terminals> of <left_prefix> <coindexed_operator> those of <right_prefix>'`.

**Contract (Docstring):** Say the factored clause once — the natural *"have the same"* form over sibling prefixes.

Detecting sibling prefixes selects the natural branch here (the faithful branch would instead
read *… are equal to those of …*). The two identical comparisons fold to one clause, and the
leaf they both compare — *name* — is listed once, not *"name and name"*:

>>> pair = variable(LoveBirds, [])
>>> verbalize_expression(
...     and_(pair.bird_1.name == pair.bird_2.name, pair.bird_1.name == pair.bird_2.name)
... )
'the bird_1 and bird_2 of a LoveBirds have the same name'

**Parameters:**
- `node`: `CoindexedFold` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Articles.THE.as_fragment`, `Prepositions.OF.as_fragment`, `context.child`, `coindexed_operator`, `CoindexedPhrases.THOSE_OF.as_fragment`, `oxford_comma`, `self._attribute`, `Conjunctions.AND.as_fragment`, `CoindexedPhrases.HAVE_THE_SAME.as_fragment` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

#### `CoindexedFoldRule._attribute`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L255-L268`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L255-L268) (14 LOC)

```python
@staticmethod
def _attribute(*, pair: tuple) -> RoleFragment
```

**Explanation:** It supplies just one attribute noun such as *name*; `build` calls it per hop to build
the *bird_1 and bird_2* and *name and name* lists of the factored clause.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> flatten_fragment_to_plain_text(CoindexedFoldRule._attribute(pair=('name', Bird)))
'name'

**Parameters:**
- `pair`: `tuple`

**Returns:** `RoleFragment` — The role-tagged attribute fragment for a `(name, owner)` hop.

**Implementation Details:**
- Key calls: `RoleFragment.for_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:220 (CoindexedFoldRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:228 (CoindexedFoldRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:227 (CoindexedFoldRule.build)`

### Class `SharedSubjectComparisonsRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L271-L325`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L271-L325) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Factored disjunction *"the <subject> is <tail>, …, or <tail>"* — the
`SharedSubjectComparisons` artifact produced when every disjunct of an `OR` is a value
comparison on one shared subject chain.

Saying the subject and its copula once and coordinating only the operator-and-value tails is
coordination reduction over the shared subject (the disjunctive analogue of the *"between"* range
fold). The disjunction is inclusive, so the tails are coordinated with a plain *"or"* and are
**not** fronted with *"either"* (which reads as exclusive-or). Making it a first-class
verbalizable means a caller that has folded its disjuncts renders the result through the normal
recursion (`context.child`) and never has to know a folding helper exists.

>>> robot = variable(Robot, [])
>>> verbalize_expression(or_(robot.battery > 50, robot.battery < 10))
'the battery of a Robot is greater than 50 or less than 10'

#### `SharedSubjectComparisonsRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L290-L312`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L290-L312) (23 LOC)

```python
def build(self, *, node: SharedSubjectComparisons, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the factored disjunction — subject and copula once, tails coordinated under
a plain *or*.

It owns the *is … or …* framing: the shared subject and its copula are stated
once and each comparator contributes only its copula-less operator-and-value
tail (*greater than 50*), so the disjuncts read as one clause rather than
repeating the subject per disjunct.

**Parameters:**
- `node`: `SharedSubjectComparisons` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `context.child`, `copula_with`, `oxford_comma`, `Conjunctions.OR.as_fragment`, `self._tail`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

#### `SharedSubjectComparisonsRule._tail`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L315-L325`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L315-L325) (11 LOC)

```python
@staticmethod
def _tail(*, comparator: Comparator, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** differing piece coordinated under the shared subject. A bare equality has an empty operator
core (*"is 30"* → *"30"*), so only the value is kept.

**Parameters:**
- `comparator`: `Comparator`
- `context`: `RuleContext`

**Returns:** `VerbalizationFragment` — a comparator's copula-less operator-and-value tail (*"greater than 50"*) — the

**Implementation Details:**
- Key calls: `PhraseFragment`, `flatten_fragment_to_plain_text(operator).strip`, `flatten_fragment_to_plain_text`, `context.child`, `comparator_operator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:303 (SharedSubjectComparisonsRule.build)`

### Class `SharedSubjectConjunctionRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L328-L405`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L328-L405) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Factored conjunction *"<subject> is <tail>, …, and <tail>"* — the
`SharedSubjectConjunction` artifact produced when every conjunct of an `AND` is a value
comparison on one shared *bare variable*.

The subject and the leading copula are said once and the predicate tails coordinate as one main
clause; the conjunctive analogue of `SharedSubjectComparisonsRule` (*"… is … or …"*),
so a conjunction and a disjunction over the same subject read with the same *"<subject> is …"* lead.

>>> x = variable(int, [])
>>> verbalize_expression(and_(x > 1, x < 10, x != 5))
'an Integer is between 1 and 10 and not 5'

#### `SharedSubjectConjunctionRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L344-L363`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L344-L363) (20 LOC)

```python
def build(self, *, node: SharedSubjectConjunction, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the factored conjunction — subject once, the lead copula carried by the first tail, the
tails coordinated Oxford-style.

>>> x = variable(int, [])
>>> verbalize_expression(and_(x > 5, x != 5))
'an Integer is greater than 5 and not 5'

**Parameters:**
- `node`: `SharedSubjectConjunction` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `context.child`, `oxford_comma`, `Conjunctions.AND.as_fragment`, `self._tail`, `enumerate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

#### `SharedSubjectConjunctionRule._tail`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L366-L390`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L366-L390) (25 LOC)

```python
@classmethod
def _tail(cls, *, tail, context: RuleContext, lead: bool) -> VerbalizationFragment
```

**Explanation:** Formats one conjunct tail inside a `SharedSubjectConjunction` relative clause, factoring out the shared copula after the `lead` item. Renders `RangeFold` via `between_phrase(..., compact=not lead)`, delegates non-lead `operator.ne` comparators to `cls._negated_tail` (`'not 5'`), preserves the copula when `lead` is `True` or the operator core is empty (bare equality `'is 5'`), and otherwise emits the bare operator core plus value.

**Contract (Docstring):** high"* (with the lead copula when it leads); a `Comparator` reads its
operator-and-value tail. The lead tail carries the clause's copula (*"is greater than 1"*); a
negation drops the shared copula but keeps its *"not"* (*"not 5"*, giving *"is between 1 and
10 and not 5"*); a bare equality has an empty core, so it keeps the copula (*"is 5"*) to stay
unambiguous; every other positive tail shares the lead copula and drops it
(*"less than 10"*).

**Parameters:**
- `tail`
- `context`: `RuleContext`
- `lead`: `bool`

**Returns:** `VerbalizationFragment` — one relative-clause tail. A folded `RangeFold` reads *"between low and

**Implementation Details:**
- Key calls: `PhraseFragment`, `comparator_operator`, `flatten_fragment_to_plain_text(core).strip`, `flatten_fragment_to_plain_text`, `cls._negated_tail`, `context.child`, `isinstance`, `between_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:355 (SharedSubjectConjunctionRule.build)`

#### `SharedSubjectConjunctionRule._negated_tail`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L393-L405`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L393-L405) (13 LOC)

```python
@staticmethod
def _negated_tail(*, core: VerbalizationFragment, value: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** the shared lead copula is dropped, so *"is not 5"* reduces to *"not 5"* and the temporal
*"is not at <date>"* to *"not at <date>"*. The *core* is the copula-less operator remainder,
empty for the plain inequality.

**Parameters:**
- `core`: `VerbalizationFragment`
- `value`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — a non-lead `!=` tail as *"not <core> <value>"* — the negation word is kept while

**Implementation Details:**
- Key calls: `PhraseFragment`, `parts.append`, `Logicals.NOT.as_fragment`, `flatten_fragment_to_plain_text(core).strip`, `flatten_fragment_to_plain_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:383 (SharedSubjectConjunctionRule._tail)`

### Class `OrRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L408-L450`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L408-L450) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Inclusive disjunction *"a, b, or c"*; flattens nested ORs. When every disjunct is a value
comparison on one shared subject chain it factors to *"the <subject> is … or …"* via the
`SharedSubjectComparisons` fold. The disjunction is inclusive, so it is not fronted with
*"either"* (which reads as exclusive-or).

>>> robot = variable(Robot, [])
>>> verbalize_expression(or_(robot.battery > 50, robot.name == 'x'))
"the battery of a Robot is greater than 50, or the name of the Robot is 'x'"
>>> verbalize_expression(or_(robot.battery > 50, robot.battery < 10))
'the battery of a Robot is greater than 50 or less than 10'

#### `OrRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L423-L450`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L423-L450) (28 LOC)

```python
def build(self, *, node: OR, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Grammar rule realizing an `OR` disjunction AST node. Flattens nested `OR` trees with `flatten_operands`, delegates to `context.child(node=shared_subject)` whenever `fold_shared_subject_comparisons` matches, returns the single child if only one operand exists, and otherwise joins rendered disjuncts with comma separation and a trailing `', or <last>'`.

**Contract (Docstring):** Say the flattened disjuncts as *"a, b, or c"*, or the factored *"… is … or …"*
when they share a subject.

It owns the *…, or …* framing around the disjuncts of the class example — the
comma-*or* before the last — while the disjunct clauses come from the recursion;
a shared-subject disjunction is delegated to the
`SharedSubjectComparisons` fold instead.

**Parameters:**
- `node`: `OR` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Punctuation.COMMA.as_fragment`, `Conjunctions.OR.as_fragment`, `len`, `context.child`, `fold_shared_subject_comparisons`, `flatten_operands`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `NotRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L453-L470`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L453-L470) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Generic negation *"not (<child>)"* (specialised by the guarded Not rules below).

>>> robot = variable(Robot, [])
>>> verbalize_expression(Not(_child_=or_(robot.battery > 50, robot.name == 'x')))
"not (the battery of a Robot is greater than 50, or the name of the Robot is 'x')"

#### `NotRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L463-L470`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L463-L470) (8 LOC)

```python
def build(self, *, node: Not, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Wrap the child in *"not (<child>)"* via the orthography pass.

It owns the *not (…)* wrapper of the class example — the leading *not* and the
parentheses — around the disjunction child the recursion renders.

**Parameters:**
- `node`: `Not` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `_negation_wrap`, `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `NotVerbalizablePredicateRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L487-L530`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L487-L530) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Inline-negated verbalizable predicate (Not over a predicate whose type builds its own
verbalization fragment).

Because the predicate states its clause with the typed clause vocabulary, the negation is set as
a feature on the clause's head verb or copula — realised by the morphology pass as do-support
(*"does not work"*) or copula suppletion (*"is not reachable"*) — rather than wrapping the whole
clause in *"not (...)"*. A clause with no verb or copula head has nothing to negate, so it falls
back to the wrapped form.

>>> verbalize_expression(Not(_child_=IsReachable(location=variable(Location, []), body=variable(Robot, []))))
'a Location is not reachable for a Robot'
>>> employee, department = variable(StaffMember, []), variable(Department, [])
>>> verbalize_expression(Not(_child_=WorksIn(employee=employee, department=department)))
'a StaffMember does not work in a Department'

#### `NotVerbalizablePredicateRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L506-L517`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L506-L517) (12 LOC)

```python
def when(self, *, node: Not, context: RuleContext) -> bool
```

**Explanation:** Fires when the negation wraps a predicate that builds its own verbalization
fragment.

Detecting a verbalizable-predicate child is the gate that selects this rule over
the generic `NotRule`, so the class example negates the predicate's head
verb / copula in place instead of wrapping it in *not (…)*.

**Parameters:**
- `node`: `Not` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` when the rule applies to *node*.

**Implementation Details:**
- Key calls: `isinstance`, `InstantiatedPlanner.has_fragment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `NotVerbalizablePredicateRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L519-L530`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L519-L530) (12 LOC)

```python
def build(self, *, node: Not, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the predicate with its head verb / copula negated, or wrap it when it has
neither.

Marking the clause's verb or copula negated is what yields the inline *does not
work in* / *is not reachable*; a clause with no such head has nothing to negate,
so it falls back to the *not (…)* wrapper.

**Parameters:**
- `node`: `Not` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `_negation_wrap`, `negate_clause`, `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `NotComparatorRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L533-L568`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L533-L568) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Inline negated comparator *"a is not greater than b"* (Not over a Comparator).

>>> verbalize_expression(Not(_child_=variable(Robot, []).battery > 50))
'the battery of a Robot is not greater than 50'

#### `NotComparatorRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L543-L554`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L543-L554) (12 LOC)

```python
def when(self, *, node: Not, context: RuleContext) -> bool
```

**Explanation:** Fires when the negation wraps a comparator.

Detecting that the negation wraps a `Comparator` is the gate that selects this rule
over the generic `NotRule`, which is why the example reads the inline *is not greater
than 50* instead of the wrapped *not (… is greater than 50)*.

>>> verbalize_expression(Not(_child_=variable(Robot, []).battery > 50))
'the battery of a Robot is not greater than 50'

**Parameters:**
- `node`: `Not` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` when the rule applies to *node*.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `NotComparatorRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L556-L568`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L556-L568) (13 LOC)

```python
def build(self, *, node: Not, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the inner comparator with the negation folded into the operator.

Pushing the negation into the predicate is what yields the inline *is not greater than 50*
operator span, leaving no outer *not (…)* wrapper.

>>> verbalize_expression(Not(_child_=variable(Robot, []).battery > 50))
'the battery of a Robot is not greater than 50'

**Parameters:**
- `node`: `Not` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `ConditionAssembler(context=context).predicate`, `ConditionAssembler`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `NotBooleanAttributeRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L571-L608`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L571-L608) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Negated boolean attribute chain *"<nav> is not <attribute>"* (Not over a bool-
attribute chain).

>>> verbalize_expression(Not(_child_=variable(Task, []).completed))
'a Task is not completed'

#### `NotBooleanAttributeRule.when`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L582-L593`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L582-L593) (12 LOC)

```python
def when(self, *, node: Not, context: RuleContext) -> bool
```

**Explanation:** Fires when the negation wraps a boolean-attribute chain.

Detecting a negated boolean-attribute chain is the gate that selects this rule over the
generic `NotRule`, which is why the example reads the predicative *is not completed*
instead of the wrapped *not (a Task is completed)*.

>>> verbalize_expression(Not(_child_=variable(Task, []).completed))
'a Task is not completed'

**Parameters:**
- `node`: `Not` — The candidate EQL expression.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `bool` — `True` when the rule applies to *node*.

**Implementation Details:**
- Key calls: `is_boolean_attribute_chain`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.when`

#### `NotBooleanAttributeRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L595-L608`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L595-L608) (14 LOC)

```python
def build(self, *, node: Not, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say the negated predicative *"<nav> is not <attribute>"*.

It owns the *is not completed* span, emitting the boolean attribute as a negated predicative
rather than appending a *not (…)* wrapper.

>>> verbalize_expression(Not(_child_=variable(Task, []).completed))
'a Task is not completed'

**Parameters:**
- `node`: `Not` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `ChainAssembler(context=context).boolean_predicative`, `ChainAssembler`, `context.microplan.plan_for`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `ForAllRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L611-L645`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L611-L645) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

*"for all <plural var>, <condition>"*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(for_all(robot, robot.battery > 0))
'for all Robots, their batteries are greater than 0'

#### `ForAllRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L621-L645`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L621-L645) (25 LOC)

```python
def build(self, *, node: ForAll, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Grammar rule realizing a universal quantifier `ForAll` node as `'for all <plural variable>, <condition>'`. Renders `node.variable` with `GrammaticalNumber.PLURAL` before folding `node.condition`, opening a plural discourse scope so subsequent coreference transforms variable chains inside the condition into agreeing plurals (`'their batteries are ...'`).

**Contract (Docstring):** Say *"for all <plural var>, <condition>"*.

It owns the *for all Robots,* prefix — rendering the variable as plural and joining it to the
condition — while the condition clause comes from the recursion. Rendering the variable
*plural* is what makes the body distribute over the population: the quantifier opens a
discourse scope on the variable, so the condition's chain pronominalises to the agreeing
*their batteries are* rather than repeating *the battery of the Robot is*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(for_all(robot, robot.battery > 0))
'for all Robots, their batteries are greater than 0'

**Parameters:**
- `node`: `ForAll` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Logicals.FOR_ALL.as_fragment`, `Punctuation.COMMA.as_fragment`, `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `ExistsRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L648-L679`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L648-L679) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

*"there exists <variable> such that <condition>"*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(exists(robot, robot.battery > 0))
'there exists a Robot such that its battery is greater than 0'

#### `ExistsRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L658-L679`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L658-L679) (22 LOC)

```python
def build(self, *, node: Exists, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Say *"there exists <variable> such that <condition>"*.

It owns the *there exists a Robot such that* framing around the condition; the condition
clause itself comes from the recursion. The quantifier opens a discourse scope on the
(singular) variable, so the condition pronominalises to *its battery* rather than repeating
*the battery of the Robot*.

>>> robot = variable(Robot, [])
>>> verbalize_expression(exists(robot, robot.battery > 0))
'there exists a Robot such that its battery is greater than 0'

**Parameters:**
- `node`: `Exists` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Logicals.THERE_EXISTS.as_fragment`, `Keywords.SUCH_THAT.as_fragment`, `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `FilterRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L682-L702`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L682-L702) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

Transparent wrapper (Where / Having) → delegate to the condition.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

#### `FilterRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L692-L702`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L692-L702) (11 LOC)

```python
def build(self, *, node: Filter, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Delegate transparently to the wrapped condition.

It adds no surface text of its own — unwrapping the Where/Having node so the *whose battery
is greater than 50* of the example comes entirely from the condition it forwards to.

>>> robot = variable(Robot, [])
>>> verbalize_expression(an(entity(robot).where(robot.battery > 50)))
'Find a Robot whose battery is greater than 50'

**Parameters:**
- `node`: `Filter` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `context.child`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`

### Class `CausesEffectRule`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L767-L809`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L767-L809) | **Bases:** `PhraseRule` | **Class references:** 0 prod, 0 test

`causes_effect(...)` → *"<cause attribute> causes <attribute> to be <value>"*.

Evaluates identically to a plain condition under every backend (see
`krrood.entity_query_language.operators.causal.CausesEffect`) -- only
`krrood.parametrization.probabilistic_backend.ProbabilisticBackend` additionally
reads it -- but names the searched cause explicitly, so a causal query is
recognisable from its verbalization alone rather than reading as a vague *"what"*.

>>> pick = variable(Pick, [])
>>> verbalize_expression(CausesEffect(_child_=pick.grasped == True, cause_attributes=[pick.arm]))
'the arm of a Pick causes the Pick to be grasped'

#### `CausesEffectRule.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:L783-L809`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py#L783-L809) (27 LOC)

```python
def build(self, *, node: CausesEffect, context: RuleContext) -> VerbalizationFragment
```

**Explanation:** Grammar rule realizing a `CausesEffect` node. Renders the effect subtree via `_causal_effect_clause`, falls back to `'what causes <effect>'` when `node.cause_attributes` is empty, and otherwise builds a `clause` with the cause attribute(s) (wrapped in `ConjunctivePhrase` when multiple) as subject, `Verb(lemma='cause')`, and `effect_clause`.

**Contract (Docstring):** Prefix the effect condition with *"<cause attribute> causes"*, rendering each
equality comparator through `_causal_effect_clause` -- *"<attribute> to be
<value>"*, or for a boolean attribute, *"<navigation> to [not] <predicate>"*.

Falls back to the generic *"what causes"* when built without any
`cause_attributes` (a `CausesEffect` constructed directly rather than
through `krrood.entity_query_language.query.match.Match.causes_effect`).

**Parameters:**
- `node`: `CausesEffect` — The EQL expression to verbalize.
- `context`: `RuleContext` — The per-node context (recursion and services).

**Returns:** `VerbalizationFragment` — The fragment for *node*.

**Implementation Details:**
- Key calls: `clause`, `Verb`, `len`, `ConjunctivePhrase`, `Noun`, `context.child`, `PhraseFragment`, `Keywords.WHAT_CAUSES.as_fragment`, `_causal_effect_clause`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.framework.phrase_rule.PhraseRule.build`
