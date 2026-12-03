[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.attribute_predicates`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py) (203 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 5 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Assembles English predicate clauses for boolean attributes (`SpelledOutHead`, `default_boolean_predicate`, `resolve_boolean_predicate`, `boolean_predicate_clause`, `boolean_alternative_clause`). Infers possessive, adjectival, or spelled-head readings when no explicit `GrammarMetadata` is declared and positions `'either ... or not'` based on in-place vs do-support negation.

> **Module docstring:** Assemble a boolean attribute's predicate clause.

A boolean attribute reads as a predicate whose form is declared per field
(`krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate`) or inferred
from the attribute name's shape. Each predicate builds its own head and object; this module assembles
them into the positive clause, derives the open-boolean *"either … or not"* coordination, and resolves
which predicate a field uses. The negation is *derived*, not re-templated — the head carries the
`negated` flag and the morphology pass realises do-support (*"does not have milk"*) or copula
suppletion (*"is not operational"*).

It depends only on the parts-of-speech vocabulary, the predicate types, and morphology (no `grammar`
import), so the chain assembler can call it without a cycle.

## Contents

- **Top-Level Functions:** [`default_boolean_predicate`](#default_boolean_predicate), [`resolve_boolean_predicate`](#resolve_boolean_predicate), [`boolean_predicate_clause`](#boolean_predicate_clause), [`boolean_alternative_clause`](#boolean_alternative_clause), [`_head_negates_in_place`](#_head_negates_in_place)
- **Classes:** [`SpelledOutHead`](#class-spelledouthead) (2 methods)

## Top-Level Functions

### `default_boolean_predicate`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L88-L113`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L88-L113) (26 LOC)

```python
def default_boolean_predicate(attribute_name: str) -> BooleanPredicate
```

**Explanation:** Infers a default `BooleanPredicate` grammatical reading from a snake_case boolean `attribute_name` when no explicit `GrammarMetadata` is declared. Checks `SpelledOutHead.opening(words)` first (e.g., `'has_collision'` -> possessive `'has collision'`), falls back to `AdjectivalPredicate` when `morphology.is_past_participle` or `is_likely_adjective` matches the last word (`'completed'`, `'operational'`), and otherwise defaults to `PossessivePredicate` (`'milk'` -> `'has milk'`).

**Contract (Docstring):** A best-effort fallback for a field with no explicit
`krrood.entity_query_language.verbalization.grammar_metadata.GrammarMetadata`. The
participle test is deterministic; the adjective test is a suffix heuristic, so a suffix-less
adjective (*"airborne"*) falls through to possessive. A verbal reading (*"produces milk"*) is
never inferred — a lexical verb cannot be told from a noun by shape — so it requires an explicit
`krrood.entity_query_language.verbalization.boolean_predicate.VerbalPredicate`. The
reliable source of the classification is an explicit definition through the field's grammar
metadata.

**Parameters:**
- `attribute_name`: `str` — The boolean attribute's name.

**Returns:** `BooleanPredicate` — The predicate inferred from *attribute_name*'s shape — the one whose head the name already spells (*"has_collision"* → *"has collision"*), else adjectival for a participle/adjective-shaped name (*"completed"*, *"operational"*), else possessive (*"milk"* → *"has milk"*).

**Implementation Details:**
- Key calls: `PossessivePredicate`, `morphology.is_past_participle`, `morphology.is_likely_adjective`, `AdjectivalPredicate`, `spelled_head.predicate_for`, `' '.join`, `SpelledOutHead.opening`, `attribute_name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:129 (resolve_boolean_predicate)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:95 (test_noun_name_defaults_to_possessive)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:99 (test_participle_name_defaults_to_adjectival)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:103 (test_adjective_suffix_name_defaults_to_adjectival)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:113 (test_verbs_are_never_inferred_only_declared)`, `test/krrood_test/test_eql/test_verbalization/test_method_call_chains.py:127 (test_a_possessive_name_does_not_repeat_its_verb)` (+3 more)

### `resolve_boolean_predicate`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L116-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L116-L129) (14 LOC)

