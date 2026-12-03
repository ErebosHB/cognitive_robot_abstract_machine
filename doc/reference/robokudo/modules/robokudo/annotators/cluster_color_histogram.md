[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.cluster_color_histogram`

- **Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py) (224 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ClusterColorHistogramAnnotator`, which computes normalized 2D Hue-Saturation histograms via `cv2.calcHist` over masked `ObjectHypothesis` ROIs in HSV_FULL space. Each normalized histogram is attached as a `ColorHistogram` annotation, with an optional matplotlib grid rendering for visual debugging.

> **Module docstring:** Color histogram analysis for object hypotheses.

This module provides an annotator for:

* Calculating 2D color histograms for object hypotheses
* Analyzing hue and saturation distributions
* Supporting masked ROI analysis
* Optional visualization of histogram plots

The module uses:

* HSV color space for analysis
* 2D histograms for hue-saturation distributions
* Matplotlib for optional visualization

> **Note:**
   Histogram plotting is optional and can be disabled for performance.

## Contents

- **Classes:** [`ClusterColorHistogramAnnotator`](#class-clustercolorhistogramannotator) (3 methods), [`ClusterColorHistogramAnnotator.Descriptor`](#class-clustercolorhistogramannotatordescriptor) (0 methods), [`ClusterColorHistogramAnnotator.Descriptor.Parameters`](#class-clustercolorhistogramannotatordescriptorparameters) (1 methods)

## Classes

### Class `ClusterColorHistogramAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L47-L224`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L47-L224) | **Bases:** `BaseAnnotator` | **Class references:** 8 prod, 0 test

Hue and saturation histogram analysis for object hypotheses with RGB ROI and Mask.

This annotator:

* Calculates 2D histograms of hue and saturation
* Processes masked ROIs from object hypotheses
* Normalizes histogram distributions
* Optionally generates visualization plots

> **Warning:**
   Histogram plotting can significantly impact performance (200-500ms).

#### `ClusterColorHistogramAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L80-L91`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L80-L91) (12 LOC)

```python
def __init__(self, name: str='ClusterColorHistogramAnnotator', descriptor: ClusterColorHistogramAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the color histogram analyzer. Minimal one-time init!

**Parameters:**
- `name`: `str` = `'ClusterColorHistogramAnnotator'` — Name of this annotator instance
- `descriptor`: `ClusterColorHistogramAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ClusterColorHistogramAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L93-L124`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L93-L124) (32 LOC)

```python
def update(self) -> Status
```

**Explanation:** Retrieves `CASViews.CLOUD` and `CASViews.COLOR_IMAGE`, invokes `create_color_histogram_annotations(color=color)`, and falls back to a deep copy of the color image when plot generation is disabled. Publishes the visualization image and point cloud to the annotator output struct, sets `feedback_message` with elapsed runtime, and returns `Status.SUCCESS`.

**Contract (Docstring):** Process object hypotheses and calculate color histograms.

The method:

* Loads point cloud and color image from CAS
* Creates color histogram annotations
* Updates visualization if enabled

**Returns:** `Status` — SUCCESS after processing

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_geometries`, `copy.deepcopy`, `self.create_color_histogram_annotations`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `ClusterColorHistogramAnnotator.create_color_histogram_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L126-L224`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L126-L224) (99 LOC)

```python
def create_color_histogram_annotations(self, *, color: npt.NDArray) -> npt.NDArray | None
```

**Explanation:** Iterates over all `ObjectHypothesis` annotations with a non-None `roi.mask`, crops each ROI from `color`, converts it to `HSV_FULL`, and computes a normalized 2D `[hue, saturation]` histogram using `cv2.calcHist` over `[0, 256, 0, 256]`. Appends a normalized `ColorHistogram` annotation to each hypothesis and, when `generate_plot_output` is `True`, plots all histograms in a 3-column matplotlib subplot grid, converts the Agg `buffer_rgba()` canvas to BGR, clears axes, and returns the composite plot image.

**Contract (Docstring):** Calculate 2D color histograms for object hypotheses.

For each object hypothesis with a valid ROI mask:

* Extracts color image region and mask
* Converts to HSV color space
* Calculates 2D histogram of hue and saturation
* Normalizes histogram distribution
* Creates histogram annotation
* Optionally generates visualization plot

**Parameters:**
- `color`: `npt.NDArray` — Input color image

**Returns:** `npt.NDArray | None` — Combined histogram plot image if enabled, None otherwise

**Implementation Details:**
- Key calls: `fig.canvas.draw`, `np.asarray`, `fig.canvas.buffer_rgba`, `cv2.cvtColor`, `plt.cla`, `cv2.calcHist`, `histogram_2d.sum`, `ColorHistogram`, `object_hypothesis.annotations.append`, `axes1d[cluster_index].imshow` (+10 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_color_histogram.py:109 (ClusterColorHistogramAnnotator.update)`

### Class `ClusterColorHistogramAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L61-L78`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L61-L78) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for color histogram analysis.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClusterColorHistogramAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L64-L75`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L64-L75) | **Class references:** 1 prod, 0 test

Parameters for configuring histogram calculation.

#### `ClusterColorHistogramAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color_histogram.py:L67-L75`](../../../../../../robokudo/src/robokudo/annotators/cluster_color_histogram.py#L67-L75) (9 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes 2D histogram parameters for `ClusterColorHistogramAnnotator`, setting `histogram_cols = 16` (hue bins), `histogram_rows = 16` (saturation bins), and `generate_plot_output = False` to avoid expensive per-tick matplotlib rendering (200-500 ms) unless explicitly enabled.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.generate_plot_output`, `self.histogram_cols`, `self.histogram_rows`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
