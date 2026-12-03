[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../../README.md)

# Module `krrood.entity_query_language.verbalization.rendering.coreference_processor`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py) (702 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CoreferenceProcessor(RealizationPass)` (702 LOC), the first realization pass resolving first vs repeat mentions (`'a Robot'` -> `'the Robot'`), same-noun disambiguation (`'another Robot'`, `'the second Robot'`), discourse-subject pronominalization (`'its'`/`'their'`, `'it'`/`'they'`), centering-theory local topic tracking (`_center`), selected-quantity reduction, and synchronized subject-verb agreement.

## Contents

- **Classes:** [`SubjectFrame`](#class-subjectframe) (0 methods), [`CoreferenceProcessor`](#class-coreferenceprocessor) (22 methods)

## Classes

### Class `SubjectFrame`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L46-L61`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L46-L61) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

One entry of the coreference pass's subject stack — the current pronoun-
eligible subject.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subject_id` | `uuid.UUID \| None` | *(required)* | The subject's referent id, or `None` for a scope with no single subject (e.g. `SetOf`). |
| `number` | `GrammaticalNumber` | `GrammaticalNumber.SINGULAR` | The subject's grammatical number — selects *"its"* (singular) vs.  *"their"* (plural). Filled from the subject's own noun phrase when the pass walks it (rules supply no number). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CoreferenceProcessor`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L65-L702`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L65-L702) | **Bases:** `RealizationPass` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 12 test

Resolve every referring noun phrase in document order (first / repeat / pronoun) — the one
place the discourse (coreference) decision is made.

A referring expression is named differently each time it appears: an indefinite first mention
(*"a Robot"*), a definite subsequent mention (*"the Robot"*), or a pronoun (*"its …"*) when it
is the current discourse subject. Rules emit the first-mention form; this pass walks the
finished tree in document order, tracking which referents have been introduced and which is
the current subject, and downgrades every repeat mention to a definite reference (dropping the
first-mention modifiers, keeping the head label) or a pronoun.

The discourse subject is **not** marked by the rules: each fragment carries the EQL node it was
built from (its `source`), and this pass asks the `DiscourseView` who the focus of a
query-sourced fragment is. So a scope opens wherever a query node's fragment appears, and the
rules emit only structure + identity.

Stateful per pass: the walk threads `_seen` and `_subject_stack`.

Reference: :cite:t:`reiter2000building` — referring-expression generation as a microplanning subtask;
:cite:t:`gatt2009simplenlg` — ordered realisation stages.

Both chains rooted at the Employee subject are downgraded to the pronoun *its*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).where(employee.salary > employee.starting_salary)))
'Find an Employee such that its salary is greater than its starting_salary'

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `discourse` | `DiscourseView` | `EMPTY_DISCOURSE` | The focus-per-scope view, consulted to open a scope at a query-sourced fragment. |
| `distinguisher_index` | `DistinguisherIndex` | `field(default_factory=DistinguisherIndex)` | Same-noun-group disambiguation (*"another Robot"*, *"a second Robot"*), assigned lazily as this pass first encounters each referent, in discourse order — the pre-scan only knows which referents share a noun and how many there are, not which will be said first. |
| `previously_introduced_referents` | `Iterable[uuid.UUID]` | `()` | Referents introduced by *prior* builds sharing the same context, so the same expression verbalized twice against one context reads *"a Robot"* then *"the Robot"* — treated as already-mentioned before the walk begins. |
| `_seen` | `set[uuid.UUID]` | `field(init=False, default_factory=set)` | Referent ids already mentioned at the current point of the walk. |
| `_subject_stack` | `list[SubjectFrame]` | `field(init=False, default_factory=list)` | Stack of `SubjectFrame` entries — the number selects *"its"*/*"their"*. |
| `_center` | `uuid.UUID \| None` | `field(init=False, default=None)` | The local centre — the grammatical subject of the immediately preceding clause (see `_chain_topic`).  The next chain's attribute on that referent pronominalises to *"its …"*; a clause about something else (or one headed by an attribute) clears it, so *"its"* binds only to the referent that was the subject just before (centering theory, Grosz/Joshi/Weinstein 1995). |

#### `CoreferenceProcessor.process`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L137-L160`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L137-L160) (24 LOC)

