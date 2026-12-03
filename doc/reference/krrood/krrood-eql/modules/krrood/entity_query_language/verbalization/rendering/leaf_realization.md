[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.leaf_realization`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py) (419 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 10 classes, 0 top-level functions, 35 total functions/methods (35 active, 0 test-only, 0 unreferenced)

## Overview

Implements open-closed specificity-ranked leaf inflection rules (`LeafRealization`, `CardinalNumberRealization`, `IndexOrdinalRealization`, `AgreeingRealization`, `PolarRealization`, `NounRealization`, `CollectionElementNounRealization`, `VerbRealization`, `VerbFormRealization`, `CopulaRealization`) translating abstract fragment features into concrete inflected English words.

> **Module docstring:** The ways a leaf of the fragment tree is realized as surface words.

## Contents

- **Classes:** [`LeafRealization`](#class-leafrealization) (4 methods), [`CardinalNumberRealization`](#class-cardinalnumberrealization) (1 methods), [`IndexOrdinalRealization`](#class-indexordinalrealization) (1 methods), [`AgreeingRealization`](#class-agreeingrealization) (3 methods), [`PolarRealization`](#class-polarrealization) (5 methods), [`NounRealization`](#class-nounrealization) (3 methods), [`CollectionElementNounRealization`](#class-collectionelementnounrealization) (3 methods), [`VerbRealization`](#class-verbrealization) (6 methods), [`VerbFormRealization`](#class-verbformrealization) (2 methods), [`CopulaRealization`](#class-copularealization) (7 methods)

## Classes

### Class `LeafRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L39-L77`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L39-L77) | **Bases:** `Generic[RealizedLeaf]`, `SubClassSafeGeneric`, `SpecificityRankedAlternative`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 4 test

Realizes the leaves of its bound type as surface words.

A new way of realizing a leaf is a new subclass: the most specific one that applies
to a leaf realizes it.

#### `LeafRealization.leaf_type`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L50-L54`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L50-L54) (5 LOC)

```python
@classproperty
def leaf_type(cls) -> type
```

**Explanation:** The type of the leaves this realization handles.

**Returns:** `type` — Returns `cls.get_type_of_generic_parameter(parameter=RealizedLeaf)`.

**Implementation Details:**
- Key calls: `cls.get_type_of_generic_parameter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:69 (LeafRealization.applies)`

#### `LeafRealization.guard`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L57-L61`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L57-L61) (5 LOC)

```python
@classproperty
def guard(cls) -> Callable[..., bool]
```

**Explanation:** `applies`.

**Returns:** `Callable[..., bool]` — Returns `cls.applies`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.specificity_ranking.SpecificityRankedAlternative.guard) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.specificity_ranking.SpecificityRankedAlternative.guard`

#### `LeafRealization.applies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L64-L69`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L64-L69) (6 LOC)

```python
@classmethod
def applies(cls, *, leaf: VerbalizationFragment) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `bool` — Whether *leaf* is of `leaf_type`; a realization narrows this when some leaves of that type are realized differently.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.applies`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CollectionElementNounRealization.applies`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.applies`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbFormRealization.applies`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CopulaRealization.applies`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:61 (LeafRealization.guard)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:223 (NounRealization.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:293 (VerbRealization.applies)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:390 (CopulaRealization.applies)`

#### `LeafRealization.realize`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L73-L77`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L73-L77) (5 LOC)

```python
@classmethod
@abstractmethod
def realize(cls, *, leaf: RealizedLeaf) -> VerbalizationFragment
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `RealizedLeaf` — A leaf this realization applies to.

**Returns:** `VerbalizationFragment` — The leaf realized as surface words.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.CardinalNumberRealization.realize`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.IndexOrdinalRealization.realize`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.realize`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.realize`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/morphology_processor.py:94 (MorphologyProcessor.rewrite)`

### Class `CardinalNumberRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L84-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L84-L95) | **Bases:** `LeafRealization[CardinalNumber]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A count as its English cardinal word.

#### `CardinalNumberRealization.realize`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L90-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L90-L95) (6 LOC)

```python
@classmethod
def realize(cls, *, leaf: CardinalNumber) -> WordFragment
```

