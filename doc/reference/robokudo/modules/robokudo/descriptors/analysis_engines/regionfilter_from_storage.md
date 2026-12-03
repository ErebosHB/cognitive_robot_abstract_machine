[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.regionfilter_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py) (111 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed semantic-region filtering Analysis Engine that bootstraps `world_iai_kitchen20` into the shared world via `WorldDescriptorBootstrapAnnotator`, builds the scene point cloud, filters points to active semantic regions with `RegionFilter`, and runs `WorldUpdatingAnnotator`.

> **Module docstring:** Analysis engine for region-based filtering using world descriptors.

This module provides an analysis engine that demonstrates how to filter point
cloud data based on predefined regions from world descriptors. It processes stored
camera data and applies region-based filtering to focus on specific areas of
interest.

The pipeline implements the following functionality:

* Reading stored camera data from MongoDB
* Image preprocessing
* Region-based filtering using world descriptor data
* Optional pipeline trigger for step-by-step execution
* Optional camera viewpoint visualization

> **Note:**
    This engine requires properly configured world descriptors with defined regions
    of interest. The regions are used to filter the point cloud data during
    processing.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py:L38-L111`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py#L38-L111) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for region-based point cloud filtering.

This class implements a pipeline that filters point cloud data based on
predefined regions from world descriptors. It processes stored camera data
and applies region filtering to focus on specific areas of interest.

The pipeline includes:

* Collection reader for stored data access
* Image preprocessing
* Region-based filtering
* Optional pipeline trigger
* Optional viewpoint visualization

> **Note:**
    The pipeline can be configured to run continuously or with step-by-step
    execution using the pipeline trigger. Viewpoint visualization can be
    enabled for debugging purposes.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py:L60-L66`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py#L60-L66) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py:L68-L111`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/regionfilter_from_storage.py#L68-L111) (44 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StoragePipeline` replaying MongoDB frames, merging `world_iai_kitchen20` into the shared world via `WorldDescriptorBootstrapAnnotator`, building the scene cloud, filtering points to semantic regions via `RegionFilter`, and updating the world.

**Contract (Docstring):** Create a pipeline for region-based point cloud filtering.

This method constructs a processing pipeline that applies region-based
filtering to point cloud data. The regions are defined in world descriptors
and used to filter the data during processing.

Pipeline execution sequence:

1. Initialize pipeline
2. Read stored camera data
3. Bootstrap world descriptor entities into the shared world
4. Preprocess image
5. Apply region filter
6. Optional: Visualize camera viewpoint

> **Note:**
    The pipeline includes commented-out options for adding a trigger
    and camera viewpoint visualization, which can be useful for
    debugging and development.

**Returns:** `Pipeline` — The configured pipeline for region-based filtering

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `WorldDescriptorBootstrapAnnotator`, `ImagePreprocessorAnnotator`, `RegionFilter`, `WorldUpdatingAnnotator`, `Pipeline`, `WorldDescriptorBootstrapAnnotator.Descriptor`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
