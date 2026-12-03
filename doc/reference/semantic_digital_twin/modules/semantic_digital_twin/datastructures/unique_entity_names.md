[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.unique_entity_names`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py) (68 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `UniqueEntityNames`, a helper that generates collision-free entity names within a `World` by appending deterministic numeric suffixes when duplicates occur.

## Contents

- **Classes:** [`UniqueEntityNames`](#class-uniqueentitynames) (3 methods)

## Classes

### Class `UniqueEntityNames`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py:L15-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py#L15-L68) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Names entities for a format that identifies everything by a name no two things
share, while entity names need not be unique even within one world.

Only entities that actually share a name are told apart, by appending their
identifier; every other entity keeps its `preferred_name`.

The name an entity is first given is kept for as long as this object lives, so a
name never moves to another entity and an entity arriving later never renames the
ones already named.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_name_per_entity` | `dict[UUID, str]` | `field(init=False, default_factory=dict)` | The name each entity has been given so far. |
| `_assigned_names` | `set[str]` | `field(init=False, default_factory=set)` | Every name handed out so far, kept even after the entity holding it is gone so that no later entity can take over a name something may still refer to. |

#### `UniqueEntityNames.assign`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py:L39-L50`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py#L39-L50) (12 LOC)

```python
def assign(self, entity: WorldEntityWithID) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `WorldEntityWithID` — The entity to name.

**Returns:** `str` — the name of the entity, giving it one if it has none yet.

**Implementation Details:**
- Key calls: `self._assigned_names.add`, `self._unused_name_for`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 19)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1879 (SimulatorModelNames.of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1881 (SimulatorModelNames.of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1882 (SimulatorModelNames.of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:213 (TfPublisherModelCallback._transform_between)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:214 (TfPublisherModelCallback._transform_between)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:320 (TFPublisher._publish_root_link)` (+3 more)
- Test references: `test/robokudo_test/test_process.py:877 (TestPublishingItsOwnWorld.test_publishes_its_objects_without_claiming_the_frames_of_the_camera_pose)`, `test/robokudo_test/test_process.py:893 (TestPublishingItsOwnWorld.test_publishes_markers_of_its_objects)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:198 (test_an_element_is_named_after_the_short_name_of_its_entity)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:206 (test_the_second_of_two_equally_named_entities_is_told_apart_by_its_id)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:207 (test_the_second_of_two_equally_named_entities_is_told_apart_by_its_id)` (+14 more)

#### `UniqueEntityNames._unused_name_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py:L52-L60`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py#L52-L60) (9 LOC)

```python
def _unused_name_for(self, entity: WorldEntityWithID) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `entity`: `WorldEntityWithID` — An entity that has not been named yet.

**Returns:** `str` — the name the entity should get.

**Implementation Details:**
- Key calls: `self.preferred_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py:47 (UniqueEntityNames.assign)`

#### `UniqueEntityNames.preferred_name`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py:L63-L68`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py#L63-L68) (6 LOC)

```python
@abstractmethod
def preferred_name(self, entity: WorldEntityWithID) -> str
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `entity`: `WorldEntityWithID` — The entity to name.

**Returns:** `str` — the name the entity gets unless another entity already has it.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.SimulatorElementNames.preferred_name`, `semantic_digital_twin.adapters.ros.tf_publisher.TfFrameNames.preferred_name`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/unique_entity_names.py:57 (UniqueEntityNames._unused_name_for)`
