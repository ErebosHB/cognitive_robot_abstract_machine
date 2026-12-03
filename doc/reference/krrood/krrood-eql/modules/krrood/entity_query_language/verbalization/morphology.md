[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.morphology`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py) (247 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 13 top-level functions, 13 total functions/methods (12 active, 1 test-only, 0 unreferenced)

## Overview

Provides English morphological inflection and classification helpers built on `inflect` and `lemminflect`: `plural`, `ensure_plural`, `singular`, `is_plural`, `is_past_participle`, `is_likely_adjective` (`AdjectivalSuffix`), `third_person_singular`, `present_participle`, `verb_lemma`, `indefinite_article` (`a`/`an`), `ordinal`, `index_ordinal`, and `cardinal`.

## Contents

- **Top-Level Functions:** [`plural`](#plural), [`ensure_plural`](#ensure_plural), [`singular`](#singular), [`is_plural`](#is_plural), [`is_past_participle`](#is_past_participle), [`is_likely_adjective`](#is_likely_adjective), [`third_person_singular`](#third_person_singular), [`present_participle`](#present_participle), [`verb_lemma`](#verb_lemma), [`indefinite_article`](#indefinite_article), [`ordinal`](#ordinal), [`index_ordinal`](#index_ordinal), [`cardinal`](#cardinal)
- **Classes:** [`AdjectivalSuffix`](#class-adjectivalsuffix) (0 methods)

## Top-Level Functions

### `plural`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L12-L22`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L12-L22) (11 LOC)

```python
def plural(word: str) -> str
```

**Explanation:** >>> plural("Robot")
'Robots'
>>> plural("battery")
'batteries'

**Parameters:**
- `word`: `str` — An English noun (assumed singular).

**Returns:** `str` — The plural form of *word*, unconditionally (e.g. `"Robot"` → `"Robots"`).

**Implementation Details:**
- Key calls: `_engine.plural`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology.py:15 (test_plural_is_unconditional)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:16 (test_plural_is_unconditional)`

### `ensure_plural`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L25-L35`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L25-L35) (11 LOC)

```python
def ensure_plural(word: str) -> str
```

**Explanation:** >>> ensure_plural("Robot")
'Robots'
>>> ensure_plural("Robots")
'Robots'

**Parameters:**
- `word`: `str` — An English noun in either number.

**Returns:** `str` — The plural form of *word*, without double-pluralising an already-plural word.

**Implementation Details:**
- Key calls: `_engine.singular_noun`, `_engine.plural`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:242 (NounRealization.plural_text)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:275 (CollectionElementNounRealization.plural_text)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology.py:20 (test_ensure_plural_does_not_double_pluralise)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:21 (test_ensure_plural_does_not_double_pluralise)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:22 (test_ensure_plural_does_not_double_pluralise)`

### `singular`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L38-L52`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L38-L52) (15 LOC)

```python
def singular(word: str) -> str
```

**Explanation:** >>> singular("tasks")
'task'
>>> singular("task")
'task'
>>> singular("children")
'child'

**Parameters:**
- `word`: `str` — An English noun in either number.

**Returns:** `str` — The singular form of *word*, leaving an already-singular word unchanged (*"tasks"* → *"task"*, *"task"* → *"task"*).

**Implementation Details:**
- Key calls: `_engine.singular_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:268 (CollectionElementNounRealization.singular_text)`

### `is_plural`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L55-L65`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L55-L65) (11 LOC)

```python
def is_plural(word: str) -> bool
```

**Explanation:** >>> is_plural("Robots")
True
>>> is_plural("Robot")
False

**Parameters:**
- `word`: `str` — An English noun.

**Returns:** `bool` — `True` when *word* is already in plural form.

**Implementation Details:**
- Key calls: `bool`, `_engine.singular_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/planner.py:279 (InferencePlanner._plan_consequent)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/planner.py:98 (InstantiatedPlanner._bindings)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology.py:26 (test_is_plural)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:27 (test_is_plural)`

### `is_past_participle`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L68-L91`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L68-L91) (24 LOC)

```python
def is_past_participle(word: str) -> bool
```

**Explanation:** Deterministic dictionary + rule lookup (`lemminflect`): the word's verb lemma is taken, and the
word is checked against that lemma's generated `VBN` forms. No statistical model, no data
download — so it is reproducible and offline, unlike a context-sensitive POS tagger.

