[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.semdt_raytracer_query_demo`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py) (80 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Query-driven synthetic ray-tracing Analysis Engine combining `QueryAnnotator` and `GenerateQueryResult(filter_by_query=True)` with `RayTracingCameraConfiguration` over `world_semdt_raytracer_tabletop` to answer filtered object queries end-to-end.

> **Module docstring:** Analysis engine for simulated RGB-D input from SemDT RayTracer with query functionality.

This pipeline mirrors the standard tabletop segmentation flow but uses the
`ray_tracing` camera descriptor, which renders color/depth images from a
world descriptor instead of reading a physical camera stream.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py:L34-L80`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py#L34-L80) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Answers a query with the tabletop objects it segments in images rendered from the
`world_semdt_raytracer_tabletop` world descriptor, and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py:L40-L41`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py#L40-L41) (2 LOC)

```python
def name(self) -> str
```

**Explanation (Inherited from `robokudo.analysis_engine.AnalysisEngineInterface.name`):** Get the name of this Analysis Engine.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `str` — The unique name identifying this Analysis Engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py:L43-L80`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_query_demo.py#L43-L80) (38 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs query-driven `SemDTRayTracerPipeline` combining `QueryAnnotator`, `RayTracingCameraConfiguration` on `world_semdt_raytracer_tabletop`, tabletop segmentation, color/pose estimation, `WorldUpdatingAnnotator`, `GenerateQueryResult(filter_by_query=True)`, and `ActionServerCheck`.

**Inherited Contract (`robokudo.analysis_engine.AnalysisEngineInterface.implementation`):** Get the behavior tree implementation for this Analysis Engine.

**Returns:** `Pipeline` — A pipeline that waits for a query, renders the tabletop world, segments the objects on the table plane, estimates their color and pose, puts them into the world and answers the query with the matching ones.

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `QueryAnnotator`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterColorAnnotator`, `ClusterPoseBBAnnotator` (+8 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
