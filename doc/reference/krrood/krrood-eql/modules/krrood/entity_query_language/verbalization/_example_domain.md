[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization._example_domain`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py) (478 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 24 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines 24 lightweight example dataclasses and predicates (`Robot`, `Mission`, `Task`, `Worker`, `BankTransaction`, `Employee`, `IsReachable`, `WorksIn`, `LoveBirds`, `Drawer`, `Cabinet`, etc.) packaged under `src` specifically so Sphinx doctests and verbalization reference guides can execute self-contained queries without external robotics dependencies.

> **Module docstring:** Example domain classes for the EQL verbalization documentation.

These small dataclasses are the *domain* that the verbalization user guide
(`/eql/user/verbalization`) queries over — *"Find a Robot whose battery is
greater than 50"*, *"the sum of amounts among BankTransactions …"*, and so on.

They live here, under `src`, for one reason: Sphinx AutoAPI documents this
module like any other, so the source-link resolver
(`krrood.entity_query_language.verbalization.rendering.source_link_resolver.AutoAPIResolver`)
resolves the class/attribute hyperlinks in the rendered examples to real AutoAPI
pages — both on the published GitHub Pages site and in a locally built docs tree —
with no hand-maintained mock API.

They are illustrative only: not used by the verbalization engine itself, and safe
to import without side effects.  Grouped by the doc section that uses them.

Canonical class list (the single source of truth;
`test_example_domain.py::_EXAMPLE_CLASSES` enforces that this stays in sync):

* Robots & missions — `Robot`, `Mission`
* Boolean & list attributes — `Task`, `Worker`
* Money (aggregation / nested / dates) — `AmountDetails`, `BankTransaction`
* Employees (disambiguation / grouping / having) — `Employee`
* Custom predicates — `Location`, `IsReachable`, `Department`, `StaffMember`, `WorksIn`
* Birds (rule-tree / inference) — `Bird`, `LoveBirds`, `BirdView`, `StrongLoveBird`,
  `WeakLoveBird`
* Containers (deep-nesting rule trees) — `Handle`, `Container`, `FixedConnection`,
  `PrismaticConnection`, `Drawer`, `Cabinet`
* Causal queries (`cause` / `causes_effect()`) — `Pick`

## Contents

- **Classes:** [`Robot`](#class-robot) (0 methods), [`Mission`](#class-mission) (0 methods), [`Task`](#class-task) (0 methods), [`Worker`](#class-worker) (0 methods), [`AmountDetails`](#class-amountdetails) (0 methods), [`BankTransaction`](#class-banktransaction) (0 methods), [`Employee`](#class-employee) (0 methods), [`Location`](#class-location) (0 methods), [`IsReachable`](#class-isreachable) (2 methods), [`Department`](#class-department) (0 methods), [`StaffMember`](#class-staffmember) (0 methods), [`WorksIn`](#class-worksin) (2 methods), [`Bird`](#class-bird) (0 methods), [`LoveBirds`](#class-lovebirds) (0 methods), [`BirdView`](#class-birdview) (0 methods), [`StrongLoveBird`](#class-stronglovebird) (0 methods), [`WeakLoveBird`](#class-weaklovebird) (0 methods), [`Handle`](#class-handle) (0 methods), [`Container`](#class-container) (0 methods), [`FixedConnection`](#class-fixedconnection) (0 methods), [`PrismaticConnection`](#class-prismaticconnection) (0 methods), [`Drawer`](#class-drawer) (0 methods), [`Cabinet`](#class-cabinet) (0 methods), [`Pick`](#class-pick) (0 methods)

## Classes

### Class `Robot`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L58-L76`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L58-L76) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 32 test

An example autonomous robot.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The robot's identifier string. |
| `battery` | `int` | *(required)* | Charge level from 0 to 100. |
| `operational` | `bool` | *(required)* | Whether the robot is operational (a boolean terminal for predicative chains). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Mission`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L80-L93`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L80-L93) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 6 test

A task assigned to a `Robot`, with a numeric priority.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `assigned_to` | `Robot` | *(required)* | The robot the mission is assigned to. |
| `priority` | `int` | *(required)* | Priority rank (higher is more urgent). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Task`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L100-L113`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L100-L113) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A unit of work with a boolean completion flag.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The task's name. |
| `completed` | `bool` | *(required)* | Whether the task is finished — drives the predicative *"is completed"* form. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Worker`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L117-L130`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L117-L130) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 8 test

A worker holding an ordered list of `Task` objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The worker's name. |
| `tasks` | `list[Task]` | *(required)* | The worker's tasks (indexable, e.g. `tasks[0]`). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AmountDetails`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L137-L145`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L137-L145) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A monetary amount, nested inside a `BankTransaction`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `float` | *(required)* | The amount of money. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BankTransaction`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L149-L162`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L149-L162) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 5 test

A bank transaction with a nested amount and a booking date.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `amount_details` | `AmountDetails` | *(required)* | The transaction's amount (a nested attribute chain). |
| `booking_date` | `datetime.datetime` | *(required)* | When the transaction was booked (used for *"between … and …"* date folding). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Employee`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L169-L192`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L169-L192) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 8 test

An employee record with numeric salary fields used in grouping examples.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The employee's name. |
| `department` | `str` | *(required)* | The employee's department name (a grouping key). |
| `salary` | `int` | *(required)* | Current salary. |
| `starting_salary` | `int` | *(required)* | Salary at hiring time. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Location`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L199-L207`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L199-L207) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 9 test

