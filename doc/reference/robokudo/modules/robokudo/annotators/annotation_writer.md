[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.annotation_writer`

- **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py) (167 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 0 top-level functions, 7 total functions/methods (6 active, 0 test-only, 1 unreferenced)

## Overview

Provides output sink annotators that export CAS annotations out of a RoboKudo pipeline either to sequential JSON files on disk (`AnnotationStorageWriter`) or onto a ROS 2 topic (`AnnotationPublisherWriter`). Both annotators serialize `CAS.annotations` via `krrood` serialization helpers (`serialize_annotations`) and measure per-tick execution latency in `feedback_message`.

> **Module docstring:** Annotation writer classes for RoboKudo.

This module provides annotators for writing and publishing annotations.

## Contents

- **Classes:** [`AnnotationStorageWriter`](#class-annotationstoragewriter) (2 methods), [`AnnotationStorageWriter.Descriptor`](#class-annotationstoragewriterdescriptor) (0 methods), [`AnnotationStorageWriter.Descriptor.Parameters`](#class-annotationstoragewriterdescriptorparameters) (1 methods), [`AnnotationPublisherWriter`](#class-annotationpublisherwriter) (3 methods), [`AnnotationPublisherWriter.Descriptor`](#class-annotationpublisherwriterdescriptor) (0 methods), [`AnnotationPublisherWriter.Descriptor.Parameters`](#class-annotationpublisherwriterdescriptorparameters) (1 methods)

## Classes

### Class `AnnotationStorageWriter`

**Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L25-L95`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L25-L95) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for writing annotations to storage in JSON format.

This annotator writes the current CAS annotations to files in a specified
directory, using JSON serialization.

#### `AnnotationStorageWriter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L48-L62`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L48-L62) (15 LOC)

```python
def __init__(self, name: str='AnnotationStorageWriter', descriptor: AnnotationStorageWriter.Descriptor | None=None) -> None
```

**Explanation:** Initialize the annotation storage writer. Minimal one-time init!

**Parameters:**
- `name`: `str` = `'AnnotationStorageWriter'` — Name of the annotator instance
- `descriptor`: `AnnotationStorageWriter.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.counter`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `AnnotationStorageWriter.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L64-L95`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L64-L95) (32 LOC)

```python
def update(self) -> Status
```

**Explanation:** Serializes `self.get_cas().annotations` via `serialize_annotations` and dumps the resulting JSON string to `<basic_path>/<self.name>/<counter>.<suffix>`. Increments `self.counter` on each tick (cleaning any pre-existing directory if `self.counter == 0` and ensuring directory creation via `os.makedirs`), records elapsed runtime in `feedback_message`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Write current CAS annotations to storage.

Serializes the current annotations to JSON and writes them to a file
in the configured directory. Files are numbered sequentially.

**Returns:** `Status` — SUCCESS after writing annotations

**Implementation Details:**
- Mutates state: `self.counter`, `self.feedback_message`
- Key calls: `default_timer`, `open`, `f.write`, `os.path.join`, `'{}.{}'.format`, `os.makedirs`, `os.path.exists`, `shutil.rmtree`, `json.dumps`, `serialize_annotations` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `AnnotationStorageWriter.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L32-L46`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L32-L46) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for annotation storage writer.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AnnotationStorageWriter.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L35-L43`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L35-L43) | **Class references:** 0 prod, 0 test

Parameters for configuring annotation storage.

#### `AnnotationStorageWriter.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L38-L43`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L38-L43) (6 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes default file-output parameters for `AnnotationStorageWriter`, setting `basic_path` to `"annotations"` as the root output directory and `suffix` to `"json"` as the output file extension. These parameters are inspected on each tick by `AnnotationStorageWriter.update` to construct numbered per-annotator output paths.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.basic_path`, `self.suffix`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `AnnotationPublisherWriter`

**Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L98-L167`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L98-L167) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for publishing annotations via ROS topics.

This annotator publishes the current CAS annotations as JSON-encoded
strings over a ROS topic.

#### `AnnotationPublisherWriter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L118-L132`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L118-L132) (15 LOC)

```python
def __init__(self, name: str='AnnotationPublisherWriter', descriptor: AnnotationPublisherWriter.Descriptor | None=None) -> None
```

**Explanation:** Initialize the annotation publisher. Minimal one-time init!

**Parameters:**
- `name`: `str` = `'AnnotationPublisherWriter'` — Name of the annotator instance
- `descriptor`: `AnnotationPublisherWriter.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.pub`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `AnnotationPublisherWriter.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L134-L144`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L134-L144) (11 LOC)

```python
def setup(self, *, timeout: float) -> None
```

**Explanation:** Set up the ROS2 publisher for annotation messages.

**Parameters:**
- `timeout`: `float` — Maximum time to wait for setup completion

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.pub`
- Key calls: `node.create_publisher`, `ROSNodeRegistry().get`, `ROSNodeRegistry`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.setup, Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.setup`, `Behaviour.setup`

#### `AnnotationPublisherWriter.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L146-L167`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L146-L167) (22 LOC)

```python
def update(self) -> Status
```

**Explanation:** Publish current CAS annotations.

Serializes the current annotations to JSON and publishes them
on the configured ROS topic.

**Returns:** `Status` — SUCCESS after publishing annotations

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.pub.publish`, `String`, `RuntimeError`, `json.dumps`, `serialize_annotations`, `self.get_cas`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `AnnotationPublisherWriter.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L105-L116`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L105-L116) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for annotation publisher.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AnnotationPublisherWriter.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L108-L113`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L108-L113) | **Class references:** 2 prod, 0 test

Parameters for configuring annotation publishing.

#### `AnnotationPublisherWriter.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/annotation_writer.py:L111-L113`](../../../../../../robokudo/src/robokudo/annotators/annotation_writer.py#L111-L113) (3 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes configuration parameters for `AnnotationPublisherWriter`, setting the default ROS 2 publication topic `topic_name` to `"/annotations"`. This topic name is used during annotator setup to create the ROS publisher for serialized annotation streams.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.topic_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
