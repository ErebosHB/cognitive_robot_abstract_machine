[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.filereader`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filereader.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filereader.py) (117 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

File-based RGB-D replay Analysis Engine reading disk datasets from `robokudo_test_data/data` with `ColorToDepthRatio(0.5, 0.5)`, restricting X bounds to `[-0.3, 0.3]` m, and running plane segmentation, cluster extraction, and world updating.

> **Module docstring:** Analysis engine for processing stored RGB-D data from files.

This module provides an analysis engine that demonstrates how to read and process
RGB-D data stored in the local filesystem. It implements a pipeline for reading
Kinect 360 data and performing basic object detection and segmentation.

The pipeline implements the following functionality:
- Reading RGB-D data from files
- Image preprocessing
- Point cloud cropping with restricted field of view
- Plane detection
- Point cloud cluster extraction

> **Note:**
    This engine requires the robokudo_test_data repository to be cloned into
    your workspace. The repository contains example data from a Kinect 360
    camera in high-resolution mode.

> **Warning:**
    Clone https://gitlab.informatik.uni-bremen.de/robokudo/robokudo_test_data
    before running this pipeline.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filereader.py:L45-L117`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filereader.py#L45-L117) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for processing stored RGB-D data.

This class implements a pipeline that reads RGB-D data from files and
performs object detection and segmentation. It is designed to work with
high-resolution Kinect 360 data stored in the robokudo_test_data repository.

The pipeline includes:
- Collection reader for file-based RGB-D data
- Image preprocessing
- Point cloud cropping (restricted FOV)
- Plane detection
- Point cloud cluster extraction

> **Note:**
    The pipeline is configured to loop through the input data continuously
with calibration matching the recorded image data.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filereader.py:L65-L71`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filereader.py#L65-L71) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/filereader.py:L73-L117`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/filereader.py#L73-L117) (45 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `FileReaderPipeline` looping RGB-D files from `robokudo_test_data/data` with `ColorToDepthRatio(0.5, 0.5)`, cropping X to `[-0.3, 0.3]` m, and running plane detection, cluster extraction, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline for processing stored RGB-D data.

This method constructs a processing pipeline that reads RGB-D data from
files and performs object detection and segmentation. The pipeline is
configured to read data from the robokudo_test_data repository.

Configuration details:
- Data source: robokudo_test_data/data directory
- Color to depth ratio: 0.5, 0.5 (for high-res mode)
- Restricted FOV: -0.3m to 0.3m in X axis

> **Warning:**
    Make sure the robokudo_test_data repository is cloned and available
    in your ROS workspace before running this pipeline.

**Returns:** `Pipeline` — The configured pipeline for RGB-D data processing

**Implementation Details:**
- Key calls: `seq.add_children`, `ClearAnnotatorOutputs`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `WorldUpdatingAnnotator`, `Pipeline`, `PointcloudCropAnnotator.Descriptor` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
