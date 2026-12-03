[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.annotations_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py) (86 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Analysis Engine descriptor that replays stored perception frames and annotations from the MongoDB database `store_with_annotations`, preprocesses RGB-D data into a point cloud, visualizes object hypotheses via `ObjectHypothesisVisualizer`, and synchronizes them into the shared world via `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine for visualizing stored annotations.

This module provides an analysis engine that demonstrates how to read and display
data and annotations that have been previously stored in a MongoDB database. It
implements a simple pipeline for retrieving and visualizing stored object
hypotheses.

The pipeline implements the following functionality:
- Reading stored data from MongoDB
- Image preprocessing
- Visualization of stored object hypotheses

> **Note:**
    This engine requires pre-existing data in the MongoDB database. Make sure to
    store some annotated data before running this pipeline.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py:L31-L86`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py#L31-L86) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for visualizing stored annotations.

This class implements a pipeline that reads previously stored data and
annotations from a MongoDB database and visualizes them. It is designed
to demonstrate how stored object hypotheses can be retrieved and displayed.

The pipeline includes:
- Collection reader for accessing stored data
- Image preprocessing
- Object hypothesis visualization

> **Note:**
    The pipeline expects data to be stored in a MongoDB database named
    'store_with_annotations'. Ensure this database exists and contains
    the required data before running the pipeline.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py:L50-L56`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py#L50-L56) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py:L58-L86`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py#L58-L86) (29 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` reading from MongoDB database `"store_with_annotations"` via `CollectionReaderDescriptorFactory`, then chaining `pipeline_init()`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `ObjectHypothesisVisualizer`, and `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline for visualizing stored annotations.

This method constructs a processing pipeline that reads stored data and
annotations from MongoDB and visualizes them. The pipeline is configured
to read from a specific database named 'store_with_annotations'.

> **Warning:**
    Make sure to store some annotated data in the MongoDB database
    before running this pipeline, or it will not display anything.

**Returns:** `Pipeline` — The configured pipeline for annotation visualization

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `ObjectHypothesisVisualizer`, `WorldUpdatingAnnotator`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
