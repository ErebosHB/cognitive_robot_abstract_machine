[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.tiago_demo_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py) (144 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed TIAGo tabletop perception Analysis Engine demonstrating hybrid sequential and parallel composition: preprocesses stored frames, crops and clusters the scene cloud, runs `ClusterColorAnnotator` and `ClusterPosePCAAnnotator` concurrently in a synchronized `Parallel` node, and updates the shared world.

> **Module docstring:** Analysis engine for TIAGo robot perception using stored data.

This module provides an analysis engine that demonstrates TIAGo robot perception
capabilities using stored camera data. It implements a pipeline that combines
preprocessing, object detection, and parallel feature analysis.

The pipeline implements the following functionality:

* Reading stored TIAGo camera data from MongoDB
* Sequential preprocessing stage
* Parallel object analysis stage
* Color analysis
* PCA-based pose estimation
* Optional query handling (commented out)

> **Note:**
    This engine processes stored data from the TIAGo robot's camera system,
    making it useful for testing and developing perception algorithms without
    requiring direct robot access.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py:L43-L144`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py#L43-L144) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for TIAGo robot perception with stored data.

This class implements a pipeline that processes stored TIAGo camera data
using a combination of sequential and parallel processing stages. It
demonstrates advanced pipeline structuring with parallel feature analysis.

The pipeline includes:

* Sequential preprocessing stage
  * Collection reader for stored data
  * Image preprocessing
* Sequential object detection stage
  * Crop point cloud
  * Detect plane
  * Extract clusters
* Parallel feature analysis stage
  * Color analysis
  * PCA-based pose estimation

> **Note:**
    The pipeline includes commented-out query handling components that
    can be enabled for interactive operation.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py:L69-L75`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py#L69-L75) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py:L77-L144`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo_from_storage.py#L77-L144) (68 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `ContPipeline` replaying MongoDB frames through nested `Preprocessing` and `Annotators` sequences, executing `ClusterColorAnnotator` and `ClusterPosePCAAnnotator` concurrently inside a synchronized `Parallel(SuccessOnAll)` composite before finalizing with `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline for TIAGo perception with stored data.

This method constructs a processing pipeline that combines sequential
and parallel stages for processing stored TIAGo camera data. The
pipeline is structured to optimize processing by running compatible
analyses in parallel.

Pipeline structure:

1. Preprocessing sequence
   * Read stored data
   * Preprocess images
2. Object detection sequence
   * Crop point cloud
   * Detect plane
   * Extract clusters
3. Parallel analysis
   * Color analysis
   * PCA pose estimation

**Returns:** `Pipeline` — The configured pipeline with parallel processing

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `WorldUpdatingAnnotator`, `Pipeline`, `annotators.add_children`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `Sequence`, `parallel.add_children` (+8 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
