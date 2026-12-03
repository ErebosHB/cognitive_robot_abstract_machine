[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py) (611 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 11 classes, 3 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Defines the public typed part-of-speech API (611 LOC) used inside `Verbalizable._verbalization_fragment_` across CRAM packages: `ClauseElement` (`Noun`, `Verb`, `VerbForm`, `Adjective`, `Copula`, `OneOf`, `DisjunctivePhrase`, `ConjunctivePhrase`), `clause`, `predicate_clause`, `function_as_noun`, and `FunctionVerbalizationTemplates` (`possessive`, `custom_relation`).

> **Module docstring:** The typed parts of speech a predicate clause is built from, before any word is
inflected.

## Contents

- **Top-Level Functions:** [`clause`](#clause), [`function_as_noun`](#function_as_noun), [`predicate_clause`](#predicate_clause)
- **Classes:** [`ClauseElement`](#class-clauseelement) (1 methods), [`Noun`](#class-noun) (3 methods), [`Verb`](#class-verb) (1 methods), [`VerbForm`](#class-verbform) (1 methods), [`Adjective`](#class-adjective) (1 methods), [`Copula`](#class-copula) (3 methods), [`OneOf`](#class-oneof) (1 methods), [`DisjunctivePhrase`](#class-disjunctivephrase) (1 methods), [`ConjunctivePhrase`](#class-conjunctivephrase) (1 methods), [`ClauseConstituent`](#class-clauseconstituent) (1 methods), [`FunctionVerbalizationTemplates`](#class-functionverbalizationtemplates) (2 methods)

## Top-Level Functions

### `clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L386-L422`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L386-L422) (37 LOC)

```python
def clause(*constituents: ClauseConstituent) -> Clause
```

**Explanation:** Primary public vocabulary builder (13 cross-package production calls across `semantic_digital_twin` and `experiments`, 18 intra-package calls) assembling typed part-of-speech `*constituents` into a `Clause` fragment for `Verbalizable._verbalization_fragment_` implementations. Automatically detects a leading `ConjunctivePhrase` with `>= 2` items and tags the following predicate constituent (`parts[1]`) plural via `apply_subject_verb_agreement` at build time.

**Contract (Docstring):** Build a predicate clause from typed part-of-speech constituents.

A predicate states its affirmative form once — *"<subject> works in <object>"* —
`clause(Noun(subject), Verb("work"), Prepositions.IN, Noun(object))` — and the realisation
passes handle agreement and negation. A raw `VerbalizationFragment` is accepted too, so a rendered
field fragment can be dropped in directly. The result is a `Clause`, so coreference
treats the first constituent as the clause's subject (pronominalisation, verb agreement).

A subject built from `ConjunctivePhrase` (*"A, B, and C"*) is a coordination of ≥ 2
distinct entities, so the following predicate word (`Copula` / `Verb`) is tagged
plural here, at build time — coordination is static knowledge, unlike a quantified
population's plurality, which the coreference pass decides once it knows the subject is in
scope.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text, WordFragment,
... )
>>> flatten_fragment_to_plain_text(
...     clause(Noun(content=WordFragment(text="an Employee")), Verb(lemma="work"), Prepositions.IN,
...            Noun(content=WordFragment(text="a Department")))
... )
'an Employee work in a Department'

**Parameters:**
- `*constituents`: `ClauseConstituent` — The clause's elements in surface order.

**Returns:** `Clause` — The clause fragment.

**Implementation Details:**
- Key calls: `Clause`, `len`, `apply_subject_verb_agreement`, `constituent.as_fragment`, `list`, `ConjunctivePhrase`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (13 sites) (cross-pkg: 13, intra-pkg: 18, dynamic: 0, tests: 30)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:217 (StatedRelation._verbalization_fragment_)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:381 (UnreadCondition._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:108 (InContactWith._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:223 (SupportedBy._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:290 (Supports._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:368 (InsideRegion._verbalization_fragment_)` (+7 more)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1110 (IsSubclass._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1149 (IsClass._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:467 (Triple._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:526 (HasType._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:642 (Is._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:53 (IsSameSemanticEntity._verbalization_fragment_)` (+12 more)
- Test references: `test/krrood_test/dataset/blocks_world.py:143 (IsOn._verbalization_fragment_)`, `test/krrood_test/dataset/instantiated_variable_operations.py:114 (IsEven._verbalization_fragment_)`, `test/krrood_test/dataset/semantic_world_like_classes.py:159 (ContainsType._verbalization_fragment_)`, `test/krrood_test/dataset/value_comparisons.py:45 (IsGreaterThan._verbalization_fragment_)`, `test/krrood_test/dataset/value_comparisons.py:80 (IsGreaterThanByMargin._verbalization_fragment_)` (+25 more)

### `function_as_noun`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L425-L441`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L425-L441) (17 LOC)

```python
def function_as_noun(name: str, getter_prefix: str='get') -> str
```

**Explanation:** imperative *getter_prefix* so `GetQuarter` reads as *"quarter"*; a plain-noun name is unchanged.

>>> function_as_noun("GetQuarter")
'quarter'
>>> function_as_noun("RemainingLoad")
'remaining load'

**Parameters:**
- `name`: `str` — The function's identifier (or class name).
- `getter_prefix`: `str` = `'get'` — A leading imperative word (default `"get"`) dropped when reading a getter's name as a noun (`get_quarter` -> *"quarter"*).

**Returns:** `str` — a value (non-boolean) symbolic function class's name as noun words, dropping a leading

**Implementation Details:**
- Key calls: `' '.join`, `len`, `words[0].lower`, `camel_case_to_words(name).split`, `camel_case_to_words`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:492 (FunctionVerbalizationTemplates.possessive)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:535 (FunctionVerbalizationTemplates.custom_relation)`

### `predicate_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L542-L611`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L542-L611) (70 LOC)

```python
def predicate_clause(predicate_class: type, subject: ClauseConstituent, *objects: ClauseConstituent) -> Clause
```

**Explanation:** Opt-in class-name-driven clause builder used across `coraplex` and `semantic_digital_twin` (`world_rdr/rules.py`) to turn a CamelCase `predicate_class` and its `(subject, *objects)` operands into a structured `Clause`. Detects leading copular names (`head.lower() in Copula.forms`, e.g., `IsReachable`) vs verb-first names (`ConnectsTo`), and when a copular predicate takes trailing objects without ending in a preposition (e.g., `IsOneMonth(begin, end)`), reframes it grammatically as `'<complement> holds given <operands>'`.

**Contract (Docstring):** Build a predicate clause from a predicate's *class* and its operands — the boolean
counterpart of `FunctionVerbalizationTemplates.possessive`.

The class name (CamelCase or snake_case) is read as the predicate. A copular name — its leading
word a form of *"be"* (`IsReachable`) — uses the copula with the remaining words as the
complement (*"<subject> is reachable"*). Any other name reads verb-first, so a wrapping `Not`
negates it with do-support (`ConnectsTo` → *"<subject> connects to <object>"*). The first
operand is the subject; any further operands are trailing objects.

A copular complement attaches trailing operands only through a final preposition
(`is_supported_by` → *"… is supported by <object>"*). With none, an adjective/noun complement
cannot take them as objects and naming any single operand the subject would be a false claim, so
the condition is stated to *hold given* all operands: *"one month holds given the begin and the end"*.

> **Note:** The class name is only read as an English predicate when it happens to be a grammatical
    verb phrase (`IsReachable`, `ConnectsTo`). This surface is opt-in — a predicate uses it by
    building its `…predicate.Verbalizable._verbalization_fragment_` from this function; one
    whose name does not read that way builds a custom clause from the `clause` vocabulary
    instead.

A bare literal `Noun` (e.g. `Noun("Robot")`) still needs the lowering passes
(`…rendering.realization.realize_tree`) to choose its article before it can be flattened
to text — the examples below realize the clause first, the same as a full query render does.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> from krrood.entity_query_language.verbalization.rendering.realization import (
...     realize_tree,
... )
>>> def render(fragment):
...     return flatten_fragment_to_plain_text(realize_tree(fragment))
>>> class IsReachable: pass
>>> render(predicate_clause(IsReachable, Noun(content="Robot")))
'a Robot is reachable'
>>> class ConnectsTo: pass
>>> render(predicate_clause(ConnectsTo, Noun(content="body"), Noun(content="gripper")))
'a body connects to a gripper'
>>> class IsOneMonth: pass
>>> render(predicate_clause(IsOneMonth, Noun.the(head="begin"), Noun.the(head="end")))
'one month holds given the begin and the end'

**Parameters:**
- `predicate_class`: `type` — The predicate's class; its name is read as the predicate.
- `subject`: `ClauseConstituent` — The first operand, rendered as the clause's subject.
- `*objects`: `ClauseConstituent` — Any further operands, rendered as trailing objects.

**Returns:** `Clause` — The predicate clause.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `VerbForm`, `Prepositions.texts`, `ConjunctivePhrase(items=[Noun(content=subject), *(Noun(content=obj) for obj in objects)]).as_fragment`, `ConjunctivePhrase`, `PhraseFragment`, `Verb`, `WordFragment` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `coraplex/src/coraplex/querying/predicates.py:83 (GripperHolds._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:275 (IsNamedAfter._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:304 (NamesARecognisedKind._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:334 (IsNamedAfterFurniture._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:412 (IsPartOfARobot._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:443 (HasCollisionGeometry._verbalization_fragment_)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:44 (<module>)`, `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:45 (<module>)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:179 (test_holds_given_branch_keeps_its_singular_subject)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:1681 (test_name_based_clause_reads_a_verb_name_verb_first.EarnsMoreThan._verbalization_fragment_)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:1706 (test_name_based_clause_reads_a_copular_name_as_subject_is_complement.IsActive._verbalization_fragment_)`

## Classes

### Class `ClauseElement`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L51-L64`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L51-L64) | **Bases:** `ABC` | **Class references:** 8 prod, 0 test

One typed part-of-speech constituent of a predicate clause.

A predicate's `_verbalization_fragment_` builds its clause from these elements
rather than raw fragments, so the author writes the affirmative, present-tense form
once and the realisation passes inflect it (verb agreement, copula suppletion) and
negate it (do- support). The element only declares *what part of speech* a word is;
how it is realised is the morphology pass's job.

#### `ClauseElement.as_fragment`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L63-L64`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L63-L64) (2 LOC)

```python
@abstractmethod
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `VerbalizationFragment` — the fragment this element contributes to the clause.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.Noun.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.Verb.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.VerbForm.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.Adjective.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.Copula.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.OneOf.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.DisjunctivePhrase.as_fragment`, `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ConjunctivePhrase.as_fragment`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:102 (Noun.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:221 (Copula.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:275 (OneOf.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:359 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:358 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:419 (clause)`

### Class `Noun`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L68-L120`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L68-L120) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 50 prod, 50 test

A noun constituent — a predicate
`krrood.entity_query_language.predicate.VerbalizationField`, an already-
rendered fragment, or a literal noun given by its *head word only*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `content` | `str \| ClauseConstituent` | *(required)* | A literal noun *head* (the article is a feature, not part of the text — write `"instance"`, not `"an instance"`), or any constituent (a field, a rendered fragment) rendered as-is. |
| `definiteness` | `Definiteness` | `Definiteness.INDEFINITE` | For a literal-head noun, the article to realise — *"an instance"* (indefinite, the default) vs *"the instance"*.  Ignored when *content* is already a rendered constituent. |

#### `Noun.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L90-L102`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L90-L102) (13 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** chosen by the determiner pass (*"a"* / *"an"*) and the head pluralises and reduces with
coreference — else the constituent's own fragment.

>>> Noun(content="instance").as_fragment().definiteness
<Definiteness.INDEFINITE: 'indefinite'>

**Returns:** `VerbalizationFragment` — an indefinite (or definite) noun phrase for a literal head — so the article is

**Implementation Details:**
- Key calls: `self.content.as_fragment`, `isinstance`, `NounPhrase`, `WordFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 33, tests: 2)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:130 (PossessivePredicate.predicate_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:172 (VerbalPredicate.predicate_object)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:318 (DisjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:494 (FunctionVerbalizationTemplates.possessive)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:535 (FunctionVerbalizationTemplates.custom_relation)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_symbolic_function_verbalization.py:51 (RemainingLoad._verbalization_fragment_)`, `test/krrood_test/test_eql/test_verbalization/test_symbolic_function_verbalization.py:99 (Doubled._verbalization_fragment_)`

#### `Noun.the`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L105-L111`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L105-L111) (7 LOC)

```python
@classmethod
def the(cls, *, head: str) -> Noun
```

**Explanation:** >>> Noun.the(head="name").as_fragment().definiteness
<Definiteness.DEFINITE: 'definite'>

**Parameters:**
- `head`: `str`

**Returns:** `Noun` — a definite literal noun (*"the name"*).

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:645 (Is._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/role_predicates.py:56 (IsSameSemanticEntity._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:535 (FunctionVerbalizationTemplates.custom_relation)`
- Test references: `test/krrood_test/test_eql/test_core/test_queries.py:694 (test_select_predicate.HasName._verbalization_fragment_)`, `test/krrood_test/test_eql/test_core/test_queries.py:746 (test_literal_predicate.HasName._verbalization_fragment_)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:179 (test_holds_given_branch_keeps_its_singular_subject)`

#### `Noun.bare`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L114-L120`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L114-L120) (7 LOC)

```python
@classmethod
def bare(cls, *, head: str) -> Noun
```

**Explanation:** Alternative constructor returning a `Noun(content=head, definiteness=Definiteness.BARE)` without any article (`'of type'` instead of `'of a type'`). Used across packages and built-in predicates like `HasType._verbalization_fragment_`.

**Contract (Docstring):** >>> Noun.bare(head="type").as_fragment().definiteness
<Definiteness.BARE: 'bare'>

**Parameters:**
- `head`: `str`

**Returns:** `Noun` — a bare literal noun with no article (*"of type"*, not *"of a type"*).

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:384 (UnreadCondition._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:112 (InContactWith._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:598 (HoldsOpenableParts._verbalization_fragment_)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:530 (HasType._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:494 (FunctionVerbalizationTemplates.possessive)`

### Class `Verb`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L124-L149`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L124-L149) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 17 prod, 23 test

A lexical verb given as its lemma.

The morphology pass realises it present-tense (*"work"* → *"works"*) and negates it
with do-support (*"does not work"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lemma` | `str` | *(required)* | The verb's base form (*"work"*, *"contain"*, *"love"*). |
| `number` | `GrammaticalNumber` | `GrammaticalNumber.SINGULAR` | The subject number the verb agrees with — `PLURAL` reads the bare *"work"* / *"have"* for a coordinated or plural subject. |

#### `Verb.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L143-L149`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L143-L149) (7 LOC)

```python
def as_fragment(self) -> RoleFragment
```

**Explanation:** >>> Verb(lemma="work").as_fragment().role
<SemanticRole.VERB: 'verb'>

**Returns:** `RoleFragment` — a `VERB`-role leaf carrying the lemma for the morphology pass to inflect.

**Implementation Details:**
- Key calls: `RoleFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 32, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:123 (PossessivePredicate.head)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:164 (VerbalPredicate.head)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:120 (test_verb_element_is_a_verb_role_leaf_carrying_the_lemma)`

### Class `VerbForm`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L153-L170`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L153-L170) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

A lexical verb given in any of its forms (*"connects"*), as read off a predicate's
name; the morphology pass reduces it to its lemma before inflecting it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `form` | `str` | *(required)* | The verb as written (*"connects"*, *"has"*). |

#### `VerbForm.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L164-L170`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L164-L170) (7 LOC)

```python
def as_fragment(self) -> VerbFormFragment
```

**Explanation:** >>> VerbForm(form="connects").as_fragment().role
<SemanticRole.VERB: 'verb'>

**Returns:** `VerbFormFragment` — a `VERB`-role leaf carrying the form for the morphology pass to inflect.

**Implementation Details:**
- Key calls: `VerbFormFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:102 (Noun.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:221 (Copula.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:275 (OneOf.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:359 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:358 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:419 (clause)`

### Class `Adjective`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L174-L190`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L174-L190) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 19 test

A predicative adjective complement after a copula (*"is **reachable**"*).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `word` | `str` | *(required)* | The adjective's surface word. |

#### `Adjective.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L184-L190`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L184-L190) (7 LOC)

```python
def as_fragment(self) -> WordFragment
```

**Explanation:** >>> Adjective(word="reachable").as_fragment().text
'reachable'

**Returns:** `WordFragment` — a plain word leaf for the adjective.

**Implementation Details:**
- Key calls: `WordFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:98 (AdjectivalPredicate.predicate_object)`

### Class `Copula`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L194-L221`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L194-L221) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 28 prod, 19 test

The copula *"is"* of a predicative clause — realised for number (*"is"* / *"are"*)
and negation (*"is not"*) by the morphology pass.

#### `Copula.lemma`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L201-L205`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L201-L205) (5 LOC)

```python
@classproperty
def lemma(cls) -> str
```

**Explanation:** The copula's base form, *"be"*.

**Returns:** `str` — Returns `'be'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:94 (AdjectivalPredicate.bare_head)`

#### `Copula.forms`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L208-L213`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L208-L213) (6 LOC)

```python
@classproperty
def forms(cls) -> frozenset[str]
```

**Explanation:** Every simple form of *"be"*, the words that make a predicate name copular
(`IsReachable`, `WasMoved`).

**Returns:** `frozenset[str]` — Returns `frozenset({'be', 'am', 'is', 'are', 'was', 'were'})`.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:595 (predicate_clause)`

#### `Copula.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L215-L221`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L215-L221) (7 LOC)

```python
def as_fragment(self) -> RoleFragment
```

**Explanation:** >>> Copula().as_fragment().text
'is'

**Returns:** `RoleFragment` — the affirmative singular copula leaf the morphology pass inflects.

**Implementation Details:**
- Key calls: `Copulas.IS.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:91 (AdjectivalPredicate.head)`

### Class `OneOf`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L225-L279`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L225-L279) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 0 prod, 2 test

A bounded membership set — *"one of A, B, or C"* — over a collection of admissible
values.

This is the high-level element for a "the subject is one of these"
clause (a tuple of admissible types, a small value domain), so an
author never re-implements the listing: each member renders as a
linked type reference when it is a class, else as a literal value,
and a set larger than the cap is summarised by count (*"one of seven
types"*) rather than spelled out — the same bounded surface a
domain-constrained variable uses.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `members` | `Iterable \| VerbalizationField` | *(required)* | The admissible values — a predicate `krrood.entity_query_language.predicate.VerbalizationField` bound to a collection, or a collection directly.  Classes render as linked type references, other values as literals. |

#### `OneOf.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L248-L279`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L248-L279) (32 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** Renders a `OneOf` vocabulary element (accepting either raw sequences or a `VerbalizationField`) as `'one of A, B, or C'` via `one_of(...)` when member count is within `MAX_SET_MEMBERS`. Past the cap, summarizes membership by count (`'one of <N> types'` or `'one of <N> values'`, distinguishing type tuples via `type_members`).

**Contract (Docstring):** >>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> flatten_fragment_to_plain_text(OneOf(members=(int, str)).as_fragment())
'one of Integer or Text'

**Returns:** `VerbalizationFragment` — the membership phrase, or a count summary past the cap.

**Implementation Details:**
- Key calls: `PhraseFragment`, `SetMembership.ONE_OF.as_fragment`, `CardinalNumber`, `len`, `WordFragment`, `type_members`, `one_of`, `RoleFragment.for_value`, `list`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:102 (Noun.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:221 (Copula.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:359 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:358 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:419 (clause)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:55 (<module>)`

### Class `DisjunctivePhrase`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L283-L321`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L283-L321) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A disjunctive coordination of admissible values — *"A, B, or C"* — over a
collection.

The vocabulary-level oxford-comma disjunction over any iterable of members, each
rendered by `…fragments.base.RoleFragment.for_value` (a class as a linked
type reference, any other value as a literal) and joined with *"or"*. An author
writes `DisjunctivePhrase(field)` rather than reaching for the low-level
`…fragments.base.oxford_comma` / `Conjunctions` builders. A field
bound to a single (non- iterable) value keeps that value's own rendered fragment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `members` | `Iterable \| VerbalizationField` | *(required)* | The admissible values — a predicate `krrood.entity_query_language.predicate.VerbalizationField` bound to an iterable (or a single value), or an iterable directly. |

#### `DisjunctivePhrase.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L303-L321`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L303-L321) (19 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> flatten_fragment_to_plain_text(DisjunctivePhrase(members=(int, str)).as_fragment())
'Integer or Text'

**Returns:** `VerbalizationFragment` — the disjunction phrase *"A, B, or C"*, or a single member's own fragment.

**Implementation Details:**
- Key calls: `disjunctive_phrase`, `RoleFragment.for_value`, `isinstance`, `Noun(content=self.members).as_fragment`, `Noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:102 (Noun.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:221 (Copula.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:275 (OneOf.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:359 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:358 (ConjunctivePhrase.as_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:419 (clause)`

### Class `ConjunctivePhrase`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L325-L360`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L325-L360) | **Bases:** `ClauseElement` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 5 test

A conjunctive coordination of clause constituents — *"A, B, and C"* — the
counterpart of `DisjunctivePhrase` for constituents that already know how to
render themselves.

Each item is rendered through its `as_fragment` and the parts are joined with
*"and"* (an oxford comma before the final conjunct). An author writes
`ConjunctivePhrase(operands)` rather than reaching for the low- level
`…fragments.base.oxford_comma` / `Conjunctions` builders, so the
conjunction pattern lives in one place.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `items` | `Iterable[ClauseConstituent]` | *(required)* | The constituents to conjoin, in order; each must provide `as_fragment`. |

#### `ConjunctivePhrase.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L343-L360`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L343-L360) (18 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
...     WordFragment,
... )
>>> flatten_fragment_to_plain_text(
...     ConjunctivePhrase(
...         items=[WordFragment(text="a"), WordFragment(text="b")]
...     ).as_fragment()
... )
'a and b'

**Returns:** `VerbalizationFragment` — the conjunction phrase *"A, B, and C"*.

**Implementation Details:**
- Key calls: `oxford_comma`, `item.as_fragment`, `Conjunctions.AND.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 30, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.ClauseElement.as_fragment`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:496 (FunctionVerbalizationTemplates.possessive)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:537 (FunctionVerbalizationTemplates.custom_relation)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:597 (predicate_clause)`

### Class `ClauseConstituent`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L364-L383`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L364-L383) | **Bases:** `Protocol` | **Decorators:** `@runtime_checkable` | **Class references:** 7 prod, 0 test

The one contract every clause constituent satisfies: it renders itself to a
`VerbalizationFragment`.

A typed part-of-speech element (`ClauseElement` — `Noun` / `Verb` / …), a
`krrood.entity_query_language.verbalization.vocabulary.english.Prepositions` member, a
predicate `krrood.entity_query_language.predicate.VerbalizationField`, and a
raw `VerbalizationFragment` all satisfy it structurally (each defines `as_fragment`), so
`clause` depends on this single abstraction rather than enumerating concrete types — a new
kind of constituent only has to implement the method (open/closed).

This is a `typing.Protocol`, not a base class, because the constituents are
deliberately heterogeneous: `Prepositions` is an `Enum` (it cannot also inherit an ABC) and
`VerbalizationField` is a core type (it must not depend on this verbalization layer). Structural typing
unifies them without forcing inheritance.

#### `ClauseConstituent.as_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L382-L383`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L382-L383) (2 LOC)

```python
def as_fragment(self) -> VerbalizationFragment
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `VerbalizationFragment` — the fragment this constituent contributes to a clause.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:536 (FunctionVerbalizationTemplates.custom_relation)`

### Class `FunctionVerbalizationTemplates`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L444-L539`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L444-L539) | **Class references:** 18 prod, 6 test

The name-based surface templates a value
`krrood.entity_query_language.predicate.SymbolicFunction` reuses to
verbalize itself: call the template that matches how the value relates to
its operands. Each reading lives here in one place rather than being
duplicated per class, so a value function only has to pick a template.

The templates are stateless static methods; each takes the value function's *class* (its name read
as the value's noun, a leading `get` dropped) followed by its already-rendered operands, in the
order they are spoken.

> **Note:** These build *noun phrases* — a value is a referring expression. The boolean counterpart for
    a predicate is `predicate_clause`, which builds a subject-led `Clause`.

#### `FunctionVerbalizationTemplates.possessive`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L461-L497`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L461-L497) (37 LOC)

```python
@staticmethod
def possessive(*operands: ClauseConstituent, function_class: type) -> VerbalizationFragment
```

**Explanation:** Static template helper for `SymbolicFunction` / value-callable verbalizations producing `'the <noun> of <operands>'` (or a bare noun when nullary) from `function_as_noun(function_class.__name__)`. Joins multiple `*operands` with `ConjunctivePhrase` inside `possessive_path` and is reused across packages for domain metric functions.

**Contract (Docstring):** Build *"the <noun> of <operands>"* — the operands read as a possessive genitive
over the value's noun. A nullary function is just the noun.

Reach for this when the value relates to its operands by the possessive *"of"* (`Length` →
*"the length **of** …"*); use `custom_relation` for any other relating word.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> from krrood.entity_query_language.verbalization.rendering.realization import (
...     realize_tree,
... )
>>> flatten_fragment_to_plain_text(realize_tree(
...     FunctionVerbalizationTemplates.possessive(function_class=type("GetQuarter", (), {}))
... ))
'quarter'
>>> flatten_fragment_to_plain_text(realize_tree(
...     FunctionVerbalizationTemplates.possessive(
...         Noun.the(head="capacity"), function_class=type("RemainingLoad", (), {})
...     )
... ))
'the remaining load of the capacity'

**Parameters:**
- `*operands`: `ClauseConstituent` — The function's already-rendered arguments, in spoken order.
- `function_class`: `type` — The value function's class; its name is read as the value's noun.

**Returns:** `VerbalizationFragment` — The value noun phrase.

**Implementation Details:**
- Key calls: `possessive_path`, `PathStep`, `ConjunctivePhrase(items=operands).as_fragment`, `ConjunctivePhrase`, `Noun.bare(head=noun).as_fragment`, `Noun.bare`, `function_as_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 8, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/querying/grasp_closeness.py:125 (GraspsByCloseness._verbalization_fragment_)`, `experiments/src/experiments/random_events_experiments/task_condition_survey/task_conditions.py:303 (MeasuredValue._verbalization_fragment_)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:366 (NamedContainerKind._verbalization_fragment_)`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:926 (NodeId._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:954 (NodeDescendants._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:982 (NodeType._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1010 (NodeChildren._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1038 (AttributeOwnerClass._verbalization_fragment_)`, `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:1066 (NodeParents._verbalization_fragment_)` (+2 more)
- Test references: `test/krrood_test/dataset/blocks_world.py:167 (SupportName._verbalization_fragment_)`, `test/krrood_test/test_eql/test_match.py:822 (XCoordinate._verbalization_fragment_)`, `test/krrood_test/test_eql/test_verbalization/test_operand_referring.py:203 (RoleNamedReading._verbalization_fragment_)`

#### `FunctionVerbalizationTemplates.custom_relation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:L500-L539`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py#L500-L539) (40 LOC)

```python
@staticmethod
def custom_relation(*operands: ClauseConstituent, function_class: type, relation: ClauseConstituent) -> VerbalizationFragment
```

**Explanation:** Static template helper generalizing `possessive` to arbitrary relating words (`'the <noun> <relation> <operands>'`, e.g., `'the inheritance path length between the begin and the end'`). Combines `Noun.the(function_as_noun(function_class.__name__))`, `relation.as_fragment()`, and `ConjunctivePhrase(items=operands).as_fragment()`.

**Contract (Docstring):** Build *"the <noun> <relation> <operands...>"* — the general value noun
phrase for a value whose relation to its operands is not the possessive
*"of"* that `possessive` hardcodes (e.g. a length BETWEEN two
things).

The operands are joined with *"and"*; the relation is any constituent, typically a
`krrood.entity_query_language.verbalization.vocabulary.english.Prepositions` member.

>>> from krrood.entity_query_language.verbalization.fragments.base import (
...     flatten_fragment_to_plain_text,
... )
>>> from krrood.entity_query_language.verbalization.rendering.realization import (
...     realize_tree,
... )
>>> flatten_fragment_to_plain_text(realize_tree(
...     FunctionVerbalizationTemplates.custom_relation(
...         Noun.the(head="begin"),
...         Noun.the(head="end"),
...         function_class=type("InheritancePathLength", (), {}),
...         relation=Prepositions.BETWEEN,
...     )
... ))
'the inheritance path length between the begin and the end'

**Parameters:**
- `*operands`: `ClauseConstituent` — The function's already-rendered arguments, in spoken order.
- `function_class`: `type` — The value function's class; its name is read as the value's noun.
- `relation`: `ClauseConstituent` — The word relating the value to its operands.

**Returns:** `VerbalizationFragment` — The value noun phrase.

**Implementation Details:**
- Key calls: `PhraseFragment`, `Noun.the(head=function_as_noun(function_class.__name__)).as_fragment`, `Noun.the`, `function_as_noun`, `relation.as_fragment`, `ConjunctivePhrase(items=operands).as_fragment`, `ConjunctivePhrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/inheritance_path_length.py:66 (InheritancePathLength._verbalization_fragment_)`
