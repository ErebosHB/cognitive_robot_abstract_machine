[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.boolean_predicate`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py) (174 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 4 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `BooleanPredicate` hierarchy (`AdjectivalPredicate`, `PossessivePredicate`, `VerbalPredicate`) specifying how a boolean domain field constructs its finite `head()`, infinitive `bare_head()`, and optional `predicate_object(attribute=...)` for both standard predicates and causal effect clauses.

> **Module docstring:** How a boolean attribute reads as a predicate, and how it builds its clause.

A boolean attribute reads as a predicate: possessive (*"has milk"*), adjectival (*"is operational"*),
or verbal (*"produces milk"*). Which form an attribute takes is declared per field via
`krrood.entity_query_language.verbalization.grammar_metadata.GrammarMetadata`, or inferred
from the attribute name's shape when unspecified.

Each `BooleanPredicate` owns its own realisation: it contributes the finite `head` (the
verb/copula the morphology pass inflects and negates) and the `predicate_object` after it (a
predicative adjective, a possessed noun, an object noun). The positive clause is assembled in
`krrood.entity_query_language.verbalization.attribute_predicates`; its negation is *derived* —
the head carries the `negated` flag and the morphology pass realises do-support (*"does not have
milk"*) or copula suppletion (*"is not operational"*).

## Contents

- **Classes:** [`BooleanPredicate`](#class-booleanpredicate) (3 methods), [`AdjectivalPredicate`](#class-adjectivalpredicate) (3 methods), [`PossessivePredicate`](#class-possessivepredicate) (3 methods), [`VerbalPredicate`](#class-verbalpredicate) (3 methods)

## Classes

### Class `BooleanPredicate`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L43-L76`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L43-L76) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 2 test

How a boolean attribute reads as a predicate when it holds.

A declarative hint attached to a field via
`krrood.entity_query_language.verbalization.grammar_metadata.GrammarMetadata`. One of its
concrete subclasses (`AdjectivalPredicate`, `PossessivePredicate`,
`VerbalPredicate`) is declared, never this class directly; each contributes the two
constituents the clause is assembled from, so a new predicate kind is a new subclass with no
dispatch to edit (open/closed).

#### `BooleanPredicate.head`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L56-L59`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L56-L59) (4 LOC)

```python
@abstractmethod
def head(self) -> VerbalizationFragment
```

**Explanation:** negates — a copula for the adjectival reading, *have* for the possessive, the lexical verb
for the verbal.

**Returns:** `VerbalizationFragment` — The finite verb/copula leaf (affirmative, singular) the clause agrees with and

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.boolean_predicate.AdjectivalPredicate.head`, `krrood.entity_query_language.verbalization.boolean_predicate.PossessivePredicate.head`, `krrood.entity_query_language.verbalization.boolean_predicate.VerbalPredicate.head`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:147 (boolean_predicate_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:175 (boolean_alternative_clause)`

#### `BooleanPredicate.bare_head`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L62-L66`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L62-L66) (5 LOC)

```python
@abstractmethod
def bare_head(self) -> VerbalizationFragment
```

**Explanation:** *"have"*, the lexical verb's own lemma) rather than the finite, morphology-inflected one —
for an infinitive context (*"causes it to **be** operational"*) where inflecting the verb
would be wrong.

**Returns:** `VerbalizationFragment` — The same verb/copula as `head`, but in its bare infinitive form (*"be"*,

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Overridden by: `krrood.entity_query_language.verbalization.boolean_predicate.AdjectivalPredicate.bare_head`, `krrood.entity_query_language.verbalization.boolean_predicate.PossessivePredicate.bare_head`, `krrood.entity_query_language.verbalization.boolean_predicate.VerbalPredicate.bare_head`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:760 (_boolean_causal_effect_clause)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:279 (test_adjectival_bare_head_is_the_copula_lemma)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:285 (test_possessive_bare_head_is_the_verb_lemma)`, `test/krrood_test/test_eql/test_verbalization/test_boolean_predicates.py:291 (test_verbal_bare_head_is_the_declared_verb_lemma)`

#### `BooleanPredicate.predicate_object`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L69-L76`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L69-L76) (8 LOC)

```python
@abstractmethod
def predicate_object(self, *, attribute: Attribute) -> VerbalizationFragment | None
```

**Explanation:** default surface when the predicate names none.

**Parameters:**
- `attribute`: `Attribute` — The boolean attribute node, supplying the owner class and name for the

**Returns:** `VerbalizationFragment | None` — The constituent the head takes — a predicative adjective (*"is **operational**"*), a possessed noun (*"has **milk**"*), or an object noun (*"produces **milk**"*) — or `None` for an intransitive verb.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.verbalization.boolean_predicate.AdjectivalPredicate.predicate_object`, `krrood.entity_query_language.verbalization.boolean_predicate.PossessivePredicate.predicate_object`, `krrood.entity_query_language.verbalization.boolean_predicate.VerbalPredicate.predicate_object`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:148 (boolean_predicate_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/attribute_predicates.py:176 (boolean_alternative_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/rules.py:761 (_boolean_causal_effect_clause)`

### Class `AdjectivalPredicate`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L80-L101`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L80-L101) | **Bases:** `BooleanPredicate` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 11 test

The attribute reads as a predicative adjective — *"is operational"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `adjective` | `str \| None` | `None` | The adjective word; `None` uses the attribute's own (display) name. |

#### `AdjectivalPredicate.head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L90-L91`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L90-L91) (2 LOC)

```python
def head(self) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head`):** negates — a copula for the adjectival reading, *have* for the possessive, the lexical verb
for the verbal.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `VerbalizationFragment` — The finite verb/copula leaf (affirmative, singular) the clause agrees with and

