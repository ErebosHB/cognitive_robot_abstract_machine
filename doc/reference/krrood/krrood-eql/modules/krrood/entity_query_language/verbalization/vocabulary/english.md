[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.vocabulary.english`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py) (1095 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 29 classes, 3 top-level functions, 28 total functions/methods (28 active, 0 test-only, 0 unreferenced)

## Overview

Central English lexicon (1,095 LOC, 29 vocabulary classes/enums) defining `Keywords`, `Directive`, `Logicals`, `Aggregations`, `Copulas`, `Prepositions`, `Conjunctions`, `Absence`/`NonExistence`/`PassiveAbsence`, `Quantifiers`, `SetMembership`, `GroupingPhrases`, `Specificity`, `Operators`, `Pronouns`, `Articles`, `ExistentialPhrase`, plus copula-factoring helpers (`copula_with`, `predicative_operator`, `predicative_core`).

> **Module docstring:** The English words and phrases verbalization builds its clauses from.

## Contents

- **Top-Level Functions:** [`copula_with`](#copula_with), [`predicative_operator`](#predicative_operator), [`predicative_core`](#predicative_core)
- **Classes:** [`SingularExistential`](#class-singularexistential) (1 methods), [`PluralExistential`](#class-pluralexistential) (1 methods), [`FallbackNounWord`](#class-fallbacknounword) (1 methods), [`CommonGroupKeyWord`](#class-commongroupkeyword) (1 methods), [`Keywords`](#class-keywords) (0 methods), [`Directive`](#class-directive) (0 methods), [`Logicals`](#class-logicals) (0 methods), [`Aggregations`](#class-aggregations) (5 methods), [`Copulas`](#class-copulas) (1 methods), [`Prepositions`](#class-prepositions) (1 methods), [`Conjunctions`](#class-conjunctions) (0 methods), [`Absence`](#class-absence) (1 methods), [`NonExistence`](#class-nonexistence) (1 methods), [`PassiveAbsence`](#class-passiveabsence) (1 methods), [`Quantifiers`](#class-quantifiers) (0 methods), [`SetMembership`](#class-setmembership) (0 methods), [`GroupingPhrases`](#class-groupingphrases) (0 methods), [`Specificity`](#class-specificity) (0 methods), [`Punctuation`](#class-punctuation) (0 methods), [`Pronouns`](#class-pronouns) (2 methods), [`RangePhrases`](#class-rangephrases) (0 methods), [`CoindexedPhrases`](#class-coindexedphrases) (0 methods), [`OrderingRangeWords`](#class-orderingrangewords) (0 methods), [`RankingWords`](#class-rankingwords) (0 methods), [`Articles`](#class-articles) (0 methods), [`ExistentialPhrase`](#class-existentialphrase) (2 methods), [`FallbackNouns`](#class-fallbacknouns) (2 methods), [`GroupKeyPhrases`](#class-groupkeyphrases) (1 methods), [`Operators`](#class-operators) (4 methods)

## Top-Level Functions

### `copula_with`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L1001-L1040`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L1001-L1040) (40 LOC)

```python
def copula_with(core: str, number: GrammaticalNumber=GrammaticalNumber.SINGULAR, *, negated: bool=False) -> VerbalizationFragment
```

**Explanation:** Builds a predicative operator fragment pairing an agreeing copula `RoleFragment` (`'is'` or `'is not'`, tagged with `number`) with an optional invariant operator `core` (e.g., `'greater than'`, `'between'`). Returns the copula leaf directly when `core` is empty so downstream morphology agrees only on the copula without duplicating core strings per number.

**Contract (Docstring):** Compose a predicative operator as an agreeing copula followed by an invariant core.

The copula leaf carries *number*; the morphology pass realises agreement on it alone (*is* →
*are*), so the core after it is never duplicated per number.

Its contribution is making the operator *agree*: the *is* leaf carries *number*, so once the
morphology pass runs, a plural number realises *are greater than* where a singular one stays
*is greater than*.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> from krrood.entity_query_language.verbalization.rendering.morphology_processor import MorphologyProcessor
>>> realise = lambda fragment: flatten_fragment_to_plain_text(MorphologyProcessor().process(fragment=fragment))
>>> realise(copula_with("greater than", GrammaticalNumber.SINGULAR))
'is greater than'
>>> realise(copula_with("greater than", GrammaticalNumber.PLURAL))
'are greater than'
>>> realise(copula_with("", GrammaticalNumber.PLURAL))
'are'

