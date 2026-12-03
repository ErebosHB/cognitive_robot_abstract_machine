[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.demo_subtree`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py) (58 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Analysis Engine demonstrating subtree composition on live Kinect data (`kinect_wo_tf`). Instantiates `subtree_tabletop_object_localization.Subtree` for plane and cluster segmentation, then enriches hypotheses with `ClusterColorAnnotator`, `ClusterColorHistogramAnnotator`, and `ClusterPositionAnnotator` before updating the world.

> **Module docstring:** Analysis engine localizing tabletop objects in Kinect data with the tabletop object
localization subtree.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py:L26-L58`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py#L26-L58) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Segments the tabletop objects in Kinect data read without TF, annotates their color,
color histogram and position, and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py:L32-L33`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py#L32-L33) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py:L35-L58`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py#L35-L58) (24 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Create a pipeline that does tabletop segmentation.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `PointcloudCropAnnotator`, `TTLocalizationSubtree().implementation`, `TTLocalizationSubtree`, `ClusterColorAnnotator`, `ClusterColorHistogramAnnotator`, `ClusterPositionAnnotator` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