```python
def process(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Entry point for the coreference resolution pass over a `VerbalizationFragment` tree. Seeds `self._seen` with `self.previously_introduced_referents` (supporting cross-sentence coreference across shared `MicroplanningServices`), resets `self._subject_stack` and centering `self._center`, and traverses the tree via `self._walk`.

**Contract (Docstring):** Verbalizing one expression twice against a shared context reads *"a Robot"* then *"the
Robot"* — the second build's referents were seeded from the first:

>>> from krrood.entity_query_language.verbalization.context import MicroplanningServices
>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> robot = variable(Robot, [])
>>> query = a(entity(robot))
>>> shared = MicroplanningServices.from_expression(expression=robot)
>>> flatten_fragment_to_plain_text(EQLVerbalizer().build(expression=query, services=shared))
'Find a Robot'
>>> flatten_fragment_to_plain_text(EQLVerbalizer().build(expression=query, services=shared))
'Find the Robot'

**Parameters:**
- `fragment`: `VerbalizationFragment` — Root of the fragment tree.

**Returns:** `VerbalizationFragment` — A new tree with referring noun phrases resolved (first / repeat / pronoun), seeded with the referents from prior builds (`previously_introduced_referents`).

**Implementation Details:**
- Mutates state: `self._center`, `self._seen`, `self._subject_stack`
- Key calls: `self._walk`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Overrides: `krrood.entity_query_language.verbalization.rendering.passes.RealizationPass.process`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/realization.py:84 (realize_tree)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1280 (Mesh.from_3d_points)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:66 (_text)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:77 (test_non_referring_noun_phrase_is_preserved)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:86 (test_query_sourced_fragment_is_processed_transparently)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:95 (test_recurses_into_noun_phrase_modifiers)`, `test/krrood_test/test_eql/test_verbalization/test_coreference_phase.py:107 (_realise)` (+4 more)

#### `CoreferenceProcessor._walk`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L162-L184`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L162-L184) (23 LOC)

```python
def _walk(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Document-order rebuild, threading the accumulating discourse state.

A fragment built from a query node opens a discourse scope whose focus the
`DiscourseView` supplies (`None` suppresses pronominalisation, e.g. a set-of).

Here it is `_walk` that opens the Mission's scope, so the *it* in *the Robot to which
it is assigned* resolves to the in-scope Mission subject (with no scope open, that *it* would
instead re-name the whole *a Mission*):

>>> mission = variable(Mission, [])
>>> verbalize_expression(a(entity(mission).where(mission.assigned_to.battery > 50)))
'Find a Mission such that the battery of the Robot to which it is assigned is greater than 50'

**Parameters:**
- `fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `self._dispatch`, `self.discourse.is_scope`, `self._subject_stack.append`, `SubjectFrame`, `self.discourse.focus_of`, `self._subject_stack.pop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (17 sites) (cross-pkg: 0, intra-pkg: 17, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:160 (CoreferenceProcessor.process)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:210 (CoreferenceProcessor._dispatch)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:236 (CoreferenceProcessor._predicate_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:278 (CoreferenceProcessor._subject_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:283 (CoreferenceProcessor._subject_clause)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:332 (CoreferenceProcessor._owned_attributes)` (+11 more)

#### `CoreferenceProcessor._dispatch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L186-L212`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L186-L212) (27 LOC)

```python
def _dispatch(self, *, fragment: VerbalizationFragment) -> VerbalizationFragment
```

**Explanation:** Structural pattern-matching router inside `CoreferenceProcessor` dispatching `NounPhrase`, `PossessiveChain`, `OwnedAttributes`, `Clause`, and `PossessiveChain`-led `PhraseFragment` nodes to specialized resolution methods, while rebuilding any other container fragment through `map_structural_children(..., self._walk)`.

**Contract (Docstring):** Resolve *fragment* by kind (the scope, if any, is already on the stack).

Its contribution is the routing: each possessive chain (*its salary*, *its starting_salary*)
is sent to `_possessive_chain`; a plain structural node would instead be rebuilt around
its recursed children.

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).where(employee.salary > employee.starting_salary)))
'Find an Employee such that its salary is greater than its starting_salary'

