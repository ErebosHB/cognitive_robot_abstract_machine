[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.world_descriptor_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py) (124 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed Analysis Engine demonstrating world-descriptor visualization alongside static object detection: bootstraps `world_iai_kitchen20`, detects a configured `Mug` bounding box with hardcoded camera-frame pose, renders hypotheses (`ObjectHypothesisVisualizer`), world entities (`WorldVisualizer`), cluster colors, and updates the world.

> **Module docstring:** Analysis engine for object detection and world visualization from stored data.

This module provides an analysis engine that demonstrates object detection and
world visualization using stored camera data. It combines static object
detection with various visualization components to display object hypotheses,
world descriptor entities, and color information.

The pipeline implements the following functionality:
- Reading stored camera data from MongoDB
- Bootstrapping static world descriptor entities into the shared world
- Image preprocessing
- Static object detection with predefined parameters
- Visualization of object hypotheses
- Visualization of world descriptor entities
- Color analysis of detected objects

> **Note:**
    This engine uses predefined object detection parameters optimized for a
    specific use case (mug detection). Adjust the parameters for other objects
    or scenarios.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py:L43-L124`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py#L43-L124) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for object detection and world descriptor visualization.

This class implements a pipeline that combines static object detection with
various visualization components. It processes stored camera data to detect
objects and visualize their properties and associated world descriptor entities.

The pipeline includes:
- Collection reader for accessing stored data
- Image preprocessing
- Static object detection with predefined parameters
- Object hypothesis visualization
- World descriptor visualization
- Color analysis and visualization

> **Note:**
    The static object detector is configured with specific parameters for
    mug detection. These parameters include bounding box dimensions and
    pose information that should be adjusted for different objects.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py:L65-L71`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py#L65-L71) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py:L73-L124`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/world_descriptor_from_storage.py#L73-L124) (52 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` reading MongoDB frames, bootstrapping `world_iai_kitchen20`, running `StaticObjectDetectorAnnotator` configured for a fixed `Mug` bounding box (`397,126,49x106`) with hardcoded quaternion pose, visualizing both hypotheses (`ObjectHypothesisVisualizer`) and world entities (`WorldVisualizer`), analyzing cluster colors, and updating the world.

**Contract (Docstring):** Create a pipeline for object detection and world descriptor visualization.

This method constructs a processing pipeline that reads stored camera data,
performs object detection with predefined parameters, and visualizes the
results including object hypotheses, world descriptor entities, and color information.

The static object detector is configured with specific parameters for a mug:
- Bounding box: 397x126 pixels with size 49x106
- Position: (0.202, -0.109, 1.096)
- Rotation: Quaternion (0.575, 0.666, -0.360, 0.310)

**Returns:** `Pipeline` — The configured pipeline for object detection and visualization

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `WorldDescriptorBootstrapAnnotator`, `ImagePreprocessorAnnotator`, `StaticObjectDetectorAnnotator`, `ObjectHypothesisVisualizer`, `WorldVisualizer`, `ClusterColorAnnotator`, `WorldUpdatingAnnotator` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
