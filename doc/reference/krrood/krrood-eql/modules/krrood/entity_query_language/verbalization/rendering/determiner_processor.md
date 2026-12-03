[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.determiner_processor`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py) (223 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `DeterminerProcessor(RewritePass)`, lowering every `NounPhrase` node into concrete determiner fragments (`'the unique'`, `'the'`, `'the other'`, `'another'`, `IndefiniteArticle('a')`, or bare determiner drop for plurals), ordinal/pre-head qualifiers, disjunctive additional heads, and processed modifiers.

> **Module docstring:** The realisation pass that lowers every noun phrase to a determiner-bearing phrase.

## Contents

- **Classes:** [`DeterminerProcessor`](#class-determinerprocessor) (5 methods)

## Classes

### Class `DeterminerProcessor`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:L30-L223`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py#L30-L223) | **Bases:** `RewritePass` | **Class references:** 2 prod, 11 test

Lower every noun phrase to a determiner-bearing phrase, choosing its determiner from
its definiteness and number; *"a"* versus *"an"* is left to the morphology pass.

.. list-table::
   :header-rows: 1

   * - Definiteness
     - Singular
     - Plural
   * - `INDEFINITE`
     - *"a"* + head
     - bare head
   * - `DEFINITE`
     - *"the"* + head
     - *"the"* + head
   * - `UNIQUE`
     - *"the unique"* + head
     - *"the unique"* + head
   * - `BARE`
     - bare head
     - bare head

Reference: :cite:t:`gatt2009simplenlg` — `NPPhraseSpec` realisation.

#### `DeterminerProcessor.rewrite`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:L57-L67`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py#L57-L67) (11 LOC)

```python
def rewrite(self, *, leaf: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Leaf rewrite hook of the `DeterminerProcessor` realization pass: routes `NounPhrase` nodes to `self._lower_noun_phrase` and returns all other fragment leaves unchanged.

**Contract (Docstring):** >>> verbalize_expression(a(entity(variable(Robot, []))))
'Find a Robot'

**Parameters:**
- `leaf`: `VerbalizationFragment` — A leaf fragment. :return: Its replacement (or *leaf* unchanged).

**Returns:** `VerbalizationFragment` — A lowered noun-phrase leaf; any other leaf passes through unchanged.

**Implementation Details:**
- Key calls: `isinstance`, `self._lower_noun_phrase`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.passes.RewritePass.rewrite`
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/executors.py:260 (PlanExecutor.prepare)`, `coraplex/src/coraplex/plans/plan_transformation.py:357 (RecoveryByInsertion.recover)`

#### `DeterminerProcessor._lower_noun_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:L69-L126`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py#L69-L126) (58 LOC)

```python
def _lower_noun_phrase(self, *, noun_phrase: NounPhrase) -> VerbalizationFragment
```

**Explanation:** Lowers a high-level `NounPhrase` into concrete determiner + head + modifier fragments. Prepends any `ordinal` distinguisher (`morphology.ordinal(ordinal - 1)`) and processed `pre_head` qualifier before the primary `_head_group`, expands any `additional_heads` into separate determiner-head groups joined with `oxford_comma(..., 'or')`, and appends recursively processed `modifiers` using `noun_phrase.modifier_separator`.

**Contract (Docstring):** Lower *noun_phrase* to a determiner-bearing phrase: the chosen determiner, an optional
ordinal-distinguisher and pre-head qualifier, the number-tagged head, and the recursed
modifiers. When `…fragments.base.NounPhrase.additional_heads` is non-empty, each
alternative becomes its own determiner-and-head group (the ordinal/pre-head qualifier
applies only to the first), joined with *"or"*.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> phrase = NounPhrase(head=RoleFragment.for_type(type_=Robot), definiteness=Definiteness.INDEFINITE)
>>> flatten_fragment_to_plain_text(DeterminerProcessor()._lower_noun_phrase(noun_phrase=phrase))
'a Robot'

**Parameters:**
- `noun_phrase`: `NounPhrase` — The noun-phrase specification to lower.

**Returns:** `VerbalizationFragment` — The lowered fragment.

**Implementation Details:**
- Key calls: `PhraseFragment`, `self.process`, `self._head_group`, `oxford_comma`, `Conjunctions.OR.as_fragment`, `WordFragment`, `morphology.ordinal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:64 (DeterminerProcessor.rewrite)`

#### `DeterminerProcessor._head_group`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:L128-L161`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py#L128-L161) (34 LOC)

```python
def _head_group(self, *, noun_phrase: NounPhrase, head: VerbalizationFragment, pre_head: list[VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation:** Constructs a single determiner-plus-head fragment group inside `DeterminerProcessor`. Processes and number-tags `head` via `_tag_number(self.process(head), noun_phrase.number)`, resolves the determiner from `noun_phrase`'s `(definiteness, number, alternative)` via `_determiner`, prepends any `pre_head` qualifiers (such as ordinals or ranking modifiers), and returns the single fragment or a `PhraseFragment` combining them.

**Contract (Docstring):** Build one determiner-and-head group: *head*, number-tagged and processed,
preceded by its own determiner and any *pre_head* qualifier. *noun_phrase*
supplies the shared definiteness, number, and alternative/pair-distinguisher
features every group agrees on.

**Parameters:**
- `noun_phrase`: `NounPhrase` — The enclosing phrase, for its shared definiteness/number/alternative.
- `head`: `VerbalizationFragment` — The head fragment for this group (the phrase's own head, or one of its `…fragments.base.NounPhrase.additional_heads`).
- `pre_head`: `list[VerbalizationFragment]` — Any pre-head qualifier fragments (ordinal, ranking phrase) for this group; empty for a non-leading additional head.

**Returns:** `VerbalizationFragment` — The determiner-and-head group fragment.

**Implementation Details:**
- Key calls: `len`, `PhraseFragment`, `self._determiner`, `self._tag_number`, `self.process`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:102 (DeterminerProcessor._lower_noun_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:109 (DeterminerProcessor._lower_noun_phrase)`

#### `DeterminerProcessor._tag_number`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:L164-L175`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py#L164-L175) (12 LOC)

```python
@staticmethod
def _tag_number(*, head: VerbalizationFragment, number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** Tag the head leaf with the phrase's number.

>>> DeterminerProcessor._tag_number(head=WordFragment(text="Robot"), number=GrammaticalNumber.PLURAL).number
<GrammaticalNumber.PLURAL: 'plural'>

**Parameters:**
- `head`: `VerbalizationFragment`
- `number`: `GrammaticalNumber`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `isinstance`, `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:148 (DeterminerProcessor._head_group)`

#### `DeterminerProcessor._determiner`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:L178-L223`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py#L178-L223) (46 LOC)

```python
@staticmethod
def _determiner(*, definiteness: Definiteness, number: GrammaticalNumber, alternative: bool=False) -> VerbalizationFragment | None
```

**Explanation:** Maps `(definiteness, number, alternative)` to the appropriate article or pair-distinguisher fragment: `Articles.THE_UNIQUE` for `UNIQUE`, `Articles.THE_OTHER` vs `Articles.THE` for `DEFINITE`, `Articles.ANOTHER` vs `IndefiniteArticle('a')` (later inflected to `'an'` by `MorphologyProcessor`) for `INDEFINITE + SINGULAR`, and `None` (determiner drop) for `BARE` or `INDEFINITE + PLURAL`.

**Contract (Docstring):** indefinite article is the lexeme *"a"*, whose *"an"* form the morphology pass realises.

*alternative* selects the fused indefinite/definite pair-distinguisher determiner in place
of the ordinary article — *"another"* (indefinite singular) / *"the other"* (definite) —
for the second of a same-noun pair of distinct referents (`NounPhrase.alternative`).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> type(DeterminerProcessor._determiner(definiteness=Definiteness.INDEFINITE, number=GrammaticalNumber.SINGULAR)).__name__
'IndefiniteArticle'
>>> flatten_fragment_to_plain_text(
...     DeterminerProcessor._determiner(definiteness=Definiteness.DEFINITE, number=GrammaticalNumber.SINGULAR))
'the'
>>> DeterminerProcessor._determiner(definiteness=Definiteness.INDEFINITE, number=GrammaticalNumber.PLURAL) is None
True
>>> flatten_fragment_to_plain_text(
...     DeterminerProcessor._determiner(definiteness=Definiteness.INDEFINITE, number=GrammaticalNumber.SINGULAR,
...                                      alternative=True))
'another'
>>> flatten_fragment_to_plain_text(
...     DeterminerProcessor._determiner(definiteness=Definiteness.DEFINITE, number=GrammaticalNumber.SINGULAR,
...                                      alternative=True))
'the other'

**Parameters:**
- `definiteness`: `Definiteness`
- `number`: `GrammaticalNumber`
- `alternative`: `bool` = `False`

**Returns:** `VerbalizationFragment | None` — The determiner fragment for *(definiteness, number)*, or `None` (bare). The

**Implementation Details:**
- Key calls: `Articles.ANOTHER.as_fragment`, `IndefiniteArticle`, `Articles.THE_OTHER.as_fragment`, `Articles.THE.as_fragment`, `Articles.THE_UNIQUE.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/determiner_processor.py:151 (DeterminerProcessor._head_group)`
