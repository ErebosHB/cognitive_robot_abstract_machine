[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.demo_usb_camera`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py) (96 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

OpenCV camera/media demo Analysis Engine configured with `camera="opencv"` (defaulting to USB webcam `device=0` with `loop_mode=1` and depth-flag update), forwarding frames to `ObjectHypothesisVisualizer` and `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine for demonstrating USB camera integration.

This module provides an analysis engine that demonstrates how to read and process
video data from various sources using OpenCV, including:
- USB webcams
- Video files
- Image files
- Network video streams

The pipeline implements basic video capture and visualization functionality,
serving as a starting point for more complex video processing applications.

> **Note:**
    The default configuration uses a USB webcam (device 0), but can be easily
    modified to use other video sources by changing the device parameter.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py:L32-L96`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py#L32-L96) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for basic video capture and visualization.

This class implements a simple pipeline for reading video data from various
sources and visualizing it. It supports multiple input sources through OpenCV's
video capture interface.

Supported input sources:
- USB webcams (default)
- Local video files (e.g., .webm, .mp4)
- Image files (e.g., .jpg, .png)
- Network video streams (via URL)

> **Note:**
    The pipeline is configured to loop once through the input source by default.
    This can be modified using the loop_mode parameter in the camera config.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py:L51-L57`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py#L51-L57) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py:L59-L96`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py#L59-L96) (38 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` reading from OpenCV `device=0` (`loop_mode=1`, `update_global_with_depth_parameter=True`) and forwarding frames through `ObjectHypothesisVisualizer` and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Basic demo to read video data from a local usb webcam.

This method constructs a simple processing pipeline that reads video data
from a configured source and visualizes it. The source can be configured
by modifying the device parameter in the camera configuration.

Example device configurations:
- USB webcam: device = 0
- Video file: device = "/path/to/video.webm"
- Image file: device = "/path/to/image.jpg"
- Network stream: device = "https://example.com/video.gif"

**Returns:** `Pipeline` — The configured pipeline for video processing

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ObjectHypothesisVisualizer`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
