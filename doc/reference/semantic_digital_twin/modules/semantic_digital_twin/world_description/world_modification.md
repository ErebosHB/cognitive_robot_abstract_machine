[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.world_modification`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py) (890 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 18 classes, 1 top-level functions, 75 total functions/methods (74 active, 1 test-only, 0 unreferenced)

## Overview

Implements the command/event-sourcing log for structural world changes (`WorldModification` subclasses, `WorldModelModificationBlock`, and `@synchronized_attribute_modification`), enabling transactional replay, undo/revert, and cross-process world synchronization.

> **Module docstring:** Changes to the structure of a world, recorded so they can be replayed, reverted and
synchronized between worlds.

## Contents

- **Top-Level Functions:** [`synchronized_attribute_modification`](#synchronized_attribute_modification)
- **Classes:** [`WorldModification`](#class-worldmodification) (3 methods), [`WorldModificationWithWorldEntityReference`](#class-worldmodificationwithworldentityreference) (1 methods), [`AddKinematicStructureEntityModification`](#class-addkinematicstructureentitymodification) (5 methods), [`RemoveKinematicStructureEntityModification`](#class-removekinematicstructureentitymodification) (3 methods), [`AddConnectionModification`](#class-addconnectionmodification) (5 methods), [`RemoveConnectionModification`](#class-removeconnectionmodification) (3 methods), [`AddDegreeOfFreedomModification`](#class-adddegreeoffreedommodification) (5 methods), [`RemoveDegreeOfFreedomModification`](#class-removedegreeoffreedommodification) (3 methods), [`AddSemanticAnnotationModification`](#class-addsemanticannotationmodification) (6 methods), [`RemoveSemanticAnnotationModification`](#class-removesemanticannotationmodification) (5 methods), [`AddWorldSimulatorPropertyModification`](#class-addworldsimulatorpropertymodification) (3 methods), [`RemoveWorldSimulatorPropertyModification`](#class-removeworldsimulatorpropertymodification) (3 methods), [`AddActuatorModification`](#class-addactuatormodification) (5 methods), [`RemoveActuatorModification`](#class-removeactuatormodification) (3 methods), [`WorldModelModificationBlock`](#class-worldmodelmodificationblock) (7 methods), [`DegreeOfFreedomHardwareInterfaceValue`](#class-degreeoffreedomhardwareinterfacevalue) (0 methods), [`SetDofHasHardwareInterface`](#class-setdofhashardwareinterface) (5 methods), [`AttributeUpdateModification`](#class-attributeupdatemodification) (8 methods)

## Top-Level Functions

### `synchronized_attribute_modification`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L843-L890`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L843-L890) (48 LOC)

```python
def synchronized_attribute_modification(func)
```

**Explanation:** Method decorator for `WorldEntityWithID` mutators that automatically captures before/after JSON snapshots and appends an `AttributeUpdateModification` diff to the world's active `WorldModelModificationBlock`. Enforces that mutations occur inside an open `world.modify_world()` context so attribute updates are synchronized across worlds and reversible.

**Contract (Docstring):** Decorator to synchronize attribute modifications.

Ensures that any modifications to the attributes of an instance of WorldEntityWithID are properly recorded and any
resultant changes are appended to the current model modification block in the world model manager. Keeps track of
the pre- and post-modification states of the object to compute the differences and maintain a log of updates.

> **Warning:**
    This only works for WorldEntityWithID which are also completely JSONSerializable without any many-to-many/one objects
    out side of other WorldEntityWithID

**Parameters:**
- `func`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:173 (CollisionManager.add_default_rule)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:177 (CollisionManager.extend_default_rules)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:181 (CollisionManager.add_ignore_collision_rule)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:266 (CollisionManager.extend_max_avoided_bodies_rules)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:318 (AbstractRobotPart.add_joint_state)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:706 (IsStorageSpace.add_object)` (+6 more)
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:933 (TestAnnotation.update_value)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:937 (TestAnnotation.update_entity)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:941 (TestAnnotation.add_to_list)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:945 (TestAnnotation.remove_from_list)`

#### `synchronized_attribute_modification.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L857-L888`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L857-L888) (32 LOC)

```python
@wraps(func)
def wrapper(self: WorldEntityWithID, *args: Any, **kwargs: Any) -> Any
```