**Explanation:** >>> CardinalNumberRealization.realize(leaf=CardinalNumber(count=7)).text
'seven'

**Parameters:**
- `leaf`: `CardinalNumber` — A leaf this realization applies to.

**Returns:** `WordFragment` — The leaf realized as surface words.

**Implementation Details:**
- Key calls: `WordFragment`, `morphology.cardinal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize`

### Class `IndexOrdinalRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L99-L110`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L99-L110) | **Bases:** `LeafRealization[IndexOrdinal]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A sequence index as its English ordinal phrase.

#### `IndexOrdinalRealization.realize`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L105-L110`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L105-L110) (6 LOC)

```python
@classmethod
def realize(cls, *, leaf: IndexOrdinal) -> WordFragment
```

**Explanation:** >>> IndexOrdinalRealization.realize(leaf=IndexOrdinal(index=-2)).text
'second to last'

**Parameters:**
- `leaf`: `IndexOrdinal` — A leaf this realization applies to.

**Returns:** `WordFragment` — The leaf realized as surface words.

**Implementation Details:**
- Key calls: `WordFragment`, `morphology.index_ordinal`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize`

### Class `AgreeingRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L117-L147`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L117-L147) | **Bases:** `LeafRealization[AgreeingLeaf]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A realization whose text depends on the grammatical number of the leaf, which is
asked here and nowhere else.

#### `AgreeingRealization.singular_text`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L125-L128`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L125-L128) (4 LOC)

```python
@classmethod
@abstractmethod
def singular_text(cls, *, leaf: AgreeingLeaf) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `AgreeingLeaf`

**Returns:** `str` — The text of the leaf agreeing with a singular subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.singular_text`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CollectionElementNounRealization.singular_text`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:146 (AgreeingRealization.realize)`

#### `AgreeingRealization.plural_text`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L132-L135`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L132-L135) (4 LOC)

```python
@classmethod
@abstractmethod
def plural_text(cls, *, leaf: AgreeingLeaf) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `AgreeingLeaf`

**Returns:** `str` — The text of the leaf agreeing with a plural subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.plural_text`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CollectionElementNounRealization.plural_text`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:144 (AgreeingRealization.realize)`

#### `AgreeingRealization.realize`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L138-L147`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L138-L147) (10 LOC)

```python
@classmethod
def realize(cls, *, leaf: AgreeingLeaf) -> AgreeingLeaf
```

**Explanation:** The leaf with the text that agrees with its number, which it then no longer
needs to carry.

**Parameters:**
- `leaf`: `AgreeingLeaf` — A leaf this realization applies to.

**Returns:** `AgreeingLeaf` — The leaf realized as surface words.

**Implementation Details:**
- Key calls: `replace`, `cls.plural_text`, `cls.singular_text`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize`

### Class `PolarRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L151-L206`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L151-L206) | **Bases:** `LeafRealization[PolarLeaf]`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A realization whose text depends on the grammatical number and the polarity of the
leaf, which are asked here and nowhere else.

#### `PolarRealization.affirmative_singular`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L159-L162`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L159-L162) (4 LOC)

```python
@classmethod
@abstractmethod
def affirmative_singular(cls, *, leaf: PolarLeaf) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `PolarLeaf`

**Returns:** `str` — The text of the leaf agreeing with a singular subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.affirmative_singular`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CopulaRealization.affirmative_singular`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:202 (PolarRealization.realize)`

#### `PolarRealization.affirmative_plural`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L166-L169`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L166-L169) (4 LOC)

```python
@classmethod
@abstractmethod
def affirmative_plural(cls, *, leaf: PolarLeaf) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `PolarLeaf`

**Returns:** `str` — The text of the leaf agreeing with a plural subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.affirmative_plural`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CopulaRealization.affirmative_plural`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:200 (PolarRealization.realize)`

#### `PolarRealization.negated_singular`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L173-L176`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L173-L176) (4 LOC)

```python
@classmethod
@abstractmethod
def negated_singular(cls, *, leaf: PolarLeaf) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `PolarLeaf`

**Returns:** `str` — The negated text of the leaf agreeing with a singular subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.negated_singular`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CopulaRealization.negated_singular`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:196 (PolarRealization.realize)`