```python
def resolve_boolean_predicate(attribute: Attribute) -> BooleanPredicate
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `attribute`: `Attribute` — The boolean attribute node.

**Returns:** `BooleanPredicate` — The `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate` the field declares via `krrood.entity_query_language.verbalization.grammar_metadata.GrammarMetadata`, or the `default_boolean_predicate` heuristic when the field declares none.

**Implementation Details:**
- Key calls: `default_boolean_predicate`, `GrammarMetadata.of_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:146 (ChainAssembler.boolean_predicative)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:162 (ChainAssembler.boolean_alternative)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:753 (_boolean_causal_effect_clause)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:108 (test_declared_predicate_overrides_the_heuristic)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:116 (test_verbs_are_never_inferred_only_declared)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:278 (test_adjectival_bare_head_is_the_copula_lemma)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:284 (test_possessive_bare_head_is_the_verb_lemma)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:290 (test_verbal_bare_head_is_the_declared_verb_lemma)`

### `boolean_predicate_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L132-L152`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L132-L152) (21 LOC)

```python
def boolean_predicate_clause(subject: VerbalizationFragment, predicate: BooleanPredicate, attribute: Attribute, negated: bool=False, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> Clause
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `subject`: `VerbalizationFragment` — The already-rendered subject phrase (the navigation to the attribute owner).
- `predicate`: `BooleanPredicate` — How the attribute reads as a predicate.
- `attribute`: `Attribute` — The boolean attribute node (its owner and name back the default surface).
- `negated`: `bool` = `False` — Whether the predicate is negated — realised as do-support / copula suppletion.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The subject number the head agrees with (coreference re-agrees an in-scope subject).

**Returns:** `Clause` — The subject-led predicate clause (*"the Animal has milk"* / *"is not operational"*).

**Implementation Details:**
- Key calls: `clause`, `constituents.append`, `predicate.predicate_object`, `replace`, `predicate.head`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:147 (ChainAssembler.boolean_predicative)`

### `boolean_alternative_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L155-L190`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L155-L190) (36 LOC)

```python
def boolean_alternative_clause(subject: VerbalizationFragment, predicate: BooleanPredicate, attribute: Attribute) -> Clause
```

**Explanation:** Builds an open-boolean disjunction clause for a boolean `attribute` compared against both `True` and `False` (neither polarity asserted). Inspects `_head_negates_in_place(predicate.head())` to place `'either'` grammatically: after an in-place-negating copula (`'<subject> is either operational or not'`) or before a do-support verb (`'<subject> either has milk or not'`).

**Contract (Docstring):** Where *either* attaches follows how the head negates — the same fact the morphology pass uses. A
head that negates in place (copula, *"is"* → *"is not"*) is shared across both polarities, so only
the object is coordinated and *either* sits after it: *"is either operational or not"*. A head that
negates via do-support (a verb, *"has"* → *"does not have"*) is not shared, so the whole verb
phrase is coordinated and *either* fronts the head: *"either has milk or not"*, *"either breathes
or not"*.

**Parameters:**
- `subject`: `VerbalizationFragment` — The already-rendered subject phrase.
- `predicate`: `BooleanPredicate` — How the attribute reads as a predicate.
- `attribute`: `Attribute` — The boolean attribute node.

**Returns:** `Clause` — The open-boolean predicate — for a boolean attribute left open (compared to a both-`True`-and-`False` domain), so neither polarity is asserted (*"is either operational or not"*, *"either has milk or not"*).

**Implementation Details:**
- Key calls: `clause`, `constituents.append`, `_head_negates_in_place`, `predicate.predicate_object`, `predicate.head`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:163 (ChainAssembler.boolean_alternative)`

### `_head_negates_in_place`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L193-L203`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L193-L203) (11 LOC)

```python
def _head_negates_in_place(head: VerbalizationFragment) -> bool
```

**Explanation:** Mirrors the `OPERATOR`-vs-`VERB` split the
`krrood.entity_query_language.verbalization.rendering.morphology_processor.MorphologyProcessor`
uses — the one fact that also decides where *either* attaches in an open-boolean coordination.

**Parameters:**
- `head`: `VerbalizationFragment` — A predicate's finite head leaf.

**Returns:** `bool` — Whether *head* realises negation on itself (copula suppletion, *"is not"*) rather than via do-support (*"does not have"*).

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:177 (boolean_alternative_clause)`

## Classes

### Class `SpelledOutHead`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L52-L85`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L52-L85) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

A word a boolean attribute's name can open with that already spells the head of the
predicate the attribute reads as.

`has_collision` says *have* itself, so the predicate it reads as must take the
rest of the name as its object and not say *have* a second time (*"has collision"*,
never *"has has collision"*).

#### `SpelledOutHead.opening`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L68-L76`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L68-L76) (9 LOC)

```python
@classmethod
def opening(cls, *, words: list[str]) -> SpelledOutHead | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `words`: `list[str]` — The words of an attribute's name, in order.

**Returns:** `SpelledOutHead | None` — The head *words* opens with and also says something about, or `None` when it opens with no head or says nothing beyond it (a field simply called `has`).

**Implementation Details:**
- Key calls: `next`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:106 (default_boolean_predicate)`

#### `SpelledOutHead.predicate_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:L78-L85`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py#L78-L85) (8 LOC)

```python
def predicate_for(self, *, phrase: str) -> BooleanPredicate
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `phrase`: `str` — The words of the field name after this head.

**Returns:** `BooleanPredicate` — The predicate whose head this word spells, saying *phrase*.

**Implementation Details:**
- Key calls: `AdjectivalPredicate`, `PossessivePredicate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:108 (default_boolean_predicate)`
