[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.reasoning.world_reasoner`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py) (96 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines `WorldReasoner`, the main world-level reasoning facade used cross-package by `coraplex` demos. It wraps `CaseReasoner`, caches inference results against `world.get_world_model_manager().version`, applies inferred attributes inside `world.modify_world()`, and exposes `reason()` and `infer_semantic_annotations()`.

## Contents

- **Classes:** [`WorldReasoner`](#class-worldreasoner) (5 methods)

## Classes

### Class `WorldReasoner`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:L12-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py#L12-L96) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 8 test

A utility class that uses CaseReasoner for reasoning on the world concepts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world instance to reason on. |
| `_last_world_model_version` | `int \| None` | `field(init=False, default=None)` | The last world model version of the world used when `reason` was last called. |
| `reasoner` | `CaseReasoner` | `field(init=False)` | The case reasoner that is used to reason on the world concepts. |
| `model_directory` | `ClassVar[str]` | `dirname(__file__)` | The directory where the rdr model folder is located. |

#### `WorldReasoner.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:L37-L38`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py#L37-L38) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass initialization hook that instantiates the underlying `CaseReasoner(self.world, model_directory=self.model_directory)` and binds it to `self.reasoner` so the `WorldReasoner` can run RDR classification on `self.world`.

**Implementation Details:**
- Mutates state: `self.reasoner`
- Key calls: `CaseReasoner`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldReasoner.infer_semantic_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:L40-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py#L40-L49) (10 LOC)

```python
def infer_semantic_annotations(self) -> list[SemanticAnnotation]
```

**Explanation:** Runs rule-based reasoning on `self.world` inside a `with self.world.modify_world():` context via `self.reason()` and returns the inferred `'semantic_annotations'` list (defaulting to `[]` if absent). Actively used cross-package by `coraplex`'s `GarmiCleanUpDemonstration.populate_scene`.

**Contract (Docstring):** Infer the semantic annotations of the world by calling the `reason`
method and extracting all inferred semantic annotations.

**Returns:** `list[SemanticAnnotation]` — The inferred semantic annotations of the world.

**Implementation Details:**
- Key calls: `result.get`, `self.world.modify_world`, `self.reason`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:314 (GarmiCleanUpDemonstration.populate_scene)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_apartment_reasoning.py:323 (_reasoned_apartment_setup)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_apartment_reasoning.py:542 (test_a_robot_in_the_apartment_is_left_alone)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:288 (inferred_handled_drawer)`, `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:270 (test_world_reasoner_leaves_urdf_doors_and_drawers_on_their_own_joints)`

#### `WorldReasoner.reason`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:L51-L69`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py#L51-L69) (19 LOC)

```python
def reason(self) -> dict[str, Any]
```

**Explanation:** Performs version-cached Ripple Down Rules classification over `self.world` and returns a dictionary mapping concept names to inferred values. When `self.world.get_world_model_manager().version` differs from `self._last_world_model_version`, it invokes `self.reasoner.rdr.classify(case=self.world)`, applies inferred attributes inside `world.modify_world()` via `_update_world_attributes()`, and updates `_last_world_model_version`. Used cross-package by `coraplex`'s `BulletWorldDemonstration.populate_scene`.

**Contract (Docstring):** Perform rule-based reasoning on the current world and infer all possible
concepts.

**Returns:** `dict[str, Any]` — The inferred concepts as a dictionary mapping concept name to all inferred values of that concept.

**Implementation Details:**
- Mutates state: `self._last_world_model_version`
- Key calls: `self.world.get_world_model_manager`, `self.reasoner.rdr.classify`, `self.world.modify_world`, `self._update_world_attributes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 1, tests: 1)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:315 (BulletWorldDemonstration.populate_scene)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:48 (WorldReasoner.infer_semantic_annotations)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_reasoning_queries.py:61 (test_world_reasoner_reason_returns_dicts)`

#### `WorldReasoner._update_world_attributes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:L71-L83`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py#L71-L83) (13 LOC)

```python
def _update_world_attributes(self)
```

**Explanation:** Update the world attributes from the values in the result of the latest
`reason` call.

**Implementation Details:**
- Key calls: `self.reasoner.result.items`, `isinstance`, `getattr`, `list`, `setattr`, `self._hold_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:65 (WorldReasoner.reason)`

#### `WorldReasoner._hold_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:L85-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py#L85-L96) (12 LOC)

```python
def _hold_in_world(self, semantic_annotation: SemanticAnnotation) -> None
```

**Explanation:** Give the world the inferred annotation.

An inferred annotation the world already holds an equal of is dropped in favour
of the one the world holds, so that reasoning over a world that was annotated
before does not store a second copy of what it recognises.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation` — The annotation a rule inferred.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world.get_semantic_annotation_equal_to`, `self.world.add_semantic_annotation_recursively`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_reasoner.py:83 (WorldReasoner._update_world_attributes)`
