[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.value_lexicon`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py) (90 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides canonical literal and type lexicalization helpers (`type_noun`, `type_members`, `value_phrase`) mapping Python types, `None`, `Enum` members, `datetime` values, and scalar literals to clean English words.

## Contents

- **Top-Level Functions:** [`type_noun`](#type_noun), [`type_members`](#type_members), [`value_phrase`](#value_phrase)

## Top-Level Functions

### `type_noun`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py:L20-L33`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py#L20-L33) (14 LOC)

```python
def type_noun(type_: type) -> str
```

**Explanation:** Render a type as the noun it reads as in prose — the single type-name-as-noun point.

>>> type_noun(int)
'Integer'
>>> type_noun(float)
'floating-point number'

**Parameters:**
- `type_`: `type` — The class to name.

**Returns:** `str` — A friendly noun for a primitive (`int` → *"Integer"*, `float` → *"floating-point number"*), else the class `__name__`.

**Implementation Details:**
- Key calls: `_PRIMITIVE_TYPE_NOUNS.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:228 (RoleFragment.for_type)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:251 (operand_head_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:648 (ReferringExpressions._resolve_head_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:656 (ReferringExpressions._variable_type_label)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py:83 (value_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/english.py:810 (FallbackNouns.name_of)`

### `type_members`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py:L36-L53`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py#L36-L53) (18 LOC)

```python
def type_members(value: Any) -> list[type] | None
```

**Explanation:** >>> type_members((int, str))
[<class 'int'>, <class 'str'>]
>>> sorted(type_members({int, str}), key=lambda t: t.__name__)
[<class 'int'>, <class 'str'>]
>>> type_members([1, 2]) is None
True

**Parameters:**
- `value`: `Any`

**Returns:** `list[type] | None` — the classes of a non-empty iterable of types, or `None` when *value* is not such a collection.

**Implementation Details:**
- Key calls: `all`, `isinstance`, `list`, `is_iterable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/terms/rules.py:183 (LiteralRule.build)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:272 (OneOf.as_fragment)`

### `value_phrase`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py:L56-L90`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/value_lexicon.py#L56-L90) (35 LOC)

```python
def value_phrase(value: Any) -> str
```

**Explanation:** Single lexicalization point converting concrete Python literal values into human-readable English text: `None` -> `'nothing'`, `type` objects -> `type_noun(value)`, `Enum` members -> `value.name`, `datetime.datetime` -> `'May 23, 2026'` (or `'... at HH:MM'` when time is non-midnight), and everything else -> `repr(value)`.

**Contract (Docstring):** Render a Python value as a human-readable string — the single value-lexicalisation
point.

* `None` → `"nothing"` (a genuine value-slot absence; a top-level `== None` comparison
  is rendered as an absence predicate, not via this function).
* A bare `type` → its `__name__` (`Apple` → `"Apple"`).
* An `enum` member → its `name` (`OPTION_A` rather than `<TestEnum.OPTION_A: …>`).
* A `datetime` with no time → `"May 23, 2026"`; with a time → `"May 23, 2026 at 14:30"`.
* Anything else → `repr(value)`.

>>> value_phrase(None)
'nothing'
>>> value_phrase(int)
'Integer'
>>> value_phrase(datetime.datetime(2026, 5, 23))
'May 23, 2026'
>>> value_phrase(42)
'42'

**Parameters:**
- `value`: `Any` — Python value from a literal node.

**Returns:** `str` — Human-readable string representation.

**Implementation Details:**
- Key calls: `repr`, `isinstance`, `value.time`, `value.strftime`, `type_noun`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/base.py:249 (RoleFragment.for_literal)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:206 (test_value_phrase_none_is_nothing)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:217 (test_value_phrase_enum_uses_member_name)`
