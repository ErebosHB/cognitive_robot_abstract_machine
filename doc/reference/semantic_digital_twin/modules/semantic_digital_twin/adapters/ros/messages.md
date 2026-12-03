[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.messages`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py) (232 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 6 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines the JSON-serializable synchronization message dataclasses (`WorldStateUpdate`, `ModificationBlock`, `WorldUpdate`, `LoadModel`, `WorldModelSnapshot`, and `SnapshotField`) exchanged by `WorldSynchronizer` and `FetchWorldServer`.

> **Module docstring:** The messages the synchronizers of worlds exchange over ROS 2 topics, and the snapshot a
world is fetched as.

## Contents

- **Classes:** [`WorldStateUpdate`](#class-worldstateupdate) (0 methods), [`ModificationBlock`](#class-modificationblock) (0 methods), [`WorldUpdate`](#class-worldupdate) (2 methods), [`LoadModel`](#class-loadmodel) (0 methods), [`SnapshotField`](#class-snapshotfield) (0 methods), [`WorldModelSnapshot`](#class-worldmodelsnapshot) (5 methods)

## Classes

### Class `WorldStateUpdate`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L33-L42`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L33-L42) | **Bases:** `Message` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 14 test

Class describing the updates to the free variables of a world state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ids` | `list[UUID]` | *(required)* | The ids of the changed free variables. |
| `states` | `list[float]` | *(required)* | The states of the changed free variables. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ModificationBlock`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L46-L52`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L46-L52) | **Bases:** `Message` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 6 test

Message describing the modifications done to a world.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modifications` | `WorldModelModificationBlock` | *(required)* | The modifications done to a world. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldUpdate`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L56-L94`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L56-L94) | **Bases:** `Message` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 16 test

Combined model and state update published on a single ordered ROS topic.

Sending both types of change on the same topic gives FIFO delivery guarantees:
a model update published before a state update is always received before that
state update, eliminating the cross-topic ordering race present when model and
state travel on separate topics.

Either field may be `None` when only one type of change is being communicated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modification_block` | `ModificationBlock \| None` | `None` | The model modification to apply, if any. |
| `state_update` | `WorldStateUpdate \| None` | `None` | The state values to apply, if any. |

#### `WorldUpdate.modification_block_json_key`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L75-L86`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L75-L86) (12 LOC)

```python
@classproperty
def modification_block_json_key(cls) -> str
```

**Explanation:** The key under which a serialized world update holds its model modification: the
name of the one field that holds a `ModificationBlock`.

**Returns:** `str` — Returns `key`.

**Implementation Details:**
- Key calls: `fields`, `get_args`, `get_type_hints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:94 (WorldUpdate.carries_model_modification)`

#### `WorldUpdate.carries_model_modification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L89-L94`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L89-L94) (6 LOC)

```python
@classmethod
def carries_model_modification(cls, *, received: ReceivedMessage) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `received`: `ReceivedMessage` — A message of a world synchronizer, not yet built.

**Returns:** `bool` — Whether the message is a world update that modifies the model.

**Implementation Details:**
- Key calls: `received.content.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:417 (WorldSynchronizer.has_buffered_model_modification)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:537 (WorldSynchronizer._count_leading_state_only_messages)`

### Class `LoadModel`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L98-L104`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L98-L104) | **Bases:** `Message` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 3 test

Message for requesting the loading of a model identified by its primary key.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `primary_key` | `int` | *(required)* | The primary key identifying the model to be loaded. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SnapshotField`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L107-L125`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L107-L125) | **Bases:** `StrEnum` | **Class references:** 15 prod, 2 test

The parts a serialized world snapshot is made of.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorldModelSnapshot`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L129-L232`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L129-L232) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 9 test

Snapshot containing the complete modification history and the latest world state.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `modifications` | `list[WorldModelModificationBlock]` | *(required)* | The ordered list of world model modification blocks. |
| `ids` | `list[UUID]` | *(required)* | The names of the free variables contained in the state snapshot. |
| `states` | `list[float]` | *(required)* | The values of the free variables contained in the state snapshot. |
| `stream_positions` | `list[StreamPosition]` | `field(default_factory=list)` | The position of the last message of each publisher whose changes the snapshot contains; a publisher it names no position of contributed nothing to it. |

