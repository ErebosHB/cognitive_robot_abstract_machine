[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.demo_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py) (70 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed tabletop segmentation Analysis Engine that replays stored scenes through RGB-D preprocessing, cropping, RANSAC plane detection, point-cloud cluster extraction, statistical/DBSCAN outlier removal (`OutlierRemovalOnObjectHypothesisAnnotator`), bounding-box pose estimation (`ClusterPoseBBAnnotator`), and world updating.

> **Module docstring:** Analysis engine segmenting tabletop objects in camera data replayed from MongoDB.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py:L25-L70`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py#L25-L70) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for demonstrating tabletop segmentation from stored data.

This class implements a basic pipeline for tabletop segmentation using stored camera
data. It reads data from MongoDB storage and processes it through a sequence of
annotators to detect and segment objects on a table surface.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py:L34-L40`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py#L34-L40) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py:L42-L70`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py#L42-L70) (29 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` backed by default MongoDB playback (`camera="mongo"`), chaining preprocessing, point-cloud cropping, plane segmentation, cluster extraction, `OutlierRemovalOnObjectHypothesisAnnotator`, `ClusterPoseBBAnnotator`, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a basic pipeline for tabletop segmentation.

This method constructs the processing pipeline by configuring and connecting the
necessary annotators in sequence.

**Returns:** `Pipeline` — The configured pipeline for tabletop segmentation

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `OutlierRemovalOnObjectHypothesisAnnotator`, `ClusterPoseBBAnnotator`, `WorldUpdatingAnnotator` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
