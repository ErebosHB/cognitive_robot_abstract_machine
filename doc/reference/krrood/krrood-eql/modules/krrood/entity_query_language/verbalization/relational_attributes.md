[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.relational_attributes`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py) (121 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 2 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Recognizes past-participle + preposition relational attribute names (e.g., `assigned_to`, `owned_by`, `cross_referenced_with`) via `RelationVerb`, `relational_verb`, and `relational_verb_phrase`, detecting agentive `'by'` relations (`is_agentive`, `active_verb`) for active vs passive relative-clause generation.

> **Module docstring:** Recognition of *relational* attribute names — a past participle plus a preposition
(`assigned_to`, `owned_by`, `cross_referenced_with`) — shared by every surface
that renders a relation.

A relational hop reads as a relative clause (*"the Robot to which a Mission is
assigned"*) or, in absence, as a passive verb (*"has not been assigned to any Robot"*),
rather than the genitive *"the assigned_to of …"*. Keeping the recognizer here — above
the lexicon, below the grammar — lets both navigation (`chain`) and absence
(`conditions`) depend on it without depending on each other.

## Contents

- **Top-Level Functions:** [`relational_verb`](#relational_verb), [`relational_verb_phrase`](#relational_verb_phrase)
- **Classes:** [`RelationVerb`](#class-relationverb) (3 methods)

## Top-Level Functions

### `relational_verb`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:L84-L105`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py#L84-L105) (22 LOC)

```python
def relational_verb(attribute_name: str) -> RelationVerb | None
```

**Explanation:** The participle check (`morphology.is_past_participle`) is what distinguishes a relation
from a noun that merely ends in a preposition: *color_in* / *price_at* / *name_to* are rejected
because *color* / *price* / *name* are not participles.

>>> relational_verb("assigned_to").phrase
'assigned to'
>>> relational_verb("color_in") is None
True

**Parameters:**
- `attribute_name`: `str` — An attribute identifier (snake_case).

**Returns:** `RelationVerb | None` — The relation's verb, split into participle + preposition, when *attribute_name* names a relation as *past-participle + preposition* (*assigned_to* → *"assigned"* + *"to"*); else `None` for a plain noun attribute.

**Implementation Details:**
- Key calls: `RelationVerb`, `' '.join`, `morphology.is_past_participle`, `len`, `attribute_name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/planner.py:109 (ChainPlanner.plan)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:453 (RelationalBindingForm.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:356 (RelationalIdentityTransform.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:381 (RelationalIdentityTransform._relational_identity)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/scoping.py:184 (_single_relational_hop)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/referring.py:610 (ReferringExpressions._is_relational_referent)` (+1 more)

### `relational_verb_phrase`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:L108-L121`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py#L108-L121) (14 LOC)

```python
def relational_verb_phrase(attribute_name: str) -> str | None
```

**Explanation:** >>> relational_verb_phrase("written_by")
'written by'
>>> relational_verb_phrase("number_of") is None
True

**Parameters:**
- `attribute_name`: `str` — An attribute identifier (snake_case).

**Returns:** `str | None` — The humanized stranded verb phrase (*"assigned to"*) for a relational field, else `None` — the form absence uses (*"has not been assigned to any Robot"*). Thin wrapper over `relational_verb` so the recognition lives in one place.

**Implementation Details:**
- Key calls: `relational_verb`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:585 (render_absence)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_conditions.py:188 (test_relational_verb_phrase_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:189 (test_relational_verb_phrase_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:190 (test_relational_verb_phrase_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:191 (test_relational_verb_phrase_recognizer)`, `test/krrood_test/test_eql/test_verbalization/test_conditions.py:192 (test_relational_verb_phrase_recognizer)` (+6 more)

## Classes

### Class `RelationVerb`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:L30-L81`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py#L30-L81) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 0 test

A relational field's verb, split into its parts — so callers can either strand the
preposition (*"assigned to"*, used by absence) or pied-pipe it (*"to which … is
assigned"*, used by relational navigation).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `participle` | `str` | *(required)* | The past-participle verb word(s) (*"assigned"*, *"cross referenced"*). |
| `preposition` | `str` | *(required)* | The trailing preposition (*"to"*, *"by"*, *"with"*). |

#### `RelationVerb.phrase`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:L48-L54`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py#L48-L54) (7 LOC)

```python
@property
def phrase(self) -> str
```

**Explanation:** >>> RelationVerb(participle="assigned", preposition="to").phrase
'assigned to'

**Returns:** `str` — The stranded phrase *"<participle> <preposition>"* (*"assigned to"*).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/predication.py:363 (RelationalIdentityTransform.render)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:121 (relational_verb_phrase)`

#### `RelationVerb.is_agentive`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:L57-L68`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py#L57-L68) (12 LOC)

```python
@property
def is_agentive(self) -> bool
```

**Explanation:** (*"owned by"*, *"written by"*), whose owner is the agent of the action. Such a relation reads
naturally in the active voice (*"who owns"*) rather than the passive (*"by which … is
owned"*).

>>> RelationVerb(participle="owned", preposition="by").is_agentive
True
>>> RelationVerb(participle="assigned", preposition="to").is_agentive
False

**Returns:** `bool` — `True` for an agentive relation — one whose preposition is *"by"*

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:177 (_relative_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:158 (build_path_parts)`

#### `RelationVerb.active_verb`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py:L71-L81`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/relational_attributes.py#L71-L81) (11 LOC)

```python
@property
def active_verb(self) -> str
```

**Explanation:** (*"owned"* → *"owns"*, *"written"* → *"writes"*), for the active-voice reading of an agentive
relation (*"the Person who owns a Book"*).

>>> RelationVerb(participle="owned", preposition="by").active_verb
'owns'
>>> RelationVerb(participle="written", preposition="by").active_verb
'writes'

**Returns:** `str` — The active present third-person-singular form of the relation's verb

**Implementation Details:**
- Key calls: `morphology.third_person_singular`, `morphology.verb_lemma`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:183 (_relative_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/navigation_path.py:159 (build_path_parts)`
