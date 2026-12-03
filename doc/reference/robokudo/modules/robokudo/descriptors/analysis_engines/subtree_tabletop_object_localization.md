[Master Index](../../../../../README.md) / [Package Guide (`robokudo`)](../../../../README.md)

# Module `robokudo.descriptors.analysis_engines.subtree_tabletop_object_localization`

- **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/subtree_tabletop_object_localization.py`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/subtree_tabletop_object_localization.py) (21 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Reusable `SubtreeInterface` component (`Subtree`) returning a `Sequence("TT Object Localization", memory=True)` that chains `PlaneAnnotator` and `PointCloudClusterExtractor` to localize tabletop objects above the dominant plane.

## Contents

- **Classes:** [`Subtree`](#class-subtree) (1 methods)

## Classes

### Class `Subtree`

**Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/subtree_tabletop_object_localization.py:L8-L21`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/subtree_tabletop_object_localization.py#L8-L21) | **Bases:** `SubtreeInterface` | **Class references:** 2 prod, 0 test

#### `Subtree.implementation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/descriptors/analysis_engines/subtree_tabletop_object_localization.py:L9-L21`](../../../../../../../robokudo/src/robokudo/descriptors/analysis_engines/subtree_tabletop_object_localization.py#L9-L21) (13 LOC)

```python
def implementation(self) -> Sequence
```

**Explanation:** Returns a sequence which will find objects on the biggest plane in available 3d
data.

**Returns:** `Sequence` — The root node of the behavior tree implementing this engine

**Implementation Details:**
- Key calls: `seq.add_children`, `PlaneAnnotator`, `PointCloudClusterExtractor`, `Sequence`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `robokudo.analysis_engine.AnalysisEngineInterface.implementation`
- Intra-package callers: `robokudo/src/robokudo/descriptors/analysis_engines/demo_subtree.py:50 (AnalysisEngine.implementation)`