**Parameters:**
- `fragment`: `VerbalizationFragment`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `self._noun_phrase`, `self._possessive_chain`, `self._owned_attributes`, `self._subject_clause`, `self._predicate_clause`, `map_structural_children`, `self._walk`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:181 (CoreferenceProcessor._walk)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:184 (CoreferenceProcessor._walk)`

#### `CoreferenceProcessor._predicate_clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L214-L240`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L214-L240) (27 LOC)

```python
def _predicate_clause(self, *, clause: PhraseFragment) -> VerbalizationFragment
```

**Explanation:** Resolves a `PhraseFragment` clause headed by a `PossessiveChain` subject (such as a comparator or `'between'` range) while keeping copula agreement synchronized with pronominalization. Computes `subject_number` via `_clause_subject_number`, recursively walks children, and calls `self._with_agreed_copula` whenever pronominalizing over a plural population yields `GrammaticalNumber.PLURAL` (`'their batteries are ...'`).

**Contract (Docstring):** A clause led by its subject chain (*"<subject> <copula> <value>"* — a comparator
predicate or a *"… is between …"* range) whose finite copula agrees with that subject.

The build tags the copula singular; coreference is what may realise the subject as a plural
population (*"their batteries"*), distributing a scalar attribute over the quantified
variable. Since that population reading is decided here — with the pronominalisation — the
copula's agreement is decided here too, in one place, rather than pre-baked into the
quantifier rule (which cannot know whether the body's grammatical subject is the variable).
A singular subject leaves the copula untouched, so every plain predicate is unaffected.

Both surfaces agree off the same plural subject (*"are"* / *"are between"*):

>>> robot = variable(Robot, [])
>>> verbalize_expression(for_all(robot, robot.battery > 0))
'for all Robots, their batteries are greater than 0'
>>> robot = variable(Robot, [])
>>> verbalize_expression(for_all(robot, and_(robot.battery > 10, robot.battery < 90)))
'for all Robots, their batteries are between 10 and 90'

**Parameters:**
- `clause`: `PhraseFragment`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `self._with_agreed_copula`, `map_structural_children`, `self._walk`, `self._clause_subject_number`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:207 (CoreferenceProcessor._dispatch)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:274 (CoreferenceProcessor._subject_clause)`

#### `CoreferenceProcessor._clause_subject_number`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L242-L253`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L242-L253) (12 LOC)

```python
def _clause_subject_number(self, *, subject: VerbalizationFragment) -> GrammaticalNumber
```

**Explanation:** a pronominalised chain distributes a scalar leaf over a plural population (*"their
batteries"*); singular for every other subject (a deeper chain, a non-pronominalised one, or
a plain noun phrase the build already agreed).

**Parameters:**
- `subject`: `VerbalizationFragment`

**Returns:** `GrammaticalNumber` — The grammatical number the clause's subject is realised with — plural only when

**Implementation Details:**
- Key calls: `chain_head_number`, `isinstance`, `self._pronominalises`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:234 (CoreferenceProcessor._predicate_clause)`

#### `CoreferenceProcessor._subject_clause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L255-L286`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L255-L286) (32 LOC)

```python
def _subject_clause(self, *, clause: Clause) -> VerbalizationFragment
```

**Explanation:** Resolves a typed part-of-speech `Clause` during coreference. Delegates `PossessiveChain`-headed clauses to `_predicate_clause`; otherwise checks `_subject_pronoun_number(clause.parts[0])`—if the subject matches the current discourse subject, replaces it with the nominative pronoun (`'it'`/`'they'`) and applies `apply_subject_verb_agreement` across all remaining clause constituents.

**Contract (Docstring):** A part-of-speech predicate clause (*"<subject> <verb/copula> …"* built by
`krrood.entity_query_language.verbalization.vocabulary.parts_of_speech.clause`).

When the leading constituent is the current discourse subject, it pronominalises to the
nominative *"it"* / *"they"* and the finite verb or copula agrees with that subject's number
(*"is"* → *"are"*, *"works"* → *"work"*); otherwise the clause is rebuilt unchanged, so a
plain predicate and a top-level mention are untouched. A clause whose subject is a navigation
chain defers to `_predicate_clause` (the *"its/their …"* path).

The body's subject is the quantified population, so it reads *"they"* and the copula agrees:

>>> location = variable(Location, [])
>>> robot = variable(Robot, [])
>>> verbalize_expression(for_all(location, IsReachable(location=location, body=robot)))
'for all Locations, they are reachable for a Robot'

**Parameters:**
- `clause`: `Clause`

**Returns:** `VerbalizationFragment`

**Implementation Details:**
- Key calls: `replace`, `apply_subject_verb_agreement`, `self._walk`, `Pronouns.nominative(number=number).as_fragment`, `Pronouns.nominative`, `map_structural_children`, `self._subject_pronoun_number`, `isinstance`, `self._predicate_clause`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:205 (CoreferenceProcessor._dispatch)`