**Explanation:** Wrapper returned by `synchronized_attribute_modification`: verifies `self._world._model_manager.has_open_modification` (raising `MissingWorldModificationContextError` otherwise), serializes `self` before and after calling `func`, computes `shallow_diff_json`, and appends an `AttributeUpdateModification` to `current_model_modification_block`.

**Contract (Docstring):** Call `func` and record the attributes it changed as an
`AttributeUpdateModification` of the entity's world.

**Parameters:**
- `*args`: `Any`
- `**kwargs`: `Any`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `current_model_modification_block.append`, `AttributeUpdateModification.from_kwargs`, `to_json`, `self._world.get_world_model_manager`, `shallow_diff_json`, `tracker.create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`, `func`, `MissingWorldModificationContextError`
- Raises: `MissingWorldModificationContextError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `synchronized_attribute_modification` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `WorldModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L53-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L53-L89) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 17 prod, 0 test

An abstract base class representing a modification to the world which may be
synchronized.

#### `WorldModification.apply`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L60-L65`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L60-L65) (6 LOC)

```python
@abstractmethod
def apply(self, *, world: World) -> None
```

**Explanation:** Apply this change to the given world.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_modification.AddKinematicStructureEntityModification.apply`, `semantic_digital_twin.world_description.world_modification.RemoveKinematicStructureEntityModification.apply`, `semantic_digital_twin.world_description.world_modification.AddConnectionModification.apply`, `semantic_digital_twin.world_description.world_modification.RemoveConnectionModification.apply`, `semantic_digital_twin.world_description.world_modification.AddDegreeOfFreedomModification.apply`, `semantic_digital_twin.world_description.world_modification.RemoveDegreeOfFreedomModification.apply`, `semantic_digital_twin.world_description.world_modification.AddSemanticAnnotationModification.apply`, `semantic_digital_twin.world_description.world_modification.RemoveSemanticAnnotationModification.apply` (+6 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`

#### `WorldModification.revert`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L68-L77`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L68-L77) (10 LOC)

```python
@abstractmethod
def revert(self, *, world: World) -> None
```

**Explanation:** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_modification.AddKinematicStructureEntityModification.revert`, `semantic_digital_twin.world_description.world_modification.RemoveKinematicStructureEntityModification.revert`, `semantic_digital_twin.world_description.world_modification.AddConnectionModification.revert`, `semantic_digital_twin.world_description.world_modification.RemoveConnectionModification.revert`, `semantic_digital_twin.world_description.world_modification.AddDegreeOfFreedomModification.revert`, `semantic_digital_twin.world_description.world_modification.RemoveDegreeOfFreedomModification.revert`, `semantic_digital_twin.world_description.world_modification.AddSemanticAnnotationModification.revert`, `semantic_digital_twin.world_description.world_modification.RemoveSemanticAnnotationModification.revert` (+6 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`

#### `WorldModification.from_kwargs`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L81-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L81-L89) (9 LOC)

```python
@classmethod
@abstractmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation:** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_modification.AddKinematicStructureEntityModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.RemoveKinematicStructureEntityModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.AddConnectionModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.RemoveConnectionModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.AddDegreeOfFreedomModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.RemoveDegreeOfFreedomModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.AddSemanticAnnotationModification.from_kwargs`, `semantic_digital_twin.world_description.world_modification.RemoveSemanticAnnotationModification.from_kwargs` (+6 more)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

### Class `WorldModificationWithWorldEntityReference`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L93-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L93-L111) | **Bases:** `WorldModification`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 5 prod, 0 test

An abstract base class representing a modification to the world which may be
synchronized, and which contains a reference to an entity in the world, as those
cases may sometimes be treated differently (see World.__deepcopy__).

#### `WorldModificationWithWorldEntityReference.update_reference_for_world`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L101-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L101-L111) (11 LOC)

```python
@abstractmethod
def update_reference_for_world(self, world: World) -> Self
```

**Explanation:** Update the reference to the entity in the world to point to the corresponding
entity in the given world.

This is used when applying modifications to a copied world, to ensure that the
references in the modifications point to the entities in the copied world rather
than the original world.

**Parameters:**
- `world`: `World` — The world to update the reference for.

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_modification.AddKinematicStructureEntityModification.update_reference_for_world`, `semantic_digital_twin.world_description.world_modification.AddConnectionModification.update_reference_for_world`, `semantic_digital_twin.world_description.world_modification.AddDegreeOfFreedomModification.update_reference_for_world`, `semantic_digital_twin.world_description.world_modification.AddActuatorModification.update_reference_for_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:629 (WorldModelModificationBlock.update_references_for_world_and_apply)`

### Class `AddKinematicStructureEntityModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L115-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L115-L159) | **Bases:** `WorldModificationWithWorldEntityReference` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 11 test

