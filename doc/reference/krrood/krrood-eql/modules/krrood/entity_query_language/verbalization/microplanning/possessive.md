[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.microplanning.possessive`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py) (386 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 13 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Realizes walked `PathStep` chains into English possessives, genitives, and relative clauses (`attribute_fragment`, `indexed_noun`, `_relative_clause`, `subject_relative_relation`, `coordinated_genitive`, `possessive_path`, `chain_head_number`, `pronominal_path`). Handles active vs pied-piped passive relational hops, ordinal indexing, and plural scalar distribution.

> **Module docstring:** Navigation chains read out as possessives, genitives and relative clauses.

## Contents

- **Top-Level Functions:** [`attribute_fragment`](#attribute_fragment), [`indexed_noun`](#indexed_noun), [`_ordinal_genitive_step`](#_ordinal_genitive_step), [`_genitive_article`](#_genitive_article), [`_genitive_step`](#_genitive_step), [`_relative_clause`](#_relative_clause), [`subject_relative_relation`](#subject_relative_relation), [`coordinated_genitive`](#coordinated_genitive), [`_extend_hop`](#_extend_hop), [`possessive_path`](#possessive_path), [`chain_head_number`](#chain_head_number), [`_pronominal_first_hop`](#_pronominal_first_hop), [`pronominal_path`](#pronominal_path)

## Top-Level Functions

### `attribute_fragment`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L42-L63`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L42-L63) (22 LOC)

```python
def attribute_fragment(step: PathStep, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> RoleFragment
```

**Explanation:** (a single-hop possessive of a plural subject distributes — *"their salaries"*).

Routed through `RoleFragment.for_attribute` so a field's registered display name
(*"beginning"* for `begin`) applies here just as it does for a standalone attribute leaf.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> flatten_fragment_to_plain_text(attribute_fragment(PathStep(name="salary")))
'salary'

**Parameters:**
- `step`: `PathStep`
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `RoleFragment` — A role-tagged attribute fragment for *step*, tagged with *number* for inflection

**Implementation Details:**
- Key calls: `RoleFragment.for_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:180 (SelectionAssembler._folded)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:86 (indexed_noun)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:151 (_genitive_step)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:348 (_pronominal_first_hop)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:423 (CoreferenceProcessor._reduced_selected_quantity)`

### `indexed_noun`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L66-L95`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L66-L95) (30 LOC)

```python
def indexed_noun(step: PathStep, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> list[VerbalizationFragment]
```

**Explanation:** Builds the `[IndexOrdinal, CollectionElementNoun]` fragment pair for an indexed collection hop (e.g., `'first task'` from `tasks[0]`), singularizing the attribute name because a single element is addressed. When `step` does not index a plain attribute (such as indexing a call result), returns `[IndexOrdinal(index=step.index)]` alone.

**Contract (Docstring):** *"first task"* body of *"the first task of a Worker"*, without its article or owner. A hop that
indexes no attribute (a call result) is the ordinal alone (*"the first of …"*).

The collection noun singularizes (*"tasks"* → *"task"*) because a single element is named, and
the ordinal precedes it as a modifier.

>>> from krrood.entity_query_language.verbalization.fragments.base import PhraseFragment
>>> from krrood.entity_query_language.verbalization.fragments.source_reference import SourceReference
>>> from krrood.entity_query_language.verbalization.rendering.realization import realize_subtree
>>> step = PathStep(name="tasks", index=0, source_reference=SourceReference.for_attribute(owner=Worker, attribute_name="tasks"))
>>> realize_subtree(PhraseFragment(parts=indexed_noun(step)))
'first task'

**Parameters:**
- `step`: `PathStep`
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `list[VerbalizationFragment]` — the ordinal followed by the singularized collection noun for an indexed hop — the

**Implementation Details:**
- Key calls: `CollectionElementNoun`, `attribute_fragment`, `IndexOrdinal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:114 (_ordinal_genitive_step)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:346 (_pronominal_first_hop)`

### `_ordinal_genitive_step`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L98-L118`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L98-L118) (21 LOC)

```python
def _ordinal_genitive_step(step: PathStep, owner_fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** (*"the first task of a Worker"*).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> from krrood.entity_query_language.verbalization.fragments.source_reference import SourceReference
>>> from krrood.entity_query_language.verbalization.rendering.realization import realize_subtree
>>> step = PathStep(name="tasks", index=0, source_reference=SourceReference.for_attribute(owner=Worker, attribute_name="tasks"))
>>> realize_subtree(_ordinal_genitive_step(step, WordFragment(text="Worker")))
'the first task of Worker'

**Parameters:**
- `step`: `PathStep`
- `owner_fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — *"the <ordinal> <noun> of <owner>"* — an indexed collection hop naming one element

