[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.realsense`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/realsense.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/realsense.py) (50 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Live Intel RealSense (`realsense`) tabletop segmentation Analysis Engine chaining `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, and `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine segmenting tabletop objects in RealSense camera data.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/realsense.py:L21-L50`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/realsense.py#L21-L50) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Segments the tabletop objects in RealSense camera data and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/realsense.py:L26-L27`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/realsense.py#L26-L27) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/realsense.py:L29-L50`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/realsense.py#L29-L50) (22 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Create a basic pipeline that does tabletop segmentation.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