#### `CoreferenceProcessor._subject_pronoun_number`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L288-L303`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L288-L303) (16 LOC)

```python
def _subject_pronoun_number(self, *, subject: VerbalizationFragment) -> GrammaticalNumber | None
```

**Explanation:** number when *subject* is the current, already-introduced discourse subject, else `None`
(leaving the subject as its first/repeat noun-phrase mention).

**Parameters:**
- `subject`: `VerbalizationFragment`

**Returns:** `GrammaticalNumber | None` — The number to pronominalise the clause subject with — the in-scope subject's

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:275 (CoreferenceProcessor._subject_clause)`

#### `CoreferenceProcessor._with_agreed_copula`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L306-L316`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L306-L316) (11 LOC)

```python
@staticmethod
def _with_agreed_copula(*, clause: PhraseFragment, number: GrammaticalNumber) -> VerbalizationFragment
```

**Explanation:** morphology pass realises it). Only the operator slot's leading copula inflects — the subject
and value (and any copula nested in a relative clause on either) are left untouched.

**Parameters:**
- `clause`: `PhraseFragment`
- `number`: `GrammaticalNumber`

**Returns:** `VerbalizationFragment` — *clause* with its finite copula tagged *number* (*"is"* → *"are"* once the

**Implementation Details:**
- Key calls: `replace`, `apply_subject_verb_agreement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:239 (CoreferenceProcessor._predicate_clause)`

#### `CoreferenceProcessor._owned_attributes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L318-L337`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L318-L337) (20 LOC)

```python
def _owned_attributes(self, *, owned: OwnedAttributes) -> VerbalizationFragment
```

**Explanation:** the current subject, else the genitive *"the <attrs> of <owner>"* — the same pronominalise vs.
spell-out choice `_possessive_chain` makes for a navigation chain, but for a coordinated
attribute list whose owner has no further hops (e.g. a *"predict"* point on the selection).

>>> verbalize_expression(a(Robot)(name="R2", battery=...))
"Generate a Robot and predict its battery value given that its name is 'R2'"

**Parameters:**
- `owned`: `OwnedAttributes`

**Returns:** `VerbalizationFragment` — the owner's attributes as the possessive *"its/their <attrs>"* when the owner is

**Implementation Details:**
- Key calls: `coordinated_genitive`, `self._walk`, `self._owner_is_subject`, `Pronouns.possessive(number=self._subject_stack[-1].number).as_fragment`, `Pronouns.possessive`, `PhraseFragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:203 (CoreferenceProcessor._dispatch)`

#### `CoreferenceProcessor._owner_is_subject`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L339-L348`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L339-L348) (10 LOC)

```python
def _owner_is_subject(self, *, owned: OwnedAttributes) -> bool
```

**Explanation:** selecting the possessive *"its <attrs>"* over the genitive (the `OwnedAttributes`
analogue of `_pronominalises`).

**Parameters:**
- `owned`: `OwnedAttributes`

**Returns:** `bool` — whether *owned*'s owner is the current, already-introduced subject — the gate

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:327 (CoreferenceProcessor._owned_attributes)`

#### `CoreferenceProcessor._possessive_chain`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L350-L397`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L350-L397) (48 LOC)

```python
def _possessive_chain(self, *, possessive_chain: PossessiveChain) -> VerbalizationFragment
```

**Explanation:** Lowers a `PossessiveChain` into its context-sensitive English form and updates the local centering topic `self._center`. Checks in priority order: (1) repeat-mention reduction of a selected aggregation quantity (`_reduced_selected_quantity`), (2) local-center continuation via `_relational_possessive` (which preserves `_center` for consecutive `'its ...'` clauses), (3) subject pronominalization via `pronominal_path`, or (4) full `possessive_path`, walking the built result and advancing `self._center` to `_chain_topic`.

**Contract (Docstring):** pronoun agreeing with the subject's number — *"their"* for a plural population), else as
the possessive *"the … of <root>"* (resolving the root noun phrase for first/subsequent
mention).

The built chain is walked, not returned raw: a relational hop emits a referring noun phrase
(*"the Robot to which it is assigned"*), so the walk resolves its first/repeat mention — a
second mention of the same navigation reduces to a bare *"the Robot"*.