A named place, used as the location of the `IsReachable` predicate.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The location's name. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `IsReachable`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L211-L239`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L211-L239) | **Bases:** `Predicate` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 11 test

Two-field custom predicate: *"<location> is reachable for <body>"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `location` | `object` | *(required)* | The place whose reachability is asserted. |
| `body` | `object` | *(required)* | The entity the location must be reachable for. |

#### `IsReachable.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L226-L227`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L226-L227) (2 LOC)

```python
def __call__(self)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `IsReachable._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L230-L239`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L230-L239) (10 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: Mapping[str, VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields`: `Mapping[str, VerbalizationFragment]` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Copula`, `Adjective`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `Department`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L243-L251`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L243-L251) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 1 prod, 6 test

A department, used as the second field of `WorksIn`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The department's name. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StaffMember`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L255-L268`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L255-L268) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 3 test

A staff member belonging to a `Department`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The staff member's name. |
| `department` | `Department` | *(required)* | The department the staff member works in. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorksIn`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L272-L299`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L272-L299) | **Bases:** `Predicate` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 0 prod, 6 test

Multi-field custom predicate: *"<employee> works in <department>"*.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `employee` | `object` | *(required)* | The employee (first positional field of the predicate). |
| `department` | `object` | *(required)* | The department (second positional field of the predicate). |

#### `WorksIn.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L287-L288`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L287-L288) (2 LOC)

```python
def __call__(self)
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** Returns `True`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `WorksIn._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L291-L299`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L291-L299) (9 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: Mapping[str, VerbalizationFragment]) -> VerbalizationFragment
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`):** Structured verbalization for this predicate — a required clause (no string
fallback).

Build the clause from the typed part-of-speech vocabulary
(`…vocabulary.parts_of_speech.clause` with `Noun` / `Verb` / `Copula` /
`Prepositions` / `Adjective`), composing the already-rendered field fragments in *fields*
(keyed by field name). State only the **affirmative, present-tense** form: a `Verb` is given
as its lemma, and the realisation passes inflect it (*"work"* → *"works"*) and agree its
number. Returning a typed clause rather than a string keeps the predicate composable — a
wrapping `Not` negates it automatically (a verb with do-support, *"does not love"*; a copula
with suppletion, *"is not reachable"*) and coreference still reduces the operands.

> **Note:** Abstract, so every concrete predicate must supply a clause; a missing implementation
    fails at (concrete) instantiation rather than only when the predicate is verbalized.

Example::

    @dataclass(eq=False)
    class Loves(Predicate):
        person_1: Person
        person_2: Person

        @classmethod
        def _verbalization_fragment_(cls, fields):
            return clause(Noun(fields["person_1"]), Verb("love"), Noun(fields["person_2"]))

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `fields`: `Mapping[str, VerbalizationFragment]` — The rendered fragment for each predicate field, keyed by field name.

**Returns:** `VerbalizationFragment` — The predicate's verbalization fragment.

**Implementation Details:**
- Key calls: `clause`, `Noun`, `Verb`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`

### Class `Bird`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L306-L314`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L306-L314) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

An example bird.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The bird's name. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LoveBirds`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L318-L336`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L318-L336) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A pair of `Bird` objects with a strength-of-bond flag.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bird_1` | `Bird` | *(required)* | The first bird of the pair. |
| `bird_2` | `Bird` | *(required)* | The second bird of the pair. |
| `strong_love` | `bool` | *(required)* | Whether the two birds share a strong bond. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BirdView`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L340-L348`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L340-L348) | **Bases:** `Symbol` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A perceived view over a `Bird` (the base of the inferred bird symbols).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `bird` | `Bird` | *(required)* | The bird this view is about. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StrongLoveBird`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L352-L355`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L352-L355) | **Bases:** `BirdView` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A bird inferred to be in a strong-love pairing.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WeakLoveBird`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L359-L362`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L359-L362) | **Bases:** `BirdView` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A bird inferred to be in a weak-love pairing.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Handle`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L369-L377`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L369-L377) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A handle attached to a container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The handle's name. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Container`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L381-L389`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L381-L389) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 0 test

A container that may hold handles and nest inside other containers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The container's name. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FixedConnection`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L393-L406`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L393-L406) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A rigid connection between a container and a handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `Container` | *(required)* | The container side of the connection. |
| `child` | `Handle` | *(required)* | The handle side of the connection. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PrismaticConnection`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L410-L423`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L410-L423) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A sliding connection between two containers (a drawer-in-cabinet joint).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent` | `Container` | *(required)* | The outer container. |
| `child` | `Container` | *(required)* | The inner (sliding) container. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Drawer`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L427-L440`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L427-L440) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A drawer inferred from a container plus a handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container` | `Container` | *(required)* | The drawer's container. |
| `handle` | `Handle` | *(required)* | The drawer's handle. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Cabinet`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L444-L457`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L444-L457) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A cabinet inferred from a container plus a set of drawers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container` | `Container` | *(required)* | The cabinet's container. |
| `drawers` | `list` | *(required)* | The cabinet's drawers (aggregated antecedent → plural *"there are … drawers"*). |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pick`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py:L464-L478`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/_example_domain.py#L464-L478) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

A robot's attempt to grasp an object, whose success may hinge on where its arm was
positioned.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arm` | `float` | *(required)* | The arm's position at the time of the attempt. |
| `grasped` | `bool` | *(required)* | Whether the attempt succeeded. |

*No methods defined directly on this class (pure data/enum/marker class).*
