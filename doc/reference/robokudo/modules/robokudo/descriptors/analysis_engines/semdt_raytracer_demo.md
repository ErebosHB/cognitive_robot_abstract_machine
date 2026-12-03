[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.semdt_raytracer_demo`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py) (70 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Synthetic ray-tracing tabletop Analysis Engine using `RayTracingCameraConfiguration` on `world_semdt_raytracer_tabletop`, running 1 cm RANSAC plane detection, cluster extraction, color classification, pose estimation, and `WorldUpdatingAnnotator` without physical sensors or ROS.

> **Module docstring:** Analysis engine for simulated RGB-D input from SemDT RayTracer.

This pipeline mirrors the standard tabletop segmentation flow but uses the
`ray_tracing` camera descriptor, which renders color/depth images from a
world descriptor instead of reading a physical camera stream.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py:L32-L70`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py#L32-L70) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Segments the tabletop objects in images rendered from the
`world_semdt_raytracer_tabletop` world descriptor and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py:L38-L39`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py#L38-L39) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py:L41-L70`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/semdt_raytracer_demo.py#L41-L70) (30 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `SemDTRayTracerPipeline` reading synthetic RGB-D views from `world_semdt_raytracer_tabletop` via `RayTracingCameraConfiguration`, running 0.01 m RANSAC plane segmentation, cluster extraction, color analysis, bounding-box pose estimation, and `WorldUpdatingAnnotator`.

**Inherited Contract (`robokudo.analysis_engine.AnalysisEngineInterface.implementation`):** Get the behavior tree implementation for this Analysis Engine.

**Returns:** `Pipeline` — A pipeline that renders the tabletop world, segments the objects on the table plane, estimates their color and pose and puts them into the world.

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `ClusterColorAnnotator`, `ClusterPoseBBAnnotator`, `WorldUpdatingAnnotator` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