#### `WorldModelSnapshot.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L149-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L149-L161) (13 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes a `WorldModelSnapshot` into a JSON dictionary keyed by `SnapshotField` (`MODIFICATIONS`, `STATE` with `IDS` and `STATES`, and `STREAM_POSITIONS`) using `krrood`'s `to_json` on top of `SubclassJSONSerializer.to_json`.

**Contract (Docstring):** `SubclassJSONSerializer.to_json`, laid out by `SnapshotField`.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`, `to_json`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 2, tests: 2)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Cross-package callers: `robokudo/src/robokudo/annotators/storage.py:134 (StorageWriter.update)`
- Test references: `test/robokudo_test/test_camera_replay.py:154 (_snapshot)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:315 (TestSnapshotStreamPositions.test_snapshot_without_stream_positions_names_none)`

#### `WorldModelSnapshot._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L164-L178`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L164-L178) (15 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation:** `SubclassJSONSerializer._from_json` of a snapshot laid out by
`SnapshotField`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `cls`, `from_json`, `data.get`, `state.get`, `cls.stream_positions_from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

#### `WorldModelSnapshot.stream_positions_from_json`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L181-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L181-L191) (11 LOC)

```python
@staticmethod
def stream_positions_from_json(*, json_data: dict[str, Any]) -> list[StreamPosition]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `json_data`: `dict[str, Any]` — A serialized snapshot.

**Returns:** `list[StreamPosition]` — The stream positions of the snapshot; none for a snapshot of a server that does not name them.

**Implementation Details:**
- Key calls: `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:177 (WorldModelSnapshot._from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:246 (join_shared_world)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_joining.py:308 (TestSnapshotStreamPositions.test_served_snapshot_names_what_the_server_published)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:318 (TestSnapshotStreamPositions.test_snapshot_without_stream_positions_names_none)`

#### `WorldModelSnapshot.apply_to_json_snapshot_to_world`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L194-L213`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L194-L213) (20 LOC)

```python
@staticmethod
def apply_to_json_snapshot_to_world(world: World, json_data: dict[str, Any], **kwargs)
```

**Explanation:** Replays a JSON-serialized `WorldModelSnapshot` onto `world`: first deserializes and applies every modification block inside `world.modify_world()`, then deserializes DoF IDs and state arrays and applies them via `WorldModelSnapshot._apply_json_state`.

**Contract (Docstring):** Deserialize modifications and state from JSON and apply them to the world.

1. Deserialize modifications from JSON and apply them to the world, block by block.
2. Deserialize state from JSON and apply it to the world.

**Parameters:**
- `world`: `World` — The world to apply the snapshot to.
- `json_data`: `dict[str, Any]` — The JSON data containing the snapshot.
- `**kwargs`

**Implementation Details:**
- Key calls: `WorldModelSnapshot._apply_json_state`, `state.get`, `from_json`, `json_data.get`, `world.modify_world`, `from_json(modification, **kwargs).apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 1)
- Cross-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:223 (StorageReaderInterface._restore_world)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:206 (fetch_world_from_service)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:239 (join_shared_world)`
- Test references: `test/robokudo_test/test_camera_replay.py:193 (test_full_snapshot_replays_only_camera_context)`

#### `WorldModelSnapshot._apply_json_state`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:L216-L232`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py#L216-L232) (17 LOC)

```python
@staticmethod
def _apply_json_state(world: World, ids: list[float], states: list[UUID])
```

**Explanation:** Apply the state contained in the JSON snapshot to the world.

**Parameters:**
- `world`: `World` — The world whose state to update.
- `ids`: `list[float]` — The ids of the free variables.
- `states`: `list[UUID]` — The values of the free variables.

**Implementation Details:**
- Key calls: `world.notify_state_change`, `float`, `zip`, `world.state._index.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/messages.py:213 (WorldModelSnapshot.apply_to_json_snapshot_to_world)`
