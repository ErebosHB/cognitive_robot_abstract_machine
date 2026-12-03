[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.adapters.world_entity_kwargs_tracker`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py) (88 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `WorldEntityWithIDKwargsTracker` and `WorldEntityReference` to resolve `WorldEntityWithID` references against an existing `World` during JSON deserialization; actively used across `cramph`, `giskardpy`, `robokudo`, and ROS world synchronization.

## Contents

- **Classes:** [`WorldEntityReference`](#class-worldentityreference) (1 methods), [`WorldEntityWithIDKwargsTracker`](#class-worldentitywithidkwargstracker) (3 methods)

## Classes

### Class `WorldEntityReference`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:L24-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py#L24-L36) | **Bases:** `ObjectReference` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

How a serialized object points at a world entity.

#### `WorldEntityReference.resolve`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:L29-L36`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py#L29-L36) (8 LOC)

```python
def resolve(self, *, data: dict[str, Any], **kwargs) -> WorldEntityWithID
```

**Explanation (Inherited from `krrood.adapters.object_reference.ObjectReference.resolve`):** The object a serialized object refers to.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `data`: `dict[str, Any]` — The json of the object that refers to it.
- `**kwargs` — The kwargs of the `_from_json` that is reading it.

**Returns:** `WorldEntityWithID` — Returns `tracker.get(key=from_json(data[self.id_key]), name=from_json(data.get(self.name_key)))`.

**Implementation Details:**
- Key calls: `tracker.get`, `from_json`, `data.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`
- Raises: `WorldEntityWithIDNotInKwargs` (If nothing known carries that id.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.object_reference.ObjectReference.resolve`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:74 (DegreeOfFreedomVariable._from_json)`

### Class `WorldEntityWithIDKwargsTracker`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:L40-L88`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py#L40-L88) | **Bases:** `DeserializedObjectTracker[UUID, 'WorldEntityWithID']`, `CartesianFrame3DResolver` | **Decorators:** `@dataclass` | **Class references:** 47 prod, 50 test

The world entities deserialized from one JSON document, by their id.

An entity the document does not contain is looked up in the world the tracker was
created with through `from_world`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_world` | `World \| None` | `field(init=False, default=None)` | The world to look up the entities in that were not deserialized from the document. |

#### `WorldEntityWithIDKwargsTracker.from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:L58-L69`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py#L58-L69) (12 LOC)

```python
@classmethod
def from_world(cls, world: World) -> Self
```

**Explanation:** Constructs a `WorldEntityWithIDKwargsTracker` backed by `world` (raising `MissingWorldError` if `world` is `None`) so JSON deserialization (`from_json`) can resolve `WorldEntityWithID` references against existing entities in `world`. Widely used cross-package by `cramph`, `giskardpy`, `robokudo`, and ROS synchronizers.

**Contract (Docstring):** Create a new tracker from a world.

**Parameters:**
- `world`: `World` — A world instance that will be used as a backup to look for world entities.

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `MissingWorldError`
- Raises: `MissingWorldError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 7, dynamic: 1, tests: 59)
- Cross-package callers: `cramph/src/cramph/orm/model.py:161 (StatechartMapping.to_domain_object)`, `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:183 (ChildChoiceMessage.apply_to)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:299 (GiskardClientExecutor._take_over_result)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:318 (MotionServer.compile_goal)`, `robokudo/src/robokudo/io/storage.py:229 (Storage.decode_view_document)`, `robokudo/src/robokudo/io/storage.py:335 (Storage.load_annotations_from_mongo_in_cas)` (+1 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:209 (fetch_world_from_service)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:242 (join_shared_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:89 (Synchronizer.build_message)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:381 (AddSemanticAnnotationModification.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:437 (RemoveSemanticAnnotationModification.revert)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:760 (AttributeUpdateModification.apply)` (+1 more)
- Test references: `test/conftest.py:310 (cylinder_bot_world)`, `test/conftest.py:499 (cylinder_bot_diff_world)`, `test/conftest.py:549 (world_with_urdf_factory)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:671 (test_an_action_is_sent_with_its_collision_allowances)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:2397 (test_a_carry_runs_where_the_statechart_was_received)` (+54 more)

#### `WorldEntityWithIDKwargsTracker._has_untracked`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:L71-L74`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py#L71-L74) (4 LOC)

```python
def _has_untracked(self, *, key: UUID) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `UUID` — A key no object was added for.

**Returns:** `bool` — Whether `_get_untracked` finds an object for the key.

**Implementation Details:**
- Key calls: `self._world.find_world_entity_with_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._has_untracked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._has_untracked`

#### `WorldEntityWithIDKwargsTracker._get_untracked`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py:L76-L88`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/world_entity_kwargs_tracker.py#L76-L88) (13 LOC)

```python
def _get_untracked(self, *, key: UUID, name: PrefixedName | None=None) -> WorldEntityWithID
```

**Explanation (Inherited from `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked`):** Finds an object that was not deserialized from the document, for trackers that
know another source of objects.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `key`: `UUID` — A key no object was added for.
- `name`: `PrefixedName | None` = `None` — The name the reference to the object went by.

**Returns:** `WorldEntityWithID` — The object for the key.

**Implementation Details:**
- Key calls: `WorldEntityWithIDNotInKwargs`, `self._world.find_world_entity_with_id`, `MissingWorldError`
- Raises: `MissingWorldError` (If the tracker has no world to look the entity up in.); `UntrackedObjectError` (If there is no such object.); `WorldEntityWithIDNotInKwargs` (If the world holds no entity with the id.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.deserialized_object_tracker.DeserializedObjectTracker._get_untracked`