**Parameters:**
- `core`: `str` — The invariant text after the copula (*"greater than"*, *"between"*, *"equal to"*); empty for a bare equality (the copula alone).
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The grammatical number the copula agrees with.
- `negated`: `bool` = `False` — Use the negative copula (*"is not"* / *"are not"*).

**Returns:** `VerbalizationFragment` — The copula leaf alone when *core* is empty, else a phrase of copula then core.

**Implementation Details:**
- Key calls: `PhraseFragment`, `RoleFragment.for_operator`, `RoleFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:309 (SharedSubjectComparisonsRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/coordination.py:833 (_between_operator)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:1074 (predicative_operator)`

### `predicative_operator`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L1043-L1074`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L1043-L1074) (32 LOC)

```python
def predicative_operator(text: str, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Factors a standard-register operator phrase into an agreeing copula plus invariant core via `copula_with(predicative_core(text), number, negated=negated)` whenever the phrase starts with `'is'` (detecting `'is not'` as negated). Non-copular verb operators like `'contains'` or `'does not contain'` pass through untouched as a single `RoleFragment.for_operator`.

**Contract (Docstring):** Factor a baked predicative operator surface into an agreeing copula and its invariant core.

A copular form (*"is greater than"*, *"is not at most"*, *"is no later than"*) splits at its
leading copula, so number agreement is realised on the copula alone. A verb operator with no
leading copula (*"contains"*, *"does not contain"*) carries no copula and is returned un-agreed.

Its contribution is the split that enables agreement: it separates the leading *is* (which
agrees) from the invariant *greater than*, so once the morphology pass runs a plural owner reads
*are greater than*. A verb operator with no leading copula (*contains*) carries none and stays
un-agreed.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> from krrood.entity_query_language.verbalization.rendering.morphology_processor import MorphologyProcessor
>>> realise = lambda fragment: flatten_fragment_to_plain_text(MorphologyProcessor().process(fragment=fragment))
>>> realise(predicative_operator("is greater than", GrammaticalNumber.PLURAL))
'are greater than'
>>> realise(predicative_operator("contains", GrammaticalNumber.PLURAL))
'contains'

**Parameters:**
- `text`: `str` — The selected standard-register operator surface.
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR` — The grammatical number the copula agrees with.

**Returns:** `VerbalizationFragment` — The factored operator fragment.

**Implementation Details:**
- Key calls: `copula_with`, `predicative_core`, `len`, `RoleFragment.for_operator`, `text.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:465 (_operator_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:544 (coindexed_operator)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:55 (test_predicative_operator_factors_copula_for_agreement)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:59 (test_predicative_operator_factors_copula_for_agreement)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:64 (test_predicative_operator_factors_copula_for_agreement)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:68 (test_predicative_operator_factors_copula_for_agreement)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:73 (test_predicative_operator_factors_copula_for_agreement)`

### `predicative_core`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L1077-L1095`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L1077-L1095) (19 LOC)

```python
def predicative_core(text: str) -> str
```

**Explanation:** >>> predicative_core("is greater than")
'greater than'
>>> predicative_core("is")
''
>>> predicative_core("contains")
'contains'

**Parameters:**
- `text`: `str` — A baked predicative operator surface (*"is greater than"*, *"is"*, *"contains"*).

**Returns:** `str` — the invariant core after a leading copula (and any following *"not"*) — *"is greater than"* → *"greater than"*, *"is"* → *""* — so a shared copula can be factored out across coordinated tails. A copula-less verb operator (*"contains"*) is returned unchanged.

**Implementation Details:**
- Key calls: `' '.join`, `len`, `text.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:464 (_operator_fragment)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:1074 (predicative_operator)`

## Classes

### Class `SingularExistential`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L60-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L60-L95) | **Bases:** `PlainWord` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 1 prod, 2 test

Parameterised existential phrase: *"there's a/an TypeName"*.

Its article is the lexeme *"a"*, which the morphology pass makes agree with the noun.

#### `SingularExistential.build_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L67-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L67-L95) (29 LOC)

```python
def build_phrase(self, *, type_name: str, referent_id: uuid.UUID | None=None) -> VerbalizationFragment
```

**Explanation:** Constructs the singular existential introduction `'there\'s a/an <type_name>'`. When `referent_id` is supplied, wraps the `RoleFragment` inside a referring `NounPhrase(referent_id=referent_id)` so coreference tracks subsequent mentions; otherwise emits `[WordFragment(self.text), IndefiniteArticle('a'), noun]` for morphology-stage article agreement.

**Contract (Docstring):** Build *"there's a/an <type_name>"*.

