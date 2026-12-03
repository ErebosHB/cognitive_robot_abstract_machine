[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.file_reader_interface`

- **Source:** [`robokudo/src/robokudo/io/file_reader_interface.py`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py) (275 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FileReaderInterface` and `RGBDFileReaderInterface` for replaying timestamped RGB-D image and JSON camera-observation recordings saved by `FileWriter` from a local directory or ROS package share path, with optional looping and static camera transform injection.

> **Module docstring:** File-based data reading interface for RoboKudo.

This module provides interfaces for reading sensor data from the local filesystem.
It supports reading:

* RGB-D camera data (color and depth images)
* Camera calibration information
* Timestamped data sequences

The module is primarily used for:

* Unit testing with recorded data
* Simple demos and examples
* Development and debugging

## Contents

- **Classes:** [`FileReaderInterface`](#class-filereaderinterface) (3 methods), [`RGBDFileReaderInterface`](#class-rgbdfilereaderinterface) (1 methods)

## Classes

### Class `FileReaderInterface`

**Source:** [`robokudo/src/robokudo/io/file_reader_interface.py:L49-L224`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py#L49-L224) | **Bases:** `CameraInterface` | **Decorators:** `@dataclass(init=False, eq=False, kw_only=True)` | **Class references:** 1 prod, 8 test

A camera interface for reading stored data from the local filesystem.

This interface reads sensor data from files in a specified directory.
Files must follow the naming convention:
* rk_TIMESTAMP_color_image.jpg - Color image data
* rk_TIMESTAMP_depth_image.png - Depth image data
* rk_TIMESTAMP_camera_observation.json - Camera observation metadata

The 'rk_' prefix is configurable. Data suffixes use the corresponding
`robokudo.cas.CASViews` names.

> **Note:**
    This interface is primarily for testing and demos. For production,
    use StorageReaderInterface instead.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame_timestamps` | `list[RecordedTimestamp]` | `field(init=False, default_factory=list)` | Timestamps in playback order. |
| `next_frame_index` | `int` | `field(init=False, default=0)` | Position of the next frame to read. |

#### `FileReaderInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/file_reader_interface.py:L77-L205`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py#L77-L205) (129 LOC)

```python
def __init__(self, camera_config: Any) -> None
```

**Explanation:** Validates and resolves the source directory from either `target_ros_package` (via `ament_index_python`) or `target_dir` (raising `InvalidFileSource` if missing), warns if unsupported `lookup_viewpoint` is enabled, discovers matching `<filename_prefix>*` files, eagerly loads color images, depth images (`cv2.IMREAD_ANYDEPTH`), and JSON `CAMERA_OBSERVATION` metadata (deserializing `effective_camera_model` via `from_json`), and indexes timestamps into `self.frame_timestamps`.

**Contract (Docstring):** Initialize the file reader interface.

Sets up the directory structure and loads all matching data files. Raises
exceptions for invalid configurations or missing files.

**Parameters:**
- `camera_config`: `Any` — Camera configuration object

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.filename_prefix`, `self.frame_timestamps`, `self.initialized`, `self.loaded_data`, `self.loaded_paths`, `self.next_frame_index`, `self.target_dir`, `self.target_dir_path`
- Key calls: `list`, `re.search`, `regexp_result.groups`, `InvalidFileSource`, `CASViews`, `dict`, `cv2.imread`, `str`, `open`, `json.load` (+12 more)
- Raises: `Exception` (If target directory or ROS package is invalid); `InvalidFileSource`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.__init__`

#### `FileReaderInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/file_reader_interface.py:L207-L214`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py#L207-L214) (8 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation (Inherited from `robokudo.io.camera_interface.CameraInterface.has_new_data`):** Check if new data is available.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `bool` — True if new data is available, False otherwise

**Implementation Details:**
- Mutates state: `self.next_frame_index`
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.has_new_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `robokudo.io.camera_interface.CameraInterface.has_new_data`
- Test references: `test/robokudo_test/test_file_reader_interface.py:47 (test_reads_frames_in_file_order)`, `test/robokudo_test/test_file_reader_interface.py:46 (test_reads_frames_in_file_order)`, `test/robokudo_test/test_file_reader_interface.py:49 (test_reads_frames_in_file_order)`, `test/robokudo_test/test_file_reader_interface.py:61 (test_restarts_loop_after_last_frame)`, `test/robokudo_test/test_file_reader_interface.py:73 (test_empty_directory_has_no_frames)`

#### `FileReaderInterface.get_next_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/file_reader_interface.py:L216-L224`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py#L216-L224) (9 LOC)

```python
def get_next_data(self) -> dict[CASViews, Any] | None
```

**Explanation:** Return the next recorded frame, or `None` after the final frame.

**Returns:** `dict[CASViews, Any] | None`

**Implementation Details:**
- Mutates state: `self.next_frame_index`
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/io/file_reader_interface.py:251 (RGBDFileReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_file_reader_interface.py:48 (test_reads_frames_in_file_order)`, `test/robokudo_test/test_file_reader_interface.py:50 (test_reads_frames_in_file_order)`, `test/robokudo_test/test_file_reader_interface.py:51 (test_reads_frames_in_file_order)`, `test/robokudo_test/test_file_reader_interface.py:60 (test_restarts_loop_after_last_frame)`, `test/robokudo_test/test_file_reader_interface.py:62 (test_restarts_loop_after_last_frame)` (+1 more)

### Class `RGBDFileReaderInterface`

**Source:** [`robokudo/src/robokudo/io/file_reader_interface.py:L231-L275`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py#L231-L275) | **Bases:** `FileReaderInterface` | **Decorators:** `@dataclass(init=False, eq=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Specialized file reader interface for RGB-D camera data.

This class extends FileReaderInterface to handle the specific case of reading RGB-D
camera data, including color images, depth images, and camera calibration
information.

Inherits all instance variables from FileReaderInterface.

#### `RGBDFileReaderInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/file_reader_interface.py:L242-L275`](../../../../../../robokudo/src/robokudo/io/file_reader_interface.py#L242-L275) (34 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Advances playback via `self.get_next_data()`, returning early if exhausted; otherwise populates `CASViews.COLOR_IMAGE`, `CASViews.DEPTH_IMAGE`, and `CASViews.COLOR_TO_DEPTH_RATIO`, resolves any configured static camera transform (`static_world_T_camera_if_configured`), and records the `CameraObservation` with `(COLOR, DEPTH)` modalities into `cas`.

**Contract (Docstring):** Put the next recorded color and depth images, camera frame, camera model and
timestamp into the CAS, applying the configured static camera transform if
enabled.

**Parameters:**
- `cas`: `CAS` — Common Analysis Structure to update
- `world`: `World` — The world perception perceives into

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.store_camera_observation`, `self.static_world_T_camera_if_configured`, `cas.set`, `self.get_next_data`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_file_writer.py:113 (test_file_writer_and_reader_roundtrip_recorded_camera_metadata)`