Addition of a body to the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_structure_entity` | `KinematicStructureEntity` | *(required)* | The body that was added. |
| `original_kinematic_structure_entity_id` | `UUID \| None` | `field(default=None)` | The ID of the body when this block was created.  This is used to ensure the KinematicStructureEntity sent is the same as the one that was originally added. This should always be the case, but if for some reason its not it will be annoying to debug, and this check should be cheap anyways. |

#### `AddKinematicStructureEntityModification.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L136-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L136-L137) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that caches `self.original_kinematic_structure_entity_id = self.kinematic_structure_entity.id` for serialization and revert tracking.

**Implementation Details:**
- Mutates state: `self.original_kinematic_structure_entity_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AddKinematicStructureEntityModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L140-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L140-L141) (2 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `AddKinematicStructureEntityModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L143-L153`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L143-L153) (11 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_kinematic_structure_entity`, `MismatchingIDsInWorldModification`
- Raises: `MismatchingIDsInWorldModification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1816 (MujocoScrewAxisJointConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2945 (assert_rebuilds_to_same_structure)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)` (+3 more)

#### `AddKinematicStructureEntityModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L155-L156`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L155-L156) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `AddKinematicStructureEntityModification.update_reference_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L158-L159`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L158-L159) (2 LOC)

```python
def update_reference_for_world(self, world: World) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`):** Update the reference to the entity in the world to point to the corresponding
entity in the given world.

This is used when applying modifications to a copied world, to ensure that the
references in the modifications point to the entities in the copied world rather
than the original world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to update the reference for.

**Returns:** `Self` — Returns `self.__class__(self.kinematic_structure_entity.copy_for_world(world))`.

**Implementation Details:**
- Key calls: `self.__class__`, `self.kinematic_structure_entity.copy_for_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:629 (WorldModelModificationBlock.update_references_for_world_and_apply)`

### Class `RemoveKinematicStructureEntityModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L163-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L163-L191) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Removal of a body from the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_structure_id` | `UUID` | *(required)* | The UUID of the body that was removed. |
| `kinematic_structure_entity` | `KinematicStructureEntity \| None` | `field(default=None, repr=False)` | The body that was removed, kept so this modification can be reverted. |

#### `RemoveKinematicStructureEntityModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L181-L183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L181-L183) (3 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `RemoveKinematicStructureEntityModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L185-L188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L185-L188) (4 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_kinematic_structure_entity`, `world.get_kinematic_structure_entity_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2945 (assert_rebuilds_to_same_structure)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)` (+3 more)

#### `RemoveKinematicStructureEntityModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L190-L191`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L190-L191) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

### Class `AddConnectionModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L195-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L195-L232) | **Bases:** `WorldModificationWithWorldEntityReference` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 8 test

Addition of a connection to the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `Connection` | *(required)* | The connection that was added. |
| `original_child_id` | `UUID \| None` | `field(default=None)` |  |
| `original_parent_id` | `UUID \| None` | `field(default=None)` |  |

#### `AddConnectionModification.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L208-L210`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L208-L210) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that records `self.original_child_id` and `self.original_parent_id` from `self.connection` for later replay and undo.

**Implementation Details:**
- Mutates state: `self.original_child_id`, `self.original_parent_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AddConnectionModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L213-L214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L213-L214) (2 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `AddConnectionModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L216-L226`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L216-L226) (11 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_connection`, `self.connection.copy_for_world`, `MismatchingIDsInWorldModification`
- Raises: `MismatchingIDsInWorldModification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1816 (MujocoScrewAxisJointConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2945 (assert_rebuilds_to_same_structure)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)` (+3 more)

#### `AddConnectionModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L228-L229`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L228-L229) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_connection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `AddConnectionModification.update_reference_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L231-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L231-L232) (2 LOC)

```python
def update_reference_for_world(self, world: World) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`):** Update the reference to the entity in the world to point to the corresponding
entity in the given world.

This is used when applying modifications to a copied world, to ensure that the
references in the modifications point to the entities in the copied world rather
than the original world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to update the reference for.