>>> from krrood.entity_query_language.verbalization.rendering.realization import realize_subtree
>>> realize_subtree(SingularExistential(text="there's").build_phrase(type_name="Apple"))
"there's an Apple"

**Parameters:**
- `type_name`: `str` — English noun in singular form (e.g. `"Robot"`, `"Apple"`).
- `referent_id`: `uuid.UUID | None` = `None` — When given, the noun is a referring noun phrase for that entity.

**Returns:** `VerbalizationFragment` — Phrase fragment whose indefinite article agrees with *type_name* once realised.

**Implementation Details:**
- Key calls: `PhraseFragment`, `WordFragment`, `IndefiniteArticle`, `NounPhrase`, `RoleFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:337 (InferenceAssembler._group_key_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:776 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:777 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:834 (GroupKeyPhrases.build_phrase)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:59 (<module>)`

### Class `PluralExistential`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L99-L126`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L99-L126) | **Bases:** `PlainWord` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 1 prod, 0 test

Parameterised existential phrase: *"there are TypeNames"*.

#### `PluralExistential.build_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L104-L126`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L104-L126) (23 LOC)

```python
def build_phrase(self, *, type_name: str) -> VerbalizationFragment
```

**Explanation:** Build *"there are <plural_type_name>"*.

The noun is tagged `GrammaticalNumber.PLURAL`; its surface inflection is realised by the later
morphology pass.

>>> PluralExistential(text="there are").build_phrase(type_name="Robot").parts[1].number
<GrammaticalNumber.PLURAL: 'plural'>

**Parameters:**
- `type_name`: `str` — English noun in singular form; pluralised automatically.

**Returns:** `VerbalizationFragment` — Phrase fragment with pluralised type name.

**Implementation Details:**
- Key calls: `PhraseFragment`, `self.as_fragment`, `RoleFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:337 (InferenceAssembler._group_key_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:776 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:777 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:834 (GroupKeyPhrases.build_phrase)`

### Class `FallbackNounWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L130-L144`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L130-L144) | **Bases:** `PlainWord` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A fallback noun used when no type information is available from the
expression.

Provides both a singular and a plural fragment.

#### `FallbackNounWord.plural_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L138-L144`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L138-L144) (7 LOC)

```python
def plural_fragment(self) -> WordFragment
```

**Explanation:** >>> FallbackNounWord(text="entity").plural_fragment().number
<GrammaticalNumber.PLURAL: 'plural'>

**Returns:** `WordFragment` — A noun fragment tagged plural (e.g. `"entity"` → `"entities"`).

**Implementation Details:**
- Key calls: `WordFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:106 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:138 (QueryAssembler._realize_empty)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:795 (FallbackNouns.plural_fragment)`

### Class `CommonGroupKeyWord`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L148-L173`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L148-L173) | **Bases:** `PlainWord` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 1 prod, 0 test

Group-key binding phrase: *"the common <field> of the <plural_root>"*.

#### `CommonGroupKeyWord.build_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L153-L173`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L153-L173) (21 LOC)

```python
def build_phrase(self, *, field_name: str, root: str) -> VerbalizationFragment
```

**Explanation:** Build *"the common <field_name> of the <plural root>"*.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> flatten_fragment_to_plain_text(CommonGroupKeyWord(text="the common").build_phrase(field_name="location", root="Robot"))
'the common location of the Robot'

**Parameters:**
- `field_name`: `str` — Name of the grouped field (e.g. `"location"`).
- `root`: `str` — Singular root type name (e.g. `"Robot"`); pluralised in the phrase.

**Returns:** `VerbalizationFragment` — Phrase fragment.

**Implementation Details:**
- Key calls: `PhraseFragment`, `self.as_fragment`, `WordFragment`, `Prepositions.OF.as_fragment`, `Articles.THE.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:337 (InferenceAssembler._group_key_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:776 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:777 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:834 (GroupKeyPhrases.build_phrase)`

### Class `Keywords`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L179-L205`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L179-L205) | **Bases:** `VocabEnum` | **Class references:** 50 prod, 0 test

EQL structural keywords (IF, THEN, FIND, WHERE, etc.).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Directive`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L208-L219`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L208-L219) | **Bases:** `VocabEnum` | **Class references:** 15 prod, 3 test

The opening phrase of a request: *"Find"* a match in the domain, *"Generate"* an
underspecified one, or *"The distribution over"* one whose free variables'
distribution is wanted instead of a concrete match -- the two imperatives ask for
rows, the third asks for a description of the query, so it takes the same slot
without being one itself.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Logicals`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L222-L230`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L222-L230) | **Bases:** `VocabEnum` | **Class references:** 15 prod, 0 test