After resolving, the centre advances to this clause's subject — unless the clause was itself
an *"its …"* continuation of the current centre, which *keeps* it (a centering CONTINUE), so
a run of attributes on one referent stays uniformly pronominal (*"its battery … its
power"*) rather than mixing *"its battery … the power of the Robot"*.

Its contribution here is choosing the chain's form: it renders this one through the relational
hop as *the Robot to which it is assigned* (not a pronoun — the Robot is not the subject) and
advances the centre to that Robot:

>>> mission = variable(Mission, [])
>>> verbalize_expression(a(entity(mission).where(mission.assigned_to.battery > 50)))
'Find a Mission such that the battery of the Robot to which it is assigned is greater than 50'

**Parameters:**
- `possessive_chain`: `PossessiveChain`

**Returns:** `VerbalizationFragment` — The chain as *"its/their …"* when its root is the current subject (the

**Implementation Details:**
- Mutates state: `self._center`
- Key calls: `self._chain_topic`, `self._relational_possessive`, `self._walk`, `self._pronominalises`, `pronominal_path`, `possessive_path`, `self._reduced_selected_quantity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:201 (CoreferenceProcessor._dispatch)`

#### `CoreferenceProcessor._reduced_selected_quantity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L399-L425`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L399-L425) (27 LOC)

```python
def _reduced_selected_quantity(self, *, possessive_chain: PossessiveChain) -> VerbalizationFragment | None
```

**Explanation:** Shortens subsequent mentions of an aggregation's measured attribute (e.g., filtering the same attribute being maximized) to a bare definite `NounPhrase` (`'the battery'`) instead of repeating the full navigation path. Consults `self.discourse.is_selected_quantity(node_id)`, records `node_id` on its first occurrence (returning `None` so it spells out in full), and emits the bare definite terminal attribute on later occurrences.

**Contract (Docstring):** A query's selected / measured quantity (an aggregation's measured attribute) spells out
in full where it is first named — *"the average of the battery of the Robot to which a
Mission is assigned"* — and a later mention of that same quantity (a WHERE on the very
attribute being aggregated) reduces to a bare *"the battery"* rather than repeating it.

The measured `battery` spells out in full where the aggregation names it, and the WHERE on
that same attribute reduces to a bare *"the battery"*:

>>> mission = variable(Mission, [])
>>> verbalize_expression(an(entity(max(mission.assigned_to.battery)).where(mission.assigned_to.battery > 5)))
'Find the maximum of the battery of the Robot to which a Mission is assigned such that the battery is greater than 5'

**Parameters:**
- `possessive_chain`: `PossessiveChain`

**Returns:** `VerbalizationFragment | None` — The bare definite attribute on a repeat of the selected quantity, or `None` when the chain is not a selected quantity (or is its first mention, recorded here).

**Implementation Details:**
- Key calls: `NounPhrase`, `attribute_fragment`, `self._seen.add`, `self.discourse.is_selected_quantity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:375 (CoreferenceProcessor._possessive_chain)`

#### `CoreferenceProcessor._outermost_relation`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L428-L447`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L428-L447) (20 LOC)

```python
@staticmethod
def _outermost_relation(*, parts: list[PathStep]) -> tuple[uuid.UUID, list] | None
```

**Explanation:** entity it introduces and the attributes hanging off it — or `None` when the chain has no
relational hop (or it carries no referent id).

It singles out the *assigned_to* hop and the Robot it introduces — the related entity the
pass goes on to centre on (so a later attribute of that Robot can read *its …*). The *it* in
*to which it is assigned* is the Mission subject, pied-piped into the relative clause:

>>> mission = variable(Mission, [])
>>> verbalize_expression(a(entity(mission).where(mission.assigned_to.battery > 50)))
'Find a Mission such that the battery of the Robot to which it is assigned is greater than 50'

**Parameters:**
- `parts`: `list[PathStep]`

**Returns:** `tuple[uuid.UUID, list] | None` — `(referent_id, tail)` for the chain's outermost relational hop — the related

**Implementation Details:**
- Key calls: `reversed`, `range`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:470 (CoreferenceProcessor._chain_topic)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:498 (CoreferenceProcessor._relational_possessive)`

#### `CoreferenceProcessor._chain_topic`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L449-L474`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L449-L474) (26 LOC)

