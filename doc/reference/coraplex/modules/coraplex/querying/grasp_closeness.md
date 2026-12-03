[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.querying.grasp_closeness`

- **Source:** [`coraplex/src/coraplex/querying/grasp_closeness.py`](../../../../../../coraplex/src/coraplex/querying/grasp_closeness.py) (127 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GraspCloseness` (an ordered frozen dataclass ranking grasps by horizontal distance then approach-axis alignment angle) and `GraspsByCloseness` (an EQL `SymbolicFunction` with custom verbalization). Used extensively in underspecified pick-up and container-opening queries to evaluate candidate grasps closest to wherever the robot stands at grounding time.

> **Module docstring:** The order in which the grasps of an object are tried from a standing position.

## Contents

- **Classes:** [`GraspCloseness`](#class-graspcloseness) (1 methods), [`GraspsByCloseness`](#class-graspsbycloseness) (2 methods)

## Classes

### Class `GraspCloseness`

**Source:** [`coraplex/src/coraplex/querying/grasp_closeness.py:L27-L71`](../../../../../../coraplex/src/coraplex/querying/grasp_closeness.py#L27-L71) | **Decorators:** `@dataclass(frozen=True, order=True, kw_only=True)` | **Class references:** 1 prod, 5 test

How close a grasp is to where the robot stands: a grasp nearer by horizontal
distance is closer, and of two equally near grasps the one approached more directly
from the standing position is.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `horizontal_distance` | `float` | *(required)* | The horizontal distance from the standing position to the grasp, in meters. |
| `approach_angle` | `float` | *(required)* | The angle between the direction the grasp is approached along and the direction from the standing position to it, in radians. |

#### `GraspCloseness.from_grasp`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/src/coraplex/querying/grasp_closeness.py:L46-L71`](../../../../../../coraplex/src/coraplex/querying/grasp_closeness.py#L46-L71) (26 LOC)

```python
@classmethod
def from_grasp(cls, *, grasp: GraspCandidate, world_T_object: NDArray[np.float64], world_P_standing: NDArray[np.float64]) -> GraspCloseness
```

**Explanation:** Computes the `GraspCloseness` sorting key for a `GraspCandidate` given `world_T_object` and homogeneous `world_P_standing`. It computes the world-frame grasp transform `world_T_grasp = world_T_object @ grasp.grasp_pose.to_np()`, measures the XY `horizontal_distance` from standing pose to grasp position, and computes `approach_angle` as `arccos(clip(x_axis . standing_to_grasp / distance, -1, 1))` (returning `0.0` when standing exactly at the grasp).

**Parameters:**
- `grasp`: `GraspCandidate` — A grasp on the object.
- `world_T_object`: `NDArray[np.float64]` — The object's root frame in the world frame.
- `world_P_standing`: `NDArray[np.float64]` — Where the robot stands, as a homogeneous point in the world frame.

**Returns:** `GraspCloseness` — How close `grasp` is to the standing position.

**Implementation Details:**
- Key calls: `cls`, `float`, `np.arccos`, `np.clip`, `np.linalg.norm`, `grasp.grasp_pose.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `coraplex/src/coraplex/querying/grasp_closeness.py:108 (GraspsByCloseness.__call__)`
- Test references: `test/coraplex_test/test_transporting.py:446 (_assert_each_standing_pose_tries_its_grasps_closest_first)`, `test/coraplex_test/test_transporting.py:461 (_closeness)`

### Class `GraspsByCloseness`

**Source:** [`coraplex/src/coraplex/querying/grasp_closeness.py:L78-L127`](../../../../../../coraplex/src/coraplex/querying/grasp_closeness.py#L78-L127) | **Bases:** `SymbolicFunction` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 14 prod, 10 test

The grasps an object offers, ordered by their `GraspCloseness` to a standing
position, the closest first, and at most `number_of_grasps` of them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graspable` | `IsGraspable` | *(required)* | The object offering the grasps. |
| `standing_position` | `Pose2D` | *(required)* | Where the robot stands on the floor while taking one of the grasps, read when the grasps are ranked, so a pose relative to the robot is where the robot stands then. |
| `number_of_grasps` | `int \| None` | `3` | How many of the closest grasps are kept, all of them if None. |

#### `GraspsByCloseness.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/querying/grasp_closeness.py:L100-L114`](../../../../../../coraplex/src/coraplex/querying/grasp_closeness.py#L100-L114) (15 LOC)

```python
def __call__(self) -> list[GraspCandidate]
```

**Explanation (Inherited from `krrood.entity_query_language.predicate.SymbolicFunction.__call__`):** Compute the value for the supplied arguments.

Makes instances callable as functions.

**Returns:** `list[GraspCandidate]` — Returns `grasps_by_closeness[:self.number_of_grasps]`.

**Implementation Details:**
- Key calls: `sorted`, `self.graspable.grasp_candidates`, `GraspCloseness.from_grasp`, `self.graspable.root.global_transform.to_np`, `world.transform(self.standing_position.pose, world.root).to_np`, `world.transform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.SymbolicFunction.__call__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.SymbolicFunction.__call__`, `krrood.entity_query_language.predicate.SymbolicCallable.__call__`

#### `GraspsByCloseness._verbalization_fragment_`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/querying/grasp_closeness.py:L117-L127`](../../../../../../coraplex/src/coraplex/querying/grasp_closeness.py#L117-L127) (11 LOC)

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

**Returns:** `VerbalizationFragment` — The noun phrase *"the grasps by closeness of <graspable> and <standing position>"*.

**Implementation Details:**
- Key calls: `FunctionVerbalizationTemplates.possessive`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.predicate.Verbalizable._verbalization_fragment_`
