[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.cluster_color`

- **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py) (575 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 4 classes, 0 top-level functions, 9 total functions/methods (7 active, 0 test-only, 2 unreferenced)

## Overview

Implements `ClusterColorAnnotator`, which classifies dominant semantic colors (chromatic hues plus black, white, and grey) for masked `AnalyzableAnnotation` ROIs in HSV_FULL color space. It uses a Numba-accelerated pixel classifier (`count_colors_numba_impl`), attaches `SemanticColor` annotations above a configurable pixel ratio threshold, and draws color-coded bounding boxes and proportional color bars.

> **Module docstring:** Robokudo Color Analysis Module.

This module provides functionality for semantic color analysis of object hypotheses.
It analyzes RGB regions of interest (ROIs) and masks to determine dominant colors
using HSV color space segmentation.

> **Warning:**
   The non-numba version of color counting may contain bugs in color counting.

## Contents

- **Classes:** [`Color`](#class-color) (0 methods), [`ClusterColorAnnotator`](#class-clustercolorannotator) (7 methods), [`ClusterColorAnnotator.Descriptor`](#class-clustercolorannotatordescriptor) (0 methods), [`ClusterColorAnnotator.Descriptor.Parameters`](#class-clustercolorannotatordescriptorparameters) (1 methods)

## Classes

### Class `Color`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L39-L56`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L39-L56) | **Bases:** `Enum` | **Class references:** 50 prod, 4 test

Enumeration of semantic colors used for classification.

* Primary colors: RED, GREEN, BLUE
* Secondary colors: YELLOW, CYAN, MAGENTA
* Grayscale: WHITE, BLACK, GREY

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClusterColorAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L60-L575`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L60-L575) | **Bases:** `BaseAnnotator` | **Class references:** 22 prod, 8 test

Calculate the semantic color for every Object Hypothesis (cluster) that has a RGB
ROI and a Mask.

This annotator analyzes object hypotheses by:

* Converting RGB image regions to HSV color space
* Using HSV thresholds to classify pixels into semantic color categories
* Counting pixel distributions for each color
* Annotating objects with their dominant colors

The color classification uses configurable thresholds for:

* Hue ranges for primary/secondary colors
* Saturation threshold for chromatic colors
* Value thresholds for black/white/grey

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_name_to_bgr_values` | `dict[Color, tuple[int, ...]]` | `{Color.RED: tuple(reversed((255, 0, 0))), Color.YELLOW: tuple(reversed((255, 255, 0))), Color.GREEN: tuple(reversed((0, 255, 0))), Color.CYAN: tuple(reversed((0, 255, 255))), Color.BLUE: tuple(reversed((0, 0, 255))), Color.MAGENTA: tuple(reversed((255, 0, 255))), Color.WHITE: tuple(reversed((255, 255, 255))), Color.BLACK: tuple(reversed((0, 0, 0))), Color.GREY: tuple(reversed((127, 127, 127)))}` |  |

#### `ClusterColorAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L124-L168`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L124-L168) (45 LOC)

```python
def __init__(self, name: str='ClusterColorAnnotator', descriptor: ClusterColorAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Calls `BaseAnnotator.__init__`, computes the upper hue bin boundaries (`hue_intervals`) for `RED`, `YELLOW`, `GREEN`, `CYAN`, `BLUE`, and `MAGENTA` mapped into `self.color_hue_positions`, and initializes per-tick visualization buffers (`cluster_color_info`, `cluster_rois`). When `jit_compile_on_init` is enabled, runs a dummy 1x1 call to `count_colors_numba` to eagerly trigger Numba JIT compilation and logs compilation time.

**Contract (Docstring):** Default construction.

Minimal one-time init!

**Parameters:**
- `name`: `str` = `'ClusterColorAnnotator'` — Name of the annotator instance
- `descriptor`: `ClusterColorAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.cluster_color_info`, `self.cluster_rois`, `self.color_hue_positions`
- Key calls: `default_timer`, `np.array`, `self.count_colors_numba`, `logger.info`, `range`, `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ClusterColorAnnotator.count_colors_numba`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L170-L200`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L170-L200) (31 LOC)

```python
def count_colors_numba(self, *, hsv_image: npt.NDArray, mask: npt.NDArray) -> tuple[int, dict[Color, int]]
```

**Explanation:** Acts as the Python-to-Numba bridge for `ClusterColorAnnotator`, unpacking descriptor thresholds and passing `hsv_image` and `mask` into the Numba-compiled `count_colors_numba_impl` static method. Converts the returned raw integer count array back into a `dict[Color, int]` keyed by `Color` enum members alongside the total masked pixel count.

**Contract (Docstring):** Wrapper function for the numba version of the count colors method.

The wrapper handles the pythonic/object style data and prepares everything for
the requirements of the numba method.

