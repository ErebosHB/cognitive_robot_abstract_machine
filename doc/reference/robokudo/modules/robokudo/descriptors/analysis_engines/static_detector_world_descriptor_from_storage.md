[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.static_detector_world_descriptor_from_storage`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py) (72 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

MongoDB-backed Analysis Engine demonstrating `StaticObjectDetectorAnnotator` in `StaticObjectMode.WORLD_DESCRIPTOR` mode, bootstrapping `world_iai_kitchen20` and projecting `["cereal", "milk"]` bodies into camera-frame pose and 3D bounding-box annotations.

> **Module docstring:** Analysis engine detecting the objects a world descriptor places in camera data replayed
from MongoDB.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py:L30-L72`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py#L30-L72) | **Bases:** `robokudo.analysis_engine.AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Detects the cereal and milk the `world_iai_kitchen20` world descriptor places in
camera data replayed from MongoDB, and puts them into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py:L36-L37`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py#L36-L37) (2 LOC)

```python
def name(self)
```

**Explanation (Inherited from `robokudo.analysis_engine.AnalysisEngineInterface.name`):** Get the name of this Analysis Engine.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** The unique name identifying this Analysis Engine

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.name) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.name`

#### `AnalysisEngine.implementation`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py:L39-L72`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/static_detector_world_descriptor_from_storage.py#L39-L72) (34 LOC)

```python
def implementation(self)
```

**Explanation:** Constructs `StoragePipeline` replaying MongoDB frames, bootstrapping `world_iai_kitchen20`, running `StaticObjectDetectorAnnotator` in `WORLD_DESCRIPTOR` mode for `["cereal", "milk"]` with pose and 3D bounding-box annotations enabled, visualizing with full scene cloud, and running `WorldUpdatingAnnotator`.

**Inherited Contract (`robokudo.analysis_engine.AnalysisEngineInterface.implementation`):** Get the behavior tree implementation for this Analysis Engine.

**Returns:** A pipeline that replays camera data from MongoDB, loads the `world_iai_kitchen20` world descriptor and detects its cereal and milk.

**Implementation Details:**
- Key calls: `seq.add_children`, `robokudo.idioms.pipeline_init`, `CollectionReaderAnnotator`, `WorldDescriptorBootstrapAnnotator`, `ImagePreprocessorAnnotator`, `StaticObjectDetectorAnnotator`, `ObjectHypothesisVisualizer`, `WorldUpdatingAnnotator`, `robokudo.pipeline.Pipeline`, `ObjectHypothesisVisualizer.Descriptor` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