#### `PolarRealization.negated_plural`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L180-L183`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L180-L183) (4 LOC)

```python
@classmethod
@abstractmethod
def negated_plural(cls, *, leaf: PolarLeaf) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `leaf`: `PolarLeaf`

**Returns:** `str` — The negated text of the leaf agreeing with a plural subject.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.negated_plural`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.CopulaRealization.negated_plural`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:194 (PolarRealization.realize)`

#### `PolarRealization.realize`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L186-L206`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L186-L206) (21 LOC)

```python
@classmethod
def realize(cls, *, leaf: PolarLeaf) -> PolarLeaf
```

**Explanation:** The leaf with the text that agrees with its number and polarity, which it then
no longer needs to carry.

**Parameters:**
- `leaf`: `PolarLeaf` — A leaf this realization applies to.

**Returns:** `PolarLeaf` — The leaf realized as surface words.

**Implementation Details:**
- Key calls: `replace`, `cls.negated_plural`, `cls.negated_singular`, `cls.affirmative_plural`, `cls.affirmative_singular`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.realize`

### Class `NounRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L213-L242`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L213-L242) | **Bases:** `AgreeingRealization[WordFragment | RoleFragment]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 4 test

A noun, or any other text that is not a verb or a copula, inflected for its number.

#### `NounRealization.applies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L219-L226`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L219-L226) (8 LOC)

```python
@classmethod
def applies(cls, *, leaf: VerbalizationFragment) -> bool
```

**Explanation:** Like `LeafRealization.applies`, but a verb or a copula is not a noun.

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `bool` — Whether *leaf* is of `leaf_type`; a realization narrows this when some leaves of that type are realized differently.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().applies`, `super`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies`
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.CollectionElementNounRealization.applies`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:258 (CollectionElementNounRealization.applies)`

#### `NounRealization.singular_text`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L229-L234`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L229-L234) (6 LOC)

```python
@classmethod
def singular_text(cls, *, leaf: WordFragment | RoleFragment) -> str
```

**Explanation:** >>> NounRealization.realize(leaf=WordFragment(text="Robot")).text
'Robot'

**Parameters:**
- `leaf`: `WordFragment | RoleFragment`

**Returns:** `str` — The text of the leaf agreeing with a singular subject.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.singular_text) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.singular_text`
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.CollectionElementNounRealization.singular_text`

#### `NounRealization.plural_text`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L237-L242`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L237-L242) (6 LOC)

```python
@classmethod
def plural_text(cls, *, leaf: WordFragment | RoleFragment) -> str
```

**Explanation:** >>> NounRealization.realize(leaf=WordFragment(text="Robot", number=GrammaticalNumber.PLURAL)).text
'Robots'

**Parameters:**
- `leaf`: `WordFragment | RoleFragment`

**Returns:** `str` — The text of the leaf agreeing with a plural subject.

**Implementation Details:**
- Key calls: `morphology.ensure_plural`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.plural_text) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.plural_text`
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.CollectionElementNounRealization.plural_text`

### Class `CollectionElementNounRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L246-L275`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L246-L275) | **Bases:** `NounRealization` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

The noun naming one element of a collection, reduced from the collection's name to
its singular before it is inflected for its number.

#### `CollectionElementNounRealization.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L253-L258`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L253-L258) (6 LOC)

```python
@classmethod
def applies(cls, *, leaf: VerbalizationFragment) -> bool
```

**Explanation:** Like `NounRealization.applies`, but only for a
`CollectionElementNoun`.

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `bool` — Returns `super().applies(leaf=leaf) and isinstance(leaf, CollectionElementNoun)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().applies`, `super`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.applies, krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.applies`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies`

#### `CollectionElementNounRealization.singular_text`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L261-L268`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L261-L268) (8 LOC)

```python
@classmethod
def singular_text(cls, *, leaf: CollectionElementNoun) -> str
```

**Explanation:** >>> CollectionElementNounRealization.realize(
...     leaf=CollectionElementNoun(text="tasks", role=SemanticRole.ATTRIBUTE)
... ).text
'task'

