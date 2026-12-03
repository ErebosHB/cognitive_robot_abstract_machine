[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.world_descriptor_bootstrap`

- **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py) (233 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Implements `WorldDescriptorBootstrapAnnotator`, which loads a named `BaseWorldDescriptor` from a ROS/Python package and merges its `semantic_digital_twin` entities into the shared runtime `self.world`. Tracks exact entity, connection, DOF, and semantic-annotation deltas (`_MergedDescriptorEntities`) so descriptors can be cleanly replaced on reload.

> **Module docstring:** Bootstrap static world descriptor content into the shared world.

## Contents

- **Classes:** [`_WorldEntitySnapshot`](#class-_worldentitysnapshot) (0 methods), [`_MergedDescriptorEntities`](#class-_mergeddescriptorentities) (2 methods), [`WorldDescriptorBootstrapAnnotator`](#class-worlddescriptorbootstrapannotator) (6 methods), [`WorldDescriptorBootstrapAnnotator.Descriptor`](#class-worlddescriptorbootstrapannotatordescriptor) (0 methods), [`WorldDescriptorBootstrapAnnotator.Descriptor.Parameters`](#class-worlddescriptorbootstrapannotatordescriptorparameters) (1 methods)

## Classes

### Class `_WorldEntitySnapshot`

**Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L21-L29`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L21-L29) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Entity IDs present in the runtime world before a descriptor merge.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_structure_entity_ids` | `set[UUID]` | `field(default_factory=set)` |  |
| `connection_object_ids` | `set[int]` | `field(default_factory=set)` |  |
| `degree_of_freedom_ids` | `set[UUID]` | `field(default_factory=set)` |  |
| `semantic_annotation_ids` | `set[UUID]` | `field(default_factory=set)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `_MergedDescriptorEntities`

**Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L33-L61`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L33-L61) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Entities that were added by the last descriptor merge.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `kinematic_structure_entity_ids` | `set[UUID]` | `field(default_factory=set)` |  |
| `connections` | `list[Any]` | `field(default_factory=list)` |  |
| `degree_of_freedom_ids` | `set[UUID]` | `field(default_factory=set)` |  |
| `semantic_annotation_ids` | `set[UUID]` | `field(default_factory=set)` |  |

#### `_MergedDescriptorEntities.clear`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L43-L50`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L43-L50) (8 LOC)

```python
def clear(self) -> None
```

**Explanation:** Forget tracked descriptor entities.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.semantic_annotation_ids.clear`, `self.degree_of_freedom_ids.clear`, `self.connections.clear`, `self.kinematic_structure_entity_ids.clear`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `_MergedDescriptorEntities.is_empty`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L52-L61`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L52-L61) (10 LOC)

```python
def is_empty(self) -> bool
```

**Explanation:** Return whether no descriptor entities are currently tracked.