**Implementation Details:**
- Key calls: `PhraseFragment`, `Articles.THE.as_fragment`, `indexed_noun`, `Prepositions.OF.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:285 (_extend_hop)`

### `_genitive_article`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L121-L130`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L121-L130) (10 LOC)

```python
def _genitive_article(step: PathStep) -> VerbalizationFragment | None
```

**Explanation:** money"*, never *"the amount of the money"*), else the definite *"the"*.

A genitive hop is a fresh, non-anaphoric description of an attribute, so a mass-noun hop reads
in its bare generic form; only countable hops take *"the"*.

**Parameters:**
- `step`: `PathStep`

**Returns:** `VerbalizationFragment | None` — the article introducing a genitive hop — none for a mass noun (*"the amount of

**Implementation Details:**
- Key calls: `Articles.THE.as_fragment`, `NounCountability().is_uncountable`, `NounCountability`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:147 (_genitive_step)`

### `_genitive_step`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L133-L155`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L133-L155) (23 LOC)

```python
def _genitive_step(step: PathStep, owner_fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** hop drops the article (*"… of money of …"*).

This is the genitive case specifically: it lays down *the … of …* around the owner, so the
*battery* hop on *Robot* reads *the battery of Robot* (a relational hop would instead route
through `_relative_clause`).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> flatten_fragment_to_plain_text(_genitive_step(PathStep(name="battery"), WordFragment(text="Robot")))
'the battery of Robot'

**Parameters:**
- `step`: `PathStep`
- `owner_fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — *"the <attribute> of <owner>"* — one plain (noun) hop wrapping its owner; a mass-noun

**Implementation Details:**
- Key calls: `PhraseFragment`, `attribute_fragment`, `Prepositions.OF.as_fragment`, `_genitive_article`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:286 (_extend_hop)`

### `_relative_clause`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L158-L205`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L158-L205) (48 LOC)

```python
def _relative_clause(step: PathStep, owner_fragment: VerbalizationFragment, owner_number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Builds a referring definite `NounPhrase(relative_clause=True)` wrapping a relational `PathStep` around its `owner_fragment`. Emits active voice (`'the Person who owns a Book'`) when `step.relation.is_agentive` is `True`, or pied-piped passive voice (`'the Robot to which a Mission is assigned'`) agreeing with `owner_number` otherwise, attaching `referent_id=relation.referent_id` so repeat mentions reduce to `'the <Type>'`.

**Contract (Docstring):** reads in the active voice — *"the Person who owns a Book"* — with the related type as the verb's
subject; every other relation reads as the passive *"the <Type> <preposition> which <owner> is
<participle>"* (the preposition pied-piped before *which*: *"the Robot to which a Mission is
assigned"*), the copula agreeing with the owner's *owner_number* (*"it is"* / *"they are"*).

The clause is a *referring* noun phrase headed by the related type, so a repeat mention of the
same navigation reduces to a bare *"the <Type>"* during coreference (the relative clause is a
first-mention modifier).

>>> verbalize_expression(variable(Mission, []).assigned_to)
'the Robot to which a Mission is assigned'

**Parameters:**
- `step`: `PathStep`
- `owner_fragment`: `VerbalizationFragment`
- `owner_number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `VerbalizationFragment` — one relational hop wrapping its owner as a relative clause. An agentive relation

