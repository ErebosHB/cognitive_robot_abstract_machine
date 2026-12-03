[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.storage`

- **Source:** [`robokudo/src/robokudo/io/storage.py`](../../../../../../robokudo/src/robokudo/io/storage.py) (372 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 16 total functions/methods (14 active, 0 test-only, 2 unreferenced)

## Overview

Implements the core MongoDB persistence engine (`Storage`, `StorageDocumentField`, and `Storage.ListReader`) managing CAS document storage, separate `cas_views` collection persistence through `CASViewCodecRegistry`, and `krrood`-backed annotation encoding/decoding against a live `semantic_digital_twin` `World`.

> **Module docstring:** MongoDB storage interface for RoboKudo.

This module provides the core interface between RoboKudo and MongoDB for storing
and retrieving sensor data and annotations. It supports:

* Codec-driven serialization of CAS views
* KRROOD-backed annotation serialization
* Configurable view persistence boundaries
* Thread-safe database operations

The module handles:

* RGB-D camera data
* Camera calibration and transform objects
* Custom RoboKudo types

## Contents

- **Classes:** [`StorageDocumentField`](#class-storagedocumentfield) (0 methods), [`Storage`](#class-storage) (12 methods), [`Storage.ListReader`](#class-storagelistreader) (4 methods)

## Classes

### Class `StorageDocumentField`

**Source:** [`robokudo/src/robokudo/io/storage.py:L50-L68`](../../../../../../robokudo/src/robokudo/io/storage.py#L50-L68) | **Bases:** `StrEnum` | **Class references:** 11 prod, 18 test

Identify fields shared by recorded CAS documents.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Storage`

**Source:** [`robokudo/src/robokudo/io/storage.py:L71-L372`](../../../../../../robokudo/src/robokudo/io/storage.py#L71-L372) | **Class references:** 5 prod, 30 test

Main interface between RoboKudo and MongoDB.

This class holds the main interface code between RoboKudo and the MongoDB database.
It stores sensor data and CAS views by converting specialized types (NumPy arrays,
ROS messages, etc.) into a BSON‑encodable dictionary format.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `BLACKLISTED_TYPES` | `tuple[type, ...]` | `(type(lambda x: x),)` |  |
| `VIEW_COLLECTION_NAME` | `str` | `'cas_views'` |  |

#### `Storage.is_blacklisted`

- **Kind:** `staticmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/io/storage.py:L85-L92`](../../../../../../robokudo/src/robokudo/io/storage.py#L85-L92) (8 LOC)

```python
@staticmethod
def is_blacklisted(*, obj: Any) -> bool
```

**Explanation:** Check if an object is of a blacklisted type.

**Parameters:**
- `obj`: `Any` — Object to check

**Returns:** `bool` — True if object type is blacklisted, False otherwise

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Storage.instantiate_mongo_client`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L95-L110`](../../../../../../robokudo/src/robokudo/io/storage.py#L95-L110) (16 LOC)

```python
@staticmethod
def instantiate_mongo_client() -> MongoClient
```

**Explanation:** Create a MongoDB client instance.

Uses environment variables RK_MONGO_HOST and RK_MONGO_PORT if set, otherwise
defaults to localhost:27017.

**Returns:** `MongoClient` — MongoDB client instance

**Implementation Details:**
- Key calls: `MongoClient`, `int`, `os.getenv`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/storage.py:126 (ListReader.__init__)`, `robokudo/src/robokudo/io/storage.py:183 (Storage.__init__)`

#### `Storage.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/storage.py:L173-L190`](../../../../../../robokudo/src/robokudo/io/storage.py#L173-L190) (18 LOC)

```python
def __init__(self, db_name: str) -> None
```

**Explanation:** Initialize the storage interface.

**Parameters:**
- `db_name`: `str` — Name of the MongoDB database

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.client`, `self.db`, `self.db_name`
- Key calls: `Storage.instantiate_mongo_client`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Storage.drop_database`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L192-L196`](../../../../../../robokudo/src/robokudo/io/storage.py#L192-L196) (5 LOC)

```python
def drop_database(self) -> None
```

**Explanation:** Drop the entire database.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.client.drop_database`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/storage.py:105 (StorageWriter.setup)`
- Test references: `test/robokudo_test/test_storage.py:60 (storage_instance)`, `test/robokudo_test/test_storage.py:129 (TestStorage.test_drop_database)`, `test/robokudo_test/test_storage_roundtrip_pipeline.py:217 (TestStorageRoundtripPipeline.test_store_and_replay_sensor_data_roundtrip)`

#### `Storage.encode_view_document`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L199-L215`](../../../../../../robokudo/src/robokudo/io/storage.py#L199-L215) (17 LOC)

```python
@staticmethod
def encode_view_document(*, view_name: str, view_value: Any) -> dict[str, Any]
```

**Explanation:** Encode one CAS view value into a serializable view document.

**Parameters:**
- `view_name`: `str` — Name identifying the view in the stored document.
- `view_value`: `Any` — View contents to serialize.

**Returns:** `dict[str, Any]` — Encoded view document.

**Implementation Details:**
- Key calls: `CASViewCodecMissing`, `type`, `Storage.cas_view_codecs.encode_view`
- Raises: `CASViewCodecMissing` (If no codec accepts the view contents.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/io/storage.py:242 (Storage.store_views_in_mongo)`, `robokudo/src/robokudo/io/storage.py:351 (Storage.generate_dict_from_real_cas)`
- Test references: `test/robokudo_test/test_camera_replay.py:188 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_camera_replay.py:233 (test_replay_resolves_leading_slash_pose_frame_alias)`, `test/robokudo_test/test_camera_replay.py:279 (test_later_frame_updates_same_camera_connection)`, `test/robokudo_test/test_camera_replay.py:300 (test_later_frame_updates_same_camera_connection)`, `test/robokudo_test/test_camera_replay.py:330 (test_missing_pose_merges_camera_into_existing_world)` (+4 more)

#### `Storage.decode_view_document`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L218-L230`](../../../../../../robokudo/src/robokudo/io/storage.py#L218-L230) (13 LOC)

```python
@staticmethod
def decode_view_document(*, view_document: dict[str, Any], world: World) -> tuple[str, Any]
```

**Explanation:** Decode one serialized view document into a CAS view value.

**Parameters:**
- `view_document`: `dict[str, Any]` — The serialized view document.
- `world`: `World` — The world whose entities the view refers to.

**Returns:** `tuple[str, Any]` — Returns `Storage.cas_view_codecs.decode_view(document=view_document, **WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs())`.

**Implementation Details:**
- Key calls: `Storage.cas_view_codecs.decode_view`, `WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/io/storage.py:287 (Storage.load_views_from_mongo_in_cas)`
- Test references: `test/robokudo_test/test_camera_replay.py:203 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_camera_replay.py:248 (test_replay_resolves_leading_slash_pose_frame_alias)`, `test/robokudo_test/test_camera_replay.py:282 (test_later_frame_updates_same_camera_connection)`, `test/robokudo_test/test_camera_replay.py:303 (test_later_frame_updates_same_camera_connection)`, `test/robokudo_test/test_camera_replay.py:329 (test_missing_pose_merges_camera_into_existing_world)` (+1 more)

#### `Storage.store_views_in_mongo`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L232-L250`](../../../../../../robokudo/src/robokudo/io/storage.py#L232-L250) (19 LOC)

```python
def store_views_in_mongo(self, *, cas_dict: dict[str, Any]) -> None
```

**Explanation:** Store CAS views in MongoDB.

Persist CAS views in a dedicated view collection and store references to those
view records in `cas_dict["view_ids"]`.

**Parameters:**
- `cas_dict`: `dict[str, Any]` — CAS as a dictionary to persist

**Returns:** `None`

**Implementation Details:**
- Key calls: `cas_dict['views'].items`, `Storage.encode_view_document`, `self.db[Storage.VIEW_COLLECTION_NAME].insert_one`, `ViewStorageFailed`
- Raises: `ViewStorageFailed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/storage.py:139 (StorageWriter.update)`
- Test references: `test/robokudo_test/test_storage.py:86 (store_cas_in_storage)`, `test/robokudo_test/test_storage.py:148 (TestStorage.test_store_and_retrieve_cas)`, `test/robokudo_test/test_storage.py:188 (TestStorage.test_store_and_retrieve_cas_with_single_oh)`

#### `Storage.load_views_from_mongo_in_cas`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L252-L296`](../../../../../../robokudo/src/robokudo/io/storage.py#L252-L296) (45 LOC)

```python
def load_views_from_mongo_in_cas(self, *, cas_document: dict[str, Any], world: World, excluded_view_names: set[str] | None=None, included_view_names: set[str] | None=None) -> None
```

**Explanation:** Iterates over `cas_document[StorageDocumentField.VIEW_IDS]` and fetches and decodes persisted CAS views from MongoDB into `cas_document[StorageDocumentField.VIEWS]`. Filters views according to optional `excluded_view_names` and `included_view_names` sets, loads each raw document with `load_view_document`, decodes it against `world` via `Storage.decode_view_document`, and raises `RecordedViewNameMismatch` if the decoded view name disagrees with the key stored in `view_ids`.

**Contract (Docstring):** Load views from MongoDB into a CAS document.

Retrieve and decode each persisted view referenced in
`view_ids`.

**Parameters:**
- `cas_document`: `dict[str, Any]` — CAS document to update with loaded views
- `world`: `World` — The world whose entities the views refer to
- `excluded_view_names`: `set[str] | None` = `None` — View names to leave undecoded for caller-specific handling.
- `included_view_names`: `set[str] | None` = `None` — View names to decode when a reader selects inputs.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cas_document[StorageDocumentField.VIEW_IDS].items`, `self.load_view_document`, `Storage.decode_view_document`, `RecordedViewNameMismatch`, `set`
- Raises: `RecordedViewNameMismatch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 5)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/storage_reader_interface.py:290 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_replay.py:428 (test_sensor_replay_skips_recorded_nonsensor_views)`, `test/robokudo_test/test_storage.py:206 (TestStorage.test_store_and_retrieve_cas_with_single_oh)`, `test/robokudo_test/test_storage.py:292 (TestStorage.test_store_and_retrieve_dynamic_extra_views)`, `test/robokudo_test/test_storage.py:333 (TestStorage.test_extra_views_krrood_fallback_for_dataclass)`, `test/robokudo_test/test_storage.py:413 (TestStorage.test_camera_observation_roundtrip_preserves_current_frame_state)`

#### `Storage.load_view_document`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L298-L313`](../../../../../../robokudo/src/robokudo/io/storage.py#L298-L313) (16 LOC)

```python
def load_view_document(self, *, cas_document: dict[str, Any], view_name: str) -> dict[str, Any]
```

**Explanation:** Fetch one CAS view document referenced by a recorded frame.

**Parameters:**
- `cas_document`: `dict[str, Any]` — Recorded frame containing references to stored views.
- `view_name`: `str` — Name of the view to retrieve.

**Returns:** `dict[str, Any]` — Stored document referenced by the frame for the requested view.

**Implementation Details:**
- Key calls: `RecordedViewMissing`, `self.db[Storage.VIEW_COLLECTION_NAME].find_one`
- Raises: `RecordedViewMissing` (If the referenced view document does not exist.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/storage.py:284 (Storage.load_views_from_mongo_in_cas)`
- Test references: `test/robokudo_test/test_camera_replay.py:575 (test_storage_reports_missing_view_document)`

#### `Storage.load_annotations_from_mongo_in_cas`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L316-L336`](../../../../../../robokudo/src/robokudo/io/storage.py#L316-L336) (21 LOC)

```python
@staticmethod
def load_annotations_from_mongo_in_cas(*, cas_document: dict[str, Any], cas: CAS, world: World) -> None
```

**Explanation:** Load annotations from MongoDB into a CAS.

Restore the annotations from the database and insert them into
the CAS. If no (pickled) annotations are available, cas will be
untouched.

**Parameters:**
- `cas_document`: `dict[str, Any]` — A dict representing a frame of a CAS in the database
- `cas`: `CAS` — The 'robokudo.cas.CAS' instance where the annotations shall be inserted to
- `world`: `World` — The world whose entities the annotations refer to

**Returns:** `None`

**Implementation Details:**
- Key calls: `deserialize_annotations`, `WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/storage_reader_interface.py:310 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_storage.py:214 (TestStorage.test_store_and_retrieve_cas_with_single_oh)`

#### `Storage.generate_dict_from_real_cas`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L339-L361`](../../../../../../robokudo/src/robokudo/io/storage.py#L339-L361) (23 LOC)

```python
@staticmethod
def generate_dict_from_real_cas(*, cas: CAS) -> dict[str, Any]
```

**Explanation:** Convert a CAS instance to a MongoDB-compatible dictionary.

Generate a dictionary representation from CAS that is ready for storage. All
views are validated through the active view codec registry.

**Parameters:**
- `cas`: `CAS` — Input CAS that should be used to create a dict-representation of it.

**Returns:** `dict[str, Any]` — A dict with references to parts of the input CAS.

**Implementation Details:**
- Key calls: `dict`, `cas.views.items`, `Storage.encode_view_document`, `serialize_annotations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 4)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/storage.py:123 (StorageWriter.update)`
- Test references: `test/robokudo_test/test_storage.py:82 (store_cas_in_storage)`, `test/robokudo_test/test_storage.py:144 (TestStorage.test_store_and_retrieve_cas)`, `test/robokudo_test/test_storage.py:184 (TestStorage.test_store_and_retrieve_cas_with_single_oh)`, `test/robokudo_test/test_storage.py:352 (TestStorage.test_unknown_dynamic_view_type_raises)`

#### `Storage.store_cas_dict`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L363-L372`](../../../../../../robokudo/src/robokudo/io/storage.py#L363-L372) (10 LOC)

```python
def store_cas_dict(self, *, cas_dict: dict[str, Any]) -> InsertOneResult
```

**Explanation:** Store a CAS dictionary in MongoDB.

Stores the views and creates a CAS document in MongoDB that references them.

**Parameters:**
- `cas_dict`: `dict[str, Any]` — Dictionary representation of a CAS

**Returns:** `InsertOneResult` — MongoDB ObjectId of the stored CAS document

**Implementation Details:**
- Key calls: `self.db.cas.insert_one`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/storage.py:143 (StorageWriter.update)`
- Test references: `test/robokudo_test/test_storage.py:90 (store_cas_in_storage)`, `test/robokudo_test/test_storage.py:152 (TestStorage.test_store_and_retrieve_cas)`, `test/robokudo_test/test_storage.py:192 (TestStorage.test_store_and_retrieve_cas_with_single_oh)`

### Class `Storage.ListReader`

**Source:** [`robokudo/src/robokudo/io/storage.py:L112-L171`](../../../../../../robokudo/src/robokudo/io/storage.py#L112-L171) | **Class references:** 0 prod, 0 test

List-based MongoDB reader.

This class reads all matching records into a list for iteration, providing
better compatibility across pymongo versions and simpler cursor management.

#### `Storage.ListReader.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/io/storage.py:L120-L140`](../../../../../../robokudo/src/robokudo/io/storage.py#L120-L140) (21 LOC)

```python
def __init__(self, db_name: str) -> None
```

**Explanation:** Initialize the list reader.

**Parameters:**
- `db_name`: `str` — Name of the MongoDB database

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.data`, `self.db_reader`, `self.index`
- Key calls: `self.reset_cursor`, `Storage.instantiate_mongo_client`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Storage.ListReader.reset_cursor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L142-L151`](../../../../../../robokudo/src/robokudo/io/storage.py#L142-L151) (10 LOC)

```python
def reset_cursor(self) -> None
```

**Explanation:** Reset the reader state.

Clears and reloads all documents from the database.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.index`
- Key calls: `self.db_reader.cas.find`, `self.data.append`, `self.data.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/storage.py:140 (ListReader.__init__)`, `robokudo/src/robokudo/io/storage_reader_interface.py:257 (StorageReaderInterface.has_new_data)`

#### `Storage.ListReader.cursor_has_frames`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L153-L159`](../../../../../../robokudo/src/robokudo/io/storage.py#L153-L159) (7 LOC)

```python
def cursor_has_frames(self) -> bool
```

**Explanation:** Check if more frames are available.

**Returns:** `bool` — True if more frames exist, False otherwise

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/storage.py:167 (ListReader.get_next_frame)`, `robokudo/src/robokudo/io/storage_reader_interface.py:256 (StorageReaderInterface.has_new_data)`, `robokudo/src/robokudo/io/storage_reader_interface.py:259 (StorageReaderInterface.has_new_data)`

#### `Storage.ListReader.get_next_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage.py:L161-L171`](../../../../../../robokudo/src/robokudo/io/storage.py#L161-L171) (11 LOC)

```python
def get_next_frame(self) -> dict[Any, Any] | None
```

**Explanation:** Get the next frame from the data list.

**Returns:** `dict[Any, Any] | None` — Next frame data or None if no more frames

**Implementation Details:**
- Mutates state: `self.index`
- Key calls: `self.cursor_has_frames`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/storage_reader_interface.py:273 (StorageReaderInterface.set_data)`