>>> is_past_participle("assigned")
True
>>> is_past_participle("written")
True
>>> is_past_participle("battery")
False

**Parameters:**
- `word`: `str` — A single English word.

**Returns:** `bool` — `True` when *word* is a past-participle verb form — regular (*"assigned"*, *"located"*) or irregular (*"sent"*, *"given"*, *"written"*) — and `False` for a base form (*"assign"*), a noun (*"battery"*), or a past tense that differs from the participle (*"sang"* vs *"sung"*).

**Implementation Details:**
- Key calls: `any`, `form.lower`, `getInflection`, `getLemma`, `word.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:109 (default_boolean_predicate)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:103 (relational_verb)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:175 (test_is_past_participle_morphology)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:176 (test_is_past_participle_morphology)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:177 (test_is_past_participle_morphology)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:178 (test_is_past_participle_morphology)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:179 (test_is_past_participle_morphology)` (+5 more)

### `is_likely_adjective`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L118-L136`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L118-L136) (19 LOC)

```python
def is_likely_adjective(word: str) -> bool
```

**Explanation:** A best-effort suffix heuristic, not a part-of-speech tagger: offline tools cannot reliably
identify a general adjective, so a suffix-less adjective (*"airborne"*) is a genuine miss that a
caller corrects with an explicit hint. Use it only as a fallback after the deterministic
`is_past_participle` test.

>>> is_likely_adjective("operational")
True
>>> is_likely_adjective("venomous")
True
>>> is_likely_adjective("milk")
False

**Parameters:**
- `word`: `str` — A single English word.

**Returns:** `bool` — `True` when *word*'s ending marks it as adjectival (*"operational"*, *"aquatic"*, *"venomous"*), else `False`.

**Implementation Details:**
- Key calls: `word.lower().endswith`, `word.lower`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:109 (default_boolean_predicate)`

### `third_person_singular`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L139-L154`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L139-L154) (16 LOC)

```python
def third_person_singular(lemma: str) -> str
```

**Explanation:** >>> third_person_singular("work")
'works'
>>> third_person_singular("have")
'has'
>>> third_person_singular("contain")
'contains'

**Parameters:**
- `lemma`: `str` — A verb in its base (lemma) form.

**Returns:** `str` — The third-person-singular present form (*"work"* → *"works"*, *"have"* → *"has"*, *"go"* → *"goes"*), via `lemminflect`'s `VBZ` inflection; falls back to `lemma + "s"` for an unknown word.

**Implementation Details:**
- Key calls: `getInflection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:81 (RelationVerb.active_verb)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:308 (VerbRealization.affirmative_singular)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:65 (test_third_person_singular_regular_and_irregular)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:66 (test_third_person_singular_regular_and_irregular)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:67 (test_third_person_singular_regular_and_irregular)`, `test/krrood_test/test_eql/test_verbalization/test_predicate_clauses.py:68 (test_third_person_singular_regular_and_irregular)`

### `present_participle`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L157-L170`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L157-L170) (14 LOC)

```python
def present_participle(lemma: str) -> str
```

**Explanation:** Inflects an English verb `lemma` into its present participle (`'open'` -> `'opening'`, `'close'` -> `'closing'`) using `lemminflect.getInflection(lemma, tag='VBG')`, falling back to `lemma + 'ing'` if the word is unknown. Used both intra-package and cross-package for action/event verbalization.

**Contract (Docstring):** >>> present_participle("open")
'opening'
>>> present_participle("close")
'closing'

**Parameters:**
- `lemma`: `str` — A verb in its base (lemma) form.

**Returns:** `str` — The present participle (*"open"* → *"opening"*, *"close"* → *"closing"*), via `lemminflect`'s `VBG` inflection; falls back to `lemma + "ing"` for an unknown word.

**Implementation Details:**
- Key calls: `getInflection`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/daisy_gripper_demo/demo.py:201 (DAiSyGripperDemonstration.announcement)`

### `verb_lemma`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L173-L185`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L173-L185) (13 LOC)

```python
def verb_lemma(word: str) -> str
```

**Explanation:** >>> verb_lemma("connects")
'connect'
>>> verb_lemma("is")
'be'

**Parameters:**
- `word`: `str` — An English verb surface form.

**Returns:** `str` — Its base (lemma) form (*"connects"* → *"connect"*, *"is"* → *"be"*), via `lemminflect`; the word unchanged when no verb lemma is known.

