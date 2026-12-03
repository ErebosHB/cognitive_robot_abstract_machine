[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.parallel`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/parallel.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/parallel.py) (114 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Demonstration Analysis Engine illustrating synchronized concurrent execution of `ThreadedAnnotator` nodes (`SlowAnnotator` with 4 s and 2 s delays) inside a `Parallel` composite guarded by `PipelineTrigger`.

> **Module docstring:** Analysis engine demonstrating parallel processing capabilities.

This module provides an analysis engine that demonstrates how to implement
parallel processing within a pipeline. It shows how to configure and execute
multiple annotators concurrently using a parallel execution policy.

The pipeline implements the following functionality:

* Kinect camera data input
* Pipeline trigger for controlled execution
* Parallel execution of slow annotators
* Synchronized completion policy

> **Note:**
    This is a demonstration pipeline that uses simulated slow annotators to
    illustrate parallel processing behavior. The annotators have different
    sleep durations to show asynchronous execution.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/parallel.py:L36-L114`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/parallel.py#L36-L114) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine demonstrating parallel processing capabilities.

This class implements a pipeline that demonstrates parallel execution of
annotators. It uses the BetterParallel component with a synchronized
completion policy to ensure all parallel tasks complete before proceeding.

The pipeline includes:

* Pipeline trigger for controlled execution
* Camera data collection and preprocessing
* Fast annotator (1s processing time)
* Parallel slow annotators (2s and 4s processing times)
* Final slow annotator (2s processing time)

> **Note:**
    The pipeline uses simulated processing times to demonstrate the
    benefits of parallel execution compared to sequential processing.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/parallel.py:L57-L63`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/parallel.py#L57-L63) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/parallel.py:L65-L114`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/parallel.py#L65-L114) (50 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` gated by `PipelineTrigger`, running a 1 s `SlowAnnotator`, a synchronized `Parallel(SuccessOnAll)` group containing 4 s and 2 s `SlowAnnotator` nodes, a trailing 2 s `SlowAnnotator`, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline with parallel processing capabilities.

This method constructs a processing pipeline that demonstrates parallel
execution of annotators. It configures two slow annotators to run in
parallel, with different processing times to show asynchronous execution.

Pipeline execution sequence:

1. Pipeline trigger (wait for user)
2. Clear outputs
3. Read camera data
4. Preprocess image
5. Fast annotator (1s)
6. Parallel annotators (2s and 4s)
7. Final slow annotator (2s)

**Returns:** `Pipeline` — The configured pipeline with parallel processing

**Implementation Details:**
- Key calls: `PipelineTrigger`, `ClearAnnotatorOutputs`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `SlowAnnotator`, `WorldUpdatingAnnotator`, `seq.add_child`, `parallel.add_children`, `Parallel`, `ParallelPolicy.SuccessOnAll` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