**Parameters:**
- `leaf`: `CollectionElementNoun`

**Returns:** `str` — Returns `morphology.singular(leaf.text)`.

**Implementation Details:**
- Key calls: `morphology.singular`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.singular_text`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.singular_text`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:275 (CollectionElementNounRealization.plural_text)`

#### `CollectionElementNounRealization.plural_text`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L271-L275`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L271-L275) (5 LOC)

```python
@classmethod
def plural_text(cls, *, leaf: CollectionElementNoun) -> str
```

**Explanation:** Like `NounRealization.plural_text`, of the singular of the leaf's text.

**Parameters:**
- `leaf`: `CollectionElementNoun`

**Returns:** `str` — Returns `morphology.ensure_plural(cls.singular_text(leaf=leaf))`.

**Implementation Details:**
- Key calls: `morphology.ensure_plural`, `cls.singular_text`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.plural_text) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.NounRealization.plural_text`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.AgreeingRealization.plural_text`

### Class `VerbRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L282-L326`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L282-L326) | **Bases:** `PolarRealization[RoleFragment]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 2 test

A verb agreeing with its subject in the present tense, or with do-support when
negated.

#### `VerbRealization.applies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L289-L293`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L289-L293) (5 LOC)

```python
@classmethod
def applies(cls, *, leaf: VerbalizationFragment) -> bool
```

**Explanation:** Like `LeafRealization.applies`, but only for a leaf with the verb role.

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `bool` — Whether *leaf* is of `leaf_type`; a realization narrows this when some leaves of that type are realized differently.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().applies`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies`
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbFormRealization.applies`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:341 (VerbFormRealization.applies)`

#### `VerbRealization.lemma`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L296-L300`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L296-L300) (5 LOC)

```python
@classmethod
def lemma(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The base form of the verb that the leaf's text spells.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbFormRealization.lemma`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:308 (VerbRealization.affirmative_singular)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:312 (VerbRealization.affirmative_plural)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:322 (VerbRealization.negated_singular)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:326 (VerbRealization.negated_plural)`

#### `VerbRealization.affirmative_singular`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L303-L308`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L303-L308) (6 LOC)

```python
@classmethod
def affirmative_singular(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** >>> VerbRealization.realize(leaf=RoleFragment(text="work", role=SemanticRole.VERB)).text
'works'

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The text of the leaf agreeing with a singular subject.

**Implementation Details:**
- Key calls: `morphology.third_person_singular`, `cls.lemma`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_singular) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_singular`

#### `VerbRealization.affirmative_plural`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L311-L312`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L311-L312) (2 LOC)

```python
@classmethod
def affirmative_plural(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The text of the leaf agreeing with a plural subject.

**Implementation Details:**
- Key calls: `cls.lemma`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_plural) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_plural`

#### `VerbRealization.negated_singular`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L315-L322`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L315-L322) (8 LOC)

```python
@classmethod
def negated_singular(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** >>> VerbRealization.realize(
...     leaf=RoleFragment(text="work", role=SemanticRole.VERB, negated=True)
... ).text
'does not work'

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The negated text of the leaf agreeing with a singular subject.

**Implementation Details:**
- Key calls: `cls.lemma`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_singular) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_singular`

#### `VerbRealization.negated_plural`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L325-L326`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L325-L326) (2 LOC)

```python
@classmethod
def negated_plural(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The negated text of the leaf agreeing with a plural subject.

**Implementation Details:**
- Key calls: `cls.lemma`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_plural) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_plural`

### Class `VerbFormRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L330-L349`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L330-L349) | **Bases:** `VerbRealization` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A verb read off a name in any of its forms, reduced to its base form before it is
inflected.

#### `VerbFormRealization.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L337-L341`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L337-L341) (5 LOC)

```python
@classmethod
def applies(cls, *, leaf: VerbalizationFragment) -> bool
```

**Explanation:** Like `VerbRealization.applies`, but only for a `VerbFormFragment`.

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `bool` — Returns `super().applies(leaf=leaf) and isinstance(leaf, VerbFormFragment)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().applies`, `super`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.applies, krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.applies`, `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies`

#### `VerbFormRealization.lemma`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L344-L349`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L344-L349) (6 LOC)