**Implementation Details:**
- Key calls: `Copula().as_fragment`, `Copula`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head`

#### `AdjectivalPredicate.bare_head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L93-L94`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L93-L94) (2 LOC)

```python
def bare_head(self) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head`):** *"have"*, the lexical verb's own lemma) rather than the finite, morphology-inflected one —
for an infinitive context (*"causes it to **be** operational"*) where inflecting the verb
would be wrong.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `VerbalizationFragment` — The same verb/copula as `head`, but in its bare infinitive form (*"be"*,

**Implementation Details:**
- Key calls: `WordFragment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head`

#### `AdjectivalPredicate.predicate_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L96-L101`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L96-L101) (6 LOC)

```python
def predicate_object(self, *, attribute: Attribute) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object`):** default surface when the predicate names none.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `attribute`: `Attribute` — The boolean attribute node, supplying the owner class and name for the

**Returns:** `VerbalizationFragment` — The constituent the head takes — a predicative adjective (*"is **operational**"*), a possessed noun (*"has **milk**"*), or an object noun (*"produces **milk**"*) — or `None` for an intransitive verb.

**Implementation Details:**
- Key calls: `RoleFragment.for_attribute`, `Adjective(word=self.adjective).as_fragment`, `Adjective`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object`

### Class `PossessivePredicate`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L105-L136`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L105-L136) | **Bases:** `BooleanPredicate` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 9 test

The attribute reads as something the subject *has* — *"has milk"*, *"has a
backbone"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `noun` | `str \| None` | `None` | The possessed noun; `None` uses the attribute's own (display) name. |
| `definiteness` | `Definiteness` | `Definiteness.BARE` | The determiner before the noun — bare for a mass/plural noun, indefinite for a count noun. |

#### `PossessivePredicate.head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L122-L123`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L122-L123) (2 LOC)

```python
def head(self) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head`):** negates — a copula for the adjectival reading, *have* for the possessive, the lexical verb
for the verbal.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `VerbalizationFragment` — The finite verb/copula leaf (affirmative, singular) the clause agrees with and

**Implementation Details:**
- Key calls: `Verb(lemma='have').as_fragment`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head`

#### `PossessivePredicate.bare_head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L125-L126`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L125-L126) (2 LOC)

```python
def bare_head(self) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head`):** *"have"*, the lexical verb's own lemma) rather than the finite, morphology-inflected one —
for an infinitive context (*"causes it to **be** operational"*) where inflecting the verb
would be wrong.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `VerbalizationFragment` — The same verb/copula as `head`, but in its bare infinitive form (*"be"*,

**Implementation Details:**
- Key calls: `WordFragment`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head`

#### `PossessivePredicate.predicate_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L128-L136`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L128-L136) (9 LOC)

```python
def predicate_object(self, *, attribute: Attribute) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object`):** default surface when the predicate names none.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `attribute`: `Attribute` — The boolean attribute node, supplying the owner class and name for the

**Returns:** `VerbalizationFragment` — The constituent the head takes — a predicative adjective (*"is **operational**"*), a possessed noun (*"has **milk**"*), or an object noun (*"produces **milk**"*) — or `None` for an intransitive verb.

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_attribute`, `Noun(content=self.noun, definiteness=self.definiteness).as_fragment`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object`

### Class `VerbalPredicate`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L140-L174`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L140-L174) | **Bases:** `BooleanPredicate` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 0 prod, 5 test

The attribute reads as an action the subject performs — *"produces milk"*,
*"breathes"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `verb` | `str` | *(required)* | The verb lemma (*"produce"*, *"breathe"*); conjugated and negated by the morphology pass. |
| `object_noun` | `str \| None` | `None` | An optional object noun (*"produces **milk**"*); `None` for an intransitive verb — one that takes no object, so the predicate is the verb alone (*"breathes"*). |
| `object_definiteness` | `Definiteness` | `Definiteness.BARE` | The determiner before `object_noun`, when it is present. |

#### `VerbalPredicate.head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L163-L164`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L163-L164) (2 LOC)

```python
def head(self) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head`):** negates — a copula for the adjectival reading, *have* for the possessive, the lexical verb
for the verbal.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `VerbalizationFragment` — The finite verb/copula leaf (affirmative, singular) the clause agrees with and

**Implementation Details:**
- Key calls: `Verb(lemma=self.verb).as_fragment`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.head`

#### `VerbalPredicate.bare_head`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L166-L167`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L166-L167) (2 LOC)

```python
def bare_head(self) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head`):** *"have"*, the lexical verb's own lemma) rather than the finite, morphology-inflected one —
for an infinitive context (*"causes it to **be** operational"*) where inflecting the verb
would be wrong.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `VerbalizationFragment` — The same verb/copula as `head`, but in its bare infinitive form (*"be"*,

**Implementation Details:**
- Key calls: `WordFragment`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.bare_head`

#### `VerbalPredicate.predicate_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py:L169-L174`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/boolean_predicate.py#L169-L174) (6 LOC)

```python
def predicate_object(self, *, attribute: Attribute) -> VerbalizationFragment | None
```

**Explanation (Inherited from `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object`):** default surface when the predicate names none.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `attribute`: `Attribute` — The boolean attribute node, supplying the owner class and name for the

**Returns:** `VerbalizationFragment | None` — The constituent the head takes — a predicative adjective (*"is **operational**"*), a possessed noun (*"has **milk**"*), or an object noun (*"produces **milk**"*) — or `None` for an intransitive verb.

**Implementation Details:**
- Key calls: `Noun(content=self.object_noun, definiteness=self.object_definiteness).as_fragment`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.verbalization.boolean_predicate.BooleanPredicate.predicate_object`
