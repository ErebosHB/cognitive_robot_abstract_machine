[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.roi_adjuster`

- **Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py) (90 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ROIAdjusterAnnotator`, a utility annotator that uniformly expands or shrinks the 2D `ImageROI` boxes and optional binary masks of annotations matching `analysis_scope` by a signed `offset_pixel` margin using `adjust_image_roi` and `adjust_mask`.

> **Module docstring:** ROI adjustment for RoboKudo.

This module provides an annotator for adjusting the size of Region of Interest (ROI)
boundaries for object hypotheses. It can grow or shrink ROIs and their associated
masks by a specified pixel offset.

## Contents

- **Classes:** [`ROIAdjusterAnnotator`](#class-roiadjusterannotator) (2 methods), [`ROIAdjusterAnnotator.Descriptor`](#class-roiadjusterannotatordescriptor) (0 methods), [`ROIAdjusterAnnotator.Descriptor.Parameters`](#class-roiadjusterannotatordescriptorparameters) (1 methods)

## Classes

### Class `ROIAdjusterAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py:L21-L90`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py#L21-L90) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for adjusting ROI sizes of object hypotheses.

This annotator can grow or shrink ROIs (Regions of Interest) on object
hypotheses by a specified pixel offset. It handles both the ROI boundaries
and their associated masks, ensuring proper adjustment of both.

#### `ROIAdjusterAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py:L48-L58`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py#L48-L58) (11 LOC)

```python
def __init__(self, name: str='ROIAdjusterAnnotator', descriptor: ROIAdjusterAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the ROI adjuster.

**Parameters:**
- `name`: `str` = `'ROIAdjusterAnnotator'` — Name of the annotator instance
- `descriptor`: `ROIAdjusterAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ROIAdjusterAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py:L61-L90`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py#L61-L90) (30 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Retrieves `CASViews.COLOR_IMAGE` and all CAS annotations matching `descriptor.parameters.analysis_scope`. Mutates each annotation's `roi` by `offset_pixel` clamped to image bounds via `adjust_image_roi`, adjusts its `roi.mask` (if present) using `adjust_mask` with `fill_value_mask`, records timing, and returns `Status.SUCCESS`.

**Contract (Docstring):** Update ROIs by applying the configured pixel offset.

For each object hypothesis in the analysis scope:
- Adjusts the ROI boundaries by the specified pixel offset
- If a mask exists, adjusts it accordingly with the specified fill value

**Returns:** `Status` — SUCCESS after adjusting all ROIs

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `adjust_image_roi`, `adjust_mask`, `self.get_cas().filter_annotations_by_type`, `self.get_cas`, `self.get_cas().get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `ROIAdjusterAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py:L29-L46`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py#L29-L46) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for ROI adjustment.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ROIAdjusterAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py:L32-L43`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py#L32-L43) | **Class references:** 1 prod, 0 test

Parameters for configuring ROI adjustment behavior.

#### `ROIAdjusterAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/roi_adjuster.py:L35-L43`](../../../../../../robokudo/src/robokudo/annotators/roi_adjuster.py#L35-L43) (9 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes ROI adjustment settings for `ROIAdjusterAnnotator`: `offset_pixel = 20` (positive grows, negative shrinks), `analysis_scope = ObjectHypothesis`, and `fill_value_mask = 0` for padding newly expanded mask pixels.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.analysis_scope`, `self.fill_value_mask`, `self.offset_pixel`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