Logical connectives (NOT, FOR ALL, THERE EXISTS, EITHER).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Aggregations`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L233-L323`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L233-L323) | **Bases:** `VocabEnum` | **Class references:** 15 prod, 0 test

Aggregation function phrases (number of, sum of, average of, etc.).

#### `Aggregations.for_aggregator`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L248-L260`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L248-L260) (13 LOC)

```python
@classmethod
def for_aggregator(cls, *, aggregator_type: type[Aggregator]) -> Aggregations
```

**Explanation:** >>> from krrood.entity_query_language.operators.aggregators import Sum
>>> Aggregations.for_aggregator(aggregator_type=Sum) is Aggregations.SUM
True

**Parameters:**
- `aggregator_type`: `type[Aggregator]`

**Returns:** `Aggregations` — The aggregation phrase that verbalizes an aggregator type.

**Implementation Details:**
- Key calls: `UnknownAggregatorError`, `_AGGREGATOR_PHRASES.get`
- Raises: `UnknownAggregatorError` (When the aggregator type has no phrase.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:61 (AggregationValueAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:36 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:216 (ConditionAssembler.superlative_modifier)`

#### `Aggregations.has_child`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L263-L272`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L263-L272) (10 LOC)

```python
@property
def has_child(self) -> bool
```

**Explanation:** for a childless aggregate (*"count of all"*).

>>> Aggregations.SUM.has_child
True
>>> Aggregations.COUNT_ALL.has_child
False

**Returns:** `bool` — `True` when the aggregation takes a complement (*"sum of <x>"*); `False`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:37 (AggregatorRule.build)`

#### `Aggregations.child_number`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L275-L284`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L275-L284) (10 LOC)

```python
@property
def child_number(self) -> GrammaticalNumber
```

**Explanation:** population (*"sum of amounts"*), singular otherwise (*"maximum of the amount"*).

>>> Aggregations.SUM.child_number
<GrammaticalNumber.PLURAL: 'plural'>
>>> Aggregations.MAX.child_number
<GrammaticalNumber.SINGULAR: 'singular'>

