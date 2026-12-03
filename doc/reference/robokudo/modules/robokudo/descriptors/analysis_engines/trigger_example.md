[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.trigger_example`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py) (95 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Interactive debugging Analysis Engine demonstrating step-by-step execution gated by `PipelineTrigger`, pausing before each live Kinect acquisition and `SlowAnnotator` pass until the operator presses a trigger key.

> **Module docstring:** Analysis engine demonstrating pipeline trigger functionality.

This module provides an analysis engine that demonstrates how to use pipeline
triggers to control the execution flow. It implements a pipeline that waits for
user input (keypress) before processing each frame from a Kinect camera.

The pipeline implements the following functionality:
- Pipeline trigger for user-controlled execution
- Reading data from a Kinect camera
- Image preprocessing
- Simulated slow processing (for demonstration)

> **Note:**
    This example is particularly useful for debugging and step-by-step analysis
    of pipeline behavior, as it allows manual control over frame processing.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py:L32-L95`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py#L32-L95) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine with pipeline trigger functionality.

This class implements a pipeline that demonstrates the use of pipeline
triggers for controlled execution. The pipeline waits for user input
before processing each frame, making it useful for debugging and
step-by-step analysis.

The pipeline includes:
- Pipeline trigger for user control
- Collection reader for Kinect camera data
- Image preprocessing
- Simulated slow processing

> **Note:**
    The pipeline uses a SlowAnnotator to simulate time-consuming processing.
    This helps demonstrate the effect of the trigger mechanism on pipeline
    execution.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py:L53-L59`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py#L53-L59) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py:L61-L95`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/trigger_example.py#L61-L95) (35 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` starting with `PipelineTrigger()` so each live Kinect frame acquisition, `ImagePreprocessorAnnotator`, `SlowAnnotator`, and `WorldUpdatingAnnotator` iteration blocks until triggered by user keyboard input.

**Contract (Docstring):** Create a pipeline with trigger-controlled execution.

This method constructs a processing pipeline that includes a trigger
mechanism. The pipeline will pause and wait for user input (keypress)
before processing each frame from the Kinect camera.

The pipeline execution sequence is:
1. Wait for trigger (keypress)
2. Initialize pipeline
3. Read frame from Kinect
4. Preprocess image
5. Simulate slow processing
6. Return to step 1

**Returns:** `Pipeline` — The configured pipeline with trigger mechanism

**Implementation Details:**
- Key calls: `PipelineTrigger`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `SlowAnnotator`, `WorldUpdatingAnnotator`, `seq.add_child`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
