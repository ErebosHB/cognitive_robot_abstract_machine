[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.world_description.world_entity`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py) (1445 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 15 classes, 2 top-level functions, 91 total functions/methods (90 active, 0 test-only, 1 unreferenced)

## Overview

Defines the core world entity hierarchy (`WorldEntity`, `WorldEntityWithID`, `KinematicStructureEntity`, `Body`, `Region`, `SemanticAnnotation`, `Connection`, `Actuator`) with UUID-based identity, JSON cycle-safe serialization, world-copy rebinding, and semantic entity aggregation.

## Contents

- **Top-Level Functions:** [`_is_entity_semantic_annotation_or_iterable`](#_is_entity_semantic_annotation_or_iterable), [`_attr_values`](#_attr_values)
- **Classes:** [`WorldEntity`](#class-worldentity) (5 methods), [`WorldEntityWithID`](#class-worldentitywithid) (8 methods), [`ReferencedWorldEntity`](#class-referencedworldentity) (2 methods), [`WorldEntityReferenceWriter`](#class-worldentityreferencewriter) (1 methods), [`WorldEntityWithClassBasedID`](#class-worldentitywithclassbasedid) (1 methods), [`WorldEntityWithSimulatorProperties`](#class-worldentitywithsimulatorproperties) (0 methods), [`KinematicStructureEntity`](#class-kinematicstructureentity) (12 methods), [`GravityCompensation`](#class-gravitycompensation) (0 methods), [`Body`](#class-body) (6 methods), [`Region`](#class-region) (5 methods), [`SemanticAnnotation`](#class-semanticannotation) (15 methods), [`Connection`](#class-connection) (26 methods), [`Actuator`](#class-actuator) (4 methods), [`PositionServo`](#class-positionservo) (0 methods), [`VelocityServo`](#class-velocityservo) (1 methods)

## Top-Level Functions

### `_is_entity_semantic_annotation_or_iterable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1323-L1332`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1323-L1332) (10 LOC)

```python
def _is_entity_semantic_annotation_or_iterable(obj: object, aggregation_type: type[KinematicStructureEntity]) -> bool
```

**Explanation:** Determines if an object is a KinematicStructureEntity, a semantic annotation, or an
Iterable (excluding strings and bytes).

**Parameters:**
- `obj`: `object`
- `aggregation_type`: `type[KinematicStructureEntity]`

**Returns:** `bool` — Returns `isinstance(obj, (aggregation_type, SemanticAnnotation)) or (isinstance(obj, Iterable) and (not isinstance(obj, (str, bytes, bytearray))))`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1350 (_attr_values)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1367 (_attr_values)`

### `_attr_values`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1335-L1368`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1335-L1368) (34 LOC)

```python
def _attr_values(semantic_annotation: SemanticAnnotation, aggregation_type: type[GenericKinematicStructureEntity]) -> Iterable[object]
```

**Explanation:** Generator yielding public dataclass field values and non-aggregation `@property` values on `semantic_annotation` that satisfy `_is_entity_semantic_annotation_or_iterable` for `aggregation_type` (skipping private names and `kinematic_structure_entities`/`bodies`/`bodies_with_collision`/`regions`). Currently unreferenced in production code.

**Contract (Docstring):** Yields all dataclass fields and set properties of this semantic annotation.

Skips private fields (those starting with '_'), as well as the 'bodies' property.

**Parameters:**
- `semantic_annotation`: `SemanticAnnotation` — The semantic annotation to extract attributes from.
- `aggregation_type`: `type[GenericKinematicStructureEntity]`

**Returns:** `Iterable[object]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `inspect.getmembers`, `type`, `isinstance`, `name.startswith`, `getattr`, `_is_entity_semantic_annotation_or_iterable`, `fields`, `f.name.startswith`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `WorldEntity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L74-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L74-L141) | **Bases:** `Symbol`, `HasName[PrefixedName]` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 18 prod, 0 test

A class representing an entity in the world.

> **Warning:**
    The WorldEntity class is not meant to be instantiated directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_world` | `World \| None` | `field(default=None, repr=False, kw_only=True, hash=False)` | The backreference to the world this entity belongs to. |
| `_semantic_annotations` | `set[SemanticAnnotation]` | `field(default_factory=set, init=False, repr=False, hash=False)` | The semantic annotations this entity is part of. |
| `name` | `PrefixedName` | `field(default=None, kw_only=True, hash=False)` | The identifier for this world entity. |

#### `WorldEntity.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L99-L103`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L99-L103) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that assigns a fallback `PrefixedName` (`<ClassName>_<hash>`) if `self.name` is `None`, and automatically registers the entity via `self.add_to_world(world=self._world)` when `_world` is already supplied.

**Implementation Details:**
- Mutates state: `self.name`
- Key calls: `self.add_to_world`, `PrefixedName`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.__post_init__`, `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.__post_init__`, `semantic_digital_twin.adapters.rerun.RerunAdapter.__post_init__`, `semantic_digital_twin.adapters.ros.tf_publisher.TfPublisherModelCallback.__post_init__`, `semantic_digital_twin.adapters.ros.tf_publisher.TFPublisher.__post_init__`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_publisher.SpatialTypePublisher.__post_init__`, `semantic_digital_twin.adapters.ros.visualization.viz_marker.VizMarkerPublisher.__post_init__`, `semantic_digital_twin.adapters.ros.world_synchronizer.ModelReloadSynchronizer.__post_init__` (+16 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:157 (ModelChangeCallback.__post_init__)`

#### `WorldEntity.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L105-L111`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L105-L111) (7 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `WorldEntity` objects by checking `isinstance(other, type(self))` (returning `NotImplemented` on type mismatch so Python can fall back to the reflected operand) and comparing `hash(self) == hash(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `hash`, `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__eq__`

#### `WorldEntity.add_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L113-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L113-L127) (15 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Register this entity as part of the given world.

**Parameters:**
- `world`: `World` — The world this entity becomes part of.

**Implementation Details:**
- Mutates state: `self._world`
- Key calls: `hash`, `AlreadyBelongsToAWorldError`, `type`
- Raises: `AlreadyBelongsToAWorldError` (If this entity belongs to another world, which has to release it first. Re-registering it would leave it in the previous world's lookup table under a world it no longer reports.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.connections.ScrewAxisConnection.add_to_world`, `semantic_digital_twin.world_description.connections.Connection6DoF.add_to_world`, `semantic_digital_twin.world_description.connections.OmniDrive.add_to_world`, `semantic_digital_twin.world_description.connections.DifferentialDrive.add_to_world`, `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection.add_to_world`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection.add_to_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:755 (World.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1031 (World._add_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1072 (World._add_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1102 (World._add_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1171 (World._add_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1203 (World._add_actuator)` (+7 more)

#### `WorldEntity.remove_from_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L129-L131`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L129-L131) (3 LOC)

```python
def remove_from_world(self)
```

**Explanation:** Detaches this entity from its owning world by removing `hash(self)` from `self._world._world_entity_hash_table` and clearing `self._world` to `None`.

**Implementation Details:**
- Mutates state: `self._world`
- Key calls: `self._world._world_entity_hash_table.pop`, `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.remove_from_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1249 (World._remove_connection)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1309 (World._remove_degree_of_freedom)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1342 (World._remove_semantic_annotation)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1362 (World._remove_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:408 (KinematicStructureEntity.remove_from_world)`

#### `WorldEntity.update_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L134-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L134-L141) (8 LOC)

```python
@synchronized_attribute_modification
def update_name(self, name: PrefixedName) -> None
```

**Explanation:** Rename this world entity and record the change in the world's modification
history.

**Parameters:**
- `name`: `PrefixedName` — The new name for this world entity.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:780 (World.force_root_name)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:1817 (test_attribute_change_without_world_modification_context_leaves_entity_unchanged)`, `test/semantic_digital_twin_test/test_worlds/test_world_modifications.py:709 (test_revert_attribute_update_scalar)`

### Class `WorldEntityWithID`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L145-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L145-L310) | **Bases:** `WorldEntity`, `SubclassJSONSerializer`, `HasID` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 32 prod, 9 test

A WorldEntity that has a unique identifier.

> **Warning:**
    The WorldEntity class is not meant to be instantiated directly.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `UUID` | `field(default_factory=uuid4, kw_only=True)` | A unique identifier for this world entity. |

#### `WorldEntityWithID._hash`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L159-L160`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L159-L160) (2 LOC)

```python
@cached_property
def _hash(self)
```

**Explanation:** Cached property computing `hash(self.id)` once so repeated hash lookups on UUID-keyed world entities remain O(1).

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:163 (WorldEntityWithID.__hash__)`

#### `WorldEntityWithID.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L162-L163`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L162-L163) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Delegates hashing to the cached `self._hash` (derived from `self.id`), enabling `WorldEntityWithID` instances to be used reliably as dictionary keys and set members across kinematic graphs.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.collision_checking.pybullet_collision_detector.BulletCollisionDetector.__hash__`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.__hash__`, `semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__hash__`, `semantic_digital_twin.world_description.world_entity.Connection.__hash__`

#### `WorldEntityWithID.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L165-L176`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L165-L176) (12 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `introspector.discover`, `getattr`, `isinstance`, `self._item_to_json`, `DataclassOnlyIntrospector`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 5)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Overridden by: `semantic_digital_twin.callbacks.callback.Callback.to_json`, `semantic_digital_twin.collision_checking.collision_manager.CollisionManager.to_json`, `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection.to_json`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection.to_json`, `semantic_digital_twin.world_description.world_entity.Region.to_json`, `semantic_digital_twin.world_description.world_entity.Connection.to_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:96 (Callback.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:302 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:696 (Region.to_json)`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:102 (test_ending_condition_round_trip)`, `test/cramph_test/test_statechart/test_json_parsing.py:686 (test_state_of_an_executed_json_parsed_statechart_survives_json_round_trip)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:72 (test_body_json_serialization)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:531 (test_a_degree_of_freedom_survives_a_json_round_trip)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:364 (test_semantic_annotation_serialization_deserialization_once)`

#### `WorldEntityWithID._item_to_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L179-L188`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L179-L188) (10 LOC)

```python
@classmethod
def _item_to_json(cls, item: Any, **kwargs)
```

**Explanation:** Convert an item to JSON format, handling WorldEntityWithID objects by
serializing their ID.

**Parameters:**
- `item`: `Any`
- `**kwargs`

**Returns:** Returns `result`.

**Implementation Details:**
- Key calls: `isinstance`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:174 (WorldEntityWithID.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:172 (WorldEntityWithID.to_json)`

#### `WorldEntityWithID._track_object_in_from_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L190-L207`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L190-L207) (18 LOC)

```python
def _track_object_in_from_json(self, from_json_kwargs) -> WorldEntityWithIDKwargsTracker
```

**Explanation:** Add this object to the WorldEntityWithIDKwargsTracker.

> **Note:**
    Always use this when referencing WorldEntityWithID in the current class.
    Call this when the _from_json

**Parameters:**
- `from_json_kwargs` — The kwargs passed to the _from_json method.

**Returns:** `WorldEntityWithIDKwargsTracker` — The instance of WorldEntityWithIDKwargsTracker.