```python
def _chain_topic(self, *, parts: list[PathStep]) -> uuid.UUID | None
```

**Explanation:** Determines which relational referent (if any) serves as the grammatical subject head of a resolved `PossessiveChain` to become the local discourse center `self._center`. Calls `_outermost_relation(parts)` and returns `referent_id` strictly when `tail` is empty (meaning no genitive attribute sits above the relational referent to displace it as head).

**Contract (Docstring):** subject noun phrase — to carry forward as the local centre for *"its …"*.

A relational referent is the subject head only when nothing is predicated of an attribute of
it: a boolean predicative (*"the Robot to which it is assigned is operational"*) or a bare
relational mention. A genitive attribute (*"the **battery** of the Robot …"*) is itself the
subject head and displaces the referent — so a following attribute of that referent is not
*"its power"* (which a reader would bind to the battery) but spells out *"the power of the
Robot"*. This is also why an aggregation's measured quantity (*"the average of the battery
…"*) clears the centre: the battery heads the phrase, not the Robot. `None` when no
relational referent heads the clause.

After *the Robot to which it is assigned is operational* (a boolean predicative, so the Robot
heads the clause), `_chain_topic` carries that Robot forward as the centre — which is
why the next clause's attribute reads *its battery* rather than *the battery of the Robot*:

>>> mission = variable(Mission, [])
>>> verbalize_expression(a(entity(mission).where(and_(mission.assigned_to.operational, mission.assigned_to.battery > 50))))
'Find a Mission such that the Robot to which it is assigned is operational, and its battery is greater than 50'

**Parameters:**
- `parts`: `list[PathStep]`

**Returns:** `uuid.UUID | None` — The referent the clause just said is grammatically *about* — the head of its

**Implementation Details:**
- Key calls: `self._outermost_relation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:396 (CoreferenceProcessor._possessive_chain)`

#### `CoreferenceProcessor._relational_possessive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L476-L504`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L476-L504) (29 LOC)

```python
def _relational_possessive(self, *, possessive_chain: PossessiveChain) -> VerbalizationFragment | None
```

**Explanation:** Pronominalizes the attribute tail of a `PossessiveChain` when its outermost relational referent matches the active local center `self._center` and has a non-empty `tail` (turning `'the battery of the Robot'` into `'its battery'` immediately after a clause centered on that Robot). Delegates to `pronominal_path(tail, SINGULAR)` or returns `None` otherwise.

**Contract (Docstring):** An attribute reached *through* the local centre reads as *"its <attribute>"* rather than
re-naming the referent — after *"the Robot to which it is assigned is operational"* a
following *"the battery of the Robot"* becomes *"its battery"*.

The centre is the *subject* of the clause just said (see `_chain_topic`), so *"its"*
binds where a reader binds it — to that subject — and never to an attribute that merely
happened to be named more recently.

This is the step that produces the second clause's *its battery*: the Robot was made the
centre by the first clause, so its following attribute pronominalises instead of repeating
*the battery of the Robot*:

>>> mission = variable(Mission, [])
>>> verbalize_expression(a(entity(mission).where(and_(mission.assigned_to.operational, mission.assigned_to.battery > 50))))
'Find a Mission such that the Robot to which it is assigned is operational, and its battery is greater than 50'

**Parameters:**
- `possessive_chain`: `PossessiveChain`

**Returns:** `VerbalizationFragment | None` — The pronominalised tail, or `None` when the chain's relational referent is not the current centre (leaving the subject / possessive forms to apply).

**Implementation Details:**
- Key calls: `pronominal_path`, `self._outermost_relation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:381 (CoreferenceProcessor._possessive_chain)`

#### `CoreferenceProcessor._pronominalises`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L506-L527`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L506-L527) (22 LOC)

```python
def _pronominalises(self, *, possessive_chain: PossessiveChain) -> bool
```

**Explanation:** It is the gate that decides pronominalisation: returning `True` for each chain rooted at the
Employee subject is what renders *its salary* / *its starting_salary* instead of *the salary
of the Employee*.

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).where(employee.salary > employee.starting_salary)))
'Find an Employee such that its salary is greater than its starting_salary'

**Parameters:**
- `possessive_chain`: `PossessiveChain` — The navigation chain to test.

**Returns:** `bool` — `True` when the chain root is the current, already-introduced subject.

