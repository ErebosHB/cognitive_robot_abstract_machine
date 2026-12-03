[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.semdt_demo_from_storage_full`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py) (64 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Single-pass (`loop=False`) MongoDB semantic-digital-twin Analysis Engine extending tabletop clustering, color/histogram analysis, and bounding-box pose estimation with zero-shot `CLIPAnnotator` classification before updating `semantic_digital_twin` via `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine putting the tabletop objects it segments and classifies with CLIP in
camera data replayed once from MongoDB into the world.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py:L28-L64`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py#L28-L64) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Segments the tabletop objects in camera data replayed once from MongoDB, annotates
their color, color histogram, bounding box and CLIP class, and puts them into the
world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py:L35-L36`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py#L35-L36) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py:L38-L64`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_demo_from_storage_full.py#L38-L64) (27 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs single-pass (`loop=False`) MongoDB `RWPipeline` executing tabletop segmentation, color and histogram analysis, bounding-box pose estimation, zero-shot `CLIPAnnotator` classification, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline that does tabletop segmentation and integrates primary
navigation using a YOLO annotator.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterColorAnnotator`, `ClusterColorHistogramAnnotator`, `ClusterPoseBBAnnotator` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
