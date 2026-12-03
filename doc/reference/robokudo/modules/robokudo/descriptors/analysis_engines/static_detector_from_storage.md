[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.static_detector_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py) (99 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed Analysis Engine demonstrating `StaticObjectDetectorAnnotator` in fixed 2D bounding-box mode (`(40, 40)`, `100x60` px) paired with `ObjectHypothesisVisualizer` and `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine for static object detection from stored data.

This module provides an analysis engine that demonstrates static object detection
using stored camera data. It implements a pipeline that uses predefined bounding
box parameters to detect objects in stored images.

The pipeline implements the following functionality:

* Reading stored camera data from MongoDB
* Image preprocessing
* Static object detection with fixed bounding box
* Object hypothesis visualization

> **Note:**
    This engine uses a static object detector with fixed bounding box parameters,
    making it suitable for detecting objects with known and consistent dimensions
    in the camera view.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py:L34-L99`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py#L34-L99) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for static object detection from stored data.

This class implements a pipeline that performs object detection using a
static bounding box approach. It processes stored camera data and detects
objects based on predefined bounding box dimensions.

The pipeline includes:

* Collection reader for stored data access
* Image preprocessing
* Static object detection with fixed parameters
* Object hypothesis visualization

> **Note:**
    The static object detector is configured with a fixed bounding box
    of 100x60 pixels, positioned at (40, 40). Adjust these parameters
    based on your specific object detection requirements.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py:L55-L61`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py#L55-L61) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py:L63-L99`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_from_storage.py#L63-L99) (37 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` replaying MongoDB scenes through `StaticObjectDetectorAnnotator` configured with a fixed `(40, 40, 100x60)` 2D bounding box, `ObjectHypothesisVisualizer`, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline for static object detection.

This method constructs a processing pipeline that performs object
detection using a static bounding box approach. The detector uses
fixed parameters suitable for objects with known dimensions.

Static detector configuration:

* Bounding box position: (40, 40)
* Bounding box size: 100x60 pixels

**Returns:** `Pipeline` — The configured pipeline for static object detection

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `StaticObjectDetectorAnnotator`, `ObjectHypothesisVisualizer`, `WorldUpdatingAnnotator`, `Pipeline`, `StaticObjectDetectorAnnotator.Descriptor`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
