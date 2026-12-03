[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.yolo_demo_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py) (59 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed deep-learning perception Analysis Engine running `YoloAnnotator` (`yolov8m.pt`, `threshold=0.2`, `precision_mode=True` with SAM masks), `ClusterColorAnnotator`, and `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine detecting objects with YOLO in camera data replayed from MongoDB.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py:L20-L59`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py#L20-L59) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine detecting objects in stored camera data with YOLO.

The detections are segmented with SAM (precision mode) and their colors annotated.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py:L27-L31`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py#L27-L31) (5 LOC)

```python
def name(self) -> str
```

**Explanation (Inherited from `robokudo.analysis_engine.AnalysisEngineInterface.name`):** Get the name of this Analysis Engine.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py:L33-L59`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/yolo_demo_from_storage.py#L33-L59) (27 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` reading MongoDB frames through `ImagePreprocessorAnnotator`, `YoloAnnotator` configured with `yolov8m.pt`, `threshold=0.2`, and SAM `precision_mode=True`, followed by `ClusterColorAnnotator` and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline detecting and segmenting objects in data read from MongoDB.

**Returns:** `Pipeline` — The configured pipeline

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `YoloAnnotator`, `ClusterColorAnnotator`, `WorldUpdatingAnnotator`, `Pipeline`, `YoloAnnotator.Descriptor`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
