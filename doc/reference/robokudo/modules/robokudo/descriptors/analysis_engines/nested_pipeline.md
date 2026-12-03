[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.nested_pipeline`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py) (124 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Example Analysis Engine illustrating nested behavior-tree composition by running a live Kinect front-end followed by a `Condition`-wrapped `Belief State Pipeline` sequence driven by `TickCounter` and `SuccessEveryN` nodes.

> **Module docstring:** Analysis engine demonstrating nested pipeline functionality.

This module provides an analysis engine that demonstrates how to create and use
nested pipelines within the main processing pipeline. It implements a main pipeline
with a nested belief state pipeline that runs in parallel.

The pipeline implements the following functionality:

* Main pipeline with Kinect camera input
* Nested belief state pipeline with counting annotators
* Conditional execution based on belief state
* Visualization redraw control

> **Note:**
    This is a demonstration pipeline that shows how to structure complex
    processing flows using nested pipelines and conditional execution.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py:L38-L124`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py#L38-L124) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine demonstrating nested pipeline architecture.

This class implements a pipeline that combines a main processing pipeline
with a nested belief state pipeline. It demonstrates how to structure
complex processing flows using nested pipelines and conditional execution.

The pipeline includes:

* Main pipeline with camera data processing
* Nested belief state pipeline with tick counters
* Conditional execution control
* Pipeline redraw functionality

> **Note:**
    The nested pipeline uses tick counters to simulate belief state
    processing, with configurable success/failure conditions.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py:L58-L65`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py#L58-L65) (8 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py:L67-L124`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/nested_pipeline.py#L67-L124) (58 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `Real-World Pipeline` with Kinect acquisition, preprocessing, `SlowAnnotator`, `SetPipelineRedraw`, a `Condition`-wrapped nested `Belief State Pipeline` sequence (`TickCounter` nodes plus `SuccessEveryN`), and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline with nested belief state processing.

This method constructs a processing pipeline that includes both a main
pipeline for camera data processing and a nested pipeline for belief
state management. The nested pipeline uses tick counters to
simulate belief state processing.

The nested pipeline configuration:

* Preprocessing Annotator: Runs for 9 iterations, succeeds on 10th
* Data Analysis Annotator: Runs for 9 iterations, succeeds on 10th
* Success check every 2 iterations

**Returns:** `Pipeline` — The configured pipeline with nested belief state processing

**Implementation Details:**
- Key calls: `seq.add_child`, `WorldUpdatingAnnotator`, `SetPipelineRedraw`, `ClearAnnotatorOutputs`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `SlowAnnotator`, `Pipeline`, `Condition`, `second_seq.add_children` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