**Parameters:**
- `hsv_image`: `npt.NDArray` — Image in HSV color space
- `mask`: `npt.NDArray` — Binary mask indicating pixels to analyze

**Returns:** `tuple[int, dict[Color, int]]` — A tuple with the number of analyzed pixels (given by the mask) as well as a dict with the counted colors. The key is a Color enum from this module.

**Implementation Details:**
- Key calls: `ClusterColorAnnotator.count_colors_numba_impl`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_color.py:164 (ClusterColorAnnotator.__init__)`, `robokudo/src/robokudo/annotators/cluster_color.py:451 (ClusterColorAnnotator.create_color_annotations)`

#### `ClusterColorAnnotator.count_colors_numba_impl`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L204-L272`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L204-L272) (69 LOC)

```python
@staticmethod
@numba.njit
def count_colors_numba_impl(*, hsv_image: npt.NDArray, mask: npt.NDArray, total_amount_of_colors: int, min_saturation_color: int, min_value_color: int, max_value_black: int, min_value_white: int, number_of_colors: int, color_range: float) -> tuple[int, npt.NDArray]
```

**Explanation:** Numba-compatible tight pixel loop that scans every pixel where `mask[i][j] == 255` and classifies `(hue, sat, val)` into one of 9 discrete buckets in an `int32` count array. Pixels exceeding both `min_saturation_color` and `min_value_color` are binned across the 6 chromatic hue intervals (wrapping top-end hues back to `RED`); low-saturation/low-value pixels are split into `BLACK`, `WHITE`, or `GREY` using `max_value_black` and `min_value_white`.

**Contract (Docstring):** Iterate over the masked pixels on a given hsv image to count how many pixels can
be assigned to the defined color ranges. Requires the numba library and passes
the required parameters to avoid class access and object-mode from numba.

**Parameters:**
- `hsv_image`: `npt.NDArray` — Image in HSV color space.
- `mask`: `npt.NDArray` — Binary mask indicating pixels to analyze.
- `total_amount_of_colors`: `int` — Total number of color categories.
- `min_saturation_color`: `int` — Minimum saturation for chromatic colors.
- `min_value_color`: `int` — Minimum value for chromatic colors.
- `max_value_black`: `int` — Maximum value for black classification.
- `min_value_white`: `int` — Minimum value for white classification.
- `number_of_colors`: `int` — Number of hue divisions.
- `color_range`: `float` — Size of each hue division.

**Returns:** `tuple[int, npt.NDArray]` — A tuple with the number of analyzed pixels (given by the mask) as well as a numpy array with the counted colors. The id refers the indices of the Color enum from this module.

**Implementation Details:**
- Key calls: `range`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_color.py:184 (ClusterColorAnnotator.count_colors_numba)`

#### `ClusterColorAnnotator.count_colors`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L274-L359`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L274-L359) (86 LOC)

```python
def count_colors(self, *, hsv_image: npt.NDArray, mask: npt.NDArray) -> tuple[int, dict]
```

**Explanation:** Unreferenced pure-NumPy fallback implementation of HSV color counting that extracts masked pixels (`hsv_image[mask == 255]`) and partitions them sequentially via an inner `split` helper into chromatic vs achromatic pools and then hue buckets. Note that `np.append(pl_red, pl_rest)` flattens the 2D pixel array, causing the documented bug in red pixel counting when overflow pixels exist; production ticks use `count_colors_numba` instead.

**Contract (Docstring):** Non-numba version of the count_colors_numba_impl method.

Use only if you can't use numba.

> **Warning:**
   Seems to contain a bug in color counting.

**Parameters:**
- `hsv_image`: `npt.NDArray` — Image in HSV color space
- `mask`: `npt.NDArray` — Binary mask indicating pixels to analyze

**Returns:** `tuple[int, dict]` — A tuple with the number of analyzed pixels and a dict with color counts

**Implementation Details:**
- Key calls: `len`, `np.append`, `split`, `np.logical_and`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `ClusterColorAnnotator.count_colors.<locals>.split`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L297-L300`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L297-L300) (4 LOC)

```python
def split(arr: npt.NDArray, cond: npt.NDArray) -> tuple[npt.NDArray, npt.NDArray]
```

**Explanation:** Tiny local helper inside the unreferenced `ClusterColorAnnotator.count_colors` method that partitions a NumPy array `arr` into two complementary subsets `(arr[cond], arr[~cond])` according to boolean mask `cond`.

**Parameters:**
- `arr`: `npt.NDArray`
- `cond`: `npt.NDArray`

**Returns:** `tuple[npt.NDArray, npt.NDArray]`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `count_colors` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClusterColorAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L361-L398`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L361-L398) (38 LOC)

```python
def update(self) -> Status
```

