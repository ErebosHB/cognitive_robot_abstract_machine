[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.grammar.conditions.predication`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py) (647 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 6 classes, 9 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Implements standalone predicate realization via the specificity-ranked `PredicateTransform` family (`GenericComparator`, `AbsenceTransform`, `CoindexedEqualityTransform`, `BooleanPolarityTransform`, `RelationalIdentityTransform`) alongside `comparator_operator`, `negate_clause`, `coindexed_operator`, and `render_absence`.

> **Module docstring:** Predicate realization — how a comparator/condition is said as a *predicate*.

This is the predicate counterpart of the surface-form toolkit in
`…conditions.assembler.ConditionAssembler`: the assembler's `predicate` dispatches over the
`PredicateTransform` registry here (mirroring how the query assembler dispatches over
`query/ranking.py`), so the generic *"<left> <op> <right>"* is one transform alongside the absence
(*"has no …"*) and boolean-polarity (*"is [not] <attr>"*) forms — adding a predicate form is a new
subclass, nothing else changes (open/closed). The operator-word selection
(`comparator_operator`, `coindexed_operator`) and the absence rendering
(`render_absence`) live here too, since they are the lower-level pieces a predicate is built
from.

## Contents

- **Top-Level Functions:** [`_lone_coindexed_fold`](#_lone_coindexed_fold), [`comparator_operator`](#comparator_operator), [`_operator_fragment`](#_operator_fragment), [`_is_negatable_head`](#_is_negatable_head), [`negate_clause`](#negate_clause), [`coindexed_operator`](#coindexed_operator), [`render_absence`](#render_absence), [`_relation_target`](#_relation_target), [`_boolean_constraint`](#_boolean_constraint)
- **Classes:** [`PredicateTransform`](#class-predicatetransform) (2 methods), [`GenericComparator`](#class-genericcomparator) (2 methods), [`AbsenceTransform`](#class-absencetransform) (2 methods), [`CoindexedEqualityTransform`](#class-coindexedequalitytransform) (2 methods), [`BooleanPolarityTransform`](#class-booleanpolaritytransform) (2 methods), [`RelationalIdentityTransform`](#class-relationalidentitytransform) (3 methods)

## Top-Level Functions

### `_lone_coindexed_fold`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L210-L224`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L210-L224) (15 LOC)

```python
def _lone_coindexed_fold(comparator: Comparator) -> CoindexedFold | None
```

**Explanation:** (`p.begin.month == p.end.month`), or `None` when *comparator* is not co-indexed — the
one-terminal case of the conjunct-list fold, so a lone such comparison reuses the same form.

**Parameters:**
- `comparator`: `Comparator`

**Returns:** `CoindexedFold | None` — the single-terminal `CoindexedFold` for a co-indexed comparison

**Implementation Details:**
- Key calls: `CoindexedFold`, `coindexed_signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:255 (CoindexedEqualityTransform.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:266 (CoindexedEqualityTransform.render)`

### `comparator_operator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L392-L452`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L392-L452) (61 LOC)

```python
def comparator_operator(comparator: Comparator, services: MicroplanningServices, *, negated: bool=False, compact: bool | None=None, number: GrammaticalNumber=GrammaticalNumber.SINGULAR, copula: bool=True) -> VerbalizationFragment
```

**Explanation:** Selects and constructs the verbal operator fragment for a `Comparator` (such as `'is greater than'`, `'is not equal to'`, or `'is before'`). Checks for calculation equality (`==`/`!=` involving aggregations -> `Operators.CALC_EQ` with XOR negation), temporal operands (`is_temporal`), and `Operators.for_callable(operation)` (falling back to `comparator._name_` for custom operators), then applies `_operator_fragment` with `number`, `compact`, and `copula` factoring flags.

