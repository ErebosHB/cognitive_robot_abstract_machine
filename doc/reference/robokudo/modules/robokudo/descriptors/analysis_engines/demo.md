[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.demo`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo.py) (107 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Default live Kinect (`kinect_wo_tf`) tabletop perception demo Analysis Engine. Chains `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, and `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine demonstrating basic tabletop segmentation.

This module provides a basic analysis engine that demonstrates tabletop
segmentation using a Kinect camera. It implements a straightforward pipeline
for processing point cloud data to identify objects on a table surface.

The pipeline implements the following functionality:
- Reading data from a Kinect camera (without transform lookup)
- Image preprocessing
- Point cloud cropping
- Plane detection (table surface)
- Point cloud cluster extraction (objects)

> **Note:**
    This is a basic demonstration pipeline that can be used as a starting point
    for more complex object detection and segmentation tasks.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo.py:L34-L107`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo.py#L34-L107) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for basic tabletop segmentation.

This class implements a simple pipeline for tabletop segmentation using
a Kinect camera. It processes point cloud data to identify and segment
objects on a table surface.

The pipeline includes:
- Collection reader for Kinect camera data
- Image preprocessing
- Point cloud cropping
- Plane detection
- Point cloud cluster extraction

> **Note:**
    The pipeline uses the Kinect configuration without transform lookup
    for simplicity. For more advanced applications, consider using the
    version with transform lookup enabled.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo.py:L55-L61`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo.py#L55-L61) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo.py:L63-L107`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo.py#L63-L107) (45 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` using the `"kinect_wo_tf"` camera configuration and chaining `pipeline_init()`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a basic pipeline for tabletop segmentation.

This method constructs a processing pipeline that performs tabletop
segmentation using point cloud data from a Kinect camera. The pipeline
processes the data through several stages to identify objects on a
table surface.

The pipeline execution sequence is:
1. Initialize pipeline
2. Read frame from Kinect
3. Preprocess image
4. Crop point cloud to region of interest
5. Detect table plane
6. Extract object clusters

> **Note:**
    The pipeline includes commented-out options for adding triggers
    and slow processing simulation, which can be useful for debugging.

**Returns:** `Pipeline` — The configured pipeline for tabletop segmentation

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