**Implementation Details:**
- Key calls: `tracker.add`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:704 (Region._from_json)`

#### `WorldEntityWithID._from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L210-L255`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L210-L255) (46 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** Deserializes a `WorldEntityWithID` subclass from JSON using a shared `WorldEntityWithIDKwargsTracker` to deduplicate and resolve cyclic entity references by `UUID`. Allocates an uninitialized instance via `cls.__new__(cls)`, registers its `id` in the tracker before recursively deserializing fields (preserving `set` vs `list` containers), and finally calls `__init__(**init_args)`.

**Contract (Docstring):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `half_initialized_instance.__init__`, `fields_.items`, `data.keys`, `isinstance`, `type_name.lower().startswith`, `type_name.lower`, `container_type`, `cls._item_from_json`, `fields`, `tracker.add` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `semantic_digital_twin.callbacks.callback.Callback._from_json`, `semantic_digital_twin.collision_checking.collision_manager.CollisionManager._from_json`, `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection._from_json`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection._from_json`, `semantic_digital_twin.world_description.world_entity.Region._from_json`, `semantic_digital_twin.world_description.world_entity.Connection._from_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:100 (Callback._from_json)`

#### `WorldEntityWithID._item_from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L258-L266`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L258-L266) (9 LOC)

```python
@classmethod
def _item_from_json(cls, data: dict[str, Any], **kwargs) -> Any
```

**Explanation:** Deserializes a single JSON field value using `from_json`: if the decoded value is a `uuid.UUID`, it resolves and returns the tracked `WorldEntityWithID` instance from `WorldEntityWithIDKwargsTracker`; otherwise it returns the decoded object directly.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `isinstance`, `from_json`, `state.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:252 (WorldEntityWithID._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:249 (WorldEntityWithID._from_json)`

#### `WorldEntityWithID.copy_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L268-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L268-L310) (43 LOC)

```python
def copy_for_world(self, world: World) -> Self
```

**Explanation:** Creates a copy of this `WorldEntityWithID` rebound to `world` by introspecting dataclass fields via `DataclassOnlyIntrospector` and remapping referenced `WorldEntityWithID` instances, `JointState`s, `ShapeCollection`s (stripped of old frame), and `SpatialType` reference/child frames to their corresponding entities in `world`.

**Contract (Docstring):** Copy the object, while updating all references to WorldEntityWithID objects,
including the frames of its spatial types, to point to the new world.

This assumes that the referenced objects are already in the new world.

**Parameters:**
- `world`: `World`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `self.__class__`, `introspector.discover`, `getattr`, `isinstance`, `value.__class__`, `_resolve_item`, `DataclassOnlyIntrospector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 1, tests: 2)
- Overridden by: `semantic_digital_twin.world_description.world_entity.Actuator.copy_for_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1399 (Actuator.copy_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:159 (AddKinematicStructureEntityModification.update_reference_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:226 (AddConnectionModification.apply)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:232 (AddConnectionModification.update_reference_for_world)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:303 (AddDegreeOfFreedomModification.update_reference_for_world)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_world.py:2483 (test_copy_for_world)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:2491 (test_copy_for_world)`

##### `WorldEntityWithID.copy_for_world.<locals>._resolve_frame`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L276-L281`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L276-L281) (6 LOC)

```python
def _resolve_frame(frame: CartesianFrame3D | None, world: World) -> CartesianFrame3D | None
```

**Explanation:** Local helper inside `copy_for_world` that remaps a `KinematicStructureEntity` frame to its counterpart in `world` via `world.get_kinematic_structure_entity_by_id(frame.id)`, returning non-entity frames unchanged.

**Parameters:**
- `frame`: `CartesianFrame3D | None`
- `world`: `World`

**Returns:** `CartesianFrame3D | None`

**Implementation Details:**
- Key calls: `isinstance`, `world.get_kinematic_structure_entity_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `copy_for_world` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `WorldEntityWithID.copy_for_world.<locals>._resolve_item`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L283-L296`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L283-L296) (14 LOC)

```python
def _resolve_item(item: Any, world: World) -> Any
```

**Explanation:** Local helper inside `copy_for_world` that rebinds a field value to `world`: resolves `WorldEntityWithID` by ID, delegates `JointState.copy_for_world`, strips frames from `ShapeCollection`, deep-copies `SpatialType` while remapping `reference_frame`/`child_frame`, and deep-copies all other values.

