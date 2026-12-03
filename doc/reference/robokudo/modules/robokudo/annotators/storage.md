[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.storage`

- **Source:** [`robokudo/src/robokudo/annotators/storage.py`](../../../../../../robokudo/src/robokudo/annotators/storage.py) (152 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `StorageWriter`, a MongoDB persistence annotator that serializes each tick's `CAS` (including views stored separately via `Storage.store_views_in_mongo`) alongside a JSON-serialized `WorldModelSnapshot` of the shared `semantic_digital_twin` world's modification blocks and kinematic state.

> **Module docstring:** Storage writer annotator for RoboKudo.

This module provides an annotator for storing sensor data in MongoDB.
It supports:

* MongoDB integration
* CAS data persistence
* View data storage
* Database management
* Configurable database settings

The module is used for:

* Data recording
* Offline processing
* Dataset creation
* Experiment logging

## Contents

- **Classes:** [`StorageWriter`](#class-storagewriter) (3 methods), [`StorageWriter.Descriptor`](#class-storagewriterdescriptor) (0 methods), [`StorageWriter.Descriptor.Parameters`](#class-storagewriterdescriptorparameters) (1 methods)

## Classes

### Class `StorageWriter`

**Source:** [`robokudo/src/robokudo/annotators/storage.py:L39-L152`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L39-L152) | **Bases:** `BaseAnnotator` | **Class references:** 4 prod, 6 test

Annotator for storing sensor data in MongoDB.

This annotator provides methods to store sensor data in a MongoDB database,
allowing for data recording and offline processing without using ROS bag files.

#### `StorageWriter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/storage.py:L71-L88`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L71-L88) (18 LOC)

```python
def __init__(self, name: str='StorageWriter', descriptor: StorageWriter.Descriptor | None=None) -> None
```

**Explanation:** Initialize the storage writer. Minimal one-time init!

**Parameters:**
- `name`: `str` = `'StorageWriter'` — Annotator name
- `descriptor`: `StorageWriter.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.storage`, `self.storage_preparation_completed`
- Key calls: `Storage`, `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `StorageWriter.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/storage.py:L90-L108`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L90-L108) (19 LOC)

```python
def setup(self, **kwargs: Any) -> bool
```

**Explanation:** Prepare storage before recording begins.
It is guarded to execute only once, since setup might be called multiple times
in the chosen tree executor.

**Parameters:**
- `**kwargs`: `Any` — Arguments forwarded to BaseAnnotator.setup()

**Returns:** `bool` — Whether storage preparation succeeded.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.storage_preparation_completed`
- Key calls: `self.storage.drop_database`, `super().setup`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.setup, Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `robokudo.annotators.core.BaseAnnotator.setup`, `Behaviour.setup`
- Test references: `test/robokudo_test/test_storage_writer_lifecycle.py:50 (test_storage_writer_defers_database_reset_until_setup)`, `test/robokudo_test/test_storage_writer_lifecycle.py:51 (test_storage_writer_defers_database_reset_until_setup)`

#### `StorageWriter.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/storage.py:L110-L152`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L110-L152) (43 LOC)

```python
def update(self) -> Status
```

**Explanation:** Deep-copies the current `CAS`, flattens it via `self.storage.generate_dict_from_real_cas`, and captures a `WorldModelSnapshot` of `self.world`'s model modification blocks, DOF IDs, and state positions serialized as JSON under `StorageDocumentField.WORLD`. Persists individual CAS views into MongoDB (`store_views_in_mongo`), strips raw views, inserts the top-level CAS document (`store_cas_dict`), and returns `Status.SUCCESS` or `Status.FAILURE` based on MongoDB acknowledgment.

**Contract (Docstring):** Store current CAS data in MongoDB.

Creates a deep copy of the CAS, flattens it into a dictionary,
and stores both views and CAS data in the database.

**Returns:** `Status` — SUCCESS if storage successful, FAILURE otherwise

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `logger.error`, `self.storage.store_cas_dict`, `self.storage.store_views_in_mongo`, `json.dumps`, `snapshot.to_json`, `WorldModelSnapshot`, `list`, `self.world.get_world_model_manager`, `self.world.state.keys` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `StorageWriter.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/storage.py:L47-L69`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L47-L69) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for storage writer.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StorageWriter.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/storage.py:L52-L66`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L52-L66) | **Class references:** 1 prod, 0 test

Parameter container for storage configuration.

#### `StorageWriter.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/storage.py:L57-L66`](../../../../../../robokudo/src/robokudo/annotators/storage.py#L57-L66) (10 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets MongoDB recording parameters for `StorageWriter`: target database name `db_name = "rk_scenes"` and `drop_database_on_storage = True` to wipe existing records before starting a new recording session.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.db_name`, `self.drop_database_on_storage`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