**Returns:** `Self` — Returns `self.__class__(self.connection.copy_for_world(world))`.

**Implementation Details:**
- Key calls: `self.__class__`, `self.connection.copy_for_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:629 (WorldModelModificationBlock.update_references_for_world_and_apply)`

### Class `RemoveConnectionModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L236-L267`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L236-L267) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Removal of a connection from the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent_id` | `UUID` | *(required)* | The UUID of the parent body of the removed connection. |
| `child_id` | `UUID` | *(required)* | The UUIDs of the entities connected by the removed connection. |
| `connection` | `Connection \| None` | `field(default=None, repr=False)` | The connection that was removed, kept so this modification can be reverted. |

#### `RemoveConnectionModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L257-L259`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L257-L259) (3 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `RemoveConnectionModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L261-L264`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L261-L264) (4 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_connection`, `world.get_connection`, `world.get_kinematic_structure_entity_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 8)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2945 (assert_rebuilds_to_same_structure)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)` (+3 more)

#### `RemoveConnectionModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L266-L267`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L266-L267) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_connection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

### Class `AddDegreeOfFreedomModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L271-L303`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L271-L303) | **Bases:** `WorldModificationWithWorldEntityReference` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

Addition of a degree of freedom to the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degree_of_freedom` | `DegreeOfFreedom` | *(required)* | The degree of freedom that was added. |
| `original_degree_of_freedom_id` | `UUID \| None` | `field(default=None)` |  |

#### `AddDegreeOfFreedomModification.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L283-L284`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L283-L284) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that caches `self.original_degree_of_freedom_id = self.degree_of_freedom.id` for serialization and revert tracking.

**Implementation Details:**
- Mutates state: `self.original_degree_of_freedom_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AddDegreeOfFreedomModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L287-L288`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L287-L288) (2 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `AddDegreeOfFreedomModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L290-L297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L290-L297) (8 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_degree_of_freedom`, `MismatchingIDsInWorldModification`
- Raises: `MismatchingIDsInWorldModification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 7)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:252 (ConnectionModificationTestCase.test_duplicate_name_modification_serialization)` (+2 more)

#### `AddDegreeOfFreedomModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L299-L300`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L299-L300) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_degree_of_freedom`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `AddDegreeOfFreedomModification.update_reference_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L302-L303`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L302-L303) (2 LOC)

```python
def update_reference_for_world(self, world: World) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`):** Update the reference to the entity in the world to point to the corresponding
entity in the given world.

This is used when applying modifications to a copied world, to ensure that the
references in the modifications point to the entities in the copied world rather
than the original world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to update the reference for.

**Returns:** `Self` — Returns `self.__class__(self.degree_of_freedom.copy_for_world(world))`.

**Implementation Details:**
- Key calls: `self.__class__`, `self.degree_of_freedom.copy_for_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:629 (WorldModelModificationBlock.update_references_for_world_and_apply)`

### Class `RemoveDegreeOfFreedomModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L307-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L307-L347) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Removal of a degree of freedom from the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degree_of_freedom_id` | `UUID` | *(required)* | The UUID of the degree of freedom that was removed. |
| `degree_of_freedom` | `DegreeOfFreedom \| None` | `field(default=None, repr=False)` | The degree of freedom that was removed, kept so this modification can be reverted. |
| `state_before_removal` | `npt.NDArray[np.float64] \| None` | `field(default=None, repr=False)` | The position and derivatives the degree of freedom had when it was removed, given back to it when this modification is reverted. |

#### `RemoveDegreeOfFreedomModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L331-L337`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L331-L337) (7 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`, `dof._world.state[dof.id].data.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `RemoveDegreeOfFreedomModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L339-L342`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L339-L342) (4 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_degree_of_freedom`, `world.get_degree_of_freedom_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 7)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:252 (ConnectionModificationTestCase.test_duplicate_name_modification_serialization)` (+2 more)

#### `RemoveDegreeOfFreedomModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L344-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L344-L347) (4 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_degree_of_freedom`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

### Class `AddSemanticAnnotationModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L351-L407`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L351-L407) | **Bases:** `WorldModification`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Addition of a semantic annotation, held as its JSON so that it can be rebuilt in
another world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_json` | `JSONData` | *(required)* |  |
| `semantic_annotation_id` | `UUID \| None` | `field(default=None)` | The ID of the semantic annotation that was added, kept so this modification can be reverted. |

#### `AddSemanticAnnotationModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L366-L371`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L366-L371) (6 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `AddSemanticAnnotationModification.from_domain_object`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L374-L378`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L374-L378) (5 LOC)

