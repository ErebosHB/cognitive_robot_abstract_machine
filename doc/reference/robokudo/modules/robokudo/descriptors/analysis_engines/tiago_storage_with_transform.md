[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.tiago_storage_with_transform`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py) (93 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Live TIAGo data-recording Analysis Engine that reads `tiago` RGB-D frames (including TF camera transforms), preprocesses point clouds, persists frames and world snapshots to MongoDB via `StorageWriter`, and runs `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine for recording TIAGo sensor data with transforms.

This module provides an analysis engine that demonstrates how to record sensor
data from a TIAGo robot's camera system while preserving transformation data.
It implements a pipeline that captures, preprocesses, and stores camera data
along with associated coordinate transforms.

The pipeline implements the following functionality:

* Reading data from TIAGo's camera
* Image preprocessing
* Data storage with transform information

> **Note:**
    This engine uses the TIAGo camera configuration with transform lookup
    enabled, ensuring that coordinate transformations are properly recorded
    along with the sensor data.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py:L33-L93`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py#L33-L93) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for TIAGo sensor data recording with transforms.

This class implements a pipeline that records sensor data from a TIAGo
robot's camera system while preserving coordinate transformation data.
It ensures that spatial relationships between different coordinate frames
are properly stored.

The pipeline includes:

* Collection reader for TIAGo camera data
* Image preprocessing
* Storage writer with transform preservation

> **Note:**
    The pipeline is configured to use the TIAGo camera configuration
    with transform lookup enabled, which is essential for maintaining
    spatial relationships in the stored data.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py:L54-L60`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py#L54-L60) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py:L62-L93`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_storage_with_transform.py#L62-L93) (32 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs a recording `Pipeline` reading live `tiago` RGB-D frames (with TF camera transforms), generating point clouds via `ImagePreprocessorAnnotator`, persisting CAS and world snapshots to MongoDB via `StorageWriter`, and running `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline for recording TIAGo data with transforms.

This method constructs a processing pipeline that captures and stores
sensor data from a TIAGo robot's camera system. The pipeline ensures
that coordinate transformation data is preserved during storage.

Pipeline execution sequence:

1. Initialize pipeline
2. Read TIAGo camera data (with transforms)
3. Preprocess image
4. Store data and transforms

**Returns:** `Pipeline` — The configured pipeline for data recording

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `StorageWriter`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
