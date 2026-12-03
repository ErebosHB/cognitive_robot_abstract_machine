[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.grasping.grasp_trials`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py) (134 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (3 active, 1 test-only, 0 unreferenced)

## Overview

Implements `GraspPerformer`, `GraspTrialRecord`, and `GraspTrials` to execute grasp attempts against objects and record outcomes for learning grasp models.

> **Module docstring:** Trying grasps on an object to collect the data a model of grasps is learned from.

## Contents

- **Classes:** [`GraspPerformer`](#class-graspperformer) (1 methods), [`GraspTrialRecord`](#class-grasptrialrecord) (0 methods), [`GraspTrials`](#class-grasptrials) (3 methods)

## Classes

### Class `GraspPerformer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L29-L40`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L29-L40) | **Bases:** `ABC` | **Class references:** 1 prod, 2 test

Performs grasps and tells what happened, for example a robot in a physics simulation
or in the real world.

#### `GraspPerformer.perform`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L36-L40`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L36-L40) (5 LOC)

```python
@abstractmethod
def perform(self, grasp: GraspCandidate) -> GraspResult
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `grasp`: `GraspCandidate` — The grasp to perform.

**Returns:** `GraspResult` — What happened to the object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:133 (GraspTrials.run)`

### Class `GraspTrialRecord`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L47-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L47-L60) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

One tried grasp as it is recorded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasped_part` | `IsGraspable` | *(required)* | The part the grasp was placed on. |
| `grasp` | `ObjectRelativeGrasp` | *(required)* | The grasp, with its result. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspTrials`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L64-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L64-L134) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 6 test

Grasps drawn from the statement of where an object's grasped part may be grasped,
each tried and given its result.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graspable` | `IsGraspable` | *(required)* | The object to grasp. |
| `performer` | `GraspPerformer` | *(required)* | Tries each grasp. |
| `number_of_trials` | `int` | `20` | How many grasps are drawn. |
| `model_registry` | `ModelRegistry` | `field(default_factory=UniformPriorRegistry)` | Answers the statement. |
| `result_pattern` | `Callable[[], Match[GraspResult]] \| None` | `None` | Builds the pattern of the result the grasps asked for are to have had, such as `GraspResult.lifting_pattern`; any result when `None`. |
| `grasp_strategy` | `GraspStrategy \| None` | `None` | Where the grasps are drawn from; the `grasped_part`'s own strategy when `None`. |

#### `GraspTrials.grasped_part`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L103-L107`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L103-L107) (5 LOC)

```python
@property
def grasped_part(self) -> IsGraspable
```

**Explanation:** Read-only property returning `self.graspable.grasped_part()`.

**Returns:** `IsGraspable` — The part of the object the grasps are placed on.

**Implementation Details:**
- Key calls: `self.graspable.grasped_part`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:114 (GraspTrials.drawn_grasps)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:129 (GraspTrials.run)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:161 (test_every_tried_grasp_is_recorded_with_its_result)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:176 (test_an_object_with_a_handle_is_tried_at_its_handle)`

#### `GraspTrials.drawn_grasps`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L109-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L109-L120) (12 LOC)

```python
def drawn_grasps(self) -> list[ObjectRelativeGrasp]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ObjectRelativeGrasp]` — `number_of_trials` grasps answering the statement of where `grasp_strategy` allows `grasped_part` to be grasped.

**Implementation Details:**
- Key calls: `draw_grasps`, `strategy.statement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:130 (GraspTrials.run)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:121 (test_drawn_grasps_lie_where_the_annotation_states)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:145 (test_trials_draw_grasps_where_the_strategy_they_are_given_states)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:188 (test_trials_can_ask_only_for_lifting_grasps)`

#### `GraspTrials.run`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:L122-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py#L122-L134) (13 LOC)

```python
def run(self) -> Iterator[GraspTrialRecord]
```

**Explanation:** Try every drawn grasp.

**Returns:** `Iterator[GraspTrialRecord]` — A record of each grasp tried, with its result, as they are tried. A grasp that does not reach the surface of the grasped part is skipped.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.drawn_grasps`, `grasp.reaches_surface_of`, `self.performer.perform`, `grasp.grasp_candidate`, `GraspTrialRecord`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:156 (test_every_tried_grasp_is_recorded_with_its_result)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_trials.py:170 (test_an_object_with_a_handle_is_tried_at_its_handle)`