```python
@classmethod
def from_domain_object(cls, domain_object: SemanticAnnotation)
```

**Explanation:** Factory classmethod that creates an `AddSemanticAnnotationModification` by serializing `domain_object` with `to_json(domain_object)` and storing its `id`. Currently only exercised in tests.

**Parameters:**
- `domain_object`: `SemanticAnnotation`

**Implementation Details:**
- Key calls: `cls`, `to_json`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:203 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:204 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:568 (test_revert_add_semantic_annotation)`

#### `AddSemanticAnnotationModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L380-L385`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L380-L385) (6 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_semantic_annotation`, `from_json`, `tracker.create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 7)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:252 (ConnectionModificationTestCase.test_duplicate_name_modification_serialization)` (+2 more)

#### `AddSemanticAnnotationModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L387-L390`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L387-L390) (4 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_semantic_annotation`, `world.get_semantic_annotation_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `AddSemanticAnnotationModification.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L395-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L395-L400) (6 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:715 (SetDofHasHardwareInterface.to_json)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:302 (test_connection_t_child_expression_survives_json_roundtrip)`

#### `AddSemanticAnnotationModification._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L403-L407`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L403-L407) (5 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `RemoveSemanticAnnotationModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L411-L455`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L411-L455) | **Bases:** `WorldModification`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Removal of a semantic annotation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_id` | `UUID` | *(required)* |  |
| `semantic_annotation_json` | `JSONData \| None` | `field(default=None)` | The semantic annotation that was removed, kept so this modification can be reverted. |

#### `RemoveSemanticAnnotationModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L424-L429`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L424-L429) (6 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `RemoveSemanticAnnotationModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L431-L434`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L431-L434) (4 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_semantic_annotation`, `world.get_semantic_annotation_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 9)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:219 (ConnectionModificationTestCase.test_semantic_annotation_modifications)` (+4 more)

#### `RemoveSemanticAnnotationModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L436-L441`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L436-L441) (6 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_semantic_annotation`, `from_json`, `tracker.create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `RemoveSemanticAnnotationModification.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L443-L448`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L443-L448) (6 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:715 (SetDofHasHardwareInterface.to_json)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:302 (test_connection_t_child_expression_survives_json_roundtrip)`

#### `RemoveSemanticAnnotationModification._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L451-L455`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L451-L455) (5 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `AddWorldSimulatorPropertyModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L459-L477`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L459-L477) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Addition of a simulator property to the world itself, such as a MuJoCo tendon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator_property` | `SimulatorAdditionalProperty` | *(required)* | The property that was added. |

#### `AddWorldSimulatorPropertyModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L470-L471`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L470-L471) (2 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `AddWorldSimulatorPropertyModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L473-L474`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L473-L474) (2 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_simulator_property`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:252 (test_world_property_addition_survives_json)`

#### `AddWorldSimulatorPropertyModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L476-L477`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L476-L477) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_simulator_property`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`

### Class `RemoveWorldSimulatorPropertyModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L481-L499`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L481-L499) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Removal of a simulator property from the world itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `simulator_property` | `SimulatorAdditionalProperty` | *(required)* | The property that was removed. |

#### `RemoveWorldSimulatorPropertyModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L492-L493`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L492-L493) (2 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `RemoveWorldSimulatorPropertyModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L495-L496`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L495-L496) (2 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_simulator_property`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`

#### `RemoveWorldSimulatorPropertyModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L498-L499`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L498-L499) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_simulator_property`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`

### Class `AddActuatorModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L503-L558`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L503-L558) | **Bases:** `WorldModificationWithWorldEntityReference` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Addition of an actuator, together with the degrees of freedom it drives.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `actuator` | `Actuator` | *(required)* | The actuator that was added. |
| `original_actuator_id` | `UUID \| None` | `field(default=None)` | The id the actuator had when it was added, checked again when this modification is applied. |
| `degree_of_freedom_ids` | `list[UUID]` | `field(default_factory=list)` | The ids of the degrees of freedom the actuator drives, attached to an actuator that drives none when this modification is applied. |

