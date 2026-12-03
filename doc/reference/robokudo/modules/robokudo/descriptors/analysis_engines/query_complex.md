[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.query_complex`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py) (86 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Preemption-aware ROS 2 query Analysis Engine that wraps tabletop segmentation, `ClusterColorAnnotator`, and `QueryFeedbackAndCount` inside a `Selector` guarded by an inverted `ActionServerNoPreemptRequest`, finalizing with `WorldUpdatingAnnotator` and `GenerateQueryResult`.

> **Module docstring:** Analysis engine answering a query with the tabletop objects it segments in Kinect data.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py:L32-L86`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py#L32-L86) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Answers a query with the tabletop objects it segments in Kinect data and annotates
with their color, and puts them into the world, unless the query is preempted.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py:L38-L39`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py#L38-L39) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py:L41-L86`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/query_complex.py#L41-L86) (46 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs a preemption-aware `RWPipeline` that waits on `QueryAnnotator`, executes a `ConditionalSelector` combining inverted `ActionServerNoPreemptRequest` with a tabletop segmentation, color-analysis, and `QueryFeedbackAndCount` sequence, and finishes with `WorldUpdatingAnnotator` and `GenerateQueryResult`.

**Contract (Docstring):** Create a pipeline which responds to a query.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `pipeline_init`, `QueryAnnotator`, `WorldUpdatingAnnotator`, `GenerateQueryResult`, `conditional_selector.add_children`, `Inverter`, `ActionServerNoPreemptRequest`, `Selector`, `task_sequence.add_children` (+10 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