**Contract (Docstring):** Select the operator fragment for *comparator* (e.g. *"is greater than"*, *"is not
equal to"*, *"is before"*).

Handles these orthogonal concerns declaratively:

* **Calculation equality** — `==` / `!=` against an aggregation reads
  *"is equal to"* / *"is not equal to"* rather than the bare *"is"*.
* **Temporality** — datetime operands select the temporal phrase variant.
* **Negation / compactness** — flags forwarded to the vocabulary.
* **Number agreement** — the predicative (non-compact) surface factors its copula out as an
  agreeing leaf (`…vocabulary.english.predicative_operator`), so a plural subject reads
  *"are greater than"* without a duplicated plural phrase.

Of the example sentence it supplies only the operator span *is greater than*; the surrounding
chain and value come from the caller (`GenericComparator.render`).

>>> verbalize_expression(variable(Robot, []).battery > 50)
'the battery of a Robot is greater than 50'

**Parameters:**
- `comparator`: `Comparator` — The comparator expression.
- `services`: `MicroplanningServices` — Shared verbalization state.
- `negated`: `bool` = `False` — Outer negation (from a wrapping `Not`).
- `compact`: `bool | None` = `None` — Copula-less variant — the bare operator core without *"is"*. Defaults to the full copular surface (`False`) when `None`; coordinated tails pass it explicitly.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The grammatical number the predicative copula agrees with.
- `copula`: `bool` = `True` — Keep the leading copula on the predicative (non-compact) surface. Pass `False` for the bare core (*"greater than"*) when a shared copula is factored out across coordinated tails (*"is greater than 50 or less than 10"*); ignored when *compact*.

**Returns:** `VerbalizationFragment` — The operator fragment.

**Implementation Details:**
- Key calls: `_operator_fragment`, `operator_member.select`, `RoleFragment.for_operator`, `Operators.for_callable`, `is_temporal`, `Operators.CALC_EQ.select`, `is_calculation_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:154 (ConditionAssembler.attribute_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:187 (ConditionAssembler.with_attribute_modifier)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:167 (GenericComparator.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:319 (SharedSubjectComparisonsRule._tail)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:381 (SharedSubjectConjunctionRule._tail)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:386 (SharedSubjectConjunctionRule._tail)`

### `_operator_fragment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L455-L465`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L455-L465) (11 LOC)

```python
def _operator_fragment(word: OperatorWord, number: GrammaticalNumber, *, compact: bool, copula: bool) -> VerbalizationFragment
```

**Explanation:** the bare predicative core (*"greater than"*) when `not copula`, else the agreeing predicative
*"is greater than"*.

**Parameters:**
- `word`: `OperatorWord`
- `number`: `GrammaticalNumber`
- `compact`: `bool`
- `copula`: `bool`

**Returns:** `VerbalizationFragment` — the operator surface for a selected *word* — the bare compact verb when *compact*,

**Implementation Details:**
- Key calls: `predicative_operator`, `RoleFragment.for_operator`, `predicative_core`, `word.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:442 (comparator_operator)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:452 (comparator_operator)`

### `_is_negatable_head`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L468-L477`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L468-L477) (10 LOC)

```python
def _is_negatable_head(fragment: VerbalizationFragment) -> bool
```

**Explanation:** affirmative copula (*"is"* / *"are"*) the `negated` feature attaches to.

**Parameters:**
- `fragment`: `VerbalizationFragment`

**Returns:** `bool` — whether *fragment* is a clause's negatable head — a `VERB` lemma (do-support) or an

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:502 (negate_clause)`

### `negate_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L480-L511`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L480-L511) (32 LOC)

```python
def negate_clause(fragment: VerbalizationFragment) -> VerbalizationFragment | None
```

**Explanation:** Recursively searches a predicate `VerbalizationFragment` for its first negatable head verb or copula (`_is_negatable_head`) and returns a copy with `negated=True` so the downstream morphology pass realizes natural do-support (`'does not work'`) or copula negation (`'is not reachable'`). Returns `None` if no negatable head exists, signaling the caller to fall back to `'not (...)'`.

**Contract (Docstring):** Negation is set as a feature, not rewritten as text: marking the typed head leaf lets the
morphology pass realise do-support and copula suppletion uniformly with number agreement, so a
wrapping `Not` reads *"an Employee does not work in a Department"* in place rather than
*"not (an Employee works in a Department)"*.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     PhraseFragment, WordFragment,
... )
>>> from krrood.entity_query_language.verbalization.vocabulary.parts_of_speech import Verb
>>> clause = PhraseFragment(parts=[WordFragment(text="an Employee"), Verb(lemma="work").as_fragment()])
>>> negate_clause(clause).parts[1].negated
True
>>> negate_clause(WordFragment(text="a Robot")) is None
True

**Parameters:**
- `fragment`: `VerbalizationFragment` — A predicate clause built from the typed clause vocabulary.

**Returns:** `VerbalizationFragment | None` — *fragment* with its head verb or copula marked `negated` (so the morphology pass realises *"does not work"* / *"is not reachable"*), or `None` when the clause has no verb or copula head to negate — the caller then wraps it in *"not (…)"*.

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `enumerate`, `negate_clause`, `list`, `replace`, `_is_negatable_head`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:529 (NotVerbalizablePredicateRule.build)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:193 (test_negate_clause_marks_the_verb_head)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:199 (test_negate_clause_returns_none_without_a_verb_or_copula)`

### `coindexed_operator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L514-L544`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L514-L544) (31 LOC)

```python
def coindexed_operator(operation) -> VerbalizationFragment
```

**Explanation:** Builds the plural predicative operator fragment used by faithful co-indexed comparison folds (e.g., `'are equal to'` for `operator.eq` via `Operators.CALC_EQ`, or `'are greater than'` for `operator.gt` via `Operators.from_callable`). Passes `GrammaticalNumber.PLURAL` to `predicative_operator` so the copula agrees with the coordinated plural terminals.

**Contract (Docstring):** The returned fragment carries plural number; the copula only agrees once the morphology pass
runs, so realising it through `MorphologyProcessor` yields the plural copula.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> from krrood.entity_query_language.verbalization.rendering.morphology_processor import (
...     MorphologyProcessor,
... )
>>> realise = lambda fragment: flatten_fragment_to_plain_text(
...     MorphologyProcessor().process(fragment=fragment)
... )
>>> realise(coindexed_operator(operator.eq))
'are equal to'
>>> realise(coindexed_operator(operator.gt))
'are greater than'

**Parameters:**
- `operation` — A foldable comparison operator (`eq`/`gt`/`lt`/`ge`/`le`).

**Returns:** `VerbalizationFragment` — The plural copular operator fragment for the faithful co-indexed form — *"are equal to"* for `eq` (the calculation-equality reading, since two coordinated lists cannot read a bare *"are"*), *"are greater than"* for `gt`, etc. The plural copula agrees because the coordinated terminals are the grammatical subject.

**Implementation Details:**
- Key calls: `predicative_operator`, `Operators.from_callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:248 (CoindexedFoldRule.build)`

### `render_absence`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L550-L607`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L550-L607) (58 LOC)

```python
def render_absence(comparator: Comparator, context: RuleContext, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Renders a `<chain> == None` comparator as a natural absence clause agreeing with `number`. Emits `'<subject> does not exist'` (`NonExistence`) for bare variables, `'<owner> is not <verb_phrase> <target>'` (`PassiveAbsence`) when the terminal attribute has a `relational_verb_phrase`, and `'<owner> has no <attribute>'` (`Absence`) for standard attributes.

**Contract (Docstring):** Render an `<chain> == None` comparison as an absence predicate rather than a
value: an owned attribute reads *"<owner> has no <attribute>"* (the owner is the
chain minus its terminal), and a bare variable reads *"<subject> does not exist"*
(no attribute to name).

Both flip the subject and object relative to the *"<attribute> of <owner> is <value>"* frame, so
they are standalone predicates — never folded into a *"whose"* / *"respectively"* coordination
(see `…conditions.placement.WhosePredicateForm`'s guard and the match assembler's None
split). The single definition shared by the standalone predicate path (`AbsenceTransform`)
and the subject path (`…conditions.placement.AbsenceForm`).

>>> verbalize_expression(variable(Mission, []).priority == None)
'a Mission has no priority'
>>> verbalize_expression(variable(Robot, []) == None)
'a Robot does not exist'

**Parameters:**
- `comparator`: `Comparator` — The `<chain> == None` comparator.
- `context`: `RuleContext` — The per-node context (recursion and services).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The number the verb agrees with (plural owner → *"have no"* / *"do not exist"*).

**Returns:** `VerbalizationFragment` — The absence predicate fragment.

**Implementation Details:**
- Key calls: `PhraseFragment`, `context.child`, `Absence.for_number(number=number).as_fragment`, `Absence.for_number`, `RoleFragment.for_attribute`, `PassiveAbsence.for_number(number=number).as_fragment`, `PassiveAbsence.for_number`, `_relation_target`, `relational_verb_phrase`, `isinstance` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:372 (AbsenceForm.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:207 (AbsenceTransform.render)`

### `_relation_target`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L610-L628`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L610-L628) (19 LOC)

```python
def _relation_target(attribute: Attribute) -> list[VerbalizationFragment]
```

**Explanation:** related type (*"any Robot"*), or the bare *"anything"* when that type is not a nameable class
(a primitive, a typing generic, or unknown).

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> attribute = (variable(Mission, []).assigned_to == None).left
>>> [flatten_fragment_to_plain_text(part) for part in _relation_target(attribute)]
['any', 'Robot']

**Parameters:**
- `attribute`: `Attribute`

**Returns:** `list[VerbalizationFragment]` — The object of a passive absence — *"any <Type>"* using the attribute's declared

**Implementation Details:**
- Key calls: `Quantifiers.ANYTHING.as_fragment`, `isinstance`, `Quantifiers.ANY.as_fragment`, `RoleFragment.for_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:596 (render_absence)`

### `_boolean_constraint`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L631-L647`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L631-L647) (17 LOC)

```python
def _boolean_constraint(right: SymbolicExpression) -> set[bool] | None
```

**Explanation:** `{False}` for a boolean literal or singleton domain, `{True, False}` for an open domain — or
`None` when *right* is not a boolean literal / bounded boolean-domain variable.

>>> _boolean_constraint((variable(Task, []).completed == True).right)
{True}
>>> _boolean_constraint((variable(Robot, []).battery > 50).right) is None
True

**Parameters:**
- `right`: `SymbolicExpression`

**Returns:** `set[bool] | None` — The set of boolean values *right* constrains a boolean attribute to — `{True}` /

**Implementation Details:**
- Key calls: `isinstance`, `list`, `islice`, `len`, `all`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:293 (BooleanPolarityTransform.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:306 (BooleanPolarityTransform.render)`

## Classes

### Class `PredicateTransform`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L89-L130`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L89-L130) | **Bases:** `SpecificityRule` | **Class references:** 3 prod, 0 test

One way to say a comparator as a standalone predicate — the registry the
`…conditions.assembler.ConditionAssembler.predicate` form dispatches over.

`GenericComparator` is the unguarded base every special case refines, so
`SpecificityRule.most_applicable` always returns a transform (the more-specific one when it
applies, else the generic *"<left> <op> <right>"*). Adding a predicate-level transform is a new
subclass; the `predicate` method does not change (open/closed) — mirroring the
`…conditions.placement.ConditionForm` registry one level up.

>>> verbalize_expression(variable(Robot, []).battery > 50)
'the battery of a Robot is greater than 50'

#### `PredicateTransform.applies`

- **Kind:** `abstract_classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L106-L115`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L106-L115) (10 LOC)

