[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.grasping.object_relative_grasp`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py) (164 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 2 top-level functions, 7 total functions/methods (5 active, 2 test-only, 0 unreferenced)

## Overview

Defines `ObjectRelativeGrasp`, `GraspResult`, and visualization helpers (`draw_grasps`, `_any_displacement`) for representing robot-independent grasps and evaluating trial displacements.

> **Module docstring:** Grasps described relative to the object they take hold of, independently of the robot
taking it, and what happened when a robot tried them.

## Contents

- **Top-Level Functions:** [`_any_displacement`](#_any_displacement), [`draw_grasps`](#draw_grasps)
- **Classes:** [`GraspResult`](#class-graspresult) (2 methods), [`ObjectRelativeGrasp`](#class-objectrelativegrasp) (3 methods)

## Top-Level Functions

### `_any_displacement`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L80-L87`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L80-L87) (8 LOC)

```python
def _any_displacement() -> Match[Displacement]
```

**Explanation:** Implementation defined in source.

**Returns:** `Match[Displacement]` — A pattern of a displacement with every component left free.

**Implementation Details:**
- Key calls: `a(Displacement)`, `a`, `a(Vector3)`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:76 (GraspResult.lifting_pattern)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:75 (GraspResult.lifting_pattern)`

### `draw_grasps`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L144-L164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L144-L164) (21 LOC)

```python
def draw_grasps(statement: Match[ObjectRelativeGrasp], number_of_grasps: int, model_registry: ModelRegistry | None=None) -> list[ObjectRelativeGrasp]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `statement`: `Match[ObjectRelativeGrasp]` — A statement of where an object may be grasped.
- `number_of_grasps`: `int` — How many grasps to draw, as the statement's limit.
- `model_registry`: `ModelRegistry | None` = `None` — Answers the statement; `None` draws uniformly from what it allows.

**Returns:** `list[ObjectRelativeGrasp]` — Grasps answering the statement.

**Implementation Details:**
- Key calls: `list`, `statement.limit(n=number_of_grasps).evaluate`, `statement.limit`, `ProbabilisticBackend`, `UniformPriorRegistry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:116 (GraspTrials.drawn_grasps)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:478 (IsGraspable.drawn_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:176 (test_drawn_grasps_lie_where_the_statement_allows)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:190 (test_drawing_no_grasps_draws_none)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:273 (learned_carton_model)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:291 (test_a_learned_model_answers_with_lifting_grasps)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:307 (test_a_uniform_prior_cannot_answer_for_lifting_grasps)`

## Classes

### Class `GraspResult`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L30-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L30-L77) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 10 test

What happened to an object when a robot tried to pick it up by a grasp.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_raised` | `bool` | *(required)* | Whether the object ended up clear of where it rested. |
| `motion_completed` | `bool` | *(required)* | Whether the robot went through every step of the pick-up within its time limit. |
| `object_displacement` | `Displacement` | *(required)* | How the object moved from where it rested to where it was held at the end, along the world's axes. |
| `slip` | `Displacement` | *(required)* | How the object moved relative to the grasp while it was lifted and held, along the grasp's axes. |

#### `GraspResult.lifted`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L58-L63`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L58-L63) (6 LOC)

```python
@property
def lifted(self) -> bool
```

**Explanation:** Read-only property returning `self.object_raised and self.motion_completed`.

**Returns:** `bool` — Whether the object ended up clear of where it rested and the robot went through every step of the pick-up.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:160 (test_every_tried_grasp_is_recorded_with_its_result)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:300 (test_a_learned_model_answers_with_lifting_grasps)`

#### `GraspResult.lifting_pattern`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L66-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L66-L77) (12 LOC)

```python
@classmethod
def lifting_pattern(cls) -> Match[Self]
```

**Explanation:** Implementation defined in source.

**Returns:** `Match[Self]` — A pattern of a result that lifted the object, with how the object moved left free. Only a model learned over tried grasps and their results can answer a statement asking for it.

**Implementation Details:**
- Key calls: `a(cls)`, `a`, `_any_displacement`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:184 (test_trials_can_ask_only_for_lifting_grasps)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:292 (test_a_learned_model_answers_with_lifting_grasps)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:308 (test_a_uniform_prior_cannot_answer_for_lifting_grasps)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:315 (test_an_annotation_given_a_model_draws_its_grasps_from_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:333 (test_an_annotation_without_a_model_offers_its_default_grasps_whatever_is_asked)`

### Class `ObjectRelativeGrasp`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L94-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L94-L141) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 13 prod, 0 test

A grasp of an object, described by parameters relative to the object independently
of the robot taking it, in the frame of the object's root body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `result` | `GraspResult \| None` | `field(default=None, kw_only=True)` | What happened when the grasp was tried; `None` while it has not been. |

#### `ObjectRelativeGrasp.any_pattern`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L106-L123`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L106-L123) (18 LOC)

```python
@classmethod
def any_pattern(cls, result: Match[GraspResult] | None=None) -> Match[Self]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `result`: `Match[GraspResult] | None` = `None` — The result the grasp is asked to have had; any result when `None`.

**Returns:** `Match[Self]` — A pattern of this kind of grasp with every parameter left free, for a statement to narrow down with `where`.

**Implementation Details:**
- Key calls: `a(cls)`, `a`, `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:54 (GraspStrategy.statement)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_surface_grasp.py:157 (test_drawn_grasps_lie_where_the_statement_allows)`

#### `ObjectRelativeGrasp.reaches_surface_of`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L126-L130`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L126-L130) (5 LOC)

```python
@abstractmethod
def reaches_surface_of(self, *, graspable: IsGraspable) -> bool
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `graspable`: `IsGraspable` — The object to take hold of.

**Returns:** `bool` — Whether the place this grasp names reaches the surface of the object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.grasping.axial_grasp.AxialGrasp.reaches_surface_of`, `semantic_digital_twin.grasping.surface_grasp.SurfaceGrasp.reaches_surface_of`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:131 (GraspTrials.run)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:486 (IsGraspable.drawn_grasp_candidates)`

#### `ObjectRelativeGrasp.grasp_candidate`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py:L133-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/object_relative_grasp.py#L133-L141) (9 LOC)

```python
@abstractmethod
def grasp_candidate(self, *, graspable: IsGraspable) -> GraspCandidate
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `graspable`: `IsGraspable` — The object to take hold of.

**Returns:** `GraspCandidate` — This grasp as `root_T_grasp` on the object's root body, approaching along its x-axis and closing along its y-axis; its axes are those a `GraspResult` measures slip along.

**Implementation Details:**
- Raises: `GraspNotOnObjectError` (If the grasp does not `reach the surface of` the object.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.grasping.axial_grasp.AxialGrasp.grasp_candidate`, `semantic_digital_twin.grasping.surface_grasp.SurfaceGrasp.grasp_candidate`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:133 (GraspTrials.run)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:484 (IsGraspable.drawn_grasp_candidates)`