**Parameters:**
- `item`: `Any`
- `world`: `World`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `deepcopy`, `isinstance`, `world.get_world_entity_with_id_by_id`, `item.copy_for_world`, `item.copy_without_reference_frame`, `_resolve_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `copy_for_world` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ReferencedWorldEntity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L314-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L314-L347) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Stands in a JSON document for a world entity that whoever reads the document already
has.

Reading it yields the entity of the reader's world, see
`WorldEntityWithIDKwargsTracker`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `UUID` | *(required)* | The id of the entity referred to. |
| `name` | `PrefixedName` | *(required)* | The name of the entity referred to, which says which entity was meant where it cannot be found. |

#### `ReferencedWorldEntity.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L334-L335`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L334-L335) (2 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Key calls: `DataclassJSONSerializer.to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:358 (WorldEntityReferenceWriter.write_reference)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:346 (test_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:389 (test_screw_connection_json_serialization_with_world)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:467 (test_joint_state_resolves_the_connection_it_was_built_from)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:495 (test_a_spatial_type_survives_a_json_round_trip)`

#### `ReferencedWorldEntity._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L338-L347`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L338-L347) (10 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> WorldEntityWithID
```

**Explanation (Inherited from `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`):** Create an instance from a json dict.

This method is called from the from_json method after the correct subclass is
determined and should be overwritten by the subclass.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `WorldEntityWithID` — The entity of the reader's world that the reference refers to.

**Implementation Details:**
- Key calls: `tracker.get`, `WorldEntityWithIDKwargsTracker.from_kwargs`, `DataclassJSONSerializer.from_json`
- Raises: `MissingWorldError` (If the keyword arguments carry no world to find the entity in.); `WorldEntityWithIDNotInKwargs` (If the world holds no entity with the id.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `WorldEntityReferenceWriter`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L351-L358`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L351-L358) | **Bases:** `ReferenceWriter[WorldEntityWithID]` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 10 test

Writes world entities as `ReferencedWorldEntity`, for documents whose reader
has the world the entities belong to.

#### `WorldEntityReferenceWriter.write_reference`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L357-L358`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L357-L358) (2 LOC)

```python
def write_reference(self, *, obj: WorldEntityWithID) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `obj`: `WorldEntityWithID` — The object to refer to.

**Returns:** `dict[str, Any]` — The JSON the document holds in place of the object.

**Implementation Details:**
- Key calls: `ReferencedWorldEntity(id=obj.id, name=obj.name).to_json`, `ReferencedWorldEntity`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.ReferenceWriter.write_reference) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.adapters.json_serializer.ReferenceWriter.write_reference`
- Test references: `test/cramph_test/test_statechart/test_json_parsing.py:478 (test_a_statechart_refers_to_world_entities_by_reference)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:250 (test_a_connection_written_as_a_reference_carries_only_its_id_and_name)`

### Class `WorldEntityWithClassBasedID`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L362-L378`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L362-L378) | **Bases:** `WorldEntityWithID` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 1 test

A WorldEntity that has a unique identifier based on its class name.

As a consequence, all instances of a class will have the same ID.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `UUID` | `field(init=False)` | A unique identifier for this world entity. |

#### `WorldEntityWithClassBasedID.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L374-L378`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L374-L378) (5 LOC)

```python
def __init_subclass__(cls, **kwargs)
```

**Explanation (Inherited from `krrood.patterns.subclass_safe_generic.SubClassSafeGeneric.__init_subclass__`):** Automatically updates the field types that use the generic type parameters with
the new specified types, before the class is initialized.

The base classes' own subclass hooks run afterwards, so they see the updated
fields.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.id`
- Key calls: `uuid.UUID`, `hashlib.md5(get_full_class_name(cls).encode('utf-8')).hexdigest`, `hashlib.md5`, `get_full_class_name(cls).encode`, `get_full_class_name`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.patterns.subclass_safe_generic.SubClassSafeGeneric.__init_subclass__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.patterns.subclass_safe_generic.SubClassSafeGeneric.__init_subclass__`

### Class `WorldEntityWithSimulatorProperties`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L382-L385`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L382-L385) | **Bases:** `WorldEntityWithID`, `HasSimulatorProperties` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

A WorldEntity that has properties relevant for simulation.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KinematicStructureEntity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L389-L525`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L389-L525) | **Bases:** `WorldEntityWithSimulatorProperties`, `CartesianFrame3D[PrefixedName]`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 45 test

An entity that is part of the kinematic structure of the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_world` | `World \| None` | `field(default=None, repr=False, hash=False, init=False)` | Setting init=False because it should only be set by the World, not during initialization. |
| `index` | `int \| None` | `field(default=None, init=False)` | The index of the entity in `_world.kinematic_structure`. |

#### `KinematicStructureEntity.remove_from_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L407-L409`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L407-L409) (3 LOC)

```python
def remove_from_world(self)
```

**Explanation:** Extends `WorldEntity.remove_from_world()` by also resetting the entity's kinematic-tree graph node index (`self.index = None`).

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.index`
- Key calls: `super().remove_from_world`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.remove_from_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1290 (World._remove_kinematic_structure_entity)`

#### `KinematicStructureEntity.express_in_own_frame`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L411-L412`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L411-L412) (2 LOC)

```python
def express_in_own_frame(self, value: GenericSpatialType) -> GenericSpatialType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `GenericSpatialType` — A value in the same space as this frame.

**Returns:** `GenericSpatialType` — The same value, given in this frame.

**Implementation Details:**
- Key calls: `self._world.transform`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_spatial_math.cartesian_frame_3d.CartesianFrame3D.express_in_own_frame) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_spatial_math.cartesian_frame_3d.CartesianFrame3D.express_in_own_frame`

#### `KinematicStructureEntity.combined_mesh`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L416-L419`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L416-L419) (4 LOC)

```python
@property
@abstractmethod
def combined_mesh(self) -> trimesh.Trimesh | None
```

**Explanation:** Computes the combined mesh of this KinematicStructureEntity.

**Returns:** `trimesh.Trimesh | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 14, tests: 7)
- Overridden by: `semantic_digital_twin.world_description.world_entity.Body.combined_mesh`, `semantic_digital_twin.world_description.world_entity.Region.combined_mesh`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:587 (InsideOf.compute_containment_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:588 (InsideOf.compute_containment_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:427 (KinematicStructureEntity.center_of_mass)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:595 (test_combined_mesh_merges_every_body_of_the_annotation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:609 (test_combined_mesh_is_expressed_in_the_root_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:619 (test_combined_mesh_follows_the_bodies_of_the_annotation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:623 (test_combined_mesh_follows_the_bodies_of_the_annotation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:639 (test_combined_mesh_skips_bodies_without_collision)` (+2 more)

#### `KinematicStructureEntity.center_of_mass`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L422-L436`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L422-L436) (15 LOC)

```python
@property
def center_of_mass(self) -> Point3
```

**Explanation:** Computes the center of mass of this KinematicStructureEntity.

**Returns:** `Point3` — Returns `world.transform(com, world.root)`.

**Implementation Details:**
- Key calls: `world.transform`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 21)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:538 (BodyConverter._convert)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:233 (TestSingleModelParsing.test_parses_inertial_properties)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:293 (test_declared_link_inertial_is_imported)`, `test/semantic_digital_twin_test/test_adapters/test_usd.py:573 (test_parse_inertial_reads_mass_api_properties)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:426 (test_has_left_right_arm_mixin)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:425 (test_has_left_right_arm_mixin)` (+16 more)

#### `KinematicStructureEntity.global_transform`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L439-L445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L439-L445) (7 LOC)

```python
@property
def global_transform(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property returning this entity's 4x4 `HomogeneousTransformationMatrix` relative to `self._world.root` by calling `self._world.compute_forward_kinematics(self._world.root, self)`. Widely used across `coraplex`, `giskardpy`, and `semantic_digital_twin`.

**Contract (Docstring):** Computes the transform of the KinematicStructureEntity in the world frame.

**Returns:** `HomogeneousTransformationMatrix` — TransformationMatrix representing the global transform.

**Implementation Details:**
- Key calls: `self._world.compute_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 6, dynamic: 26, tests: 145)
- Cross-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:270 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/perception_beliefs.py:260 (PerceptionBelief._move)`, `robokudo/src/robokudo/perception_beliefs.py:394 (ObjectMatcher.visual_center)`, `robokudo/src/robokudo/utils/region.py:65 (region_obb)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:51 (drawer_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:90 (door_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:598 (InsideOf.compute_containment_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:606 (InsideOf.compute_containment_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:303 (occluding_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:952 (EndEffector.body_T_grasp)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:383 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:386 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:474 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:511 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:534 (test_follow_tcp_path_multi)` (+140 more)

#### `KinematicStructureEntity.global_pose`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L448-L454`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L448-L454) (7 LOC)

```python
@property
def global_pose(self) -> Pose
```

**Explanation:** Property returning this entity's `Pose` in the world root frame via `self._world.compute_forward_kinematics(self._world.root, self).pose`. Heavily used across `coraplex`, `giskardpy`, and perception pipelines.

**Contract (Docstring):** Computes the Pose of the KinematicStructureEntity in the world frame.

**Returns:** `Pose` — Pose representing the global pose.

**Implementation Details:**
- Key calls: `self._world.compute_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (10 sites) (cross-pkg: 10, intra-pkg: 5, dynamic: 19, tests: 154)
- Cross-package callers: `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:264 (<module>)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:233 (MixingAction._path_frame)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:286 (CuttingAction._path_frame)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:382 (WipingAction._path_frame)`, `coraplex/src/coraplex/robot_plans/actions/composite/tool_based.py:536 (PouringAction._pour_poses)`, `robokudo/src/robokudo/utils/region.py:111 (region_pose_annotation)` (+4 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:691 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:138 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:139 (compute_euclidean_planar_distance)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/base.py:158 (create_reference_frame_with_only_yaw_from_body)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/boxes.py:948 (PlanarGraphOfBoundingBoxes.navigation_map_at_target)`
- Test references: `test/coraplex_test/test_bowl_and_cup.py:291 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:459 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:557 (test_grasping)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:570 (test_grasping)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:588 (test_pick_up_multi)` (+149 more)

#### `KinematicStructureEntity.parent_connection`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L457-L461`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L457-L461) (5 LOC)

```python
@property
def parent_connection(self) -> Connection
```

**Explanation:** Property returning the incoming `Connection` linking this entity to its parent in the kinematic tree via `self._world.compute_parent_connection(self)`. One of the most frequently accessed cross-package properties in `coraplex`, `experiments`, and `semantic_digital_twin`.

**Contract (Docstring):** Returns the parent connection of this KinematicStructureEntity.

**Returns:** `Connection`

**Implementation Details:**
- Key calls: `self._world.compute_parent_connection`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (15 sites) (cross-pkg: 15, intra-pkg: 15, dynamic: 38, tests: 363)
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:203 (Nudge.on_tick)`, `coraplex/src/coraplex/testing.py:127 (setup_world)`, `coraplex/src/coraplex/testing.py:132 (setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:78 (build_cram_world)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:202 (RelationalCircuitExperimentObject2D.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:538 (RelationalCircuitExperimentShelf._seat_object_on_layer)` (+9 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3427 (MujocoBuilder._build_mujoco_body)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3944 (MujocoKinematicStructureEntitySpawner._spawn_kinematic_structure_entity)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:734 (AllowCollisionForAdjacentPairs._highest_ancestor_reached_without_controlled_connection)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:737 (AllowCollisionForAdjacentPairs._highest_ancestor_reached_without_controlled_connection)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:144 (ConnectionSpecification.reconnect)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1383 (World.remove_branch_from_world)` (+9 more)
- Test references: `test/conftest.py:1027 (pr2_apartment_world)`, `test/coraplex_test/test_bowl_and_cup.py:289 (assert_bowl_and_cup_stand_on_the_kitchen_island)`, `test/coraplex_test/test_bowl_and_cup.py:350 (test_the_drawer_stays_open_while_its_contents_are_carried_away)`, `test/coraplex_test/test_bullet_world_demo_place_setting.py:69 (test_the_place_setting_rests_where_it_starts_and_where_it_is_laid)`, `test/coraplex_test/test_demonstrations.py:245 (test_real_run_merges_the_scene_into_a_world_that_does_not_have_it)` (+358 more)

#### `KinematicStructureEntity.child_kinematic_structure_entities`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L464-L468`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L464-L468) (5 LOC)

```python
@property
def child_kinematic_structure_entities(self) -> list[KinematicStructureEntity]
```

**Explanation:** Returns the direct child KinematicStructureEntity of this entity.

**Returns:** `list[KinematicStructureEntity]` — Returns `self._world.compute_child_kinematic_structure_entities(self)`.

**Implementation Details:**
- Key calls: `self._world.compute_child_kinematic_structure_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/loader.py:728 (RoboCasaDatasetLoader._attach_sub_part_annotations)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:196 (is_gripper_holding_something)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:921 (EndEffector.held_body)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:134 (ProcTHORTestCase.test_room_get_world)`, `test/semantic_digital_twin_test/test_robots/test_world_pr2.py:341 (test_search_for_connections_of_type)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:3061 (test_world_removing_a_connection_after_its_child_records_it_once)`

#### `KinematicStructureEntity.parent_kinematic_structure_entity`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L471-L475`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L471-L475) (5 LOC)

```python
@property
def parent_kinematic_structure_entity(self) -> KinematicStructureEntity
```

**Explanation:** Property returning the immediate parent `KinematicStructureEntity` of this entity in the kinematic tree via `self._world.compute_parent_kinematic_structure_entity(self)`.

**Contract (Docstring):** Returns the parent KinematicStructureEntity of this entity.

**Returns:** `KinematicStructureEntity`

**Implementation Details:**
- Key calls: `self._world.compute_parent_kinematic_structure_entity`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 6, dynamic: 7, tests: 36)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:86 (DrivenBaseTask.drive_parent)`, `giskardpy/src/giskardpy/motion_statechart/tasks/drive_tasks.py:377 (DrivenBaseGoal._drive_parent)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:401 (IsPartOfARobot.__call__)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:515 (_holder_of)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:517 (_holder_of)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2106 (World.move_branch)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2658 (World._manually_compute_world_root_T_self)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2665 (World._manually_compute_world_root_T_self)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1198 (ElevatorOperator.on_model_change)`, `test/experiments_test/test_sage10k.py:96 (test_door_opening)`, `test/giskardpy_test/test_motion_statechart/test_cartesian_tasks.py:2563 (TestDiffDriveBaseGoal.test_a_goal_bound_to_the_base_stays_where_it_was_bound_when_the_base_is_moved)`, `test/semantic_digital_twin_test/test_collision_checking/test_giskard_bullet_wrapper.py:220 (test_create_shape_from_geometry_shared_shape_does_not_leak_pose_between_worlds)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:249 (test_a_part_is_split_off_a_single_body_without_annotating_it)` (+31 more)

#### `KinematicStructureEntity.get_first_parent_connection_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L477-L491`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L477-L491) (15 LOC)

```python
def get_first_parent_connection_of_type(self, connection_type: type[GenericConnection]) -> GenericConnection
```

**Explanation:** Recursively walks upward along `self.parent_connection` toward `self._world.root` and returns the first ancestor connection matching `connection_type`. Raises `ValueError` if it reaches `self._world.root` without finding a matching connection.

**Contract (Docstring):** Traverse the chain up until an active connection is found.

**Parameters:**
- `connection_type`: `type[GenericConnection]`

**Returns:** `GenericConnection`

**Implementation Details:**
- Key calls: `self.parent_connection.parent.get_first_parent_connection_of_type`, `isinstance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/grasped_mechanism.py:95 (ArticulateGraspedMechanism.expand)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1538 (test_opening_drives_the_mechanism_to_its_upper_limit)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1544 (TestArticulateGraspedMechanism.test_a_goal_within_the_limits_is_kept)`, `test/semantic_digital_twin_test/test_artvip/test_loader.py:124 (test_hinged_door_is_reachable_as_an_active_connection_from_its_body)`

#### `KinematicStructureEntity.from_shape_collection`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L495-L497`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L495-L497) (3 LOC)

```python
@classmethod
@abstractmethod
def from_shape_collection(cls, name: PrefixedName, shape_collection: ShapeCollection) -> Self
```

**Explanation:** Abstract classmethod implemented by `Body` and `Region` to construct a kinematic entity with `name` from a `ShapeCollection`.

**Parameters:**
- `name`: `PrefixedName`
- `shape_collection`: `ShapeCollection`

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_entity.Body.from_shape_collection`, `semantic_digital_twin.world_description.world_entity.Region.from_shape_collection`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:525 (KinematicStructureEntity.from_3d_points)`

#### `KinematicStructureEntity.from_3d_points`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L500-L525`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L500-L525) (26 LOC)

```python
@classmethod
def from_3d_points(cls, name: PrefixedName, points_3d: list[Point3], minimum_thickness: float=0.005, singular_value_ratio_tolerance: float=1e-07) -> Self
```

**Explanation:** Factory classmethod that builds a `KinematicStructureEntity` (`Body` or `Region`) from a 3D point cloud `points_3d` by computing a padded convex-hull `Mesh` via `Mesh.from_3d_points` and wrapping it in `cls.from_shape_collection`.

**Contract (Docstring):** Constructs a Region from a list of 3D points by creating a convex hull around
them. The points are analyzed to determine if they are approximately planar. If
they are, a minimum thickness is added to ensure the region has a non-zero
volume.

**Parameters:**
- `name`: `PrefixedName` — Prefixed name for the region.
- `points_3d`: `list[Point3]` — List of 3D points.
- `minimum_thickness`: `float` = `0.005` — Minimum thickness to add if points are near-planar.
- `singular_value_ratio_tolerance`: `float` = `1e-07` — Tolerance for determining planarity based on singular value ratio.

**Returns:** `Self` — Region object.

**Implementation Details:**
- Key calls: `cls.from_shape_collection`, `ShapeCollection`, `Mesh.from_3d_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:821 (HasSupportingSurface.calculate_supporting_surface)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:492 (test_body_specification_from_3d_points_matches_direct_construction)`

### Class `GravityCompensation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L529-L540`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L529-L540) | **Bases:** `UniqueSimulatorProperty` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 23 test

How much of a body's weight a physical simulation carries for it: a link a servo
drives is carried by that servo in reality, so a simulation compensates its gravity
rather than making the servo spend torque holding it up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fraction` | `float` | `1.0` | The fraction of the body's weight the simulation carries; `1` cancels gravity exactly. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Body`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L544-L665`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L544-L665) | **Bases:** `KinematicStructureEntity` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 50 test

Represents a body in the world.

A body is a semantic atom, meaning that it cannot be decomposed into meaningful
smaller parts.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `visual` | `ShapeCollection` | `field(default_factory=ShapeCollection, repr=False)` | List of shapes that represent the visual appearance of the link.  The poses of the shapes are relative to the link. |
| `collision` | `ShapeCollection` | `field(default_factory=ShapeCollection, repr=False)` | List of shapes that represent the collision geometry of the link.  The poses of the shapes are relative to the link. |
| `index` | `int \| None` | `field(default=None, init=False)` | The index of the entity in `_world.kinematic_structure`. |
| `inertial` | `Inertial \| None` | `field(default=None, repr=False)` | Inertia properties of the body, or `None` if its description gives none. |

#### `Body.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L576-L583`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L576-L583) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that generates a default name `body_<id>` if `self.name` is missing, binds `self.visual.reference_frame` and `self.collision.reference_frame` to `self`, and transforms all visual and collision shapes into the body's own frame.

**Implementation Details:**
- Mutates state: `self.name`
- Key calls: `self.visual.transform_all_shapes_to_own_frame`, `self.collision.transform_all_shapes_to_own_frame`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:83 (PR2Tester.__post_init__)`

#### `Body.from_shape_collection`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L586-L597`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L586-L597) (12 LOC)

```python
@classmethod
def from_shape_collection(cls, name: PrefixedName, shape_collection: ShapeCollection, *, visuals_shape_collection: ShapeCollection | None=None) -> Self
```

**Explanation:** Factory classmethod that constructs a `Body` with `name` using `shape_collection` as its `collision` geometry and `visuals_shape_collection` (defaulting to `shape_collection`) as its `visual` geometry.

**Parameters:**
- `name`: `PrefixedName`
- `shape_collection`: `ShapeCollection`
- `visuals_shape_collection`: `ShapeCollection | None` = `None`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.from_shape_collection`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:497 (BodySpecification.to_domain_object)`

#### `Body.update_shapes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L600-L617`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L600-L617) (18 LOC)

```python
@synchronized_attribute_modification
def update_shapes(self, visual: ShapeCollection, collision: ShapeCollection) -> None
```

**Explanation:** Replace the shapes of this body and record the change in the world's
modification history, so that it is synchronized and can be rolled back.

**Parameters:**
- `visual`: `ShapeCollection` — The shapes that represent how the body looks. Shapes whose origin has no reference frame are taken relative to the body; the others are expressed relative to it.
- `collision`: `ShapeCollection` — The shapes that represent how the body collides, taken like `visual`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.collision`, `self.visual`
- Key calls: `shapes.transform_all_shapes_to_own_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:311 (CutBody.apply)`
- Test references: `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:288 (test_the_pieces_keep_the_colors_of_the_faces_they_were_cut_from)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:315 (test_shapes_without_a_reference_frame_are_taken_relative_to_the_body)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:395 (mug_with_own_collision)`

#### `Body.combined_mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L620-L626`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L620-L626) (7 LOC)

```python
@property
def combined_mesh(self) -> trimesh.Trimesh | None
```

**Explanation:** Property returning the merged `trimesh.Trimesh` of all collision shapes on this body (`self.collision.combined_mesh`), or `None` if `self.collision` is empty.

**Contract (Docstring):** Computes the combined mesh of this KinematicStructureEntity.

**Returns:** `trimesh.Trimesh | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 16, tests: 37)
- Overrides: `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.combined_mesh`
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/composite/tool_paths.py:444 (_top_surface_hull_xy)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing_object.py:74 (test_shelf_object_mesh_is_centered_on_its_body_frame)`, `test/krrood_test/test_rustworkx_utils/test_mesh_three_graph_visualizer.py:36 (body_visual_mesh)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:291 (test_a_found_handle_becomes_the_mugs_handle)`, `test/semantic_digital_twin_test/test_part_finding/test_locating.py:292 (test_a_found_handle_becomes_the_mugs_handle)`, `test/semantic_digital_twin_test/test_part_finding/test_splitting.py:163 (test_a_set_handle_field_is_not_split_again)` (+32 more)

#### `Body.has_collision`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L628-L652`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L628-L652) (25 LOC)

