[Master Index](../../../../../../README.md) / [Package Guide (`coraplex`)](../../../../../README.md)

# Module `coraplex.robot_plans.actions.composite.searching`

- **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/searching.py`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py) (148 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (2 active, 1 test-only, 0 unreferenced)

## Overview

Implements composite visual search actions `LookAtAndDetectAction` (sequentially pointing the camera and running `DetectAction`) and `SearchAction` (navigating to a vantage point and running a `TryInOrder` sweep across multiple `LookAtAndDetectAction` viewpoints until one detects the object). `SearchAction.looking_around` constructs an underspecified search using `VisibilityLocation` and a five-point cross pattern around the target.

> **Module docstring:** Actions that look around for an object until they detect it.

## Contents

- **Classes:** [`LookAtAndDetectAction`](#class-lookatanddetectaction) (1 methods), [`SearchAction`](#class-searchaction) (2 methods)

## Classes

### Class `LookAtAndDetectAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/searching.py:L32-L48`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py#L32-L48) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Looks at a place, then detects an object while looking there.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `look_at` | `LookAtAction` | *(required)* | The look at the place. |
| `detect` | `DetectAction` | *(required)* | The detection once the robot looks at the place. |

#### `LookAtAndDetectAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/searching.py:L47-L48`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py#L47-L48) (2 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`

### Class `SearchAction`

**Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/searching.py:L55-L148`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py#L55-L148) | **Bases:** `SequentialAction` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 6 test

Searches for an object: drives to where it may be seen from, then tries its looks in
turn until one detects the object.

The action fails if none does.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `navigate` | `NavigateAction` | *(required)* | The drive to where the robot looks from. |
| `looks` | `list[LookAtAndDetectAction]` | *(required)* | The looks tried in turn, until one detects the object. |

#### `SearchAction.looking_around`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/searching.py:L74-L145`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py#L74-L145) (72 LOC)

```python
@classmethod
def looking_around(cls, *, target_location: Pose, object_semantic_annotation: type[SemanticAnnotation], context: StatechartContext, cross_arm_length: float=0.5, detection_margin: float=0.5) -> Self
```

**Explanation:** Factory classmethod that constructs a `SearchAction` to find an object of type `object_semantic_annotation` around `target_location`. It builds a cubic `VolumetricBoundingBox` centered at `target_location` with half-extent `cross_arm_length + detection_margin`, defines an underspecified `NavigateAction` over a `VisibilityLocation` variable, and creates five `LookAtAndDetectAction` probes at the center and four cardinal offsets (`±cross_arm_length` along x and y in `target_location.reference_frame`).

**Contract (Docstring):** A search driving to a pose `target_location` is visible from, looking at
`target_location` and then at the ends of a cross around it along the x- and
y-axes of its reference frame.

**Parameters:**
- `target_location`: `Pose` — Where to look for the object.
- `object_semantic_annotation`: `type[SemanticAnnotation]` — The type of the object searched for.
- `context`: `StatechartContext` — The context of the plan the search runs in, whose robot performs it.
- `cross_arm_length`: `float` = `0.5` — How far from `target_location` the ends of the cross lie.
- `detection_margin`: `float` = `0.5` — How far beyond the places looked at an object may lie and still be detected.

**Returns:** `Self` — The search, with the standing pose left open.

**Implementation Details:**
- Key calls: `cls`, `a(NavigateAction)`, `a`, `variable`, `VisibilityLocation`, `LookAtAndDetectAction`, `LookAtAction`, `Pose.from_xyz_rpy`, `DetectAction`, `VolumetricBoundingBox` (+1 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1319 (test_search_action)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1345 (test_a_search_looks_at_the_target_then_at_the_ends_of_a_cross_around_it)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1375 (test_a_search_detects_within_its_cross_and_the_detection_margin)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1408 (test_a_search_leaves_the_world_as_it_found_it)`

#### `SearchAction.create_steps`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`coraplex/src/coraplex/robot_plans/actions/composite/searching.py:L147-L148`](../../../../../../../../coraplex/src/coraplex/robot_plans/actions/composite/searching.py#L147-L148) (2 LOC)

```python
def create_steps(self) -> list[StatechartNode]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[StatechartNode]` — New nodes doing what this action does, in order. Called once, when the action is expanded.

**Implementation Details:**
- Key calls: `TryInOrder`, `list`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (coraplex.robot_plans.actions.base.ActionOfSteps.create_steps) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `coraplex.robot_plans.actions.base.ActionOfSteps.create_steps`
