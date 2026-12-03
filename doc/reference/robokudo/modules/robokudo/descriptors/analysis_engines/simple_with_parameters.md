[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.simple_with_parameters`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py) (95 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Example Analysis Engine demonstrating programmatic descriptor customization by configuring `ImagePreprocessorAnnotator.Descriptor.parameters.depth_trunc = 4.5` on a live Kinect pipeline.

> **Module docstring:** Analysis engine demonstrating parameter configuration.

This module provides an analysis engine that demonstrates how to configure
and use parameters in a pipeline. It implements a simple pipeline that uses
customized parameters for image preprocessing.

The pipeline implements the following functionality:

* Kinect camera data input
* Image preprocessing with custom depth truncation
* Simulated slow processing

> **Note:**
    This example shows how to configure annotator parameters through descriptors,
    which is essential for customizing pipeline behavior without modifying
    annotator code.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py:L32-L95`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py#L32-L95) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine demonstrating parameter configuration.

This class implements a pipeline that shows how to configure annotator
parameters using descriptors. It uses a custom depth truncation value
for image preprocessing to demonstrate parameter customization.

The pipeline includes:

* Collection reader for Kinect camera data
* Image preprocessor with custom depth truncation
* Slow annotator for processing simulation

> **Note:**
    The image preprocessor is configured with a depth truncation value
    of 4.5 meters, which can be adjusted to suit different environments
    and requirements.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py:L52-L58`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py#L52-L58) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py:L60-L95`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/simple_with_parameters.py#L60-L95) (36 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` on live Kinect data with `ImagePreprocessorAnnotator` explicitly parameterized to `depth_trunc = 4.5` m, followed by `SlowAnnotator` and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline with custom parameter configuration.

This method constructs a processing pipeline that demonstrates how to
configure annotator parameters. It specifically shows how to set a
custom depth truncation value for the image preprocessor.

Pipeline configuration:

* Kinect camera interface setup
* Image preprocessor with depth_trunc = 4.5m
* Slow annotator for processing simulation

**Returns:** `Pipeline` — The configured pipeline with custom parameters

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `SlowAnnotator`, `WorldUpdatingAnnotator`, `Pipeline`, `ImagePreprocessorAnnotator.Descriptor`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
