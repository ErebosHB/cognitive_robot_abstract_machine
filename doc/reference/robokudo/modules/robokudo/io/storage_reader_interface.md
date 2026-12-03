[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.storage_reader_interface`

- **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py) (316 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements `StorageReaderInterface` and `RestoredWorld` for replaying recorded perception sessions from MongoDB into a live `CAS` and `World`. Supports both `MongoReplayMode.SENSOR_CONTEXT` (installing only the recorded camera into the reasoning world) and `MongoReplayMode.FULL_WORLD` while rejecting replay into cross-process synchronized worlds.

> **Module docstring:** MongoDB storage reader interface for RoboKudo.

This module provides an interface for reading stored sensor data and annotations
from a MongoDB database. It supports:

* Reading stored RGB-D camera data
* Loading camera calibration information
* Restoring annotations and views
* Automatic cursor management
* Optional looping through stored data

The module is primarily used for:

* Replaying recorded data
* Testing and debugging pipelines
* Offline data analysis
* Visualization of stored data

## Contents

- **Classes:** [`RestoredWorld`](#class-restoredworld) (0 methods), [`StorageReaderInterface`](#class-storagereaderinterface) (9 methods)

## Classes

### Class `RestoredWorld`

**Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L69-L82`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L69-L82) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Capture the lookup context and duration of one snapshot restoration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tracker` | `WorldEntityWithIDKwargsTracker` | *(required)* | Entity lookup context for the restored world. |
| `duration` | `timedelta` | *(required)* | Elapsed time spent decoding and applying the snapshot. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StorageReaderInterface`

**Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L88-L316`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L88-L316) | **Bases:** `CameraInterface` | **Class references:** 2 prod, 12 test

A camera interface for reading data from MongoDB storage.

This interface reads sensor data and annotations that were previously stored using
the StorageWriter annotator. It handles data deserialization and restoration of the
Common Analysis Structure (CAS) views.

#### `StorageReaderInterface.SENSOR_VIEW_NAMES`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L98-L109`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L98-L109) (12 LOC)

```python
@classproperty
def SENSOR_VIEW_NAMES(cls) -> frozenset[CASViews]
```

**Explanation:** CAS views that represent recorded sensor inputs.

**Returns:** `frozenset[CASViews]` — Returns `frozenset({CASViews.COLOR_IMAGE, CASViews.DEPTH_IMAGE, CASViews.COLOR_TO_DEPTH_RATIO, CASViews.CAMERA_OBSERVATION})`.

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:281 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_replay.py:431 (test_sensor_replay_skips_recorded_nonsensor_views)`

#### `StorageReaderInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L111-L132`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L111-L132) (22 LOC)

```python
def __init__(self, camera_config: MongoCameraConfig) -> None
```

**Explanation:** Initialize the storage reader interface.

Sets up MongoDB connection and creates a list reader for the specified database.

**Parameters:**
- `camera_config`: `MongoCameraConfig` — Configuration containing database settings

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._recorded_camera_id`, `self.reader`, `self.storage`
- Key calls: `self.storage.ListReader`, `Storage`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.__init__`

#### `StorageReaderInterface._restore_sensor_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L134-L160`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L134-L160) (27 LOC)

```python
def _restore_sensor_world(self, *, cas_frame: dict[str, Any], world: World) -> None
```

**Explanation:** Extracts only the recorded camera and its kinematic reference frames from a stored MongoDB `cas_frame` and installs them into the live reasoning `world` without clobbering existing world objects. Loads the camera observation payload, restores the recorded world snapshot into a temporary `World` to resolve entity IDs via `CameraObservationCodec().decode_with_tracker`, verifies no UUID or name collisions via `_check_sensor_conflicts`, installs the projected camera via `RecordedCameraWorld.install`, and caches `_recorded_camera_id` while logging restore/projection timings.

**Contract (Docstring):** Extract the recorded camera into `world`.

**Parameters:**
- `cas_frame`: `dict[str, Any]` — Stored frame containing the world snapshot and camera view.
- `world`: `World` — The world perception perceives into.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._recorded_camera_id`
- Key calls: `logger.debug`, `restored.duration.total_seconds`, `perf_counter`, `RecordedCameraWorld(observation=observation).install`, `RecordedCameraWorld`, `self._check_sensor_conflicts`, `CameraObservationCodec().decode_with_tracker`, `CameraObservationCodec`, `self._restore_world`, `World` (+1 more)
- Raises: `CameraObservationMissing` (If the frame has no camera observation.); `InvalidCameraObservation` (If recorded sensor identities or names conflict.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:280 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_replay.py:241 (test_replay_resolves_leading_slash_pose_frame_alias)`, `test/robokudo_test/test_camera_replay.py:525 (test_sensor_replay_requires_recorded_camera_observation)`, `test/robokudo_test/test_camera_replay.py:558 (test_sensor_replay_rejects_conflicting_camera_root_without_changing_world)`

#### `StorageReaderInterface._load_camera_payload`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L162-L175`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L162-L175) (14 LOC)

```python
def _load_camera_payload(self, *, cas_frame: dict[str, Any]) -> ViewPayload
```

**Explanation:** Load the camera observation document referenced by a recorded frame.

**Parameters:**
- `cas_frame`: `dict[str, Any]` — Stored frame containing camera view identifiers.

**Returns:** `ViewPayload` — Encoded camera observation ready for snapshot-bound decoding.

