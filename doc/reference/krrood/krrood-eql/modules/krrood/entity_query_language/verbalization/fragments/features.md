[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.fragments.features`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py) (64 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Declares grammatical and layout feature enums carried by fragment nodes prior to lowering: `Separator`, `GrammaticalNumber` (with `.of(...)` count helper), `Definiteness` (`INDEFINITE`, `DEFINITE`, `UNIQUE`, `BARE`), and `Spacing` (`LEFT`, `RIGHT`, `NONE`).

## Contents

- **Classes:** [`Separator`](#class-separator) (0 methods), [`GrammaticalNumber`](#class-grammaticalnumber) (1 methods), [`Definiteness`](#class-definiteness) (0 methods), [`Spacing`](#class-spacing) (0 methods)

## Classes

### Class `Separator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py:L6-L18`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py#L6-L18) | **Bases:** `StrEnum` | **Class references:** 15 prod, 0 test

How the parts of a phrase are joined in the rendered output — the closed set of inline
separators a `krrood.entity_query_language.verbalization.fragments.base.PhraseFragment`
uses (consistent with the formatter-side `BulletStyle` / `IndentSize` enums).  A
`StrEnum`, so a member is itself the join string (`separator.join(parts)` just works).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GrammaticalNumber`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py:L21-L40`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py#L21-L40) | **Bases:** `StrEnum` | **Class references:** 50 prod, 43 test

Grammatical number of a noun or verb (singular vs. plural).

#### `GrammaticalNumber.of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py:L30-L40`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py#L30-L40) (11 LOC)

```python
@classmethod
def of(cls, *, is_plural: bool) -> GrammaticalNumber
```

**Explanation:** >>> GrammaticalNumber.of(is_plural=True)
<GrammaticalNumber.PLURAL: 'plural'>
>>> GrammaticalNumber.of(is_plural=False)
<GrammaticalNumber.SINGULAR: 'singular'>

**Parameters:**
- `is_plural`: `bool` — Whether the number is plural.

**Returns:** `GrammaticalNumber` — `PLURAL` when *is_plural* else `SINGULAR`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/ranking.py:187 (LeadingRankForm.render)`

### Class `Definiteness`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py:L43-L53`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py#L43-L53) | **Bases:** `StrEnum` | **Class references:** 43 prod, 18 test

Grammatical definiteness of a noun phrase (*"a/an"* vs. *"the"* vs. no determiner).

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Spacing`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py:L56-L64`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/fragments/features.py#L56-L64) | **Bases:** `StrEnum` | **Class references:** 12 prod, 0 test

Orthographic spacing of a token relative to its neighbours.

*No methods defined directly on this class (pure data/enum/marker class).*