```python
def has_collision(self, volume_threshold: float=1.001e-06, surface_threshold: float=0.00061) -> bool
```

**Explanation:** Checks whether this body has non-trivial collision geometry: returns `True` immediately for any `Mesh` shape, any primitive whose analytic `shape.volume > volume_threshold` (default `1.001e-6 m^3`), or any flat primitive whose `shape.mesh.area > surface_threshold` (default `0.00061 m^2`), avoiding mesh tessellation unless volume is below threshold.

**Contract (Docstring):** Check if collision geometry is mesh or simple shape with volume/surface bigger
than thresholds.

> **Note:** A primitive is measured by `...geometry.Shape.volume` rather than
    by the volume of the mesh standing in for it, so only a shape that is too
    flat to be caught by volume has to build that mesh for its surface area.

**Parameters:**
- `volume_threshold`: `float` = `1.001e-06` — Ignore simple geometry shapes with a volume less than this (in m^3)
- `surface_threshold`: `float` = `0.00061` — Ignore simple geometry shapes with a surface area less than this (in m^2)

**Returns:** `bool` — True if collision geometry is mesh or simple shape exceeding thresholds

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 4, dynamic: 18, tests: 12)
- Cross-package callers: `segmind/src/segmind/detectors/base.py:310 (AbstractDetector.get_relation)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_groups.py:71 (CollisionGroup.add_body)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:100 (CollisionCheck.create_and_validate)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_matrix.py:103 (CollisionCheck.create_and_validate)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:433 (HasCollisionGeometry.__call__)`
- Test references: `test/coraplex_test/test_tracy_montessori_demo.py:65 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1822 (test_repeated_collision_pr2_apartment_does_not_increase_execution_time)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:1817 (test_repeated_collision_pr2_apartment_does_not_increase_execution_time)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:320 (test_an_avoid_rule_leaves_out_subset_bodies_that_cannot_collide)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_manager.py:321 (test_an_avoid_rule_leaves_out_subset_bodies_that_cannot_collide)` (+7 more)

#### `Body.get_semantic_annotations_by_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L654-L665`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L654-L665) (12 LOC)

```python
def get_semantic_annotations_by_type(self, type_: type[GenericSemanticAnnotation]) -> list[GenericSemanticAnnotation]
```

**Explanation:** Filters `self._semantic_annotations` and returns a list of all semantic annotations attached to this body that are instances of `type_`.

**Contract (Docstring):** Returns all semantic annotations of a given type which belong to this body.

**Parameters:**
- `type_`: `type[GenericSemanticAnnotation]` — The type of semantic annotations to return.

**Returns:** `list[GenericSemanticAnnotation]` — A list of semantic annotations of the given type.

**Implementation Details:**
- Key calls: `list`, `filter`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 5, tests: 305)
- Cross-package callers: `segmind/src/segmind/datastructures/events.py:302 (InsertionEvent.through_hole)`
- Test references: `test/conftest.py:820 (apartment_world_pr2_copy_with_context)`, `test/conftest.py:819 (apartment_world_pr2_copy_with_context)`, `test/conftest.py:1038 (simple_pr2_world_setup)`, `test/conftest.py:1050 (hsr_apartment_world)`, `test/coraplex_test/conftest.py:126 (pr2_apartment_context)` (+300 more)

### Class `Region`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L669-L709`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L669-L709) | **Bases:** `KinematicStructureEntity` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 27 test

Virtual KinematicStructureEntity representing a semantic region in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `area` | `ShapeCollection` | `field(default_factory=ShapeCollection, hash=False)` | The shapes that represent the area of the region. |

#### `Region.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L679-L681`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L679-L681) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that binds `self.area.reference_frame` to `self` and transforms all area shapes into the region's local frame.

**Implementation Details:**
- Key calls: `self.area.transform_all_shapes_to_own_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `Region.from_shape_collection`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L684-L687`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L684-L687) (4 LOC)

```python
@classmethod
def from_shape_collection(cls, name: PrefixedName, shape_collection: ShapeCollection)
```

**Explanation:** Factory classmethod that creates a `Region` named `name` whose `area` is `shape_collection`.

**Parameters:**
- `name`: `PrefixedName`
- `shape_collection`: `ShapeCollection`

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 1)
- Overrides: `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.from_shape_collection`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:99 (PlacementSamplerRegion.attach_to)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/robocasa_dataset/region_extraction.py:235 (GripperExclusionZoneData.attach_to)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1089 (HasSupportingSurface.spawn_bounding_boxes_as_region)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:684 (test_planar_free_space_uses_the_supporting_surface_as_search_space)`

#### `Region.combined_mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L690-L693`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L690-L693) (4 LOC)

```python
@property
def combined_mesh(self) -> trimesh.Trimesh | None
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.combined_mesh`):** Computes the combined mesh of this KinematicStructureEntity.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `trimesh.Trimesh | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (9 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 3)
- Overrides: `semantic_digital_twin.world_description.world_entity.KinematicStructureEntity.combined_mesh`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:340 (InsideRegion.compute_contained_fraction)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/predicates.py:341 (InsideRegion.compute_contained_fraction)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:180 (HasRootKinematicStructureEntity.scale)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:185 (HasRootKinematicStructureEntity.min_max_points)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:186 (HasRootKinematicStructureEntity.min_max_points)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:501 (IsGraspable.grasp_surface)` (+3 more)
- Test references: `test/semantic_digital_twin_test/test_specifications.py:2447 (test_entry_way_is_coextensive_with_the_door_leaf)`, `test/semantic_digital_twin_test/test_specifications.py:2446 (test_entry_way_is_coextensive_with_the_door_leaf)`, `test/semantic_digital_twin_test/test_worlds/test_predicates.py:1302 (test_measuring_containment_allocates_less_than_a_copy_of_both_meshes)`

#### `Region.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L695-L699`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L695-L699) (5 LOC)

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
- Key calls: `to_json`, `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json, krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`

#### `Region._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L702-L709`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L702-L709) (8 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — Returns `result`.

**Implementation Details:**
- Key calls: `from_json`, `result._track_object_in_from_json`, `cls`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `SemanticAnnotation`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L730-L939`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L730-L939) | **Bases:** `WorldEntityWithSimulatorProperties` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 6 test

Represents a semantic annotation on a set of bodies in the world.

This class can hold references to certain bodies that gain meaning in this context.

> **Warning:**

    The hash of a semantic annotation is based on the hash of its type and kinematic structure entities.
    Overwrite this with extreme care and only if you know what you are doing. Hashes are used inside rules to check if
    a new semantic annotation has been created. If you, for instance, just use the object identity, this will fail since python assigns
    new memory pointers always. The same holds for the equality operator.
    If you do not want to change the behavior, make sure to use @dataclass(eq=False) to decorate your class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_synonyms` | `ClassVar[set[str]]` | `set()` | Additional names that can be used to match this object. |

#### `SemanticAnnotation.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L750-L755`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L750-L755) (6 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that assigns a default `PrefixedName` using the annotation's class name and `self._world.name` as prefix (when attached to a world) whenever `self.name` is `None`.

**Implementation Details:**
- Mutates state: `self.name`
- Key calls: `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Overridden by: `semantic_digital_twin.datastructures.soft_trunk.SoftTrunk.__post_init__`, `semantic_digital_twin.robots.robot_parts.EndEffector.__post_init__`, `semantic_digital_twin.semantic_annotations.semantic_annotations.ToolWithHandle.__post_init__`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/datastructures/soft_trunk.py:191 (SoftTrunk.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:837 (EndEffector.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2791 (ToolWithHandle.__post_init__)`

#### `SemanticAnnotation.class_name_tokens`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L759-L763`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L759-L763) (5 LOC)

```python
@classmethod
@memoize
def class_name_tokens(cls) -> set[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `set[str]` — Set of tokens from the class name.

**Implementation Details:**
- Key calls: `set`, `n.lower`, `camel_case_split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_resolver.py:37 (ProcthorResolver.resolve)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/rules.py:207 (_match_name)`

#### `SemanticAnnotation.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L765-L766`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L765-L766) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Delegates hashing to `self.__cached_hash__`, enabling `SemanticAnnotation` instances to be stored in sets and world lookup tables.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.__hash__`
- Overridden by: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.__hash__`

#### `SemanticAnnotation.__cached_hash__`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L769-L780`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L769-L780) (12 LOC)