```python
@classmethod
def lemma(cls, *, leaf: VerbFormFragment) -> str
```

**Explanation:** >>> VerbFormRealization.lemma(leaf=VerbFormFragment(text="connects"))
'connect'

**Parameters:**
- `leaf`: `VerbFormFragment`

**Returns:** `str` — The base form of the verb that the leaf's text spells.

**Implementation Details:**
- Key calls: `morphology.verb_lemma`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.lemma) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.VerbRealization.lemma`

### Class `CopulaRealization`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L356-L419`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L356-L419) | **Bases:** `PolarRealization[RoleFragment]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A copula agreeing in number with its subject and negated by suppletion (*"is not"*,
*"are"*).

An operator that is not a copula (*"greater than"*) keeps its text.

#### `CopulaRealization.negative_forms`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L365-L372`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L365-L372) (8 LOC)

```python
@classproperty
def negative_forms(cls) -> dict[str, str]
```

**Explanation:** The negative form of each affirmative copula.

**Returns:** `dict[str, str]` — Returns `{Copulas.IS.text: Copulas.IS_NOT.text, Copulas.ARE.text: Copulas.ARE_NOT.text}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:414 (CopulaRealization.negated_singular)`

#### `CopulaRealization.plural_forms`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L375-L382`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L375-L382) (8 LOC)

```python
@classproperty
def plural_forms(cls) -> dict[str, str]
```

**Explanation:** The plural form of each singular copula.

**Returns:** `dict[str, str]` — Returns `{Copulas.IS.text: Copulas.ARE.text, Copulas.IS_NOT.text: Copulas.ARE_NOT.text}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:404 (CopulaRealization.affirmative_plural)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:419 (CopulaRealization.negated_plural)`

#### `CopulaRealization.applies`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L385-L390`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L385-L390) (6 LOC)

```python
@classmethod
def applies(cls, *, leaf: VerbalizationFragment) -> bool
```

**Explanation:** Like `LeafRealization.applies`, but only for a leaf with the operator
role.

**Parameters:**
- `leaf`: `VerbalizationFragment`

**Returns:** `bool` — Whether *leaf* is of `leaf_type`; a realization narrows this when some leaves of that type are realized differently.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().applies`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.LeafRealization.applies`

#### `CopulaRealization.affirmative_singular`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L393-L394`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L393-L394) (2 LOC)

```python
@classmethod
def affirmative_singular(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The text of the leaf agreeing with a singular subject.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_singular) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_singular`

#### `CopulaRealization.affirmative_plural`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L397-L404`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L397-L404) (8 LOC)

```python
@classmethod
def affirmative_plural(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** >>> CopulaRealization.realize(
...     leaf=RoleFragment(text="is", role=SemanticRole.OPERATOR, number=GrammaticalNumber.PLURAL)
... ).text
'are'

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The text of the leaf agreeing with a plural subject.

**Implementation Details:**
- Key calls: `cls.plural_forms.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_plural) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.affirmative_plural`

#### `CopulaRealization.negated_singular`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L407-L414`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L407-L414) (8 LOC)

```python
@classmethod
def negated_singular(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** >>> CopulaRealization.realize(
...     leaf=RoleFragment(text="is", role=SemanticRole.OPERATOR, negated=True)
... ).text
'is not'

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The negated text of the leaf agreeing with a singular subject.

**Implementation Details:**
- Key calls: `cls.negative_forms.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_singular`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:418 (CopulaRealization.negated_plural)`

#### `CopulaRealization.negated_plural`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py:L417-L419`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/leaf_realization.py#L417-L419) (3 LOC)

```python
@classmethod
def negated_plural(cls, *, leaf: RoleFragment) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `leaf`: `RoleFragment`

**Returns:** `str` — The negated text of the leaf agreeing with a plural subject.

**Implementation Details:**
- Key calls: `cls.plural_forms.get`, `cls.negated_singular`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_plural) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.rendering.leaf_realization.PolarRealization.negated_plural`