```python
@classmethod
@abstractmethod
def applies(cls, *, comparator: Comparator, negated: bool) -> bool
```

**Explanation:** It is the gate each concrete transform overrides to claim a comparator; for the plain
`battery > 50` no special case fires, so the unguarded `GenericComparator` is
selected and the class example renders as the value comparison *is greater than 50*.

**Parameters:**
- `comparator`: `Comparator` — The comparator being said as a predicate.
- `negated`: `bool` — Whether an outer negation applies.

**Returns:** `bool` — `True` when this transform renders *comparator*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.AbsenceTransform.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.CoindexedEqualityTransform.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.BooleanPolarityTransform.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.RelationalIdentityTransform.applies`

#### `PredicateTransform.render`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L119-L130`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L119-L130) (12 LOC)

```python
@classmethod
@abstractmethod
def render(cls, *, comparator: Comparator, context: RuleContext, negated: bool) -> VerbalizationFragment
```

**Explanation:** It emits the predicate text; here the selected `GenericComparator` produces the whole
*the battery of a Robot is greater than 50* sentence in value-comparison form.

**Parameters:**
- `comparator`: `Comparator` — The comparator to render.
- `context`: `RuleContext` — The per-node context (recursion and services).
- `negated`: `bool` — Whether an outer negation applies.

