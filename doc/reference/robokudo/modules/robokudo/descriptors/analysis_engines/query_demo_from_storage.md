[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.query_demo_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py) (115 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed query-handling Analysis Engine executing tabletop segmentation and `ClusterColorAnnotator` upon receiving a `Query` goal, then updating the world and replying via `QueryReply` and `ActionServerCheck`.

> **Module docstring:** Analysis engine for demonstrating query processing with stored data.

This module provides an analysis engine that demonstrates query-based processing
using stored camera data from MongoDB. It implements a pipeline that combines
query handling with tabletop segmentation and color analysis.

The pipeline implements the following functionality:

* Query handling through action server
* Reading stored camera data from MongoDB
* Image preprocessing and point cloud analysis
* Object segmentation and color analysis
* Query response generation

> **Note:**
    This demo combines query processing capabilities with stored data analysis,
    making it useful for testing and debugging query-based object analysis
    without requiring live camera input.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py:L41-L115`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py#L41-L115) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for query-based processing of stored data.

This class implements a pipeline that handles queries by processing stored
camera data. It combines query handling with tabletop segmentation and
color analysis to demonstrate complex query processing capabilities.

The pipeline includes:

* Query handling through action server
* Collection reader for stored data access
* Image preprocessing and point cloud analysis
* Object segmentation with plane detection
* Color analysis of detected objects
* Query response generation

> **Note:**
    The pipeline uses stored data from MongoDB, allowing repeatable
    testing of query processing without live camera dependencies.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py:L63-L69`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py#L63-L69) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py:L71-L115`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_demo_from_storage.py#L71-L115) (45 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` waiting on `QueryAnnotator`, replaying MongoDB data through tabletop segmentation and `ClusterColorAnnotator`, updating the world, and replying via `QueryReply` and `ActionServerCheck`.

**Contract (Docstring):** Create a pipeline for query-based processing of stored data.

This method constructs a processing pipeline that handles queries by
analyzing stored camera data. The pipeline performs tabletop segmentation
and color analysis before generating query responses.

Pipeline execution sequence:

1. Initialize pipeline
2. Wait for query
3. Read stored camera data
4. Preprocess image
5. Crop point cloud
6. Detect table plane
7. Extract object clusters
8. Analyze cluster colors
9. Generate query response
10. Check action server status

**Returns:** `Pipeline` — The configured pipeline for query processing

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `QueryAnnotator`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterColorAnnotator`, `WorldUpdatingAnnotator` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