**Returns:** `GrammaticalNumber` — The grammatical number the complement is rendered in — plural for a

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:67 (AggregationValueAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:39 (AggregatorRule.build)`

#### `Aggregations.complement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L286-L303`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L286-L303) (18 LOC)

```python
def complement(self, *, child: VerbalizationFragment) -> list[VerbalizationFragment]
```

**Explanation:** >>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> [flatten_fragment_to_plain_text(part)
...  for part in Aggregations.SUM.complement(child=WordFragment(text="amounts"))]
['of', 'amounts']
>>> Aggregations.COUNT_ALL.complement(child=WordFragment(text="amounts"))
[]

**Parameters:**
- `child`: `VerbalizationFragment` — The already-rendered complement, built at `child_number`.

**Returns:** `list[VerbalizationFragment]` — The complement modifiers — *"of"* then the child — so the bare aggregation noun stays the phrase head (a repeat reduces to *"the sum"*); empty for a childless aggregate.

**Implementation Details:**
- Key calls: `Prepositions.OF.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:47 (AggregatorRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/rules.py:56 (AggregatorRule.build)`
- Test references: `test/experiments_test/test_task_condition_survey/test_condition_event_translation.py:80 (test_negation_of_a_relation_holds_exactly_where_it_fails)`, `test/krrood_test/test_random_events/test_interval.py:35 (SimpleIntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_interval.py:46 (SimpleIntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_interval.py:152 (IntervalTestCase.test_complement)`, `test/krrood_test/test_random_events/test_product_algebra.py:135 (EventTestCase.test_complement)`

#### `Aggregations.compact_complement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L305-L323`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L305-L323) (19 LOC)

```python
def compact_complement(self, *, leaf: VerbalizationFragment) -> list[VerbalizationFragment]
```

**Explanation:** the aggregation noun — *"of <plural leaf>"* for a population (*"the sum of amounts"*), the
bare singular leaf as a noun modifier otherwise (*"the maximum amount"*); empty for a
childless aggregate.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> [flatten_fragment_to_plain_text(part)
...  for part in Aggregations.SUM.compact_complement(leaf=WordFragment(text="amounts"))]
['of', 'amounts']
>>> [flatten_fragment_to_plain_text(part)
...  for part in Aggregations.MAX.compact_complement(leaf=WordFragment(text="amount"))]
['amount']

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `list[VerbalizationFragment]` — The complement for the *compact* value form, where the leaf attaches directly to

**Implementation Details:**
- Key calls: `Prepositions.OF.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:73 (AggregationValueAssembler.realize)`

### Class `Copulas`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L340-L359`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L340-L359) | **Bases:** `VocabEnum` | **Class references:** 23 prod, 3 test

Copula verbs (IS, IS NOT, ARE) — role is OPERATOR so they share colouring
with comparators.

#### `Copulas.for_number`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L352-L359`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L352-L359) (8 LOC)

```python
@classmethod
def for_number(cls, *, number: GrammaticalNumber) -> RoleFragment
```

**Explanation:** pass agrees it (*is* / *are*).

>>> Copulas.for_number(number=GrammaticalNumber.PLURAL).number
<GrammaticalNumber.PLURAL: 'plural'>

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `RoleFragment` — The copula tagged with *number* for a directly-built leaf; the morphology

**Implementation Details:**
- Key calls: `RoleFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/assembler.py:292 (ConditionAssembler.attribute_predicate)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:159 (InstantiatedAssembler._copula)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:192 (_relative_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:233 (subject_relative_relation)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:47 (test_copula_agreement_is_applied_by_the_pass)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:48 (test_copula_agreement_is_applied_by_the_pass)`

### Class `Prepositions`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L362-L469`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L362-L469) | **Bases:** `VocabEnum` | **Class references:** 50 prod, 21 test

The closed-class inventory of English prepositions — the single preposition
vocabulary.

One enum serves every use of a preposition: the words the verbalizer *emits* (the genitive
*"of"*, the aggregate scope *"among"*, the comitative *"with"*), the prepositions a clause links
its constituents with (*"works **in** a department"*), and the lexicon a recognizer consults to
read a relation off a field name's final token (*assigned_**to***, *owned_**by***). Prepositions
are a fixed, finite class, so the inventory is enumerated in full rather than inferred — no
inflection library or part-of-speech tagger is needed (or appropriate).

> **Note:** Only simple (one-word) prepositions are members. Complex prepositions (*"in front of"*,
    *"according to"*) are multi-token, so they could not be matched against a single snake_case
    field token, and the verbalizer emits none of them.

#### `Prepositions.texts`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L466-L469`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L466-L469) (4 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def texts(cls) -> frozenset[str]
```

**Explanation:** as a preposition.

**Returns:** `frozenset[str]` — the surface word of every preposition, for testing whether a token already reads

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:596 (predicate_clause)`

### Class `Conjunctions`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L472-L478`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L472-L478) | **Bases:** `VocabEnum` | **Class references:** 50 prod, 0 test

Coordinating conjunctions (AND, OR).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Absence`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L481-L502`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L481-L502) | **Bases:** `VocabEnum` | **Class references:** 4 prod, 0 test

Absence-of-attribute verb — the *"has no"* / *"have no"* of *"the Pose has
no orientation"*, produced for an owned attribute compared `== None`.

Number-agreeing, but selected explicitly (the morphology pass only
agrees the copula), so the right member is chosen here.

#### `Absence.for_number`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L494-L502`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L494-L502) (9 LOC)

```python
@classmethod
def for_number(cls, *, number: GrammaticalNumber) -> Absence
```

**Explanation:** >>> Absence.for_number(number=GrammaticalNumber.PLURAL).text
'have no'
>>> Absence.for_number(number=GrammaticalNumber.SINGULAR).text
'has no'

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `Absence` — `HAVE_NO` for a plural owner, else `HAS_NO`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:602 (render_absence)`

### Class `NonExistence`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L505-L528`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L505-L528) | **Bases:** `VocabEnum` | **Class references:** 2 prod, 0 test

Non-existence verb — the *"does not exist"* / *"do not exist"* of *"the
Robot does not exist"*, produced for a bare variable compared `== None`
(no attribute to name).

#### `NonExistence.for_number`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L516-L528`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L516-L528) (13 LOC)

```python
@classmethod
def for_number(cls, *, number: GrammaticalNumber) -> NonExistence
```

**Explanation:** >>> NonExistence.for_number(number=GrammaticalNumber.PLURAL).text
'do not exist'
>>> NonExistence.for_number(number=GrammaticalNumber.SINGULAR).text
'does not exist'

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `NonExistence` — `DO_NOT_EXIST` for a plural subject, else `DOES_NOT_EXIST`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:582 (render_absence)`

### Class `PassiveAbsence`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L531-L558`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L531-L558) | **Bases:** `VocabEnum` | **Class references:** 2 prod, 0 test

