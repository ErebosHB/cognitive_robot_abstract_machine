[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.stretch_demo`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py) (176 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Query-driven Hello Robot Stretch perception Analysis Engine that crops the RealSense cloud to a target shelf layer in world coordinates, segments glossy red cereal boxes via HSV `ImageClusterExtractor` (`min_points_threshold = 11`), estimates poses with `ClusterPoseBBAnnotator`, updates the world, and returns unfiltered `GenerateQueryResult` answers.

> **Module docstring:** Analysis engine answering perception queries for the Stretch robot.

Localizes objects standing on the dominant plane within the apartment demo's second
shelf layer, in view of the Stretch's RealSense, and reports their poses in response to
a `robokudo_msgs.action.Query`, so a plan can correct an object's pose before
grasping it.

> **Note:**
    The pipeline localizes but does not recognize: it attaches no
    `robokudo.types.annotation.Classification`, so every reported object designator
    has an empty `type` and the caller decides what it asked for. Adding a classifying
    annotator (for example
    `robokudo.annotators.clip_annotator.CLIPAnnotator` or
    `robokudo.annotators.yolo_annotator.YoloAnnotator` with
    `classify_existing_hypotheses` enabled) before
    `robokudo.annotators.query.GenerateQueryResult` fills that field in without any
    other change.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py:L83-L176`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py#L83-L176) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 5 test

Query-driven tabletop localization for the Stretch.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py:L88-L94`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py#L88-L94) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of the analysis engine.

**Returns:** `str` — The name identifier of this analysis engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py:L96-L176`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/stretch_demo.py#L96-L176) (81 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `StretchPipeline` for the Stretch RealSense camera: waits on `QueryAnnotator`, crops `CASViews.CLOUD` to the target shelf layer in world coordinates, segments red boxes via HSV `ImageClusterExtractor` (`min_points_threshold = 11`), estimates poses with `ClusterPoseBBAnnotator`, updates the world, and returns unfiltered `GenerateQueryResult` answers.

**Contract (Docstring):** Build the pipeline that answers a query with the poses of the objects in view.

The pipeline waits for a query, reads a frame, isolates the dominant plane,
treats what stands on it as objects, estimates a pose per object from its
bounding box, and replies.

**Returns:** `Pipeline` — The configured pipeline for Stretch perception

**Implementation Details:**
- Key calls: `pipeline.add_children`, `pipeline_init`, `QueryAnnotator`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `ImageClusterExtractor`, `ClusterPoseBBAnnotator`, `WorldUpdatingAnnotator`, `GenerateQueryResult` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
- Test references: `test/robokudo_test/test_analysis_engine_query_composition.py:169 (test_stretch_demo_does_not_discard_its_real_answer)`, `test/robokudo_test/test_analysis_engine_query_composition.py:225 (built_analysis_engine_pipeline)`, `test/robokudo_test/test_stretch_demo_analysis_engine.py:38 (test_pointcloud_crop_is_narrowed_to_the_target_shelf_layer)`, `test/robokudo_test/test_stretch_demo_analysis_engine.py:65 (test_pipeline_extracts_objects_by_color_not_depth_clustering)`
