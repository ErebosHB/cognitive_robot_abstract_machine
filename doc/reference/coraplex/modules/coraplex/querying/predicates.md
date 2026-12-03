[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.querying.predicates`

- **Source:** [`coraplex/src/coraplex/querying/predicates.py`](../../../../../../coraplex/src/coraplex/querying/predicates.py) (85 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines EQL predicates over gripper occupancy: `GripperOccupancy` inspects all kinematic structure entities under `end_effector.tool_frame` (excluding the tool frame itself), and `GripperHolds` checks whether a specific `Body` is attached inside that branch with a custom EQL verbalization clause.

> **Module docstring:** Predicates about what the gripper of an end effector holds.

## Contents

- **Classes:** [`GripperOccupancy`](#class-gripperoccupancy) (1 methods), [`GripperHolds`](#class-gripperholds) (2 methods)

## Classes

### Class `GripperOccupancy`

**Source:** [`coraplex/src/coraplex/querying/predicates.py:L24-L53`](../../../../../../coraplex/src/coraplex/querying/predicates.py#L24-L53) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Base class for predicates that check the gripper occupancy.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `end_effector` | `EndEffector` | *(required)* | Semantic annotation for the gripper that should be evaluated. |

#### `GripperOccupancy.check_manipulator_occupancy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/querying/predicates.py:L34-L53`](../../../../../../coraplex/src/coraplex/querying/predicates.py#L34-L53) (20 LOC)

```python
def check_manipulator_occupancy(self, *, condition: Callable[list[Body], bool]) -> bool
```

**Explanation:** Checks the occupancy of the gripper against a condition.

The condition gets the list of bodies below the tool frame in the kinematic
structure and returns a boolean.

**Parameters:**
- `condition`: `Callable[list[Body], bool]` — The condition that should be evaluated.

**Returns:** `bool` — True if the condition is satisfied, False otherwise.

**Implementation Details:**
- Key calls: `condition`, `bodies_below_tool_frame.remove`, `self.end_effector._world.get_kinematic_structure_entities_of_branch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/src/coraplex/querying/predicates.py:71 (GripperHolds.__call__)`

### Class `GripperHolds`

**Source:** [`coraplex/src/coraplex/querying/predicates.py:L57-L85`](../../../../../../coraplex/src/coraplex/querying/predicates.py#L57-L85) | **Bases:** `GripperOccupancy`, `Predicate` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Checks if the gripper holds a particular body.

This is checked by looking at the kinematic structure below the tool frame, so a
gripper holding something else does not count.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The body the gripper is asked to hold. |

#### `GripperHolds.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/querying/predicates.py:L70-L73`](../../../../../../coraplex/src/coraplex/querying/predicates.py#L70-L73) (4 LOC)

```python
def __call__(self) -> bool
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.Predicate.__call__`):** Evaluate the predicate for the supplied values.

Makes instances callable as functions.

**Returns:** `bool` — Returns `self.check_manipulator_occupancy(condition=lambda bodies: self.body in bodies)`.

**Implementation Details:**
- Key calls: `self.check_manipulator_occupancy`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Predicate.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Predicate.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `GripperHolds._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/querying/predicates.py:L76-L85`](../../../../../../coraplex/src/coraplex/querying/predicates.py#L76-L85) (10 LOC)

```python
@classmethod
def _verbalization_fragment_(cls, *, fields: RenderedFields) -> VerbalizationFragment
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
- `fields`: `RenderedFields` — The rendered fragment for each field.

**Returns:** `VerbalizationFragment` — The clause *"<end effector> holds <body>"*.

**Implementation Details:**
- Key calls: `predicate_clause`, `Noun`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