```python
@cached_property
def __cached_hash__(self)
```

**Explanation:** Cached property that computes a structural hash over `[self.__class__]` followed by all `KinematicStructureEntity` references discovered across dataclass fields (both direct attributes and elements of lists/sets) using `DataclassOnlyIntrospector`.

**Implementation Details:**
- Key calls: `hash`, `tuple`, `introspector.discover`, `getattr`, `isinstance`, `result.extend`, `result.append`, `DataclassOnlyIntrospector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:766 (SemanticAnnotation.__hash__)`

#### `SemanticAnnotation.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L782-L783`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L782-L783) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `SemanticAnnotation` objects for equality by comparing `hash(self) == hash(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__eq__`

#### `SemanticAnnotation.kinematic_structure_entities`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L786-L799`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L786-L799) (14 LOC)

```python
@property
def kinematic_structure_entities(self) -> list[KinematicStructureEntity]
```

**Explanation:** Property returning all `KinematicStructureEntity` instances aggregated by this semantic annotation by initializing a cycle-guard `visited: set[int]` and delegating to `self._kinematic_structure_entities(visited)`. Subclasses customize aggregation by overriding `_kinematic_structure_entities` rather than this property.

**Contract (Docstring):** Returns the kinematic structure entities that are part of this semantic
annotation.

Do not override this property. If your semantic annotation subclass has a
specific way of aggregating its kinematic structure entities, override the
`_kinematic_structure_entities` method instead.

**Returns:** `list[KinematicStructureEntity]` — A list of kinematic structure entities that are part of this semantic annotation.

**Implementation Details:**
- Key calls: `self._kinematic_structure_entities`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 14, tests: 55)
- Cross-package callers: `experiments/src/experiments/graph_of_convex_sets_experiments.py:576 (GraphOfConvexSetsFreespaceBenchmark._collect_obstacle_shapes)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:639 (_SelfCollisionAvoidanceTask.build)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:849 (SemanticAnnotation.bodies)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:859 (SemanticAnnotation.regions)`
- Test references: `test/coraplex_test/test_demonstrations.py:262 (test_real_run_does_not_merge_the_scene_into_a_world_that_has_it)`, `test/coraplex_test/test_demonstrations.py:270 (test_real_run_does_not_merge_the_scene_into_a_world_that_has_it)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1405 (test_a_search_leaves_the_world_as_it_found_it)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1416 (test_a_search_leaves_the_world_as_it_found_it)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:588 (TestRealWorldUpdatesDuringAMotion.test_a_model_modification_terminates_the_motion_before_it_is_applied)` (+50 more)

#### `SemanticAnnotation._kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L801-L841`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L801-L841) (41 LOC)

```python
def _kinematic_structure_entities(self, visited: set[int]) -> list[KinematicStructureEntity]
```

**Explanation:** Recursively collects all `KinematicStructureEntity` objects referenced by this annotation's dataclass fields (single values or `CollectionKind.ELEMENT_SEQUENCE` containers) using `DataclassOnlyIntrospector`, traversing nested `SemanticAnnotation`s while guarding against reference cycles with `visited` (keyed by `id(self)`).

**Contract (Docstring):** Returns the kinematic structure entities that are part of this semantic
annotation. This is done by iterating over all fields of the semantic annotation
and checking if they are kinematic structure entities or lists of kinematic
structure entities. If a field is a semantic annotation, its kinematic structure
entities are also added to the result, via the potentially overridden
`kinematic_structure_entities` property.

**Parameters:**
- `visited`: `set[int]` — A set of ids of semantic annotations that have already been visited in the current chain of calls.

**Returns:** `list[KinematicStructureEntity]` — A list of kinematic structure entities that are part of this semantic annotation.

**Implementation Details:**
- Key calls: `introspector.discover`, `getattr`, `isinstance`, `result.extend`, `_resolve_item`, `DataclassOnlyIntrospector`, `visited.add`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain._kinematic_structure_entities`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity._kinematic_structure_entities`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:799 (SemanticAnnotation.kinematic_structure_entities)`

##### `SemanticAnnotation._kinematic_structure_entities.<locals>._resolve_item`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L821-L829`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L821-L829) (9 LOC)

```python
def _resolve_item(item: Any) -> list[KinematicStructureEntity]
```

**Explanation:** Local helper inside `_kinematic_structure_entities` that returns `[item]` for a `KinematicStructureEntity`, recursively invokes `item._kinematic_structure_entities(visited)` for an unvisited `SemanticAnnotation`, and returns `[]` otherwise.

**Parameters:**
- `item`: `Any`

**Returns:** `list[KinematicStructureEntity]`

**Implementation Details:**
- Key calls: `isinstance`, `id`, `item._kinematic_structure_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_kinematic_structure_entities` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SemanticAnnotation.bodies`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L844-L850`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L844-L850) (7 LOC)

```python
@property
def bodies(self) -> list[Body]
```

**Explanation:** Property returning all `Body` instances belonging to this semantic annotation by filtering `self.kinematic_structure_entities` with `isinstance(body, Body)`.

**Contract (Docstring):** Returns the bodies that are part of this semantic annotation.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 6, dynamic: 13, tests: 13)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:384 (_ExternalCollisionAvoidanceTask._groups_avoiding_external_collisions)`, `segmind/src/segmind/detectors/agent_event_detector_nodes.py:57 (GraspDetector.has_hold_of)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:345 (TFPublisher.create_with_ignore_robot)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2470 (KitchenEnvironment._build_coffee_table)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/robot_predicates.py:90 (robot_in_collision)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:488 (AbstractRobotPart._compensate_gravity)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:865 (SemanticAnnotation.bodies_with_collision)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:884 (SemanticAnnotation._distinct_bodies)`
- Test references: `test/coraplex_test/test_bowl_grasping.py:85 (distances_to_surface)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3259 (BodyTransformRecorder.on_state_change)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:723 (test_merge_world)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:767 (test_merge_with_connection)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:835 (test_merge_with_pose)` (+8 more)

#### `SemanticAnnotation.regions`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L853-L861`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L853-L861) (9 LOC)

```python
@property
def regions(self) -> list[Region]
```

**Explanation:** Property returning all `Region` instances belonging to this semantic annotation by filtering `self.kinematic_structure_entities` with `isinstance(region, Region)`.

**Contract (Docstring):** Returns the regions that are part of this semantic annotation.

**Returns:** `list[Region]`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 6)
- Polymorphic/dynamic production references: `experiments/src/experiments/graph_of_convex_sets_experiments.py:468 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:471 (GraphOfConvexSetsFreespaceBenchmark.run)`, `experiments/src/experiments/random_events_experiments/curved_region_approximation.py:253 (RegionApproximationExperiment.run)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:346 (GraphOfConvexPolygons.region_count)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/graph_of_convex_sets/polygons.py:405 (GraphOfConvexPolygons.from_world)`
- Test references: `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:67 (test_placement_sampler_regions_are_annotated_and_attached_at_their_resolved_pose)`, `test/semantic_digital_twin_test/test_robocasa/test_region_extraction.py:101 (test_gripper_exclusion_zone_is_annotated_and_attached_at_the_bodys_resolved_position)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:134 (TestGraphOfConvexPolygons.test_from_world_grows_at_least_one_region)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:141 (TestGraphOfConvexPolygons.test_no_region_contains_the_obstacle)`, `test/semantic_digital_twin_test/test_worlds/test_gcs_polygons.py:228 (TestGraphOfConvexPolygons.test_extra_seed_points_are_seeded_before_the_coverage_grid)` (+1 more)

#### `SemanticAnnotation.bodies_with_collision`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L864-L865`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L864-L865) (2 LOC)

```python
@property
def bodies_with_collision(self) -> list[Body]
```

**Explanation:** Property returning the subset of `self.bodies` for which `body.has_collision()` is `True`. Frequently used by collision checking, GCS obstacle builders, and perception utilities.

**Returns:** `list[Body]`