Passive absence verb for a *relational* (past-participle) attribute — the
*"has not been"* / *"have not been"* of *"a Mission has not been assigned
to any Robot"*, produced for a `<participle>_<preposition>` attribute
compared `== None`.

Number-agreeing, selected explicitly (the morphology pass only
agrees the copula).

#### `PassiveAbsence.for_number`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L546-L558`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L546-L558) (13 LOC)

```python
@classmethod
def for_number(cls, *, number: GrammaticalNumber) -> PassiveAbsence
```

**Explanation:** >>> PassiveAbsence.for_number(number=GrammaticalNumber.PLURAL).text
'have not been'
>>> PassiveAbsence.for_number(number=GrammaticalNumber.SINGULAR).text
'has not been'

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `PassiveAbsence` — `HAVE_NOT_BEEN` for a plural owner, else `HAS_NOT_BEEN`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:590 (render_absence)`

### Class `Quantifiers`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L561-L569`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L561-L569) | **Bases:** `VocabEnum` | **Class references:** 3 prod, 0 test

Indefinite quantifier for the object of a passive absence — the *"any"* of
*"… assigned to any Robot"*, or the bare *"anything"* when the related type
is not a nameable class.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SetMembership`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L572-L578`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L572-L578) | **Bases:** `VocabEnum` | **Class references:** 4 prod, 0 test

Membership phrase for a domain-constrained value variable — the *"one of"*
of *"one of OPTION_A, OPTION_B, or OPTION_C"*.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GroupingPhrases`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L581-L597`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L581-L597) | **Bases:** `VocabEnum` | **Class references:** 3 prod, 0 test

The words a grouped query fronts itself with — *"For each <key>, report all
<selection>"*, or *"Report the distinct <keys>"* when the selection is
exactly the group key.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Specificity`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L600-L606`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L600-L606) | **Bases:** `VocabEnum` | **Class references:** 2 prod, 0 test

Pre-head marking a concrete object literal as a specific instance (its
identity, not its repr) — the *"specific"* of *"a specific Body"*.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Punctuation`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L609-L617`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L609-L617) | **Bases:** `VocabEnum` | **Class references:** 18 prod, 9 test

Structural punctuation tokens — role-less, like the brackets around a tuple
(*"(v1, v2)"*) and the comma in a coordinated list (*"a, b, or c"*).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pronouns`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L620-L650`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L620-L650) | **Bases:** `VocabEnum` | **Class references:** 6 prod, 0 test

Coreference pronouns standing in for a previously introduced variable.

#### `Pronouns.possessive`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L631-L639`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L631-L639) (9 LOC)

```python
@classmethod
def possessive(cls, *, number: GrammaticalNumber) -> Pronouns
```

**Explanation:** >>> Pronouns.possessive(number=GrammaticalNumber.PLURAL).text
'their'
>>> Pronouns.possessive(number=GrammaticalNumber.SINGULAR).text
'its'

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `Pronouns` — The possessive pronoun — `THEIR` for a plural subject, else `ITS`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:369 (pronominal_path)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:328 (CoreferenceProcessor._owned_attributes)`

#### `Pronouns.nominative`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L642-L650`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L642-L650) (9 LOC)

```python
@classmethod
def nominative(cls, *, number: GrammaticalNumber) -> Pronouns
```

**Explanation:** >>> Pronouns.nominative(number=GrammaticalNumber.PLURAL).text
'they'
>>> Pronouns.nominative(number=GrammaticalNumber.SINGULAR).text
'it'

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `Pronouns` — The nominative (subject) pronoun — `THEY` for a plural subject, else `IT`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:372 (pronominal_path)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:281 (CoreferenceProcessor._subject_clause)`

### Class `RangePhrases`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L653-L664`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L653-L664) | **Bases:** `VocabEnum` | **Class references:** 3 prod, 3 test

Range (`between`) operator core, produced when a lower-bound and an
upper-bound comparison on the same attribute are folded together.

The single source for *"between"*, shared by its copula-less
(HAVING) surface and its copula-led predicative surface — agreement
on the latter is realised by the copula (`copula_with`), not
by a duplicated plural member.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoindexedPhrases`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L667-L675`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L667-L675) | **Bases:** `VocabEnum` | **Class references:** 3 prod, 0 test

Fixed phrases for the factored co-indexed comparison rendering: the *"those
of"* anaphor of the faithful form, and the *"have the same"* verb of the
natural equality form.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OrderingRangeWords`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L678-L687`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L678-L687) | **Bases:** `VocabEnum` | **Class references:** 3 prod, 0 test

The range an ORDER BY clause runs over, read as plain English rather than a
parenthetical SQL keyword.