**Implementation Details:**
- Key calls: `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:249 (CoreferenceProcessor._clause_subject_number)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:385 (CoreferenceProcessor._possessive_chain)`

#### `CoreferenceProcessor._noun_phrase`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L529-L548`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L529-L548) (20 LOC)

```python
def _noun_phrase(self, *, noun_phrase: NounPhrase) -> VerbalizationFragment
```

**Explanation:** Every mention (singular or plural) marks its referent introduced.  A repeat **singular**
mention is reduced to its head — dropping the first-mention modifiers and keeping the head
label (*"a Robot, where …"* → *"the Robot"*, *"another Robot, to which …,"* → *"the other
Robot"*).  A plural mention (*"Robots"*) only introduces the referent (it never carries an
article).  A referent whose noun is shared with another is first distinguished
(`_distinguished`) — *"another Robot"* / *"a second Robot"*.

**Parameters:**
- `noun_phrase`: `NounPhrase`

**Returns:** `VerbalizationFragment` — The resolved referring noun phrase (first / repeat), or the non-referring noun phrase rebuilt around its recursed children.

**Implementation Details:**
- Key calls: `self._rebuilt`, `self._reduced`, `self._seen.add`, `self._record_subject_number`, `self._distinguished`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:199 (CoreferenceProcessor._dispatch)`

#### `CoreferenceProcessor._distinguished`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L550-L599`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L550-L599) (50 LOC)

```python
def _distinguished(self, *, noun_phrase: NounPhrase) -> NounPhrase
```

**Explanation:** Stamps same-noun disambiguation features (`alternative` for `'another'`/`'the other'`, or `ordinal` for `'a second'`/`'the second'`) onto a `NounPhrase` using `self.distinguisher_index.distinguisher_for(referent_id)`. Preserves original definiteness and wraps any attached `relative_clause` modifiers in non-restrictive commas via `_comma_framed` when a distinguisher applies.

**Contract (Docstring):** Stamp the disambiguating feature (`…microplanning.referring.Distinguisher`) on a
referent whose noun is shared with another referent, assigned lazily in the order referents
are first encountered during this walk
(`…microplanning.referring.DistinguisherIndex.distinguisher_for`) — a relational
referent arrives as a definite *"the Robot to which …"* and, if it is the second of a
collision, becomes *"the other Robot to which …"*; a variable arrives indefinite and
becomes *"another Robot"*.

It is the step that tells the two same-noun Robots apart: the second-encountered gets its
pair distinguisher — *"another"* in *"a Robot … another Robot"*:

>>> robot_one, robot_two = variable(Robot, []), variable(Robot, [])
>>> verbalize_expression(a(entity(robot_one).where(robot_one.battery > robot_two.battery)))
'Find a Robot whose battery is greater than the battery of another Robot'

**Parameters:**
- `noun_phrase`: `NounPhrase`

**Returns:** `NounPhrase` — *noun_phrase* unchanged when it is alone in its noun group, else stamped with `alternative` or `ordinal` — its own definiteness is untouched, so the determiner pass realises *"another"*/*"a second"* on an indefinite first mention and *"the other"*/*"the second"* on a definite one. A distinguished head that also carries a relative clause becomes non-restrictive, set off by commas — it is now identified by its distinguisher, not solely by the clause.

**Implementation Details:**
- Key calls: `replace`, `isinstance`, `self._comma_framed`, `self.distinguisher_index.distinguisher_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:542 (CoreferenceProcessor._noun_phrase)`

#### `CoreferenceProcessor._comma_framed`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L602-L610`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L602-L610) (9 LOC)

```python
@staticmethod
def _comma_framed(*, modifiers: list[VerbalizationFragment]) -> list[VerbalizationFragment]
```

**Explanation:** clause reads *"the other Robot, to which its secondary is assigned, is …"*. The comma's
`Spacing.LEFT` lets the orthography pass hug it to the preceding token.

**Parameters:**
- `modifiers`: `list[VerbalizationFragment]`

**Returns:** `list[VerbalizationFragment]` — *modifiers* set off by a leading and trailing comma, so a non-restrictive relative

**Implementation Details:**
- Key calls: `Punctuation.COMMA.as_fragment`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:586 (CoreferenceProcessor._distinguished)`

#### `CoreferenceProcessor._reduced`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L612-L642`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L612-L642) (31 LOC)

```python
def _reduced(self, *, noun_phrase: NounPhrase) -> VerbalizationFragment
```