#### `AddActuatorModification.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L525-L534`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L525-L534) (10 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Record the id of the actuator and, unless given, the ids of the degrees of
freedom it drives now.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.degree_of_freedom_ids`, `self.original_actuator_id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AddActuatorModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L537-L538`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L537-L538) (2 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `AddActuatorModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L540-L552`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L540-L552) (13 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_actuator`, `self.actuator.add_dof`, `world.get_degree_of_freedom_by_id`, `MismatchingIDsInWorldModification`
- Raises: `MismatchingIDsInWorldModification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1816 (MujocoScrewAxisJointConverter._post_convert)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`

#### `AddActuatorModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L554-L555`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L554-L555) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_actuator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`

#### `AddActuatorModification.update_reference_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L557-L558`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L557-L558) (2 LOC)

```python
def update_reference_for_world(self, world: World) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`):** Update the reference to the entity in the world to point to the corresponding
entity in the given world.

This is used when applying modifications to a copied world, to ensure that the
references in the modifications point to the entities in the copied world rather
than the original world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to update the reference for.

**Returns:** `Self` — Returns `self.__class__(actuator=self.actuator.copy_for_world(world))`.

**Implementation Details:**
- Key calls: `self.__class__`, `self.actuator.copy_for_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModificationWithWorldEntityReference.update_reference_for_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:629 (WorldModelModificationBlock.update_references_for_world_and_apply)`

### Class `RemoveActuatorModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L562-L583`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L562-L583) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Removal of an actuator.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `actuator_id` | `UUID` | *(required)* |  |
| `actuator` | `Actuator \| None` | `field(default=None, repr=False)` | The actuator that was removed, kept so this modification can be reverted. |

#### `RemoveActuatorModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L575-L577`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L575-L577) (3 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `RemoveActuatorModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L579-L580`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L579-L580) (2 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.remove_actuator`, `world.get_actuator_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 7)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:252 (ConnectionModificationTestCase.test_duplicate_name_modification_serialization)` (+2 more)

#### `RemoveActuatorModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L582-L583`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L582-L583) (2 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.add_actuator`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

### Class `WorldModelModificationBlock`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L587-L643`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L587-L643) | **Decorators:** `@dataclass` | **Class references:** 19 prod, 6 test

A sequence of WorldModelModifications that were applied to the world within one
`with world.modify_world()` context.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modifications` | `list[WorldModification]` | `field(default_factory=list)` | The list of modifications to apply to the world. |

#### `WorldModelModificationBlock.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L598-L605`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L598-L605) (8 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation:** Apply all modifications in this block, in the order they were made.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `modification.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 7)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:447 (WorldSynchronizer._apply_model)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:252 (ConnectionModificationTestCase.test_duplicate_name_modification_serialization)` (+2 more)

#### `WorldModelModificationBlock.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L607-L615`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L607-L615) (9 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation:** Revert all modifications in this block, most recently applied first, restoring
the world to the state it was in before this block was applied.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `reversed`, `modification.revert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 13)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `WorldModelModificationBlock.update_references_for_world_and_apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L617-L631`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L617-L631) (15 LOC)

```python
def update_references_for_world_and_apply(self, *, world: World) -> None
```

**Explanation:** Iterates through every `modification` in `self.modifications`, rebinding any `WorldModificationWithWorldEntityReference` to `world` via `update_reference_for_world(world)` before invoking `modification.apply(world=world)`. Used when synchronizing or replaying modification blocks onto another `World` instance.

**Contract (Docstring):** Update the references in the modifications to point to the corresponding
entities in the given world, and then apply the modifications to the world. This
is used when applying modifications to a copied world, to ensure that the
references in the modifications point to the entities in the copied world rather
than the original world.

**Parameters:**
- `world`: `World` — The world to update the references for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `modification.update_reference_for_world`, `modification.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/plans/underspecified.py:621 (ActionTrial._catch_up)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2761 (World.__deepcopy__)`

#### `WorldModelModificationBlock.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L633-L634`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L633-L634) (2 LOC)

```python
def __iter__(self)
```

**Explanation:** Returns an iterator over `self.modifications`.

**Implementation Details:**
- Key calls: `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldModelModificationBlock.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L636-L637`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L636-L637) (2 LOC)

```python
def __getitem__(self, item)
```

**Explanation:** Returns the modification at index/slice `item` from `self.modifications`.

