[Master Index](../../../README.md) / [Package Guide (`robokudo`)](../../README.md)

# Module `robokudo.idioms`

- **Source:** [`robokudo/src/robokudo/idioms.py`](../../../../../robokudo/src/robokudo/idioms.py) (60 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (1 active, 0 test-only, 1 unreferenced)

## Overview

Provides standard `py_trees` initialization subtrees used at the start of RoboKudo pipelines: `pipeline_init()` (coordinating `ClearErrors`, `ClearAnnotatorOutputs`, and query action-server completion checks) and the legacy `non_query_pipeline_init()` variant without query-server gating.

> **Module docstring:** Common behavior patterns for RoboKudo pipelines.

This module provides reusable behavior patterns that are commonly used in
RoboKudo pipelines. These patterns encapsulate standard combinations of
annotators and behaviors that are frequently needed together.

The module provides:

* Standard initialization sequences for pipelines
* Common error handling patterns
* Reusable behavior combinations

## Contents

- **Top-Level Functions:** [`non_query_pipeline_init`](#non_query_pipeline_init), [`pipeline_init`](#pipeline_init)

## Top-Level Functions

### `non_query_pipeline_init`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/idioms.py:L22-L37`](../../../../../robokudo/src/robokudo/idioms.py#L22-L37) (16 LOC)

```python
def non_query_pipeline_init() -> Sequence
```

**Explanation:** Same as pipeline_init(), but without waiting for the query-related actions to
complete. This is the behavior which was used before Dec'25 in RK by default.

**Returns:** `Sequence` — A sequence behavior containing initialization steps

**Implementation Details:**
- Key calls: `seq.add_children`, `ClearAnnotatorOutputs`, `ClearErrors`, `Sequence`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `pipeline_init`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/idioms.py:L40-L60`](../../../../../robokudo/src/robokudo/idioms.py#L40-L60) (21 LOC)

```python
def pipeline_init() -> Sequence
```

**Explanation:** This method returns a Behaviour/Composite node which hosts different nodes to reset
and prepare internal datastructures properly before the next iteration can start. It
will reset the visualization outputs (Annotator Outputs), waits until all pending
operations on the query server (if present) are done (abort goal operations, send
goal results, etc.). Finally, it will clear any previous exceptions present in the
error variable.

**Returns:** `Sequence` — A sequence behavior containing initialization steps

**Implementation Details:**
- Key calls: `seq.add_children`, `ClearAnnotatorOutputs`, `ActionServerPresentAndDone`, `ClearErrors`, `Sequence`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (27 sites) (cross-pkg: 0, intra-pkg: 27, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/descriptors/analysis_engines/annotations_from_storage.py:79 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo.py:93 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo_from_storage.py:58 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py:46 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/demo_usb_camera.py:90 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/query.py:92 (AnalysisEngine.implementation)` (+21 more)
