[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.query_startstop_pipeline_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py) (149 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Continuous start/stop query Analysis Engine that loops MongoDB-backed tabletop perception inside a `Condition(..., status=Status.FAILURE)` wrapper until either preempted (`ActionServerNoPreemptRequest`) or terminated after 30 iterations (`SuccessEveryN`), then aborts the goal via `AbortGoal`.

> **Module docstring:** Analysis engine for continuous perception with start/stop control.

This module provides an analysis engine that demonstrates how to implement a
continuous perception pipeline with external start/stop control through an
action server. It processes stored camera data and can be started, stopped,
and preempted by external commands.

The pipeline implements the following functionality:

* Query-based start/stop control
* Continuous processing of stored camera data
* Image preprocessing and point cloud analysis
* Object segmentation and visualization
* Automatic failure after 30 iterations
* Preemption handling

> **Note:**
    This engine demonstrates how to implement a long-running perception pipeline
    that can be controlled externally through ROS action server commands.

> **Warning:**
    The pipeline is designed to fail after 30 iterations to demonstrate
    error handling and recovery mechanisms.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py:L53-L149`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py#L53-L149) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for continuous perception with external control.

This class implements a pipeline that runs continuous perception tasks
while allowing external control through an action server. The pipeline
can be started, stopped, and preempted, and includes automatic failure
simulation for testing error handling.

The pipeline includes:

* Query handling for start/stop control
* Continuous camera data processing
* Point cloud analysis and segmentation
* Visualization updates
* Preemption checking
* Simulated failure after 30 iterations

> **Note:**
    The pipeline uses a condition decorator to continue processing
    until failure or preemption occurs.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py:L76-L82`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py#L76-L82) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py:L84-L149`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_startstop_pipeline_from_storage.py#L84-L149) (66 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` that waits on `QueryAnnotator`, loops a MongoDB tabletop processing sequence (including `Redraw`, `ActionServerNoPreemptRequest`, an inverted `SuccessEveryN(n=30)` failure simulator, and `WorldUpdatingAnnotator`) under a `Condition(..., status=Status.FAILURE)`, and concludes with `AbortGoal`.

**Contract (Docstring):** Create a continuous perception pipeline with external control.

This method constructs a processing pipeline that runs continuously
until stopped or preempted. The pipeline processes stored camera data
and includes automatic failure simulation after 30 iterations.

Pipeline execution sequence:

1. Initialize pipeline
2. Wait for start command
3. Begin continuous processing:
   * Read stored camera data
   * Preprocess images
   * Crop point cloud
   * Detect table plane
   * Extract object clusters
   * Update visualization
   * Check for preemption
   * Fail after 30 iterations
4. Handle failure by aborting goal

> **Warning:**
    The pipeline will automatically fail after 30 iterations to
    demonstrate error handling mechanisms.

**Returns:** `Pipeline` — The configured pipeline with start/stop control

**Implementation Details:**
- Key calls: `pipeline.add_children`, `pipeline_init`, `QueryAnnotator`, `Condition`, `AbortGoal`, `Pipeline`, `processing_sequence.add_children`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator` (+9 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