**Returns:** `VerbalizationFragment` — *comparator* rendered in this transform's form.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.AbsenceTransform.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.CoindexedEqualityTransform.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.BooleanPolarityTransform.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.RelationalIdentityTransform.render`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:89 (ConditionAssembler.predicate)`

### Class `GenericComparator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L133-L170`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L133-L170) | **Bases:** `PredicateTransform` | **Class references:** 4 prod, 0 test

The unguarded default: *"<left> <operator> <right>"* (the right side in value
position).

>>> verbalize_expression(variable(Robot, []).battery > 50)
'the battery of a Robot is greater than 50'

#### `GenericComparator.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L143-L152`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L143-L152) (10 LOC)

```python
@classmethod
def applies(cls, *, comparator: Comparator, negated: bool) -> bool
```

**Explanation:** The unguarded base applies to every comparator.

Returning `True` unconditionally, it is the catch-all gate that wins whenever
no specific transform fires — which is why the class example takes the value-
comparison form *is greater than 50* rather than an absence or boolean-polarity
phrasing.

**Parameters:**
- `comparator`: `Comparator` — The comparator being said as a predicate.
- `negated`: `bool` — Whether an outer negation applies.

**Returns:** `bool` — `True` when this transform renders *comparator*.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.predication.AbsenceTransform.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.CoindexedEqualityTransform.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.BooleanPolarityTransform.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.RelationalIdentityTransform.applies`

#### `GenericComparator.render`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L155-L170`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L155-L170) (16 LOC)