**Implementation Details:**
- Key calls: `ViewPayload.from_document`, `self.storage.load_view_document`, `CameraObservationMissing`
- Raises: `CameraObservationMissing` (If the frame has no camera observation.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:144 (StorageReaderInterface._restore_sensor_world)`

#### `StorageReaderInterface._check_sensor_conflicts`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L178-L210`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L178-L210) (33 LOC)

```python
@staticmethod
def _check_sensor_conflicts(*, observation: CameraObservation, reasoning_world: World) -> None
```

**Explanation:** Guards sensor-context MongoDB replay against overwriting or duplicating entities already present in `reasoning_world`. Collects the recorded `camera`, `camera.root`, and optional pose `reference_frame` / `pose_child`, then checks `reasoning_world.find_world_entity_with_id` for UUID clashes as well as `get_bodies_by_name` and existing `Camera` annotations for name collisions, raising `InvalidCameraObservation` on any conflict.

**Contract (Docstring):** Reject recorded sensor identities or names already present in the target world.

**Parameters:**
- `observation`: `CameraObservation` — Recorded camera and direct pose frames to install.
- `reasoning_world`: `World` — Destination world whose entities must be preserved.

**Returns:** `None`

**Implementation Details:**
- Key calls: `any`, `reasoning_world.get_bodies_by_name`, `reasoning_world.get_semantic_annotations_by_type`, `InvalidCameraObservation`, `reasoning_world.find_world_entity_with_id`, `recorded_entities.append`
- Raises: `InvalidCameraObservation` (If an existing entity would conflict.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:153 (StorageReaderInterface._restore_sensor_world)`

#### `StorageReaderInterface._restore_world`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L213-L228`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L213-L228) (16 LOC)

```python
@staticmethod
def _restore_world(*, snapshot: str, target_world: World) -> RestoredWorld
```

**Explanation:** Apply a recorded snapshot into the supplied world.

**Parameters:**
- `snapshot`: `str` — JSON snapshot of the recorded world.
- `target_world`: `World` — World receiving the recorded state.

**Returns:** `RestoredWorld` — Entity tracker and elapsed duration of the restoration.

**Implementation Details:**
- Key calls: `RestoredWorld`, `timedelta`, `perf_counter`, `WorldModelSnapshot.apply_to_json_snapshot_to_world`, `json.loads`, `tracker.create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:146 (StorageReaderInterface._restore_sensor_world)`, `robokudo/src/robokudo/io/storage_reader_interface.py:238 (StorageReaderInterface._restore_full_world)`

#### `StorageReaderInterface._restore_full_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L230-L244`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L230-L244) (15 LOC)

```python
def _restore_full_world(self, *, cas_frame: dict[str, Any], world: World) -> None
```

**Explanation:** Replace the contents of `world` with the complete recorded frame world.

**Parameters:**
- `cas_frame`: `dict[str, Any]` — Recorded frame containing the complete world snapshot.
- `world`: `World` — The world perception perceives into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.debug`, `restored.duration.total_seconds`, `self._restore_world`, `world.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:283 (StorageReaderInterface.set_data)`

#### `StorageReaderInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L246-L259`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L246-L259) (14 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation:** Check if more data is available to read.

Handles looping behavior based on camera configuration and maintains cursor
position in the data sequence.

**Returns:** `bool` — True if more data is available, False otherwise

**Implementation Details:**
- Key calls: `self.reader.cursor_has_frames`, `self.reader.reset_cursor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.has_new_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.has_new_data`

#### `StorageReaderInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/storage_reader_interface.py:L261-L316`](../../../../../../robokudo/src/robokudo/io/storage_reader_interface.py#L261-L316) (56 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Advances MongoDB playback by one stored frame and populates both `cas` and `world`. First refuses to replay into a world synchronized across processes (`ReplayWorldShared`), fetches the next frame from `self.reader`, and handles either `MongoReplayMode.SENSOR_CONTEXT` (installing the recorded camera once via `_restore_sensor_world` and restricting loaded views to `SENSOR_VIEW_NAMES`) or `MongoReplayMode.FULL_WORLD` (restoring the entire snapshot). Decodes selected views into `cas`, validates camera UUID stability and updates the camera pose via `RecordedCameraWorld.apply_pose` in sensor-context mode, optionally restores stored annotations, and disables `AnnotatorPredefinedParameters.global_with_depth` if the frame lacks depth.

**Contract (Docstring):** Put the next stored frame, its views and its annotations into `cas`, and
replay its recorded camera into `world`.

**Parameters:**
- `cas`: `CAS` — Common Analysis Structure to update
- `world`: `World` — The world perception perceives into, which the recording is replayed into

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.storage.load_annotations_from_mongo_in_cas`, `InvalidCameraObservation`, `RecordedCameraWorld.apply_pose`, `cas.require_camera_observation`, `cas_frame[StorageDocumentField.VIEWS].items`, `cas.set`, `self.storage.load_views_from_mongo_in_cas`, `self._restore_sensor_world`, `set`, `self._restore_full_world` (+5 more)
- Raises: `InvalidCameraObservation`; `ReplayWorldShared` (If other processes share `world`.); `UnknownMode`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_camera_replay.py:404 (test_storage_reader_keeps_camera_identity_in_cas)`, `test/robokudo_test/test_camera_replay.py:479 (test_explicit_full_world_replay_restores_recorded_objects)`, `test/robokudo_test/test_storage_reader_interface.py:36 (TestReplayWorld.test_replaying_into_a_shared_world_raises_before_reading_a_frame)`
