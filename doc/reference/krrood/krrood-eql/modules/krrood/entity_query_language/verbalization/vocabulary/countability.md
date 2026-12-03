[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.vocabulary.countability`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py) (241 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides English noun countability classification (`Countability`, `NounCountability.classify`, `is_uncountable`) distinguishing mass/uncountable nouns from countable ones so pluralization and determiner choices stay grammatically natural.

## Contents

- **Classes:** [`Countability`](#class-countability) (0 methods), [`NounCountability`](#class-nouncountability) (2 methods)

## Classes

### Class `Countability`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py:L7-L14`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py#L7-L14) | **Bases:** `StrEnum` | **Class references:** 4 prod, 3 test

Whether a noun denotes discrete instances (countable) or an undifferentiated mass.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NounCountability`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py:L215-L241`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py#L215-L241) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 9 test

Classifies a noun as countable or uncountable against a curated mass-noun lexicon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `uncountable_nouns` | `frozenset[str]` | `_UNCOUNTABLE_NOUNS` | The mass-noun lexicon consulted; overridable so a domain may extend it. |

#### `NounCountability.classify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py:L221-L231`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py#L221-L231) (11 LOC)

```python
def classify(self, *, noun: str) -> Countability
```

**Explanation:** >>> NounCountability().classify(noun="money")
<Countability.UNCOUNTABLE: 'uncountable'>
>>> NounCountability().classify(noun="battery")
<Countability.COUNTABLE: 'countable'>

**Parameters:**
- `noun`: `str`

**Returns:** `Countability` — the countability of *noun* (case-insensitive lookup).

**Implementation Details:**
- Key calls: `noun.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py:241 (NounCountability.is_uncountable)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_countability.py:15 (test_known_mass_noun_is_uncountable)`, `test/krrood_test/test_eql/test_verbalization/test_countability.py:20 (test_ordinary_noun_is_countable)`

#### `NounCountability.is_uncountable`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py:L233-L241`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/countability.py#L233-L241) (9 LOC)

```python
def is_uncountable(self, *, noun: str) -> bool
```

**Explanation:** >>> NounCountability().is_uncountable(noun="water")
True
>>> NounCountability().is_uncountable(noun="department")
False

**Parameters:**
- `noun`: `str`

**Returns:** `bool` — whether *noun* is a mass noun.

**Implementation Details:**
- Key calls: `self.classify`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:128 (_genitive_article)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_countability.py:16 (test_known_mass_noun_is_uncountable)`, `test/krrood_test/test_eql/test_verbalization/test_countability.py:21 (test_ordinary_noun_is_countable)`, `test/krrood_test/test_eql/test_verbalization/test_countability.py:25 (test_classification_is_case_insensitive)`, `test/krrood_test/test_eql/test_verbalization/test_countability.py:30 (test_lexicon_is_overridable_for_a_domain)`, `test/krrood_test/test_eql/test_verbalization/test_countability.py:32 (test_lexicon_is_overridable_for_a_domain)` (+2 more)