```python
@classmethod
def render(cls, *, comparator: Comparator, context: RuleContext, negated: bool) -> VerbalizationFragment
```

**Explanation:** Render *"<left> <operator> <right>"* with the right side in value position.

It owns the whole *the battery of a Robot is greater than 50* span, placing the
left chain, the selected operator, and the right side in value position.

**Parameters:**
- `comparator`: `Comparator` — The comparator to render.
- `context`: `RuleContext` — The per-node context (recursion and services).
- `negated`: `bool` — Whether an outer negation applies.

**Returns:** `VerbalizationFragment` — *comparator* rendered in this transform's form.

**Implementation Details:**
- Key calls: `PhraseFragment`, `context.child`, `comparator_operator`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render`
- Overridden by: `krrood.entity_query_language.verbalization.grammar.conditions.predication.AbsenceTransform.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.CoindexedEqualityTransform.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.BooleanPolarityTransform.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.RelationalIdentityTransform.render`

### Class `AbsenceTransform`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L173-L207`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L173-L207) | **Bases:** `GenericComparator` | **Class references:** 0 prod, 0 test

A non-negated `<chain> == None` comparison → the absence predicate (*"has no …"* /
*"does not exist"*) instead of a value comparison.

>>> verbalize_expression(variable(Mission, []).priority == None)
'a Mission has no priority'

#### `AbsenceTransform.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L183-L195`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L183-L195) (13 LOC)

```python
@classmethod
def applies(cls, *, comparator: Comparator, negated: bool) -> bool
```

**Explanation:** Fires on a non-negated `<chain> == None` comparison.

Recognising the `== None` shape is the gate that selects this transform over
the generic comparator, which is why the class example reads *has no priority*
instead of a literal *is equal to None* value comparison.

**Parameters:**
- `comparator`: `Comparator`
- `negated`: `bool`

**Returns:** `bool` — Returns `not negated and comparator.operation is operator.eq and is_none_literal(comparator.right)`.

**Implementation Details:**
- Key calls: `is_none_literal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `AbsenceTransform.render`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L198-L207`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L198-L207) (10 LOC)

