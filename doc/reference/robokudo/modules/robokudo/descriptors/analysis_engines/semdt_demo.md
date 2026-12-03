[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.semdt_demo`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py) (61 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Live Kinect tabletop semantic-digital-twin Analysis Engine combining plane/cluster segmentation with `ClusterColorAnnotator`, `ClusterColorHistogramAnnotator`, `ClusterPoseBBAnnotator`, and `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine putting the tabletop objects it segments in Kinect data into the world.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py:L27-L61`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py#L27-L61) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Segments the tabletop objects in Kinect data, annotates their color, color histogram
and bounding box, and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py:L33-L34`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py#L33-L34) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py:L36-L61`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo.py#L36-L61) (26 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` on live Kinect frames running tabletop plane/cluster extraction, `ClusterColorAnnotator`, `ClusterColorHistogramAnnotator`, `ClusterPoseBBAnnotator`, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline that does tabletop segmentation and integrates primary
navigation using a YOLO annotator.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterColorAnnotator`, `ClusterColorHistogramAnnotator`, `ClusterPoseBBAnnotator` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
