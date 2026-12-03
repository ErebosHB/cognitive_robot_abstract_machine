[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.blur`

- **Source:** [`robokudo/src/robokudo/annotators/blur.py`](../../../../../../robokudo/src/robokudo/annotators/blur.py) (128 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `BlurAnnotator`, a preprocessing quality-gate annotator that evaluates image sharpness on `CASViews.COLOR_IMAGE` using Laplacian variance (`compute_bluriness`). It overlays the computed blur metric onto the visualization image and publishes both the annotated frame and current point cloud to the annotator output struct.

> **Module docstring:** Image blur detection for RoboKudo.

This module provides an annotator for calculating and visualizing image blur metrics
using the Laplacian variance method. It can optionally halt pipeline execution if
blur exceeds a threshold.

> **Note:**
   The blur metric is calculated using the Laplacian operator variance, where:

   * Higher values indicate sharper images
   * Lower values indicate more blur

## Contents

- **Classes:** [`BlurAnnotator`](#class-blurannotator) (3 methods), [`BlurAnnotator.Descriptor`](#class-blurannotatordescriptor) (0 methods), [`BlurAnnotator.Descriptor.Parameters`](#class-blurannotatordescriptorparameters) (1 methods)

## Classes

### Class `BlurAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/blur.py:L30-L128`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L30-L128) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for calculating and visualizing image blur metrics.

This annotator:

* Calculates a blur metric using Laplacian variance
* Visualizes the blur value on the image
* Optionally halts pipeline if blur exceeds threshold

> **Warning:**
   Setting return_failure_above_threshold to True will stop pipeline
   advancement when the blur threshold is exceeded.

#### `BlurAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/blur.py:L60-L71`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L60-L71) (12 LOC)

```python
def __init__(self, name: str='BlurAnnotator', descriptor: BlurAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the blur annotator. Minimal one-time init!

**Parameters:**
- `name`: `str` = `'BlurAnnotator'` — Name of the annotator instance
- `descriptor`: `BlurAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `BlurAnnotator.compute_bluriness`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/blur.py:L73-L86`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L73-L86) (14 LOC)

```python
def compute_bluriness(self, *, img: npt.NDArray) -> float
```

**Explanation:** Compute the blur metric for an image.

Uses Laplacian variance to measure image sharpness:

* Converts image to grayscale
* Computes Laplacian operator
* Returns variance of Laplacian values

**Parameters:**
- `img`: `npt.NDArray` — Input image in BGR format

**Returns:** `float` — Blur metric value (higher = sharper)

**Implementation Details:**
- Key calls: `cv2.Laplacian(img, cv2.CV_64F).var`, `cv2.Laplacian`, `cv2.cvtColor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/blur.py:103 (BlurAnnotator.update)`

#### `BlurAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/blur.py:L88-L128`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L88-L128) (41 LOC)

```python
def update(self) -> Status
```

**Explanation:** Reads `CASViews.CLOUD` and `CASViews.COLOR_IMAGE` from the current CAS, computes a sharpness score with `self.compute_bluriness(img=color)`, and renders the numeric blur metric onto a deep copy of the color image with `cv2.putText`. Publishes the annotated image and point cloud to the annotator output struct, logs execution time in `feedback_message`, and returns `Status.SUCCESS` (note that `blur_threshold` gating is not enforced in this implementation).

**Contract (Docstring):** Update blur detection and visualization.

Creates visualizations containing:

* Color image with blur metric overlay
* Point cloud data

**Returns:** `Status` — SUCCESS if blur is acceptable, FAILURE if above threshold (if configured)

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_geometries`, `cv2.putText`, `copy.deepcopy`, `self.compute_bluriness`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `BlurAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/blur.py:L44-L58`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L44-L58) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for blur detection.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BlurAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/blur.py:L47-L55`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L47-L55) | **Class references:** 1 prod, 0 test

Parameters for configuring blur detection behavior.

#### `BlurAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/blur.py:L50-L55`](../../../../../../robokudo/src/robokudo/annotators/blur.py#L50-L55) (6 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Configures default thresholds for `BlurAnnotator`, initializing `blur_threshold` to `100.0` and `return_failure_above_threshold` to `True`. These parameters control the Laplacian-variance sharpness cutoff and whether excessively blurry frames should fail the behavior-tree branch.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.blur_threshold`, `self.return_failure_above_threshold`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