```python
@classmethod
def render(cls, *, comparator: Comparator, context: RuleContext, negated: bool) -> VerbalizationFragment
```

**Explanation:** Render the absence predicate instead of a value comparison.

Delegating to `render_absence` is what supplies the *a Mission has no
priority* phrasing, flipping owner and attribute into the *has no* frame.

**Parameters:**
- `comparator`: `Comparator`
- `context`: `RuleContext`
- `negated`: `bool`

**Returns:** `VerbalizationFragment` — Returns `render_absence(comparator, context)`.

**Implementation Details:**
- Key calls: `render_absence`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render`

### Class `CoindexedEqualityTransform`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L227-L266`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L227-L266) | **Bases:** `GenericComparator` | **Class references:** 0 prod, 0 test

A lone co-indexed equality over *sibling* prefixes (``p.begin.month ==
p.end.month``) → the natural *"the begin and end of <shared> have the same <leaf>"*
form. It is the single-terminal case of the co-indexed fold, rendered by the very
same rule (`context.child` on a one-terminal `CoindexedFold`) so the
phrasing has one home. Guarded to the sibling case the natural form covers; a non-
sibling lone equality keeps *"the <leaf> of a is the <leaf> of b"*.

>>> verbalize_expression(
...     a(set_of(p.period.begin.month).such_that(p.period.begin.month == p.period.end.month))
... )  # doctest: +SKIP
'the begin and end of the period of a _Statement have the same month'

#### `CoindexedEqualityTransform.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L243-L256`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L243-L256) (14 LOC)

```python
@classmethod
def applies(cls, *, comparator: Comparator, negated: bool) -> bool
```

**Explanation:** Fires on a non-negated co-indexed equality whose sibling prefixes the natural
form covers.

Recognising the single-terminal co-indexed shape is the gate that selects this
transform over the generic comparator, which is why the example reads *the begin
and end … have the same month* instead of the verbose *the month of the begin …
is the month of the end …*.

**Parameters:**
- `comparator`: `Comparator`
- `negated`: `bool`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `coindexed_natural_parts`, `_lone_coindexed_fold`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `CoindexedEqualityTransform.render`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L259-L266`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L259-L266) (8 LOC)

```python
@classmethod
def render(cls, *, comparator: Comparator, context: RuleContext, negated: bool) -> VerbalizationFragment
```

**Explanation:** Render the lone equality through the one-terminal co-indexed fold so the *have
the same* phrasing has a single home, rather than re-emitting it here.

**Parameters:**
- `comparator`: `Comparator`
- `context`: `RuleContext`
- `negated`: `bool`

**Returns:** `VerbalizationFragment` — Returns `context.child(node=_lone_coindexed_fold(comparator))`.

**Implementation Details:**
- Key calls: `context.child`, `_lone_coindexed_fold`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render`

### Class `BooleanPolarityTransform`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L269-L316`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L269-L316) | **Bases:** `GenericComparator` | **Class references:** 0 prod, 0 test

A boolean attribute compared to a boolean value → a predicative folding the value
into the verb's polarity (*"is decaf"* / *"is not decaf"* / *"is either decaf or
not"*), never *"is decaf is True"*.

>>> verbalize_expression(variable(Task, []).completed == True)
'a Task is completed'
>>> verbalize_expression(variable(Task, []).completed == False)
'a Task is not completed'

#### `BooleanPolarityTransform.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L282-L294`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L282-L294) (13 LOC)

```python
@classmethod
def applies(cls, *, comparator: Comparator, negated: bool) -> bool
```

**Explanation:** Fires on a boolean attribute compared to a boolean value/domain.

Recognising a boolean attribute against a boolean value is the gate that selects
this transform over the generic comparator, which is why the class example folds
to *is completed* instead of the literal *is completed is True*.

**Parameters:**
- `comparator`: `Comparator`
- `negated`: `bool`

**Returns:** `bool` — Returns `comparator.operation in (operator.eq, operator.ne) and is_boolean_attribute_chain(comparator.left) and (_boolean_constraint(comparator.right) is not None)`.

