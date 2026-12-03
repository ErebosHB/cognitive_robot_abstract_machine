[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.query`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query.py) (102 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Minimal ROS 2 query-driven Analysis Engine (`kinect_wo_tf`) demonstrating the `QueryAnnotator` -> sensor acquisition -> `ImagePreprocessorAnnotator` -> `WorldUpdatingAnnotator` -> `QueryReply` -> `ActionServerCheck` lifecycle.

> **Module docstring:** Analysis engine for handling query-based processing.

This module provides an analysis engine that demonstrates how to implement
query-based processing in a pipeline. It shows how to set up a pipeline that
can receive queries, process them using camera data, and return responses.

The pipeline implements the following functionality:

* Query reception and handling
* Kinect camera data processing
* Query response generation
* Action server status checking

> **Note:**
    This is a basic query handling pipeline that can be extended with additional
    processing steps between query reception and response generation.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query.py:L36-L102`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query.py#L36-L102) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Analysis engine for query-based processing.

This class implements a pipeline that handles incoming queries by processing
them with camera data and generating appropriate responses. It uses an
action server to manage the query-response cycle.

The pipeline includes:

* Query reception through QueryAnnotator
* Camera data collection and preprocessing
* Query response generation
* Action server status monitoring

> **Note:**
    The pipeline is designed to work with the ROS action server framework,
    allowing external systems to send queries and receive responses.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query.py:L56-L62`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query.py#L56-L62) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query.py:L64-L102`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query.py#L64-L102) (39 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `RWPipeline` with `kinect_wo_tf` camera ingestion driven by `QueryAnnotator`, followed by preprocessing, `WorldUpdatingAnnotator`, mock `QueryReply`, and `ActionServerCheck`.

**Contract (Docstring):** Create a pipeline for query-based processing.

This method constructs a processing pipeline that can handle incoming
queries. The pipeline receives queries through a QueryAnnotator,
processes them using camera data, and generates responses.

Pipeline execution sequence:

1. Initialize pipeline
2. Wait for query
3. Read camera data
4. Preprocess image
5. Generate query response
6. Check action server status

**Returns:** `Pipeline` — The configured pipeline for query processing

**Implementation Details:**
- Key calls: `add_children_to_parent`, `pipeline_init`, `QueryAnnotator`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `WorldUpdatingAnnotator`, `QueryReply`, `ActionServerCheck`, `Pipeline`, `CollectionReaderDescriptorFactory.create_descriptor`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
