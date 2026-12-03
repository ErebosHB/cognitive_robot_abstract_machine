[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.task_scheduler`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py) (77 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Example Analysis Engine demonstrating dynamic subtree scheduling via `IterativeTaskScheduler`, alternating between two behavior-tree subtrees (`Tree1` and `Tree2`) that share annotator instances (`CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, `SlowAnnotator`).

> **Module docstring:** Analysis engine scheduling two perception task trees that share annotators.

## Contents

- **Classes:** [`AnalysisEngine`](#class-analysisengine) (2 methods)

## Classes

### Class `AnalysisEngine`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py:L23-L77`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py#L23-L77) | **Bases:** `AnalysisEngineInterface` | **Class references:** 0 prod, 0 test

Runs two perception task trees that share annotators, scheduled by
`IterativeTaskScheduler`, and puts the objects they perceive into the world.

#### `AnalysisEngine.name`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py:L29-L30`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py#L29-L30) (2 LOC)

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

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py:L32-L77`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py#L32-L77) (46 LOC)

```python
def implementation(self) -> Pipeline
```

**Explanation:** Constructs `Pipeline` hosting an `IterativeTaskScheduler` inside a `Task Scheduling` sequence that alternates between two subtrees (`Tree1` and `Tree2`) reusing shared `CollectionReaderAnnotator`, `ImagePreprocessorAnnotator`, and `SlowAnnotator` instances before `WorldUpdatingAnnotator`.

**Contract (Docstring):** Create a pipeline which can schedule different perception tasks in a basic way.

**Returns:** `Pipeline` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `ClearAnnotatorOutputs`, `EmptyAnnotator`, `WorldUpdatingAnnotator`, `task_scheduling.add_child`, `IterativeTaskScheduler`, `Sequence`, `Pipeline`, `add_children_to_parent`, `SlowAnnotator` (+3 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.analysis_engine.AnalysisEngineInterface.implementation) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