**Implementation Details:**
- Key calls: `is_boolean_attribute_chain`, `_boolean_constraint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `BooleanPolarityTransform.render`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L297-L316`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L297-L316) (20 LOC)

```python
@classmethod
def render(cls, *, comparator: Comparator, context: RuleContext, negated: bool) -> VerbalizationFragment
```

**Explanation:** Fold the boolean value into the verb's polarity, never *"is completed is True"*.

It owns the *is not completed* span, reading the `False` constraint to negate
the predicative copula rather than appending the value as a separate term.

**Parameters:**
- `comparator`: `Comparator`
- `context`: `RuleContext`
- `negated`: `bool`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `chain.boolean_predicative`, `chain.boolean_alternative`, `ChainAssembler`, `context.microplan.plan_for`, `_boolean_constraint`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render`

### Class `RelationalIdentityTransform`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L319-L386`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L319-L386) | **Bases:** `GenericComparator` | **Class references:** 0 prod, 0 test

An equality identifying a variable with a *relational* hop (`m.assigned_to == r`) → the
active relational predicate *"<subject> is <participle> <preposition> <owner>"* (*"it is assigned
to a Mission"*), instead of the literal *"the Robot to which a Mission is assigned is the Robot"*.

Said as a `…vocabulary.parts_of_speech.clause` so the subject pronominalises (*"it"*) and
the copula agrees, reusing the relation's participle + preposition
(`…relational_attributes.relational_verb`). The owner phrase is the recursion on the
relation's prefix, so a deeper chain reads *"… of the team of a Mission"* unchanged.

>>> robot, mission = variable(Robot, []), variable(Mission, [])
>>> verbalize_expression(an(entity(robot).where(mission.assigned_to == robot)))
'Find a Robot such that it is assigned to a Mission'

#### `RelationalIdentityTransform.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L335-L344`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L335-L344) (10 LOC)

```python
@classmethod
def applies(cls, *, comparator: Comparator, negated: bool) -> bool
```

**Explanation:** Fires on a non-negated equality whose one side is a relational hop and the other
a variable — the identity shape the active predicate collapses.

**Parameters:**
- `comparator`: `Comparator`
- `negated`: `bool`

**Returns:** `bool` — Returns `not negated and comparator.operation is operator.eq and (cls._relational_identity(comparator=comparator) is not None)`.

**Implementation Details:**
- Key calls: `cls._relational_identity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRule.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.applies`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.applies`, `krrood.patterns.specificity_ranking.SpecificityRule.applies`

#### `RelationalIdentityTransform.render`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L347-L366`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L347-L366) (20 LOC)

```python
@classmethod
def render(cls, *, comparator: Comparator, context: RuleContext, negated: bool) -> VerbalizationFragment
```

**Explanation:** Render *"<subject> is <participle> <preposition> <owner>"*, the relation's verb
supplying the participle and preposition and the recursion supplying subject and
owner phrases.

**Parameters:**
- `comparator`: `Comparator`
- `context`: `RuleContext`
- `negated`: `bool`

**Returns:** `VerbalizationFragment` — Returns `clause(Noun(content=context.child(node=subject)), Copula(), RoleFragment.for_attribute(owner=relation_hop._owner_class_, attribute_name=relation_hop._attribute_name_, text=verb.phr`.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `context.child`, `Copula`, `RoleFragment.for_attribute`, `relational_verb`, `cls._relational_identity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.grammar.conditions.predication.GenericComparator.render`, `krrood.entity_query_language.verbalization.grammar.conditions.predication.PredicateTransform.render`

#### `RelationalIdentityTransform._relational_identity`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:L369-L386`](../../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py#L369-L386) (18 LOC)

```python
@staticmethod
def _relational_identity(*, comparator: Comparator) -> tuple | None
```

**Explanation:** chain and the other a (non-literal) variable, in either order; else `None`.

**Parameters:**
- `comparator`: `Comparator`

**Returns:** `tuple | None` — `(relational_hop, subject_variable)` when one operand is a relational attribute

**Implementation Details:**
- Key calls: `isinstance`, `relational_verb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:343 (RelationalIdentityTransform.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:355 (RelationalIdentityTransform.render)`
