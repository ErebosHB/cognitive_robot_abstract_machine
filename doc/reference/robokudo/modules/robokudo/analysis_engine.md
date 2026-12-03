[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.analysis_engine`

- **Source:** [`robokudo/src/robokudo/analysis_engine.py`](../../../../../robokudo/src/robokudo/analysis_engine.py) (60 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `AnalysisEngineInterface` `Protocol` (`name()` and `implementation() -> Behaviour`) and `SubtreeInterface` (`top_level = False`) that every RoboKudo analysis engine and reusable perception subtree implements. `ModuleLoader.load_ae` discovers subclasses of these contracts when booting a pipeline.

## Contents

- **Classes:** [`AnalysisEngineInterface`](#class-analysisengineinterface) (2 methods), [`SubtreeInterface`](#class-subtreeinterface) (0 methods)

## Classes

### Class `AnalysisEngineInterface`

**Source:** [`robokudo/src/robokudo/analysis_engine.py:L17-L47`](../../../../../robokudo/src/robokudo/analysis_engine.py#L17-L47) | **Bases:** `Protocol` | **Class references:** 50 prod, 4 test

Protocol defining the interface for Analysis Engines.

This interface must be implemented by all Analysis Engines in RoboKudo.
Each Analysis Engine provides a behavior tree implementation for a specific
task or pipeline. The RoboKudo runner will load and execute these
implementations.

> **Warning:**
    Do not instantiate this class directly. Instead, create a subclass
    that implements this interface.

See `robokudo.descriptors.analysis_engines` for example implementations.

#### `AnalysisEngineInterface.name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/analysis_engine.py:L33-L39`](../../../../../robokudo/src/robokudo/analysis_engine.py#L33-L39) (7 LOC)

```python
def name(self) -> str
```

**Explanation:** Get the name of this Analysis Engine.

**Returns:** `str` — The unique name identifying this Analysis Engine

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `robokudo.descriptors.analysis_engines.annotations_from_storage.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.demo.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.demo_from_storage.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.demo_subtree.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.demo_usb_camera.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.filereader.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.filewriter_from_storage.AnalysisEngine.name`, `robokudo.descriptors.analysis_engines.nested_pipeline.AnalysisEngine.name` (+25 more)
- Intra-package callers: `robokudo/src/robokudo/process.py:192 (RoboKudo.start)`, `robokudo/src/robokudo/process.py:220 (RoboKudo.run)`

#### `AnalysisEngineInterface.implementation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/analysis_engine.py:L41-L47`](../../../../../robokudo/src/robokudo/analysis_engine.py#L41-L47) (7 LOC)

```python
def implementation(self) -> Behaviour
```

**Explanation:** Get the behavior tree implementation for this Analysis Engine.

**Returns:** `Behaviour` — The root node of the behavior tree implementing this engine

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.descriptors.analysis_engines.annotations_from_storage.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.demo.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.demo_from_storage.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.demo_subtree.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.demo_usb_camera.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.filereader.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.filewriter_from_storage.AnalysisEngine.implementation`, `robokudo.descriptors.analysis_engines.nested_pipeline.AnalysisEngine.implementation` (+26 more)
- Intra-package callers: `robokudo/src/robokudo/process.py:189 (RoboKudo.start)`

### Class `SubtreeInterface`

**Source:** [`robokudo/src/robokudo/analysis_engine.py:L50-L60`](../../../../../robokudo/src/robokudo/analysis_engine.py#L50-L60) | **Bases:** `AnalysisEngineInterface` | **Class references:** 2 prod, 0 test

Analysis Engines often contain reusable components which are used across different
use cases. To represent these parts, use the SubtreeInterface and create a subclass.
Similarly to an AnalysisEngine, return the py_trees.Behaviour in the implementation
method.

To provide semantic difference,

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `top_level` | `bool` | `False` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