**Implementation Details:**
- Key calls: `NounPhrase`, `RoleFragment.for_type`, `Keywords.WHO.as_fragment`, `RoleFragment.for_attribute`, `WordFragment`, `Keywords.WHICH.as_fragment`, `Copulas.for_number`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:283 (_extend_hop)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:344 (_pronominal_first_hop)`

### `subject_relative_relation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L208-L242`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L208-L242) (35 LOC)

```python
def subject_relative_relation(owner_class: type, attribute_name: str, relation: RelationVerb, object_fragment: VerbalizationFragment, number: GrammaticalNumber=GrammaticalNumber.SINGULAR) -> VerbalizationFragment
```

**Explanation:** Builds a passive subject-relative modifier `'that is/are <participle> <preposition> <object_fragment>'` (e.g., `'that is assigned to a Mission'`) agreeing with `number`. Mirrors `_relative_clause` by keeping the modified noun as grammatical subject/patient while placing `object_fragment` in object position.

**Contract (Docstring):** subject noun this modifies stays the clause subject and *object_fragment* the object (*"a Robot
that is assigned to a Mission"*).

Always passive: a relational attribute is a past participle, so its owning subject is the verb's
*patient* (*"a Book that is owned by a Person"*), never the agent — an active reading would reverse
the meaning. This is the mirror of `_relative_clause`, which instead heads on the related
type. The copula agrees with *number* (*"that are assigned to …"* for a plural subject).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> from krrood.entity_query_language.verbalization.relational_attributes import relational_verb
>>> verb = relational_verb("assigned_to")
>>> flatten_fragment_to_plain_text(subject_relative_relation(object, "assigned_to", verb, WordFragment(text="a Mission")))
'that is assigned to a Mission'

**Parameters:**
- `owner_class`: `type`
- `attribute_name`: `str`
- `relation`: `RelationVerb`
- `object_fragment`: `VerbalizationFragment`
- `number`: `GrammaticalNumber` = `GrammaticalNumber.SINGULAR`

**Returns:** `VerbalizationFragment` — a *subject*-relative clause *"that is <participle> <preposition> <object>"* — the

**Implementation Details:**
- Key calls: `PhraseFragment`, `Keywords.THAT.as_fragment`, `Copulas.for_number`, `RoleFragment.for_attribute`, `WordFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/conditions/placement.py:450 (RelationalBindingForm.render)`

### `coordinated_genitive`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L245-L265`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L245-L265) (21 LOC)

```python
def coordinated_genitive(attribute_fragments: list[VerbalizationFragment], owner_fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** coordinated under it (right-node raising: *"the department and salary of an Employee"*) rather
than repeated owner by owner (*"the department of an Employee and its salary"*).

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> attributes = [attribute_fragment(PathStep(name="department")), attribute_fragment(PathStep(name="salary"))]
>>> flatten_fragment_to_plain_text(coordinated_genitive(attributes, WordFragment(text="Employee")))
'the department and salary of Employee'

**Parameters:**
- `attribute_fragments`: `list[VerbalizationFragment]`
- `owner_fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — *"the <a, b, and c> of <owner>"* — several attributes sharing one genitive owner,

**Implementation Details:**
- Key calls: `PhraseFragment`, `Articles.THE.as_fragment`, `oxford_comma`, `Conjunctions.AND.as_fragment`, `Prepositions.OF.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/query/selection.py:179 (SelectionAssembler._folded)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:334 (CoreferenceProcessor._owned_attributes)`

### `_extend_hop`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L268-L286`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L268-L286) (19 LOC)

```python
def _extend_hop(step: PathStep, owner_fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** else the genitive. The shared hop builder both path readouts extend their owner with.

Its contribution is the per-hop choice: *battery* is a plain noun hop, so it dispatches to
`_genitive_step` and the result is *the battery of Robot*; a relational hop (e.g.
*assigned_to*) would instead become a *"… to which … is assigned"* relative clause.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text, WordFragment
>>> flatten_fragment_to_plain_text(_extend_hop(PathStep(name="battery"), WordFragment(text="Robot")))
'the battery of Robot'

**Parameters:**
- `step`: `PathStep`
- `owner_fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — *owner_fragment* wrapped by one more hop — the relative clause for a relational hop,