Looked up from a `SortDirection` by the ordered-by assembler.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RankingWords`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L690-L718`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L690-L718) | **Bases:** `VocabEnum` | **Class references:** 13 prod, 0 test

The qualifier words a `limit` (+ ordering) puts on the selection — *"the
first two"*, *"the top three"*, *"the lowest"*, *"… by salary"*.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Articles`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L721-L738`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L721-L738) | **Bases:** `VocabEnum` | **Class references:** 32 prod, 3 test

Definite articles (THE, THE UNIQUE), the fused *another* / *the other* alternative
determiners, and a static helper for indefinite articles.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExistentialPhrase`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L741-L777`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L741-L777) | **Bases:** `VocabEnum` | **Class references:** 3 prod, 3 test

Parameterised existential phrases (*"there's a/an TypeName"*, *"there are
TypeNames"*).

#### `ExistentialPhrase.for_number`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L751-L759`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L751-L759) (9 LOC)

```python
@classmethod
def for_number(cls, *, number: GrammaticalNumber) -> ExistentialPhrase
```

**Explanation:** >>> ExistentialPhrase.for_number(number=GrammaticalNumber.PLURAL).text
'there are'
>>> ExistentialPhrase.for_number(number=GrammaticalNumber.SINGULAR).text
"there's"

**Parameters:**
- `number`: `GrammaticalNumber`

**Returns:** `ExistentialPhrase` — The existential frame agreeing with *number*: `THERE_ARE` / `THERE_IS_A`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:186 (InferenceAssembler._antecedent_intro)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:237 (InferenceAssembler._then_items)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:81 (test_existential_noun_pluralised_by_the_pass)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:89 (test_existential_noun_pluralised_by_the_pass)`

#### `ExistentialPhrase.build_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L761-L777`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L761-L777) (17 LOC)

```python
def build_phrase(self, *, type_name: str, referent_id: uuid.UUID | None=None) -> VerbalizationFragment
```

**Explanation:** Build the existential phrase for *type_name*.

>>> from krrood.entity_query_language.verbalization.rendering.realization import realize_subtree
>>> realize_subtree(ExistentialPhrase.THERE_IS.build_phrase(type_name="Apple"))
"there's an Apple"

**Parameters:**
- `type_name`: `str` — English noun in singular form.
- `referent_id`: `uuid.UUID | None` = `None` — Optional referent for coreference (singular only).

**Returns:** `VerbalizationFragment` — Existential phrase fragment.

**Implementation Details:**
- Key calls: `self.value.build_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:186 (InferenceAssembler._antecedent_intro)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:237 (InferenceAssembler._then_items)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:81 (test_existential_noun_pluralised_by_the_pass)`, `test/krrood_test/test_eql/test_verbalization/test_number_agreement.py:89 (test_existential_noun_pluralised_by_the_pass)`

### Class `FallbackNouns`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L780-L810`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L780-L810) | **Bases:** `VocabEnum` | **Class references:** 15 prod, 0 test

Fallback noun used when no type information is available (e.g. *"entity"* /
*"entities"*).

#### `FallbackNouns.plural_fragment`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L789-L795`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L789-L795) (7 LOC)

```python
def plural_fragment(self) -> WordFragment
```

**Explanation:** >>> FallbackNouns.ENTITY.plural_fragment().number
<GrammaticalNumber.PLURAL: 'plural'>

**Returns:** `WordFragment` — A pluralised noun fragment (e.g. `"entities"`).

**Implementation Details:**
- Key calls: `self.value.plural_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/aggregation/assembler.py:106 (AggregationValueAssembler._among_population)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:138 (QueryAssembler._realize_empty)`

#### `FallbackNouns.name_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L797-L810`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L797-L810) (14 LOC)

```python
def name_of(self, *, node: object) -> str
```

**Explanation:** >>> FallbackNouns.ENTITY.name_of(node=variable(Robot, []))
'Robot'
>>> FallbackNouns.ENTITY.name_of(node=None)
'entity'

**Parameters:**
- `node`: `object` — A variable/entity-like node, or `None`.

**Returns:** `str` — *node*'s type noun (`…value_lexicon.type_noun`), or this fallback noun's text when *node* is `None` or carries no type. Centralises the one optional- `_type_` read every planner/assembler would otherwise repeat.