**Returns:** `bool` — Returns `len(self.kinematic_structure_entity_ids) == 0 and len(self.connections) == 0 and (len(self.degree_of_freedom_ids) == 0) and (len(self.semantic_annotation_ids) == 0)`.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 2)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:148 (WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities)`, `robokudo/src/robokudo/world_descriptor.py:125 (BaseWorldDescriptor.__init__)`
- Test references: `test/robokudo_test/test_process.py:255 (TestPerceptionWorld.test_without_a_shared_world_perceives_into_an_empty_world_of_its_own)`, `test/robokudo_test/test_storage_roundtrip_pipeline.py:148 (TestStorageRoundtripPipeline.test_store_and_replay_sensor_data_roundtrip)`

### Class `WorldDescriptorBootstrapAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L64-L233`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L64-L233) | **Bases:** `BaseAnnotator` | **Class references:** 9 prod, 5 test

Augment the current shared world with descriptor-defined entities.

#### `WorldDescriptorBootstrapAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L86-L96`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L86-L96) (11 LOC)

```python
def __init__(self, name: str='WorldDescriptorBootstrap', descriptor: WorldDescriptorBootstrapAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the world descriptor bootstrap annotator.

**Parameters:**
- `name`: `str` = `'WorldDescriptorBootstrap'` — Name of the annotator instance
- `descriptor`: `WorldDescriptorBootstrapAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._last_augmented_world_id`, `self._merged_descriptor_entities`
- Key calls: `_MergedDescriptorEntities`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `WorldDescriptorBootstrapAnnotator._snapshot_world_entities`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L99-L112`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L99-L112) (14 LOC)

```python
@staticmethod
def _snapshot_world_entities(*, world: Any) -> _WorldEntitySnapshot
```

**Explanation:** Capture all entities present before merging a descriptor world.

**Parameters:**
- `world`: `Any`

**Returns:** `_WorldEntitySnapshot` — Returns `_WorldEntitySnapshot(kinematic_structure_entity_ids={entity.id for entity in world.kinematic_structure_entities}, connection_object_ids={id(connection) for connection in world.conn`.

**Implementation Details:**
- Key calls: `_WorldEntitySnapshot`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:204 (WorldDescriptorBootstrapAnnotator.augment_world)`

#### `WorldDescriptorBootstrapAnnotator._entities_added_since`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L115-L142`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L115-L142) (28 LOC)

```python
@staticmethod
def _entities_added_since(*, world: Any, before: _WorldEntitySnapshot) -> _MergedDescriptorEntities
```

**Explanation:** Computes the exact set difference between the current `world` contents and a prior `_WorldEntitySnapshot` across kinematic structure entity IDs, connection object identities, DOF IDs, and semantic annotation IDs, returning a `_MergedDescriptorEntities` record used for clean rollback on descriptor reload.

**Contract (Docstring):** Return entities that were added after a snapshot was taken.

**Parameters:**
- `world`: `Any`
- `before`: `_WorldEntitySnapshot`

**Returns:** `_MergedDescriptorEntities`

**Implementation Details:**
- Key calls: `_MergedDescriptorEntities`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:206 (WorldDescriptorBootstrapAnnotator.augment_world)`

#### `WorldDescriptorBootstrapAnnotator._remove_merged_descriptor_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L144-L186`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L144-L186) (43 LOC)

```python
def _remove_merged_descriptor_entities(self) -> None
```

**Explanation:** Removes only the entities previously injected by a world descriptor inside a `self.world.modify_world()` transaction, deleting semantic annotations, connections (in reverse order), degrees of freedom, and kinematic structure entities (in reverse order), then clears `_merged_descriptor_entities`. Wraps any failure in `WorldDescriptorBootstrapError`.

**Contract (Docstring):** Remove only the entities added by the previous descriptor merge.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._merged_descriptor_entities.clear`, `self.world.modify_world`, `list`, `self.world.remove_semantic_annotation`, `reversed`, `id`, `self.world.remove_connection`, `self.world.remove_degree_of_freedom`, `self.world.remove_kinematic_structure_entity`, `WorldDescriptorBootstrapError` (+1 more)
- Raises: `WorldDescriptorBootstrapError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:201 (WorldDescriptorBootstrapAnnotator.augment_world)`

#### `WorldDescriptorBootstrapAnnotator.augment_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L188-L214`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L188-L214) (27 LOC)

```python
def augment_world(self, *, world_descriptor: BaseWorldDescriptor) -> None
```

**Explanation:** Merges `world_descriptor.world` into the shared runtime `self.world`, skipping work if the same world object (`id(self.world)`) was already augmented and `reload_on_update` is `False`. When reloading, first removes previous descriptor-owned entities via `_remove_merged_descriptor_entities`, snapshots world entities before `merge_world`, records the added delta via `_entities_added_since`, and wraps failures in `WorldDescriptorBootstrapError`.

**Contract (Docstring):** Merge descriptor entities into the current shared world.

**Parameters:**
- `world_descriptor`: `BaseWorldDescriptor`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._last_augmented_world_id`, `self._merged_descriptor_entities`
- Key calls: `self._snapshot_world_entities`, `self.world.merge_world`, `self._entities_added_since`, `WorldDescriptorBootstrapError`, `self._remove_merged_descriptor_entities`, `self._merged_descriptor_entities.clear`, `id`
- Raises: `WorldDescriptorBootstrapError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:229 (WorldDescriptorBootstrapAnnotator.update)`

#### `WorldDescriptorBootstrapAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L216-L233`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L216-L233) (18 LOC)

```python
def update(self) -> Status
```

**Explanation:** Load descriptor world and merge it into the current world.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.augment_world`, `load_world_descriptor`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `WorldDescriptorBootstrapAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L69-L84`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L69-L84) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for world descriptor bootstrap.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldDescriptorBootstrapAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L74-L82`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L74-L82) | **Class references:** 1 prod, 0 test

Parameters for world descriptor bootstrap.

#### `WorldDescriptorBootstrapAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:L79-L82`](../../../../../../robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py#L79-L82) (4 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets default world-descriptor bootstrap settings: `world_descriptor_ros_package = "robokudo"`, `world_descriptor_name = "world_iai_kitchen20"`, and `reload_on_update = False` (augmenting a given world instance only once unless reloading is requested).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.reload_on_update`, `self.world_descriptor_name`, `self.world_descriptor_ros_package`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