**Explanation:** Reads `CASViews.CLOUD` and `CASViews.COLOR_IMAGE`, resets `cluster_color_info` and `cluster_rois`, and runs `create_color_annotations(color=color)` to attach `SemanticColor` annotations to each hypothesis. Renders color boxes and histograms onto a copy of the color image via `draw_visualization`, publishes the image and point cloud to the annotator output struct, records elapsed time, and returns `Status.SUCCESS`.

**Contract (Docstring):** Process current scene to analyze colors of object hypotheses.

Steps:

* Gets current point cloud and color image
* Creates color annotations for each object hypothesis
* Updates visualization with color information
* Prepares 3D visualization geometries

**Returns:** `Status` — SUCCESS after processing is complete

**Implementation Details:**
- Mutates state: `self.cluster_color_info`, `self.cluster_rois`, `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_geometries`, `self.draw_visualization`, `copy.deepcopy`, `self.create_color_annotations`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
- Test references: `test/robokudo_test/test_annotation_source.py:156 (test_renamed_cluster_color_annotator_names_its_class)`

#### `ClusterColorAnnotator.create_color_annotations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L400-L487`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L400-L487) (88 LOC)

```python
def create_color_annotations(self, *, color: npt.NDArray) -> None
```

**Explanation:** Filters CAS annotations by `descriptor.parameters.analysis_scope` and skips any hypothesis whose `roi.mask` is `None`. Crops the matching ROI from `color`, asserts identical dimensions with `roi.mask`, converts BGR to `HSV_FULL` (0..255 hue range), classifies pixels via `count_colors_numba`, sorts colors by descending count, attaches a `SemanticColor` annotation for every color whose ratio exceeds `ratio_annotation_threshold`, and caches color distributions and ROIs for visualization.

**Contract (Docstring):** Create color annotations for all object hypotheses.

For each object hypothesis with a valid ROI mask:

* Extract color image region and mask
* Convert to HSV color space
* Count pixel colors using numba-optimized implementation
* Sort colors by frequency
* Add color annotations for colors above ratio threshold
* Store color information for visualization

**Parameters:**
- `color`: `npt.NDArray` — Input color image

**Returns:** `None`

**Implementation Details:**
- Key calls: `cv2.cvtColor`, `self.count_colors_numba`, `sorted`, `color_count_dict.items`, `SemanticColor`, `str`, `color_name.name.lower`, `self.get_class_name`, `object_hypothesis.annotations.append`, `self.cluster_color_info.append` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_color.py:383 (ClusterColorAnnotator.update)`

#### `ClusterColorAnnotator.draw_visualization`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L489-L575`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L489-L575) (87 LOC)

```python
def draw_visualization(self, *, visualization_img: npt.NDArray) -> npt.NDArray
```

**Explanation:** Iterates over cached `self.cluster_rois` and `self.cluster_color_info`, drawing each ROI's bounding box and `<index>: <DOMINANT_COLOR>` label in the BGR color of its most prevalent `Color` enum. Beneath each ROI, renders a 10-pixel-tall bordered white strip filled proportionally left-to-right with colored segments representing the full detected color ratio distribution.

**Contract (Docstring):** Draw visualization of detected colors on the image.

For each ROI:

* Draw bounding box in dominant color
* Add text label with ROI index and dominant color name
* Create color histogram showing distribution of detected colors

**Parameters:**
- `visualization_img`: `npt.NDArray` — Image to draw visualization on

**Returns:** `npt.NDArray` — Image with visualization overlays

**Implementation Details:**
- Key calls: `enumerate`, `isinstance`, `cv2.putText`, `cv2.rectangle`, `crop_image`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_color.py:386 (ClusterColorAnnotator.update)`

### Class `ClusterColorAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L79-L107`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L79-L107) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for the ClusterColorAnnotator.

Defines parameters that control the color analysis behavior:

* Number of color divisions in hue space
* Thresholds for color classification
* Minimum ratio for color annotation

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClusterColorAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L90-L104`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L90-L104) | **Class references:** 1 prod, 0 test

Parameters for color analysis configuration.

#### `ClusterColorAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/cluster_color.py:L95-L104`](../../../../../../robokudo/src/robokudo/annotators/cluster_color.py#L95-L104) (10 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes HSV segmentation and annotation parameters for `ClusterColorAnnotator`, defining 6 chromatic hue bins (`color_range = 256 / 6`), saturation/value thresholds (`min_value_color = 60`, `min_saturation_color = 60`, `max_value_black = 60`, `min_value_white = 120`), `ratio_annotation_threshold = 0.2`, `jit_compile_on_init = False`, and `analysis_scope = AnalyzableAnnotation`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.analysis_scope`, `self.color_range`, `self.jit_compile_on_init`, `self.max_value_black`, `self.min_saturation_color`, `self.min_value_color`, `self.min_value_white`, `self.num_of_colors`, `self.ratio_annotation_threshold`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