**Implementation Details:**
- Key calls: `type_noun`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:334 (InferenceAssembler._group_key_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:457 (InferencePlanner._extract_root_info)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:463 (InferencePlanner._extract_root_info)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:944 (QueryAssembler.inline_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/planner.py:349 (QueryPlanner._selected_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:297 (ExternalVariableRule.build)`

### Class `GroupKeyPhrases`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L813-L834`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L813-L834) | **Bases:** `VocabEnum` | **Class references:** 2 prod, 0 test

Group-key binding phrases (*"the common <field> of the <plural_root>"*).

#### `GroupKeyPhrases.build_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L820-L834`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L820-L834) (15 LOC)

```python
def build_phrase(self, *, field_name: str, plural_root: str) -> VerbalizationFragment
```

**Explanation:** Build the group-key phrase.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> flatten_fragment_to_plain_text(GroupKeyPhrases.COMMON_OF.build_phrase(field_name="location", plural_root="Robots"))
'the common location of the Robots'

**Parameters:**
- `field_name`: `str` — Grouped field name.
- `plural_root`: `str` — Plural root type name.

**Returns:** `VerbalizationFragment` — Group-key phrase fragment.

**Implementation Details:**
- Key calls: `self.value.build_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:337 (InferenceAssembler._group_key_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:776 (ExistentialPhrase.build_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:777 (ExistentialPhrase.build_phrase)`

### Class `Operators`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L837-L985`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L837-L985) | **Bases:** `Enum` | **Class references:** 16 prod, 0 test

Comparison operator phrases.

Each member's value holds all eight text variants for one operator.

#### `Operators.select`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L923-L939`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L923-L939) (17 LOC)

```python
def select(self, *, negated: bool=False, compact: bool=False, temporal: bool=False) -> OperatorWord
```

**Explanation:** Select the operator word for the given flag combination.

>>> Operators.GT.select().text
'is greater than'
>>> Operators.GT.select(compact=True).text
'greater than'

**Parameters:**
- `negated`: `bool` = `False` — Use the negated text variant.
- `compact`: `bool` = `False` — Use the copula-less variant for HAVING clauses.
- `temporal`: `bool` = `False` — Use the temporal variant for datetime comparisons.

**Returns:** `OperatorWord` — Selected operator word.

**Implementation Details:**
- Key calls: `self.value.select`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:451 (comparator_operator)`
- Test references: `test/giskardpy_test/test_ros2_tools/test_collision_matrix_tool.py:133 (wait_until_ready)`, `test/krrood_probabilistic_models_test/test_tensorized/test_covariance_array.py:108 (test_select_and_concatenate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_hyperrectangle_array.py:67 (test_concatenate_joins_the_nodes_in_order)`

#### `Operators.from_callable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L942-L954`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L942-L954) (13 LOC)

```python
@classmethod
def from_callable(cls, *, function) -> Operators
```

**Explanation:** Map a Python `operator` module callable to the matching member.

>>> Operators.from_callable(function=operator.gt) is Operators.GT
True

**Parameters:**
- `function` — A callable from the `operator` module (e.g. `operator.gt`, `operator.eq`) or the custom `not_contains` comparator.

**Returns:** `Operators` — The corresponding member.

**Implementation Details:**
- Raises: `KeyError` (If *function* has no registered mapping.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:542 (coindexed_operator)`

#### `Operators.for_callable`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L957-L968`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L957-L968) (12 LOC)

```python
@classmethod
def for_callable(cls, *, function) -> Operators | None
```

**Explanation:** >>> Operators.for_callable(function=operator.lt) is Operators.LT
True
>>> Operators.for_callable(function=len) is None
True

**Parameters:**
- `function` — Any callable.

**Returns:** `Operators | None` — The member for *function*, or `None` when it has no registered mapping (so a caller can fall back without catching an exception).

**Implementation Details:**
- Key calls: `_OPERATOR_CALLABLE_MAP.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:445 (comparator_operator)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:984 (Operators.is_value_comparison)`

#### `Operators.is_value_comparison`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:L971-L985`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py#L971-L985) (15 LOC)

```python
@classmethod
def is_value_comparison(cls, *, function: Callable) -> bool
```

**Explanation:** >>> Operators.is_value_comparison(function=operator.gt)
True
>>> Operators.is_value_comparison(function=operator.contains)
False

**Parameters:**
- `function`: `Callable` — Any callable.

**Returns:** `bool` — whether *function* is a scalar value comparison — an order/equality comparison of a subject against a value (`==`, `!=`, `<`, `<=`, `>`, `>=`), as opposed to membership (`contains`) or an unmapped callable. The canonical set the shared-subject folds coordinate over, read from this vocabulary rather than re-listed by each caller.

**Implementation Details:**
- Key calls: `cls.for_callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/recognition.py:250 (fold_shared_subject_conjunction)`
