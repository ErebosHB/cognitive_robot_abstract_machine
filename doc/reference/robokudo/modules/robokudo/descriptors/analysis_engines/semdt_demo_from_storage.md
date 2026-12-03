[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.semdt_demo_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py) (60 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed semantic-digital-twin Analysis Engine that replays stored scenes, segments tabletop objects, annotates color histograms and bounding-box poses, and synchronizes detected beliefs into `semantic_digital_twin` via `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine putting the tabletop objects it segments in camera data replayed from
MongoDB into the world.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py:L28-L60`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py#L28-L60) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Segments the tabletop objects in camera data replayed from MongoDB, annotates their
color histogram and bounding box, and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py:L34-L35`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py#L34-L35) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py:L37-L60`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage.py#L37-L60) (24 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Create a tabletop segmentation pipeline that synchronizes detections to SemDT.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterColorHistogramAnnotator`, `OutlierRemovalOnObjectHypothesisAnnotator`, `ClusterPoseBBAnnotator` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