**Explanation:** Reduces a subsequent mention of an already-introduced `NounPhrase` to a bare `Definiteness.DEFINITE` reference (`'the Robot'`), dropping first-mention modifiers while walking `head` and `additional_heads` and preserving `number`, `referent_id`, `alternative`, and `ordinal` distinguishers so disambiguated referents remain distinguishable.

**Contract (Docstring):** a definite reference (*"the Robot"*), preserving any distinguishing feature already
stamped by `_distinguished` (*"the other Robot"*, *"the second Robot"*) so a
distinguished referent stays told apart on every later mention. A disjunctive head's
`…fragments.base.NounPhrase.additional_heads` carry over too (*"the Circle or the
Square"*).

Verbalizing one expression twice against a shared context reduces the repeat to *"the Robot"*:

>>> from krrood.entity_query_language.verbalization.context import MicroplanningServices
>>> from krrood.entity_query_language.verbalization.verbalizer import EQLVerbalizer
>>> from krrood.entity_query_language.verbalization.fragments.base import flatten_fragment_to_plain_text
>>> robot = variable(Robot, [])
>>> query, shared = a(entity(robot)), MicroplanningServices.from_expression(expression=robot)
>>> _ = EQLVerbalizer().build(expression=query, services=shared)
>>> flatten_fragment_to_plain_text(EQLVerbalizer().build(expression=query, services=shared))
'Find the Robot'

**Parameters:**
- `noun_phrase`: `NounPhrase`

**Returns:** `VerbalizationFragment` — A repeat mention reduced to its head — the first-mention modifiers dropped — as

**Implementation Details:**
- Key calls: `NounPhrase`, `self._walk`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:547 (CoreferenceProcessor._noun_phrase)`

#### `CoreferenceProcessor._record_subject_number`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L644-L658`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L644-L658) (15 LOC)

```python
def _record_subject_number(self, *, noun_phrase: NounPhrase) -> None
```

**Explanation:** If this noun phrase *is* an enclosing scope's subject, record its grammatical number on
that frame — the subject is rendered before the chains that refer to it, so the number
(*"its"*/*"their"*) is known by the time pronominalisation is decided. Rules supply none.

A plural subject records a plural number, so its possessive reads *"their"*:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).ordered_by(variable=employee.salary)))
'Report Employees ordered by their salaries from lowest to highest'

**Parameters:**
- `noun_phrase`: `NounPhrase`

**Returns:** `None`

**Implementation Details:**
- Key calls: `reversed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:543 (CoreferenceProcessor._noun_phrase)`

#### `CoreferenceProcessor._rebuilt`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:L660-L702`](../../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py#L660-L702) (43 LOC)

```python
def _rebuilt(self, *, noun_phrase: NounPhrase) -> NounPhrase
```

**Explanation:** Recursively walks a first-mention `NounPhrase`'s `head`, `additional_heads`, and `modifiers` in document order. Whenever `referent_id` is set and `subject_of_modifiers` is `True`, pushes a `SubjectFrame(subject_id=referent_id, number=number)` onto `self._subject_stack` around walking `modifiers` (guarded by `try...finally` pop) so chains inside restrictive modifiers pronominalize automatically to the head noun.

**Contract (Docstring):** Rebuild *noun_phrase* with its head and modifiers recursed (document order preserved).

A referring noun phrase is the discourse subject *of its own modifiers*: a restrictive
modifier predicates over the head, so a chain rooted at the head pronominalises (*"a Robot
whose battery exceeds its threshold"*). This is inferred from structure — the modifiers
slot — so rules never mark the scope.

Its contribution is pushing the Employee as the subject *of its own modifiers*, so the chains
inside the WHERE pronominalise to *its salary* / *its starting_salary* rather than re-naming
the Employee:

>>> employee = variable(Employee, [])
>>> verbalize_expression(an(entity(employee).where(employee.salary > employee.starting_salary)))
'Find an Employee such that its salary is greater than its starting_salary'

**Parameters:**
- `noun_phrase`: `NounPhrase`

**Returns:** `NounPhrase`

**Implementation Details:**
- Key calls: `replace`, `self._walk`, `self._subject_stack.append`, `SubjectFrame`, `self._subject_stack.pop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:541 (CoreferenceProcessor._noun_phrase)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/rendering/coreference_processor.py:548 (CoreferenceProcessor._noun_phrase)`
