[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.world_updating`

- **Source:** [`robokudo/src/robokudo/annotators/world_updating.py`](../../../../../../robokudo/src/robokudo/annotators/world_updating.py) (92 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WorldUpdatingAnnotator`, the primary RoboKudo-to-`semantic_digital_twin` world synchronization node. Inside `self.world.modify_world()`, converts camera-frame `ObjectHypothesis` annotations into `PerceptionBelief` instances, matches them against existing world objects via `ObjectMatcher`, and adds or updates corresponding world bodies and semantic annotations.

> **Module docstring:** Putting the objects a pass perceived into the world its pipeline perceives into.

## Contents

- **Classes:** [`WorldUpdatingAnnotator`](#class-worldupdatingannotator) (2 methods)

## Classes

### Class `WorldUpdatingAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/world_updating.py:L23-L92`](../../../../../../robokudo/src/robokudo/annotators/world_updating.py#L23-L92) | **Bases:** `BaseAnnotator` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 50 prod, 12 test

Puts the object hypotheses of the CAS into the world as beliefs: each belief updates
the perceivable object it matches, as
`PerceptionBelief.update_object_in_world` describes, or is added as a new
object.

The update is one modification of the world, which no other thread changes meanwhile
and whose changes are published at its end.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_class_confidence` | `float` | `0.5` | How confident a classification has to be for an object to be believed of the class it names; a less confident one is believed an `UnknownObject`. |

#### `WorldUpdatingAnnotator.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/world_updating.py:L40-L41`](../../../../../../robokudo/src/robokudo/annotators/world_updating.py#L40-L41) (2 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Dataclass post-initialization hook that registers `WorldUpdatingAnnotator` with its `BaseAnnotator` superclass using the concrete class name (`type(self).__name__`).

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldUpdatingAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/world_updating.py:L43-L92`](../../../../../../robokudo/src/robokudo/annotators/world_updating.py#L43-L92) (50 LOC)

```python
def update(self) -> Status
```

**Explanation:** Synchronizes perceived `ObjectHypothesis` annotations into the shared `semantic_digital_twin` `self.world` inside a `self.world.modify_world()` transaction. Returns `Status.SUCCESS` with a warning if the CAS has no valid `world_T_camera` pose, raises `CameraPoseOutsideWorldError` if the camera reference frame is not in `self.world.kinematic_structure_entities`, converts hypotheses to `PerceptionBelief` objects (`PerceptionBelief.from_hypothesis`), resolves correspondences with `ObjectMatcher().match`, and either adds new objects (`belief.add_to_world`) or updates matched ones (`belief.update_object_in_world`).

**Contract (Docstring):** Put the object hypotheses the pass found so far into the world, and succeed; a
pass without a camera pose in the world logs a warning instead.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Key calls: `self.world.modify_world`, `CameraPoseOutsideWorldError`, `str`, `cas.filter_annotations_by_type`, `PerceptionBelief.from_hypothesis`, `ObjectMatcher().match`, `ObjectMatcher`, `matches.get`, `belief.add_to_world`, `belief.update_object_in_world` (+2 more)
- Raises: `CameraPoseOutsideWorldError` (If the camera pose of the pass is measured against a body that is not part of the world.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