**Implementation Details:**
- Key calls: `_genitive_step`, `_ordinal_genitive_step`, `_relative_clause`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:304 (possessive_path)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:385 (pronominal_path)`

### `possessive_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L289-L305`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L289-L305) (17 LOC)

```python
def possessive_path(parts: list[PathStep], root_fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** hop as the genitive *"the <attribute> of <owner>"*, a relational hop as the relative clause
*"the <Type> <prep> which <owner> is <participle>"*. With only plain hops this is the familiar
*"the <outer> of the <inner> of <root>"*.

>>> verbalize_expression(variable(Robot, []).battery)
'the battery of a Robot'
>>> verbalize_expression(variable(BankTransaction, []).amount_details.amount)
'the amount of the amount_details of a BankTransaction'

**Parameters:**
- `parts`: `list[PathStep]`
- `root_fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment` — the navigation read out from the root, hop by hop (parts innermost-first) — a plain

**Implementation Details:**
- Key calls: `_extend_hop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/chain/assembler.py:93 (ChainAssembler.possessive)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:148 (InstantiatedAssembler._field_reference)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:392 (CoreferenceProcessor._possessive_chain)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/vocabulary/parts_of_speech.py:495 (FunctionVerbalizationTemplates.possessive)`
- Test references: `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:63 (<module>)`, `test/krrood_test/test_eql/test_verbalization/dataset/clause_building.py:67 (<module>)`

### `chain_head_number`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L308-L330`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L308-L330) (23 LOC)

```python
def chain_head_number(parts: list[PathStep], subject_number: GrammaticalNumber) -> GrammaticalNumber
```

**Explanation:** pronominalised — *subject_number* only when a single scalar hop distributes over the subject
(*"their batteries"*), else singular: a deeper or relational chain heads on an inner genitive
that does not distribute (*"the priority of their missions"*).

This is the head-agreement counterpart of `pronominal_path` (which distributes the
*innermost* hop): a finite verb agrees with the head, so its copula reads *"are"* exactly when
this returns plural.

>>> from krrood.entity_query_language.verbalization.fragments.features import GrammaticalNumber
>>> chain_head_number([PathStep(name="battery", is_scalar_value=True)], GrammaticalNumber.PLURAL)
<GrammaticalNumber.PLURAL: 'plural'>
>>> chain_head_number(
...     [PathStep(name="assigned_to"), PathStep(name="battery", is_scalar_value=True)], GrammaticalNumber.PLURAL
... )
<GrammaticalNumber.SINGULAR: 'singular'>

**Parameters:**
- `parts`: `list[PathStep]`
- `subject_number`: `GrammaticalNumber`

**Returns:** `GrammaticalNumber` — The grammatical number the chain's head noun is realised with once its root is

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:253 (CoreferenceProcessor._clause_subject_number)`

### `_pronominal_first_hop`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L333-L349`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L333-L349) (17 LOC)

```python
def _pronominal_first_hop(first: PathStep, possessive_pronoun: VerbalizationFragment, nominative_pronoun: VerbalizationFragment, subject_number: GrammaticalNumber, attribute_number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** clause *"the <Type> <prep> which it is <participle>"* for a relation, *"its first task"* for an
indexed collection, else the plain possessive *"its <attribute>"*.

**Parameters:**
- `first`: `PathStep`
- `possessive_pronoun`: `VerbalizationFragment`
- `nominative_pronoun`: `VerbalizationFragment`
- `subject_number`: `GrammaticalNumber`
- `attribute_number`: `GrammaticalNumber`

**Returns:** `VerbalizationFragment` — the innermost hop rendered against the elided (pronominalised) root — the relative

**Implementation Details:**
- Key calls: `PhraseFragment`, `attribute_fragment`, `indexed_noun`, `_relative_clause`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:381 (pronominal_path)`

### `pronominal_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py:L352-L386`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/microplanning/possessive.py#L352-L386) (35 LOC)

```python
def pronominal_path(parts: list[PathStep], subject_number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** Verbalizes a navigation chain `parts` whose root has been pronominalized to the active discourse subject of `subject_number` (`'its'`/`'it'` for singular, `'their'`/`'they'` for plural). Returns the bare possessive pronoun when `parts` is empty; otherwise renders the innermost hop via `_pronominal_first_hop` (distributing scalar attributes into plural for plural subjects while keeping non-scalar owners singular) and wraps outer hops with `_extend_hop`.

**Contract (Docstring):** *"the attribute of its foo"* for plain hops, and the relative clause *"the <Type> <prep> which
it is <participle>"* for a relational hop (the innermost hop, adjacent to the elided root, takes
the pronoun: the possessive *its/their* for a genitive, the nominative *it/they* as the verb's
subject for a relation). Reuses the same hop builders as `possessive_path`.

>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> from krrood.entity_query_language.verbalization.fragments.features import GrammaticalNumber
>>> flatten_fragment_to_plain_text(pronominal_path([], GrammaticalNumber.SINGULAR))
'its'

**Parameters:**
- `parts`: `list[PathStep]` — The chain hops, innermost-first.
- `subject_number`: `GrammaticalNumber` — The discourse subject's number (its/it singular, their/they plural).

**Returns:** `VerbalizationFragment` — the navigation read out with the (elided) root pronominalised — *"its attribute"* /

**Implementation Details:**
- Key calls: `_extend_hop`, `_pronominal_first_hop`, `Pronouns.nominative(number=subject_number).as_fragment`, `Pronouns.nominative`, `Pronouns.possessive(number=subject_number).as_fragment`, `Pronouns.possessive`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:388 (CoreferenceProcessor._possessive_chain)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:504 (CoreferenceProcessor._relational_possessive)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:794 (test_pronominal_relative_clause_agrees_with_subject_number)`, `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:798 (test_pronominal_relative_clause_agrees_with_subject_number)`