**Implementation Details:**
- Key calls: `x.has_collision`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 12, dynamic: 6, tests: 44)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:350 (ElevatorNavigation._current_floor)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:386 (_ExternalCollisionAvoidanceTask._groups_avoiding_external_collisions)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:198 (AvoidExternalCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:263 (AvoidSelfCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:335 (AllowCollisionForEndEffector._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:403 (AllowSelfCollisions._update)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:692 (AllowCollisionBetweenFingers._finger_bodies)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:912 (SelfCollisionMatrixRule.compute_self_collision_matrix)` (+6 more)
- Test references: `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2113 (test_attached_self_collision_avoid_stick)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2178 (test_avoid_self_collision_specific_link)`, `test/giskardpy_test/test_motion_statechart/test_collision_avoidance_tasks.py:2386 (test_avoid_collision_box_between_3_boxes)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:276 (_closest_contact_with)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:319 (test_buffer_zone_scaling_sent_to_the_server_shrinks_the_buffer_zone_near_the_goal)` (+39 more)

#### `SemanticAnnotation.mass`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L868-L878`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L868-L878) (11 LOC)

```python
@property
def mass(self) -> float
```

**Explanation:** Read-only property returning `sum((body.inertial.mass for body in self._distinct_bodies() if body.inertial is not None))`.

**Returns:** `float` — The mass of what the annotation references: the sum of the masses of its bodies, the bodies of its parts included. A body that states no inertial properties counts as weightless.

**Implementation Details:**
- Key calls: `sum`, `self._distinct_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 17)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:358 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:390 (MJCFParser.parse_inertial)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:348 (InertialConverter.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:537 (BodyConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2914 (MujocoBuilder._end_build)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2908 (MujocoBuilder._end_build)` (+2 more)
- Test references: `test/experiments_test/confidence_aware_eql/test_data_generation.py:79 (test_generated_masses_are_sampled_within_a_plausible_range)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:77 (test_generated_masses_are_sampled_within_a_plausible_range)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:85 (test_generated_masses_are_sampled_within_a_plausible_range)`, `test/experiments_test/confidence_aware_eql/test_data_generation.py:83 (test_generated_masses_are_sampled_within_a_plausible_range)`, `test/semantic_digital_twin_test/test_adapters/test_gazebo.py:232 (TestSingleModelParsing.test_parses_inertial_properties)` (+12 more)

#### `SemanticAnnotation._distinct_bodies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L880-L884`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L880-L884) (5 LOC)

```python
def _distinct_bodies(self) -> list[Body]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Body]` — `bodies`, each once, told apart by their ids.

**Implementation Details:**
- Key calls: `list`, `{body.id: body for body in self.bodies}.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:497 (IsGraspable.grasp_surface)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:876 (SemanticAnnotation.mass)`

#### `SemanticAnnotation.as_bounding_box_collection_at_origin`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L886-L900`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L886-L900) (15 LOC)

```python
def as_bounding_box_collection_at_origin(self, origin: HomogeneousTransformationMatrix) -> BoundingBoxCollection
```

**Explanation:** Aggregates the collision bounding boxes of every body in `self.bodies_with_collision` relative to `origin` by calling `entity.collision.as_bounding_box_collection_at_origin(origin)` and merging all collections via `BoundingBoxCollection.merge_all`.

**Contract (Docstring):** Returns a bounding box collection that contains the bounding boxes of all bodies
in this semantic annotation.

**Parameters:**
- `origin`: `HomogeneousTransformationMatrix`

**Returns:** `BoundingBoxCollection` — A collection of bounding boxes in world-space coordinates.

**Implementation Details:**
- Key calls: `BoundingBoxCollection.merge_all`, `entity.collision.as_bounding_box_collection_at_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 2, tests: 7)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:224 (PathPlanningNavigateAction._extent_of)`, `experiments/src/experiments/graph_of_convex_sets_experiments.py:558 (GraphOfConvexSetsFreespaceBenchmark._collect_obstacles)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:1003 (Wall.bloated_bounding_box_collection)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:912 (SemanticAnnotation.as_bounding_box_collection_in_frame)`
- Test references: `test/conftest.py:715 (_apartment_world_setup)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:953 (test_gcs_navigation_plans_on_the_floor_the_robot_stands_on)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:86 (PipelineTestCase.test_center_local_geometry_and_preserve_world_pose)`, `test/semantic_digital_twin_test/test_pipeline/test_pipeline.py:110 (PipelineTestCase.test_center_local_geometry_and_preserve_world_pose)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:715 (test_planar_free_space_computes_a_missing_supporting_surface)` (+2 more)

#### `SemanticAnnotation.as_bounding_box_collection_in_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L902-L914`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L902-L914) (13 LOC)

```python
def as_bounding_box_collection_in_frame(self, reference_frame: KinematicStructureEntity) -> BoundingBoxCollection
```

**Explanation:** Returns a merged `BoundingBoxCollection` of all collision bodies in this semantic annotation expressed in `reference_frame` by delegating to `as_bounding_box_collection_at_origin(HomogeneousTransformationMatrix(reference_frame=reference_frame))`.

**Contract (Docstring):** Provides the bounding box collection for this entity in the given reference
frame.

**Parameters:**
- `reference_frame`: `KinematicStructureEntity` — The reference frame to express the bounding boxes in.

**Returns:** `BoundingBoxCollection` — A collection of bounding boxes in world-space coordinates.

**Implementation Details:**
- Key calls: `self.as_bounding_box_collection_at_origin`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 14, tests: 7)
- Cross-package callers: `experiments/src/experiments/robocasa_kitchen_demo.py:255 (_counter_top_surface)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:791 (Floor.navigable_space)`
- Test references: `test/coraplex_test/test_container_actions.py:157 (test_back_off_pose_clears_the_drawer_of_a_grasp_from_above)`, `test/coraplex_test/test_tracy_montessori_demo.py:66 (test_the_closed_pads_stay_clear_of_the_table_at_every_pieces_grasp)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:81 (test_the_mounting_table_is_a_table_at_the_robots_root)`, `test/semantic_digital_twin_test/test_robots/test_tracy_mujoco.py:343 (test_an_arm_swung_into_a_wall_is_shown_where_the_wall_stops_it)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:672 (TestFactories.test_supporting_surface_on_top_of_table_with_origin_at_a_corner)` (+2 more)

#### `SemanticAnnotation._referenced_semantic_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L916-L939`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L916-L939) (24 LOC)

```python
def _referenced_semantic_annotations(self) -> set[SemanticAnnotation]
```

**Explanation:** Extract all direct SemanticAnnotation dependencies from a given
SemanticAnnotation.

**Returns:** `set[SemanticAnnotation]` — A set of SemanticAnnotations that are referenced by the given annotation.

**Implementation Details:**
- Key calls: `introspector.discover`, `getattr`, `isinstance`, `dependencies.add`, `DataclassOnlyIntrospector`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world.py:979 (World._topologically_sort_semantic_annotations)`

### Class `Connection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L943-L1317`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L943-L1317) | **Bases:** `WorldEntityWithSimulatorProperties`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 13 test

Represents a connection between two entities in the world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `UUID` | `field(init=False)` | The identifier of this connection, derived from the ids of its parent and child.  Every copy of a connection, in any world, therefore carries the same id. |
| `_world` | `World \| None` | `field(default=None, repr=False, hash=False, init=False)` | Setting init=False because it should only be set by the World, not during initialization. |
| `parent` | `KinematicStructureEntity` | *(required)* | The parent KinematicStructureEntity of the connection. |
| `child` | `KinematicStructureEntity` | *(required)* | The child KinematicStructureEntity of the connection. |
| `parent_T_connection_expression` | `HomogeneousTransformationMatrix` | `field(default=None)` | The constant pose of the connection relative to its parent.  > **Warning:** In a world, change it only through `update_parent_T_connection`:     a direct assignment is not recorded, published or rolled back. |
| `_kinematics` | `HomogeneousTransformationMatrix` | `field(default_factory=HomogeneousTransformationMatrix, init=False)` |  |
| `connection_T_child_expression` | `HomogeneousTransformationMatrix` | `field(default=None)` | The origin expression of a connection is split into 2 transforms: 1. parent_T_connection describes the pose of the connection relative to its parent and must be constant.    It typically describes the fixed part of the origin expression, equivalent to the origin tag in urdf.  3. A transformation describing the connection's kinematics.    For example, how a revolute joint rotate around its axis.    This is always created by the connection and not should be copied. 2. connection_T_child describes the pose of the child relative to the connection and must be constant.  This split is necessary for copying Connections, because they need parent_T_connection as an input parameter and  connection_T_child is generated in the __post_init__ method.  > **Warning:** Set it only before the connection is added to a world: a later     assignment is not recorded, published or rolled back. Replace the connection. |

#### `Connection.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1001-L1036`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1001-L1036) (36 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-initialization hook that deterministically computes `self.id = uuid.uuid5(self.parent.id, str(self.child.id))`, assigns a default name if omitted, defaults missing `parent_T_connection_expression`/`connection_T_child_expression` to identity transforms, verifies both offset transforms are constant (raising `RuntimeError` if they contain free variables), validates their reference/child frames (raising `ReferenceFrameMismatchError` on mismatch), and binds `parent` and `child` frames.

**Implementation Details:**
- Mutates state: `self.connection_T_child_expression`, `self.id`, `self.name`, `self.parent_T_connection_expression`
- Key calls: `ReferenceFrameMismatchError`, `self._validate_parent_T_connection_frame`, `self.connection_T_child_expression.is_constant`, `RuntimeError`, `self.parent_T_connection_expression.free_variables`, `self.parent_T_connection_expression.is_constant`, `HomogeneousTransformationMatrix`, `self._generate_default_name`, `uuid.uuid5`, `str`
- Raises: `ReferenceFrameMismatchError`; `RuntimeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Overridden by: `semantic_digital_twin.world_description.connections.ScrewAxisConnection.__post_init__`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:253 (ScrewAxisConnection.__post_init__)`

#### `Connection.update_parent_T_connection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1039-L1059`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1039-L1059) (21 LOC)

```python
@synchronized_attribute_modification
def update_parent_T_connection(self, *, parent_T_connection: HomogeneousTransformationMatrix) -> None
```

**Explanation:** Replace the constant pose of this connection relative to its parent and record
the change in the world's modification history.

**Parameters:**
- `parent_T_connection`: `HomogeneousTransformationMatrix` — The new pose of the connection relative to its parent; it must be constant.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.parent_T_connection_expression`
- Key calls: `parent_T_connection.copy_with_new_reference_frames`, `self._validate_parent_T_connection_frame`
- Raises: `ReferenceFrameMismatchError` (If the pose is expressed relative to another frame than the parent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 8)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:135 (CenterLocalGeometryAndPreserveWorldPose._apply)`, `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:127 (CenterLocalGeometryAndPreserveWorldPose._apply)`
- Test references: `test/coraplex_test/test_locations.py:418 (test_a_target_given_in_a_body_frame_follows_the_body)`, `test/semantic_digital_twin_test/test_worlds/test_modification_block_lifecycle.py:99 (test_updating_connection_origin_is_recorded)`, `test/semantic_digital_twin_test/test_worlds/test_modification_block_lifecycle.py:114 (test_updating_connection_origin_moves_child)`, `test/semantic_digital_twin_test/test_worlds/test_modification_block_lifecycle.py:127 (test_rollback_of_connection_origin_update_restores_it)`, `test/semantic_digital_twin_test/test_worlds/test_modification_block_lifecycle.py:146 (test_updating_connection_origin_leaves_given_pose_unchanged)` (+3 more)

#### `Connection._validate_parent_T_connection_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1061-L1077`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1061-L1077) (17 LOC)

```python
def _validate_parent_T_connection_frame(self, *, parent_T_connection: HomogeneousTransformationMatrix) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parent_T_connection`: `HomogeneousTransformationMatrix` — A pose of this connection relative to its parent.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ReferenceFrameMismatchError`
- Raises: `ReferenceFrameMismatchError` (If the pose is expressed relative to another frame than the parent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1022 (Connection.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1051 (Connection.update_parent_T_connection)`

#### `Connection._serialized_fields`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1080-L1088`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1080-L1088) (9 LOC)

```python
@classmethod
def _serialized_fields(cls) -> list[Field]
```

**Explanation:** The fields a connection carries in its json.

Everything its constructor takes, since that is what makes the connection what
it is; what it computes from those is left out and computed again when it is
read.

**Returns:** `list[Field]` — Returns `[field_ for field_ in fields(cls) if field_.init]`.

**Implementation Details:**
- Key calls: `fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1094 (Connection.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1107 (Connection._from_json)`

#### `Connection.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1090-L1102`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1090-L1102) (13 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Key calls: `self._serialized_fields`, `getattr`, `isinstance`, `WorldEntityReference(subject=field_.name).write`, `WorldEntityReference`, `to_json`, `SubclassJSONSerializer.to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 5)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Overridden by: `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection.to_json`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection.to_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:45 (PiecewiseConstantCurvatureConnection.to_json)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/soft_connections.py:215 (CosseratRodConnection.to_json)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:167 (test_an_entity_a_reference_cannot_be_resolved_to_is_named)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:186 (test_a_reference_resolves_to_the_entity_it_names)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:707 (test_a_connection_survives_a_json_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:289 (TestSoftConnectionRebuilding.test_a_piecewise_constant_curvature_segment_survives_a_json_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:303 (TestSoftConnectionRebuilding.test_a_cosserat_rod_segment_survives_a_json_round_trip)`

#### `Connection._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1105-L1113`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1105-L1113) (9 LOC)

```python
@classmethod
def _from_json(cls, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — Returns `cls(**arguments)`.

**Implementation Details:**
- Key calls: `cls`, `cls._serialized_fields`, `WorldEntityReference`, `reference.resolve`, `from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection._from_json`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection._from_json`

#### `Connection.origin_expression`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1116-L1121`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1116-L1121) (6 LOC)

```python
@property
def origin_expression(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property returning the full symbolic parent-to-child transform expression `self.parent_T_connection_expression @ self._kinematics @ self.connection_T_child_expression` used when compiling forward kinematics.

**Returns:** `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 5, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2657 (World._manually_compute_world_root_T_self)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2663 (World._manually_compute_world_root_T_self)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1196 (Connection.origin_as_position_quaternion)`
- Test references: `test/semantic_digital_twin_test/test_robots/test_world_two_arm_robot.py:9 (test_simple_two_arm_robot)`, `test/semantic_digital_twin_test/test_robots/test_world_two_arm_robot.py:8 (test_simple_two_arm_robot)`

#### `Connection.reference_origin_expression`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1124-L1136`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1124-L1136) (13 LOC)

```python
@property
def reference_origin_expression(self) -> HomogeneousTransformationMatrix
```

**Explanation:** The parent-to-child transform at the reference configuration, excluding the
variable joint `_kinematics`.

> **Note:**
    A simulator must place a body's static frame with this rather than
    `origin_expression`: the latter depends on the current joint
    state, which the simulator joint would then apply a second time.

**Returns:** `HomogeneousTransformationMatrix` — The constant parent-to-child transform with the joint at zero.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1206 (Connection.reference_origin_as_position_quaternion)`

#### `Connection.active_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1139-L1140`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1139-L1140) (2 LOC)

```python
@property
def active_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Base property returning an empty list `[]`; actuated connection subclasses (`ActiveConnection`, `OmniDrive`, `DifferentialDrive`, etc.) override it to expose their controllable DOFs.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 4, tests: 9)
- Overridden by: `semantic_digital_twin.world_description.connections.ActiveConnection1DOF.active_dofs`, `semantic_digital_twin.world_description.connections.OmniDrive.active_dofs`, `semantic_digital_twin.world_description.connections.DifferentialDrive.active_dofs`, `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection.active_dofs`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection.active_dofs`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:233 (GarmiNeck.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:405 (GarmiLeftGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:465 (GarmiRightGripper.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:522 (GarmiLeftArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:578 (GarmiRightArm.setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/garmi.py:636 (GarmiTorso.setup_hardware_interfaces)` (+6 more)
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:179 (test_reference_origin_excludes_joint_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:209 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:211 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:214 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:289 (test_screw_connection_origin_couples_rotation_and_translation)` (+4 more)

#### `Connection.passive_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1143-L1144`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1143-L1144) (2 LOC)

```python
@property
def passive_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Base property returning an empty list `[]`; passive or hybrid connection subclasses (`Connection6DoF`, `WheeledDrive`, etc.) override it to expose their unactuated pose DOFs.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 2)
- Overridden by: `semantic_digital_twin.world_description.connections.Connection6DoF.passive_dofs`, `semantic_digital_twin.world_description.connections.OmniDrive.passive_dofs`, `semantic_digital_twin.world_description.connections.DifferentialDrive.passive_dofs`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1214 (Connection.dofs)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:609 (test_create_with_dofs_registers_the_six_dof_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:610 (test_create_with_dofs_registers_the_six_dof_state)`

#### `Connection.controlled_dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1147-L1148`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1147-L1148) (2 LOC)

```python
@property
def controlled_dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Property returning the subset of `self.active_dofs` whose `dof.has_hardware_interface` flag is `True`.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1436 (AbstractRobot.degrees_of_freedom_with_hardware_interface)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:206 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:211 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:216 (test_has_hardware_interface_round_trip)`

#### `Connection.is_controlled`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1151-L1152`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1151-L1152) (2 LOC)

