[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.tiago_demo`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py) (113 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Live TIAGo robot query-driven tabletop perception Analysis Engine. Waits on `QueryAnnotator`, ingests `tiago` RGB-D frames, crops the point cloud, segments the dominant plane and object clusters, estimates poses with `ClusterPosePCAAnnotator`, updates the shared world, and answers queries via `GenerateQueryResult`.

> **Module docstring:** Analysis engine for TIAGo robot perception pipeline.

This module provides an analysis engine that demonstrates perception capabilities
using the TIAGo robot's camera system. It implements a query-based pipeline for
tabletop segmentation and object pose estimation.

The pipeline implements the following functionality:

* Query-based perception control
* TIAGo camera data processing
* Point cloud analysis and segmentation
* Object pose estimation using PCA
* Query result generation and response

> **Note:**
    This engine is specifically designed for the TIAGo robot platform and uses
    its camera configuration. The pipeline can be extended with additional
    perception capabilities as needed.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py:L38-L113`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py#L38-L113) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 2 test

Analysis engine for TIAGo robot perception.

This class implements a pipeline that processes camera data from the TIAGo
robot to perform tabletop segmentation and object pose estimation. It uses
a query-based approach to control perception tasks.

The pipeline includes:

* Query handling for perception control
* TIAGo camera data collection and preprocessing
* Point cloud analysis and segmentation
* Object pose estimation using PCA
* Query result generation and response

> **Note:**
    The pipeline uses PCA-based pose estimation by default, but can be
    configured to use bounding box-based estimation by uncommenting the
    relevant annotator.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py:L60-L66`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py#L60-L66) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py:L68-L113`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/tiago_demo.py#L68-L113) (46 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `ContPipeline` for the TIAGo robot: waits for ROS queries via `QueryAnnotator`, acquires frames with `camera="tiago"`, preprocesses and crops the scene cloud, runs `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterPosePCAAnnotator`, and `WorldUpdatingAnnotator`, and replies via `GenerateQueryResult`.

**Contract (Docstring):** Create a pipeline for TIAGo robot perception.

This method constructs a processing pipeline that handles perception
tasks for the TIAGo robot. The pipeline processes camera data to
perform tabletop segmentation and object pose estimation.

Pipeline execution sequence:

1. Initialize pipeline
2. Wait for query
3. Read TIAGo camera data
4. Preprocess image
5. Crop point cloud
6. Detect table plane
7. Extract object clusters
8. Estimate object poses (PCA)
9. Generate and send query response

**Returns:** `Pipeline` — The configured pipeline for TIAGo perception

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `QueryAnnotator`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterPosePCAAnnotator`, `WorldUpdatingAnnotator` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
- Test references: `test/robokudo_test/test_analysis_engine_query_composition.py:176 (test_tiago_demo_does_not_discard_its_real_answer)`, `test/robokudo_test/test_analysis_engine_query_composition.py:225 (built_analysis_engine_pipeline)`
