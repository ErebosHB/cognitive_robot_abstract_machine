[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.file_writer`

- **Source:** [`robokudo/src/robokudo/annotators/file_writer.py`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py) (190 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FileWriter`, an offline dataset recording annotator that dumps each tick's `CASViews.COLOR_IMAGE` (as JPG), `CASViews.DEPTH_IMAGE` (as PNG), and `CASViews.CAMERA_OBSERVATION` metadata (camera frame, serialized effective camera model, and nanosecond timestamp as JSON) to a configured directory.

> **Module docstring:** Sensor data storage to filesystem.

This module provides an annotator for:

* Storing sensor data to local filesystem
* Supporting color and depth images
* Saving camera calibration info
* Using consistent naming schemes

The module uses:

* OpenCV image writing
* JSON serialization
* Timestamp-based filenames
* Configurable storage paths

> **Note:**
   Designed to work with robokudo.io.file_reader_interface.

## Contents

- **Classes:** [`FileWriter`](#class-filewriter) (3 methods), [`FileWriter.Descriptor`](#class-filewriterdescriptor) (0 methods), [`FileWriter.Descriptor.Parameters`](#class-filewriterdescriptorparameters) (1 methods)

## Classes

### Class `FileWriter`

**Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L40-L190`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L40-L190) | **Bases:** `BaseAnnotator` | **Class references:** 2 prod, 3 test

Sensor data storage to filesystem.

This module provides methods to store sensor data into the local filesystem.
This way you can work on recorded data without having to use bag files.
It is intended to be used with robokudo.io.file_reader_interface

> **Note:**
   Target directory must exist and be writable.

#### `FileWriter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L79-L102`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L79-L102) (24 LOC)

```python
def __init__(self, name: str='FileWriter', descriptor: FileWriter.Descriptor | None=None) -> None
```

**Explanation:** Initialize the file writer.

**Parameters:**
- `name`: `str` = `'FileWriter'` — Name of this annotator instance
- `descriptor`: `FileWriter.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.initialized`, `self.target_dir_path`
- Key calls: `self.target_dir_path.exists`, `self.target_dir_path.is_dir`, `logger.error`, `Path`, `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `FileWriter.generate_full_file_path_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L104-L127`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L104-L127) (24 LOC)

```python
def generate_full_file_path_(self, *, data_type: CASViews, file_extension: str) -> str
```

**Explanation:** Generate the full filename and path where data should be stored.

Creates a filepath using:

* Configured prefix
* Current timestamp
* Recorded data type
* File extension

**Parameters:**
- `data_type`: `CASViews` — Kind of recorded frame data.
- `file_extension`: `str` — File extension without dot (e.g. "jpg")

**Returns:** `str` — A string with the full path according to our naming scheme.

**Implementation Details:**
- Key calls: `str`, `self.target_dir_path.joinpath`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/file_writer.py:156 (FileWriter.update)`, `robokudo/src/robokudo/annotators/file_writer.py:162 (FileWriter.update)`, `robokudo/src/robokudo/annotators/file_writer.py:170 (FileWriter.update)`

#### `FileWriter.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L129-L190`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L129-L190) (62 LOC)

```python
def update(self) -> Status
```

**Explanation:** Checks `self.initialized` (returning `Status.FAILURE` if directory initialization failed), then reads `CASViews.COLOR_IMAGE`, `CASViews.DEPTH_IMAGE`, and `CameraObservation` from the CAS. Writes the color frame as `.jpg` and depth frame as `.png` via `cv2.imwrite`, serializes `camera_frame`, `effective_camera_model` (via `to_json`), and `timestamp_nanoseconds` to a `.json` file, records timing in `feedback_message`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Process and store sensor data.

The method:

* Checks initialization status
* Loads color and depth images plus the camera observation
* Writes color image as JPG
* Writes depth image as PNG
* Saves camera-observation metadata as JSON

**Returns:** `Status` — SUCCESS after storing, FAILURE if not initialized

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `open`, `str`, `self.generate_full_file_path_`, `json.dump`, `to_json`, `cv2.imwrite`, `self.get_cas().require_camera_observation`, `self.get_cas`, `self.get_cas().get` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
- Test references: `test/robokudo_test/test_file_writer.py:83 (test_file_writer_and_reader_roundtrip_recorded_camera_metadata)`

### Class `FileWriter.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L52-L77`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L52-L77) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for file writer.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FileWriter.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L57-L74`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L57-L74) | **Class references:** 1 prod, 0 test

Parameters for configuring file storage.

> **Note:**
   filename_prefix should match FileReader configuration.

#### `FileWriter.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/file_writer.py:L65-L74`](../../../../../../robokudo/src/robokudo/annotators/file_writer.py#L65-L74) (10 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets default disk-recording parameters for `FileWriter`, initializing `target_dir` to `"/tmp/"` and `filename_prefix` to `"rk_"` (intended to match the corresponding `FileReader` prefix when replaying captured frames).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.filename_prefix`, `self.target_dir`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