**Parameters:**
- `item`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldModelModificationBlock.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L639-L640`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L639-L640) (2 LOC)

```python
def __len__(self)
```

**Explanation:** Returns the number of recorded modifications (`len(self.modifications)`) in this block.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WorldModelModificationBlock.append`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L642-L643`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L642-L643) (2 LOC)

```python
def append(self, modification: WorldModification)
```

**Explanation:** Appends a `WorldModification` to `self.modifications` while a `modify_world()` transaction is open.

**Parameters:**
- `modification`: `WorldModification`

**Implementation Details:**
- Key calls: `self.modifications.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:772 (AttributeUpdateModification.apply)`

### Class `DegreeOfFreedomHardwareInterfaceValue`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L647-L660`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L647-L660) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

The `has_hardware_interface` flag one degree of freedom had at some point in time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degree_of_freedom_id` | `UUID` | *(required)* | The UUID of the degree of freedom. |
| `has_hardware_interface` | `bool` | *(required)* | Whether the degree of freedom had a hardware interface. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SetDofHasHardwareInterface`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L664-L731`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L664-L731) | **Bases:** `WorldModification` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Change of whether degrees of freedom have a hardware interface.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `degree_of_freedom_ids` | `list[UUID]` | *(required)* |  |
| `value` | `bool` | *(required)* |  |
| `previous_values` | `list[DegreeOfFreedomHardwareInterfaceValue]` | `field(default_factory=list)` | The `has_hardware_interface` value of every affected degree of freedom before this modification was applied, kept so this modification can be reverted. |

#### `SetDofHasHardwareInterface.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L680-L687`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L680-L687) (8 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.set_dofs_has_hardware_interface`, `world.get_degree_of_freedom_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 7)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:1940 (World.merge_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:605 (WorldModelModificationBlock.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:631 (WorldModelModificationBlock.update_references_for_world_and_apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:174 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:192 (ConnectionModificationTestCase.test_many_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:210 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:209 (ConnectionModificationTestCase.test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:252 (ConnectionModificationTestCase.test_duplicate_name_modification_serialization)` (+2 more)

#### `SetDofHasHardwareInterface.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L689-L697`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L689-L697) (9 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.revert`):** Apply the inverse of this change to the given world, restoring it to the state
it was in before this modification was applied.

Like `apply`, reverting a modification is itself recorded in the world's
modification history, so the history retains a full account of what happened.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `dofs_by_previous_value.items`, `world.set_dofs_has_hardware_interface`, `world.get_degree_of_freedom_by_id`, `dofs_by_previous_value.setdefault(previous_value.has_hardware_interface, []).append`, `dofs_by_previous_value.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 13)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:2876 (World.rollback_modification_blocks)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+8 more)

#### `SetDofHasHardwareInterface.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L700-L711`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L700-L711) (12 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`, `DegreeOfFreedomHardwareInterfaceValue`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:427 (atomic_world_modification._decorate.wrapper)`

#### `SetDofHasHardwareInterface.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L713-L721`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L713-L721) (9 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes `SetDofHasHardwareInterface` to JSON, including `degree_of_freedom_ids`, the target boolean `value`, and `previous_values` (needed for reverting the modification).

**Parameters:**
- `**kwargs`

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:302 (test_connection_t_child_expression_survives_json_roundtrip)`

#### `SetDofHasHardwareInterface._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L724-L731`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L724-L731) (8 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Reconstructs a `SetDofHasHardwareInterface` modification from JSON by deserializing `degree_of_freedom_ids`, `value`, and `previous_values` via `from_json`.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Framework lifecycle / serialization / visitor / exception hook on active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `AttributeUpdateModification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L735-L840`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L735-L840) | **Bases:** `WorldModification`, `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 13 test

An update to one or more attributes of an entity in the world.

This is used when decorating a method with  @synchronized_attribute_modification

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `entity_id` | `UUID` | *(required)* | The UUID of the entity that was updated. |
| `updated_kwargs_json_list` | `list[JSONAttributeDiff]` | *(required)* | The list of attribute names and their new values. |

#### `AttributeUpdateModification.from_kwargs`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L753-L757`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L753-L757) (5 LOC)

```python
@classmethod
def from_kwargs(cls, *, kwargs: dict[str, Any]) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`):** Factory to construct this change from the kwargs of its corresponding method in World decorated with
`atomic_world_modification(modification=cls)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `kwargs`: `dict[str, Any]` — The kwargs of the function call.

**Returns:** `Self` — A new instance.

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.from_kwargs`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:880 (synchronized_attribute_modification.wrapper)`

#### `AttributeUpdateModification.apply`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L759-L772`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L759-L772) (14 LOC)

