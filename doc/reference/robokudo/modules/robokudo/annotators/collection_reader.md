[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.collection_reader`

- **Source:** [`robokudo/src/robokudo/annotators/collection_reader.py`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py) (150 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CollectionReaderAnnotator`, the primary sensor-ingestion entry point of RoboKudo pipelines that polls a `CameraInterface` for new frames. Only after a valid camera acquisition succeeds does it populate a fresh `CAS` (preserving any active query) and publish it to the owning `Pipeline` via `create_new_cas`.

> **Module docstring:** Acquire sensor data from one camera interface and initialize the pipeline data structures.

## Contents

- **Classes:** [`CollectionReaderAnnotator`](#class-collectionreaderannotator) (3 methods), [`CollectionReaderAnnotator.Descriptor`](#class-collectionreaderannotatordescriptor) (1 methods), [`CollectionReaderAnnotator.Descriptor.__init__.<locals>.Parameters`](#class-collectionreaderannotatordescriptor__init__localsparameters) (0 methods)

## Classes

### Class `CollectionReaderAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L26-L150`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L26-L150) | **Bases:** `BaseAnnotator` | **Class references:** 50 prod, 19 test

Acquire sensor data and share it with other annotators.
It is typically the first annotator in the pipeline.

#### `CollectionReaderAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L67-L87`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L67-L87) (21 LOC)

```python
def __init__(self, descriptor: CollectionReaderAnnotator.Descriptor, name: str='CollectionReader') -> None
```

**Explanation:** Initialize the configured camera reader and its acquisition state.

**Parameters:**
- `descriptor`: `CollectionReaderAnnotator.Descriptor` — Configuration descriptor
- `name`: `str` = `'CollectionReader'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.iterations_since_last_data`, `self.iterations_since_last_data_warn_threshold`, `self.start_timer`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `CollectionReaderAnnotator.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L89-L98`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L89-L98) (10 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Clear feedback on the parent sequence's children before acquisition.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `InvalidCollectionReaderParent`
- Raises: `InvalidCollectionReaderParent` (If the parent is not a sequence.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.initialise`, `Behaviour.initialise`
- Test references: `test/robokudo_test/test_collection_reader.py:243 (test_collection_reader_initialization_requires_sequence)`

#### `CollectionReaderAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L100-L150`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L100-L150) (51 LOC)

```python
def update(self) -> Status
```

**Explanation:** Polls `camera_interface.has_new_data()`; while no frame is ready, increments `iterations_since_last_data`, logs periodic warnings after `iterations_since_last_data_warn_threshold` ticks, and returns `Status.RUNNING`. Once data arrives, verifies an owning `Pipeline` exists (returning `Status.FAILURE` otherwise), instantiates a fresh `CAS` carrying forward any active `pipeline.cas.query`, populates it via `camera_interface.set_data(cas=acquired_cas, world=pipeline.world)` (returning `Status.RUNNING` if acquisition returns `False`), publishes the new CAS via `pipeline.create_new_cas`, logs the behavior tree, and returns `Status.SUCCESS`.

**Contract (Docstring):** Publish a fresh CAS only after a camera acquisition succeeds.
Return failure when available data has no owning pipeline.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.feedback_message`, `self.iterations_since_last_data`, `self.start_timer`
- Key calls: `logger.info`, `unicode_tree`, `logger.debug`, `default_timer`, `pipeline.create_new_cas`, `camera_interface.set_data`, `CAS`, `self.get_parent_pipeline`, `camera_interface.has_new_data`, `logger.warning`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `CollectionReaderAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L32-L65`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L32-L65) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for collection reader.

#### `CollectionReaderAnnotator.Descriptor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L37-L65`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L37-L65) (29 LOC)

```python
def __init__(self, camera_config: BaseCameraConfig, camera_interface: CameraInterface) -> None
```

**Explanation:** Constructs the parameter container for `CollectionReaderAnnotator` by dynamically defining an inner `Parameters` class bound to the provided `camera_config` (`BaseCameraConfig`) and `camera_interface` (`CameraInterface`) and storing an instance on `self.parameters`. This wires concrete camera hardware/playback interfaces into the collection reader behavior-tree node.

**Contract (Docstring):** Initialize descriptor with camera configuration.

**Parameters:**
- `camera_config`: `BaseCameraConfig` — Configuration for camera interface
- `camera_interface`: `CameraInterface` — Interface for reading camera data

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.parameters`
- Key calls: `Parameters`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.Descriptor.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.Descriptor.__init__`

##### `CollectionReaderAnnotator.Descriptor.Parameters.__init__.<locals>.__init__`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L54-L63`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L54-L63) (10 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Nested initializer inside `CollectionReaderAnnotator.Descriptor.__init__` that captures the enclosing `camera_config` and `camera_interface` arguments onto the `Parameters` instance attributes `self.camera_config` and `self.camera_interface`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.camera_config`, `self.camera_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `__init__` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CollectionReaderAnnotator.Descriptor.__init__.<locals>.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/collection_reader.py:L49-L63`](../../../../../../robokudo/src/robokudo/annotators/collection_reader.py#L49-L63) | **Class references:** 1 prod, 0 test

Parameters for configuring collection reader.

*No methods defined directly on this class (pure data/enum/marker class).*