**Implementation Details:**
- Key calls: `getLemma`, `word.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:81 (RelationVerb.active_verb)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:349 (VerbFormRealization.lemma)`

### `indefinite_article`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L188-L199`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L188-L199) (12 LOC)

```python
def indefinite_article(following_word: str) -> str
```

**Explanation:** >>> indefinite_article("hour")
'an'
>>> indefinite_article("robot")
'a'

**Parameters:**
- `following_word`: `str` — The word the article precedes.

**Returns:** `str` — The indefinite article (`"a"` / `"an"`) for *following_word*, chosen phonologically (e.g. `"hour"` → `"an"`, `"robot"` → `"a"`).

**Implementation Details:**
- Key calls: `_engine.a(following_word).split`, `_engine.a`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:76 (MorphologyProcessor._agree_indefinite_articles)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology.py:31 (test_indefinite_article_is_phonological)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:32 (test_indefinite_article_is_phonological)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:33 (test_indefinite_article_is_phonological)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:34 (test_indefinite_article_is_phonological)`

### `ordinal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L202-L212`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L202-L212) (11 LOC)

```python
def ordinal(index: int) -> str
```

**Explanation:** >>> ordinal(0)
'first'
>>> ordinal(2)
'third'

**Parameters:**
- `index`: `int` — Zero-based integer index.

**Returns:** `str` — The English ordinal word for a zero-based *index* (`0` → `"first"`).

**Implementation Details:**
- Key calls: `_engine.ordinal`, `_engine.number_to_words`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:231 (index_ordinal)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:234 (index_ordinal)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:88 (DeterminerProcessor._lower_noun_phrase)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology.py:38 (test_ordinal_is_zero_based_words)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:39 (test_ordinal_is_zero_based_words)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:40 (test_ordinal_is_zero_based_words)`

### `index_ordinal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L215-L234`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L215-L234) (20 LOC)

```python
def index_ordinal(index: int) -> str
```

**Explanation:** >>> index_ordinal(0)
'first'
>>> index_ordinal(-1)
'last'
>>> index_ordinal(-2)
'second to last'

**Parameters:**
- `index`: `int` — A sequence index — a non-negative index counts from the start, a negative one from the end (Python slicing semantics).

**Returns:** `str` — The ordinal phrase naming the position: a non-negative index reads from the start (`0` → `"first"`), `-1` reads `"last"`, and a more-negative index reads *"<ordinal> to last"* (`-2` → `"second to last"`).

**Implementation Details:**
- Key calls: `ordinal`, `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:110 (IndexOrdinalRealization.realize)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_morphology.py:44 (test_index_ordinal_counts_from_start_for_non_negative)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:45 (test_index_ordinal_counts_from_start_for_non_negative)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:49 (test_index_ordinal_counts_from_end_for_negative)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:50 (test_index_ordinal_counts_from_end_for_negative)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:51 (test_index_ordinal_counts_from_end_for_negative)`

### `cardinal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L237-L247`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L237-L247) (11 LOC)

```python
def cardinal(n: int) -> str
```

**Explanation:** >>> cardinal(2)
'two'
>>> cardinal(21)
'twenty-one'

**Parameters:**
- `n`: `int` — A positive integer.

**Returns:** `str` — The English cardinal word for *n* (`2` → `"two"`).

**Implementation Details:**
- Key calls: `_engine.number_to_words`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/assembler.py:222 (QueryAssembler._assemble_ranked_report)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:92 (_cardinal)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:95 (CardinalNumberRealization.realize)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_limit_verbalization.py:204 (test_cardinal_words)`, `test/krrood_test/test_eql/test_verbalization/test_limit_verbalization.py:205 (test_cardinal_words)`, `test/krrood_test/test_eql/test_verbalization/test_limit_verbalization.py:206 (test_cardinal_words)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:55 (test_cardinal_is_number_words)`, `test/krrood_test/test_eql/test_verbalization/test_morphology.py:56 (test_cardinal_is_number_words)`

## Classes

### Class `AdjectivalSuffix`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py:L94-L115`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/morphology.py#L94-L115) | **Bases:** `enum.StrEnum` | **Class references:** 1 prod, 0 test

Word endings that mark an English word as adjectival.

A best-effort shape test — not a part-of-speech tagger — used only as the fallback
after the deterministic `is_past_participle` check.

*No methods defined directly on this class (pure data/enum/marker class).*
