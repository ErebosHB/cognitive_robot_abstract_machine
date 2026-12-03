[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.filewriter_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py) (83 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Data-export Analysis Engine that iterates once (`loop=False`) over a MongoDB collection via `CollectionReaderAnnotator`, preprocesses RGB-D data, writes each frame's color/depth/observation metadata to disk using `FileWriter`, and runs `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine for writing stored data to filesystem.

This module provides an analysis engine that demonstrates how to read data from
MongoDB storage and write it to the local filesystem. It implements a simple
pipeline for data transfer between storage systems.

The pipeline implements the following functionality:

* Reading stored data from MongoDB
* Image preprocessing
* Writing data to local filesystem

> **Note:**
    This engine requires a properly configured MongoDB database with stored data.
    The data will be written to the local filesystem in a format compatible with
    the FileReader interface.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py:L32-L83`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py#L32-L83) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for transferring data from MongoDB to filesystem.

This class implements a pipeline that reads data from MongoDB storage and
writes it to the local filesystem. It is designed to facilitate data
transfer between different storage systems.

The pipeline includes:

* Collection reader for accessing MongoDB data
* Image preprocessing for data preparation
* File writer for saving data to filesystem

> **Note:**
    The pipeline is configured to read data only once (no looping) to avoid
    duplicate files in the filesystem.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py:L51-L57`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py#L51-L57) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py:L59-L83`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filewriter_from_storage.py#L59-L83) (25 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` reading MongoDB records without looping (`loop=False`), preprocessing RGB-D data, writing frames to disk via `FileWriter`, and running `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline for writing MongoDB data to filesystem.

This method constructs a processing pipeline that reads data from MongoDB and
writes it to the local filesystem. The pipeline is configured to perform a
single pass over the stored data.

**Returns:** `Pipeline` — The configured pipeline for data transfer

**Implementation Details:**
- Key calls: `seq.add_children`, `ClearAnnotatorOutputs`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `FileWriter`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