```python
@property
def is_controlled(self)
```

**Explanation:** Base property returning `False`; overridden by active connections to indicate whether the connection is controlled by a robot controller.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 6)
- Overridden by: `semantic_digital_twin.world_description.connections.ActiveConnection.is_controlled`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_rules.py:735 (AllowCollisionForAdjacentPairs._highest_ancestor_reached_without_controlled_connection)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:102 (controlled_joint_names)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:179 (test_a_world_with_an_omni_drive_robot_controls_its_drive)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:188 (test_a_world_with_a_differential_drive_robot_controls_its_drive)`, `test/giskardpy_test/test_ros2_stuff/test_robot_interface_config.py:262 (test_closed_loop_does_not_control_a_drive_nothing_commands)`, `test/giskardpy_test/test_ros2_stuff/test_stretch_configs.py:24 (test_stretch_declares_both_wheels_as_controlled)` (+1 more)

#### `Connection.has_hardware_interface`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1155-L1156`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1155-L1156) (2 LOC)

```python
@property
def has_hardware_interface(self) -> bool
```

**Explanation:** Base property returning `False`; overridden by actuated connections to report whether their DOFs are backed by a hardware interface.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 20)
- Overridden by: `semantic_digital_twin.world_description.connections.ActiveConnection.has_hardware_interface`
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/progress_monitors.py:543 (StillProgressing.find_blocked_position_limits)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1445 (World.set_dofs_has_hardware_interface)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:117 (ActiveConnection.has_hardware_interface)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/degree_of_freedom.py:291 (DegreeOfFreedom.__deepcopy__)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1148 (Connection.controlled_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:694 (SetDofHasHardwareInterface.revert)` (+1 more)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_stretch.py:119 (test_standalone_interface_controls_the_base_drive)`, `test/semantic_digital_twin_test/test_adapters/test_json_parsing.py:104 (test_dof_hardware_interface_serialization)`, `test/semantic_digital_twin_test/test_collision_checking/test_collision_matrix.py:525 (TestCollisionRules.test_AllowCollisionForAdjacentPairs)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:205 (test_has_hardware_interface_round_trip)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:210 (test_has_hardware_interface_round_trip)` (+15 more)

#### `Connection._generate_default_name`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1159-L1164`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1159-L1164) (6 LOC)

```python
@classmethod
def _generate_default_name(cls, parent: KinematicStructureEntity, child: KinematicStructureEntity) -> PrefixedName
```

**Explanation:** Classmethod generating a conventional connection name `PrefixedName(f'{parent.name.name}_T_{child.name.name}', prefix=child.name.prefix)` whenever no explicit name is passed.

**Parameters:**
- `parent`: `KinematicStructureEntity`
- `child`: `KinematicStructureEntity`

**Returns:** `PrefixedName`

**Implementation Details:**
- Key calls: `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:328 (ScrewAxisConnection.create_with_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:611 (Connection6DoF.create_with_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:862 (OmniDrive.create_with_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:1012 (DifferentialDrive.create_with_dofs)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1003 (Connection.__post_init__)`

#### `Connection.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1166-L1167`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1166-L1167) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes a hash from `(self.parent, self.child)` since at most one kinematic-tree edge connects a given parent-child pair.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.__hash__`

#### `Connection.origin`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1170-L1174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1170-L1174) (5 LOC)

```python
@property
def origin(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property returning the evaluated relative `HomogeneousTransformationMatrix` from `self.parent` to `self.child` via `self._world.compute_forward_kinematics(self.parent, self.child)`.

**Returns:** `HomogeneousTransformationMatrix` — The relative transform between the parent and child frame.

**Implementation Details:**
- Key calls: `self._world.compute_forward_kinematics`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 4, dynamic: 8, tests: 24)
- Overridden by: `semantic_digital_twin.world_description.connections.Connection6DoF.origin`, `semantic_digital_twin.world_description.connections.Connection6DoF.origin[setter]`, `semantic_digital_twin.world_description.connections.WheeledDrive.origin`, `semantic_digital_twin.world_description.connections.WheeledDrive.origin[setter]`
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:208 (Nudge.on_tick)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:204 (Nudge.on_tick)`, `coraplex/src/coraplex/testing.py:127 (setup_world)`, `coraplex/src/coraplex/testing.py:132 (setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:78 (build_cram_world)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:202 (RelationalCircuitExperimentObject2D.spawn)` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:273 (RobotSpecification._move_localization_to_its_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1905 (World.merge_world_at_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:651 (Connection6DoF.origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:729 (WheeledDrive.origin)`
- Test references: `test/robokudo_test/_perception_world.py:224 (world_with_a_head_camera)`, `test/robokudo_test/test_perception_beliefs.py:180 (add_perceivable_object)`, `test/segmind_test/test_detectors/test_detectors_reporting_both_ends.py:73 (_place)`, `test/segmind_test/test_detectors/test_grasps.py:113 (_move_to)`, `test/segmind_test/test_detectors/test_grasps.py:330 (_raise_by)` (+19 more)

#### `Connection.origin[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1177-L1180`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1177-L1180) (4 LOC)

```python
@origin.setter
def origin(self, value)
```

**Explanation:** Base setter that raises `NotImplementedError` because arbitrary connections (such as fixed or 1-DoF joints) cannot accept an arbitrary 6-DoF origin matrix; overridden by `Connection6DoF` and `WheeledDrive`.

**Parameters:**
- `value`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 4, dynamic: 8, tests: 24)
- Overridden by: `semantic_digital_twin.world_description.connections.Connection6DoF.origin`, `semantic_digital_twin.world_description.connections.Connection6DoF.origin[setter]`, `semantic_digital_twin.world_description.connections.WheeledDrive.origin`, `semantic_digital_twin.world_description.connections.WheeledDrive.origin[setter]`
- Cross-package callers: `coraplex/demos/coraplex_failure_handling_demo/demo.py:208 (Nudge.on_tick)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:204 (Nudge.on_tick)`, `coraplex/src/coraplex/testing.py:127 (setup_world)`, `coraplex/src/coraplex/testing.py:132 (setup_world)`, `experiments/src/experiments/ormatic_experiments/reliability.py:78 (build_cram_world)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:202 (RelationalCircuitExperimentObject2D.spawn)` (+3 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/robots.py:273 (RobotSpecification._move_localization_to_its_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:1905 (World.merge_world_at_pose)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:651 (Connection6DoF.origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:729 (WheeledDrive.origin)`
- Test references: `test/robokudo_test/_perception_world.py:224 (world_with_a_head_camera)`, `test/robokudo_test/test_perception_beliefs.py:180 (add_perceivable_object)`, `test/segmind_test/test_detectors/test_detectors_reporting_both_ends.py:73 (_place)`, `test/segmind_test/test_detectors/test_grasps.py:113 (_move_to)`, `test/segmind_test/test_detectors/test_grasps.py:330 (_raise_by)` (+19 more)

#### `Connection._as_position_quaternion`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1183-L1193`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1183-L1193) (11 LOC)

```python
@staticmethod
def _as_position_quaternion(parent_T_child: HomogeneousTransformationMatrix) -> Matrix
```

**Explanation:** Stack a transform's translation and rotation into a single row.

**Parameters:**
- `parent_T_child`: `HomogeneousTransformationMatrix`

**Returns:** `Matrix` — A 1x7 matrix of `[x, y, z, qx, qy, qz, qw]`.

**Implementation Details:**
- Key calls: `Matrix.vstack`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1196 (Connection.origin_as_position_quaternion)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:1206 (Connection.reference_origin_as_position_quaternion)`

#### `Connection.origin_as_position_quaternion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1195-L1196`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1195-L1196) (2 LOC)

```python
def origin_as_position_quaternion(self) -> Matrix
```

**Explanation:** Converts `self.origin_expression` into a symbolic 7-element `[x, y, z, qx, qy, qz, qw]` `Matrix` via `self._as_position_quaternion` for FK compilation.

**Returns:** `Matrix`

**Implementation Details:**
- Key calls: `self._as_position_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2112 (MujocoFreeJoint.home_joint_positions)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:161 (TfPublisherModelCallback.update_connections_to_expression)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:171 (test_reference_origin_excludes_joint_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:181 (test_reference_origin_excludes_joint_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:300 (test_screw_connection_origin_couples_rotation_and_translation)`

#### `Connection.reference_origin_as_position_quaternion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1198-L1206`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1198-L1206) (9 LOC)

```python
def reference_origin_as_position_quaternion(self) -> Matrix
```

**Explanation:** The reference-configuration origin (see `reference_origin_expression`) as
a stacked position and quaternion, so a simulator can place a body's static
frame independently of the current joint state.

**Returns:** `Matrix` — A 1x7 matrix of `[x, y, z, qx, qy, qz, qw]`.

**Implementation Details:**
- Key calls: `self._as_position_quaternion`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:480 (KinematicStructureEntityConverter._convert)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:172 (test_reference_origin_excludes_joint_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:183 (test_reference_origin_excludes_joint_state)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:283 (test_screw_connection_origin_couples_rotation_and_translation)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:305 (test_screw_connection_origin_couples_rotation_and_translation)`

#### `Connection.dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1209-L1214`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1209-L1214) (6 LOC)

```python
@property
def dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Property returning all `DegreeOfFreedom` objects associated with this connection, ordered as `self.active_dofs + self.passive_dofs`.

**Contract (Docstring):** Returns the degrees of freedom associated with this connection, active ones
first.

**Returns:** `list[DegreeOfFreedom]`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 21, tests: 24)
- Cross-package callers: `giskardpy/src/giskardpy/motion_statechart/monitors/overwrite_state_monitors.py:104 (SetOdometry.compute_world_access)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:743 (Connection1DOFConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:825 (Connection6DOFConverter._convert)`
- Test references: `test/coraplex_test/test_plan/test_world_access.py:79 (test_setting_the_odometry_moves_the_degrees_of_freedom_of_the_drive)`, `test/cramph_test/test_statechart/test_run_start_positions.py:59 (SetsTheSliderOnStart.compute_world_access)`, `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:258 (test_a_degree_of_freedom_the_controller_does_not_command_leaves_the_robot_at_rest)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:271 (test_mimic_joints)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:627 (test_create_with_dofs_of_fixed_connection_adds_no_degrees_of_freedom)` (+19 more)

#### `Connection.create_with_dofs`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1218-L1241`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1218-L1241) (24 LOC)

```python
@classmethod
@abstractmethod
def create_with_dofs(cls, *, world: World, parent: KinematicStructureEntity, child: KinematicStructureEntity, name: PrefixedName | None=None, parent_T_connection_expression: HomogeneousTransformationMatrix | None=None, connection_T_child_expression: HomogeneousTransformationMatrix | None=None) -> Self
```

**Explanation:** Generates the degrees of freedom for this connection into the given world and
initializes the connection with them.

**Parameters:**
- `world`: `World` — Reference to the world where the dofs should be added.
- `parent`: `KinematicStructureEntity` — Parent of the connection.
- `child`: `KinematicStructureEntity` — Child of the connection.
- `name`: `PrefixedName | None` = `None` — Name of the connection. If `None`, a default is generated from parent and child.
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the connection relative to its parent.
- `connection_T_child_expression`: `HomogeneousTransformationMatrix | None` = `None` — Constant pose of the child relative to the connection.

**Returns:** `Self`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 6)
- Overridden by: `semantic_digital_twin.world_description.connections.FixedConnection.create_with_dofs`, `semantic_digital_twin.world_description.connections.ScrewAxisConnection.create_with_dofs`, `semantic_digital_twin.world_description.connections.Connection6DoF.create_with_dofs`, `semantic_digital_twin.world_description.connections.OmniDrive.create_with_dofs`, `semantic_digital_twin.world_description.connections.DifferentialDrive.create_with_dofs`, `semantic_digital_twin.world_description.soft_connections.PiecewiseConstantCurvatureConnection.create_with_dofs`, `semantic_digital_twin.world_description.soft_connections.CosseratRodConnection.create_with_dofs`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1130 (MobileBase.create_drive)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:216 (ConnectionSpecification.connect)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:46 (_add_drive)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:428 (test_copy_with_new_parent_keeps_name)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:508 (test_create_with_dofs_rejects_unknown_keyword_argument)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:528 (test_create_with_dofs_applies_drive_velocity_limits)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:703 (test_a_connection_survives_a_json_round_trip)` (+1 more)

#### `Connection.copy_with_new_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1243-L1262`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1243-L1262) (20 LOC)

```python
def copy_with_new_parent(self, new_parent: KinematicStructureEntity, parent_T_connection_expression: HomogeneousTransformationMatrix) -> Self
```

**Explanation:** Create a copy of this connection re-parented under `new_parent`, using
`parent_T_connection_expression` as the new parent offset and keeping the same
name, child, degrees of freedom and everything else the connection was built
with. Used to move a branch without collapsing its connection.

**Parameters:**
- `new_parent`: `KinematicStructureEntity`
- `parent_T_connection_expression`: `HomogeneousTransformationMatrix`

**Returns:** `Self` — Returns `replace(self, name=PrefixedName(self.name.name, prefix=self.name.prefix), parent=new_parent, parent_T_connection_expression=parent_T_connection_expression, simulator_additional_pro`.

**Implementation Details:**
- Key calls: `replace`, `PrefixedName`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:2138 (World.move_branch)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2122 (World.move_branch)`
- Test references: `test/semantic_digital_twin_test/test_connections/test_connections.py:378 (test_screw_axis_connection_copy_with_new_parent_preserves_screw_axis)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:437 (test_copy_with_new_parent_keeps_name)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:229 (TestSoftConnectionRebuilding.test_a_re_parented_piecewise_constant_curvature_segment_keeps_its_name)`, `test/semantic_digital_twin_test/test_connections/test_soft_connections.py:239 (TestSoftConnectionRebuilding.test_a_re_parented_cosserat_rod_segment_keeps_its_name)`, `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:453 (test_connection_with_new_parent_has_its_own_properties)`

#### `Connection.copy_with_new_child`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1264-L1282`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1264-L1282) (19 LOC)

```python
def copy_with_new_child(self, new_child: KinematicStructureEntity) -> Self
```

**Explanation:** Create a copy of this connection that connects its parent to `new_child`,
keeping everything else the connection was built with.

**Parameters:**
- `new_child`: `KinematicStructureEntity` — The child of the copy.

**Returns:** `Self` — The copy, named after its parent and new child.

**Implementation Details:**
- Key calls: `replace`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/pipeline/pipeline.py:180 (BodyFactoryReplace._apply)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_copies_keep_simulator_properties.py:467 (test_connection_with_new_child_has_its_own_properties)`, `test/semantic_digital_twin_test/test_worlds/test_world.py:1958 (test_a_connection_copied_with_a_new_child_connects_the_new_child)`

#### `Connection.update_references_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1284-L1297`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1284-L1297) (14 LOC)

```python
def update_references_for_world(self, world: World)
```

**Explanation:** Updates the parent and child references of this connection to the given world as
well as the references from the expression.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Mutates state: `self.child`, `self.parent`
- Key calls: `world.is_kinematic_structure_entity_in_world`, `world.get_kinematic_structure_entity_by_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world.py:1945 (World.merge_world)`

#### `Connection._calculate_local_kinematics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1299-L1317`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1299-L1317) (19 LOC)

```python
def _calculate_local_kinematics(self, transformation: HomogeneousTransformationMatrix) -> HomogeneousTransformationMatrix
```

**Explanation:** Un-compose an origin with this connection's constant offsets, leaving the part a
degree of freedom can carry.

**Parameters:**
- `transformation`: `HomogeneousTransformationMatrix` — The desired origin, already expressed in the parent frame. Callers accepting other frames convert first.

**Returns:** `HomogeneousTransformationMatrix` — The local kinematics producing that origin.

**Implementation Details:**
- Key calls: `self.parent_T_connection_expression.inverse`, `self.connection_T_child_expression.inverse`, `isinstance`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:679 (Connection6DoF.origin)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/connections.py:755 (WheeledDrive.origin)`

### Class `Actuator`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1372-L1411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1372-L1411) | **Bases:** `WorldEntityWithSimulatorProperties` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 37 prod, 14 test

Represents an actuator in the world model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_dofs` | `list[DegreeOfFreedom]` | `field(default_factory=list, init=False, repr=False)` |  |

#### `Actuator.dofs`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1380-L1384`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1380-L1384) (5 LOC)

```python
@property
def dofs(self) -> list[DegreeOfFreedom]
```

**Explanation:** Returns the degrees of freedom associated with this actuator.

**Returns:** `list[DegreeOfFreedom]` — Returns `self._dofs`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 21, tests: 24)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:848 (ActuatorConverter._convert)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1034 (MujocoActuator.create_servo)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2377 (MujocoOmniDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:2470 (MujocoDifferentialDriveJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3290 (MujocoBuilder._build_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4065 (MujocoActuatorSpawner._spawn_actuator)` (+6 more)
- Test references: `test/coraplex_test/test_plan/test_world_access.py:79 (test_setting_the_odometry_moves_the_degrees_of_freedom_of_the_drive)`, `test/cramph_test/test_statechart/test_run_start_positions.py:59 (SetsTheSliderOnStart.compute_world_access)`, `test/giskardpy_test/test_motion_statechart/test_moving_a_branch.py:258 (test_a_degree_of_freedom_the_controller_does_not_command_leaves_the_robot_at_rest)`, `test/semantic_digital_twin_test/test_adapters/test_urdf.py:271 (test_mimic_joints)`, `test/semantic_digital_twin_test/test_connections/test_connections.py:627 (test_create_with_dofs_of_fixed_connection_adds_no_degrees_of_freedom)` (+19 more)

#### `Actuator.add_dof`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1386-L1392`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1386-L1392) (7 LOC)

```python
def add_dof(self, dof: DegreeOfFreedom) -> None
```

**Explanation:** Adds a degree of freedom to this actuator.

**Parameters:**
- `dof`: `DegreeOfFreedom` — The degree of freedom to add.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._dofs.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 13)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:769 (MJCFParser.parse_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/mjcf.py:767 (MJCFParser.parse_actuator)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:480 (AbstractRobotPart._add_servo)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:549 (AddActuatorModification.apply)`
- Test references: `test/cramph_test/test_executor/test_pacer.py:209 (SimulationOfSettlingJoints.world)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_differential_drive.py:67 (_servoed_rover)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_entity_names.py:134 (add_pendulum)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:59 (test_the_servo_actuator_is_a_pd_law_clamped_to_the_joints_range)`, `test/semantic_digital_twin_test/test_adapters/test_mujoco_servos.py:74 (test_the_velocity_servo_actuator_pushes_against_the_velocity_error)` (+8 more)

#### `Actuator.copy_for_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1394-L1402`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1394-L1402) (9 LOC)

```python
def copy_for_world(self, world: World) -> Self
```

**Explanation:** `WorldEntityWithID.copy_for_world`, where the copy also drives the degrees
of freedom of `world` with the ids of this actuator's.

**Parameters:**
- `world`: `World`

**Returns:** `Self` — Returns `copied`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `copied.add_dof`, `world.get_degree_of_freedom_by_id`, `super().copy_for_world`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.copy_for_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/world_description/world_modification.py:558 (AddActuatorModification.update_reference_for_world)`

#### `Actuator.set_point`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1405-L1411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1405-L1411) (7 LOC)

```python
@property
def set_point(self) -> float
```

**Explanation:** The value the world commands this actuator to: by default, the position the
world holds for its one degree of freedom.

**Returns:** `float` — Returns `float(self._world.state[degree_of_freedom.id].position)`.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.world_description.world_entity.VelocityServo.set_point`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:1991 (MujocoConnectionJoints.control_of)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4579 (MujocoSynchronizer._position_servo_control)`

### Class `PositionServo`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1415-L1426`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1415-L1426) | **Bases:** `Actuator` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 9 prod, 21 test

An actuator that drives its degree of freedom towards a commanded position with a
PD law: the position the world holds for the degree of freedom is the servo's set
point, which the degree of freedom then reaches through the physics rather than
being teleported there.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gains` | `ServoGains` | `field(kw_only=True)` | How hard the servo pulls the degree of freedom towards the set point. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VelocityServo`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1430-L1445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1430-L1445) | **Bases:** `Actuator` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 10 test

An actuator that drives its degree of freedom at a commanded velocity: the velocity
the world holds for the degree of freedom is the servo's set point, and where the
degree of freedom ends up is what the physics makes of it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `gains` | `VelocityServoGains` | `field(kw_only=True)` | How hard the servo pushes the degree of freedom towards the set point. |

#### `VelocityServo.set_point`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:L1443-L1445`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py#L1443-L1445) (3 LOC)

```python
@property
def set_point(self) -> float
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.Actuator.set_point`):** The value the world commands this actuator to: by default, the position the
world holds for its one degree of freedom.

Read-only property returning `float(self._world.state[degree_of_freedom.id].velocity)`.

**Returns:** `float` — Returns `float(self._world.state[degree_of_freedom.id].velocity)`.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.Actuator.set_point`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4555 (MujocoSynchronizer._actuator_controls)`
