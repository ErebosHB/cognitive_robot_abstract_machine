[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/storage.py) (46 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Live Kinect (`kinect`) recording Analysis Engine that acquires RGB-D frames, preprocesses point clouds via `ImagePreprocessorAnnotator`, and persists CAS frames, views, and world snapshots to MongoDB using `StorageWriter`.

> **Module docstring:** Analysis engine that records Kinect camera data to storage.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/storage.py:L18-L46`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/storage.py#L18-L46) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Records preprocessed Kinect camera data with StorageWriter.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/storage.py:L23-L24`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/storage.py#L23-L24) (2 LOC)

```python
def name(self) -> str
```

**Explanation (Inherited from `robokudo.analysis_engine.AnalysisEngineInterface.name`):** Get the name of this Analysis Engine.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — The unique name identifying this Analysis Engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/storage.py:L26-L46`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/storage.py#L26-L46) (21 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation (Inherited from `robokudo.analysis_engine.AnalysisEngineInterface.implementation`):** Get the behavior tree implementation for this Analysis Engine.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `Pipeline` — A pipeline that reads and preprocesses Kinect camera data and stores it with `StorageWriter`.

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `StorageWriter`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