```python
def apply(self, *, world: World) -> None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_modification.WorldModification.apply`):** Apply this change to the given world.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world._model_manager.current_model_modification_block.append`, `getattr`, `isinstance`, `self._apply_to_list`, `self._resolve_item`, `from_json`, `setattr`, `world.get_world_entity_with_id_by_id`, `tracker.create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 12)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.apply`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:779 (AttributeUpdateModification.revert)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1044 (test_attribute_update_modification_apply_direct)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1054 (test_attribute_update_modification_apply_direct)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1064 (test_attribute_update_modification_apply_direct)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1076 (test_attribute_update_modification_apply_direct)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2945 (assert_rebuilds_to_same_structure)` (+7 more)

#### `AttributeUpdateModification.revert`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L774-L779`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L774-L779) (6 LOC)

```python
def revert(self, *, world: World) -> None
```

**Explanation:** Apply `inverse`, so that the inverse is what the history records and what
a synchronized world receives, as for every other modification.

**Parameters:**
- `world`: `World` — The world to modify.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.inverse().apply`, `self.inverse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 14)
- Overrides: `semantic_digital_twin.world_description.world_modification.WorldModification.revert`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:615 (WorldModelModificationBlock.revert)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:389 (test_revert_add_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:409 (test_revert_remove_kinematic_structure_entity)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:434 (test_revert_add_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:468 (test_revert_remove_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:510 (test_revert_add_degree_of_freedom)` (+9 more)

#### `AttributeUpdateModification.inverse`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L781-L795`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L781-L795) (15 LOC)

```python
def inverse(self) -> AttributeUpdateModification
```

**Explanation:** Implementation defined in source.

**Returns:** `AttributeUpdateModification` — The update that gives the attributes back the values this one replaced.

**Implementation Details:**
- Key calls: `AttributeUpdateModification`, `JSONAttributeDiff`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:779 (AttributeUpdateModification.revert)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:1313 (TestCartesianTasks.test_grasp_frame_orientation)`, `test/robokudo_test/test_static_object_detector.py:191 (test_body_detection_transforms_offset_bounding_box_into_camera_frame)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:241 (test_tool_frame_goal_applies_the_end_effectors_own_orientation)`, `test/semantic_digital_twin_test/test_robots/test_end_effector_grasps.py:285 (test_the_held_grasp_is_turned_the_way_the_gripper_faces)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:529 (TestFactories.test_door_mounts_on_a_hinge_opposite_its_handle)` (+3 more)

#### `AttributeUpdateModification._apply_to_list`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L797-L814`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L797-L814) (18 LOC)

```python
def _apply_to_list(self, world: World, current_value: list[Any], diff: JSONAttributeDiff, **kwargs)
```

**Explanation:** Applies a `JSONAttributeDiff` to a list-valued entity attribute `current_value` by deserializing `diff.removed_values` and `diff.added_values`, resolving any `UUID` entries into live world entities via `_resolve_item`, and delegating mutation to `diff.apply_to_list`.

**Parameters:**
- `world`: `World`
- `current_value`: `list[Any]`
- `diff`: `JSONAttributeDiff`
- `**kwargs`

**Implementation Details:**
- Key calls: `diff.apply_to_list`, `self._resolve_item`, `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:766 (AttributeUpdateModification.apply)`

#### `AttributeUpdateModification._resolve_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L816-L819`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L816-L819) (4 LOC)

```python
def _resolve_item(self, world: World, item: Any)
```

**Explanation:** Resolves a deserialized diff value `item`: if it is a `UUID`, looks up and returns the corresponding entity via `world.get_world_entity_with_id_by_id(item)`; otherwise returns `item` unchanged.

**Parameters:**
- `world`: `World`
- `item`: `Any`

**Implementation Details:**
- Key calls: `isinstance`, `world.get_world_entity_with_id_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:768 (AttributeUpdateModification.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:811 (AttributeUpdateModification._apply_to_list)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:807 (AttributeUpdateModification._apply_to_list)`

#### `AttributeUpdateModification.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L824-L831`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L824-L831) (8 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:715 (SetDofHasHardwareInterface.to_json)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:302 (test_connection_t_child_expression_survives_json_roundtrip)`

#### `AttributeUpdateModification._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:L834-L840`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py#L834-L840) (7 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
