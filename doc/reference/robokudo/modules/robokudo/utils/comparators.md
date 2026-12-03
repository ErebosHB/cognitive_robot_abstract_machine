[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.comparators`

- **Source:** [`robokudo/src/robokudo/utils/comparators.py`](../../../../../../robokudo/src/robokudo/utils/comparators.py) (386 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 14 classes, 0 top-level functions, 19 total functions/methods (19 active, 0 test-only, 0 unreferenced)

## Overview

Implements weighted `FeatureComparator` classes measuring `[0, 1]` similarity between queried object attributes and candidate hypotheses across translation, orientation, 3D bounding box, size, color histogram (`cv2.HISTCMP_CORREL`), semantic color, classification, SIFT descriptors (`cv2.BFMatcher`), generic data, 2D ROI/mask IoU (`ImageROIComparator`), and full 6D pose (`PoseComparator`).

> **Module docstring:** Comparators that measure how similar a queried value is to an attribute of an object
hypothesis.

## Contents

- **Classes:** [`FeatureComparator`](#class-featurecomparator) (2 methods), [`TranslationComparator`](#class-translationcomparator) (2 methods), [`OrientationComparator`](#class-orientationcomparator) (1 methods), [`BboxComparator`](#class-bboxcomparator) (1 methods), [`SizeComparator`](#class-sizecomparator) (1 methods), [`HistogramComparator`](#class-histogramcomparator) (1 methods), [`SemanticColorComparator`](#class-semanticcolorcomparator) (1 methods), [`ClassificationComparator`](#class-classificationcomparator) (1 methods), [`SIFTComparator`](#class-siftcomparator) (2 methods), [`AdditionalDataComparator`](#class-additionaldatacomparator) (1 methods), [`RoiComparator`](#class-roicomparator) (1 methods), [`MaskComparator`](#class-maskcomparator) (1 methods), [`ImageROIComparator`](#class-imageroicomparator) (2 methods), [`PoseComparator`](#class-posecomparator) (2 methods)

## Classes

### Class `FeatureComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L29-L43`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L29-L43) | **Class references:** 13 prod, 0 test

Base class for feature comparators.

#### `FeatureComparator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L32-L34`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L32-L34) (3 LOC)

```python
def __init__(self, weight: float)
```

**Explanation:** Initializes the abstract `FeatureComparator` base class by storing the scalar `weight` used to combine this comparator's similarity score in weighted multi-feature object matching.

**Parameters:**
- `weight`: `float`

**Implementation Details:**
- Mutates state: `self.weight`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overridden by: `robokudo.utils.comparators.TranslationComparator.__init__`, `robokudo.utils.comparators.SIFTComparator.__init__`, `robokudo.utils.comparators.ImageROIComparator.__init__`, `robokudo.utils.comparators.PoseComparator.__init__`
- Intra-package callers: `robokudo/src/robokudo/utils/comparators.py:50 (TranslationComparator.__init__)`, `robokudo/src/robokudo/utils/comparators.py:209 (SIFTComparator.__init__)`, `robokudo/src/robokudo/utils/comparators.py:291 (ImageROIComparator.__init__)`, `robokudo/src/robokudo/utils/comparators.py:361 (PoseComparator.__init__)`

#### `FeatureComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L36-L43`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L36-L43) (8 LOC)

```python
def compute_similarity(self, *, query_value: Any, obj_value: Any) -> float
```

**Explanation:** Computes similarity between query and object values.

**Parameters:**
- `query_value`: `Any` — The translation to use as a baseline for comparison.
- `obj_value`: `Any` — The value to compare against query_value.

**Returns:** `float` — A similarity score between 0.0 (no similarity at all) and 1.0 (completely identical).

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overridden by: `robokudo.utils.comparators.TranslationComparator.compute_similarity`, `robokudo.utils.comparators.OrientationComparator.compute_similarity`, `robokudo.utils.comparators.BboxComparator.compute_similarity`, `robokudo.utils.comparators.SizeComparator.compute_similarity`, `robokudo.utils.comparators.HistogramComparator.compute_similarity`, `robokudo.utils.comparators.SemanticColorComparator.compute_similarity`, `robokudo.utils.comparators.ClassificationComparator.compute_similarity`, `robokudo.utils.comparators.SIFTComparator.compute_similarity` (+5 more)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`

### Class `TranslationComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L46-L78`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L46-L78) | **Bases:** `FeatureComparator` | **Class references:** 3 prod, 2 test

Extended FeatureComparator that computes similarity based on translation distance between query and object values.

#### `TranslationComparator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L49-L53`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L49-L53) (5 LOC)

```python
def __init__(self, weight: float, max_distance: float=1.0)
```

**Explanation:** Initializes `TranslationComparator` with a composite similarity `weight` and a `max_distance` cutoff (default `1.0` m) beyond which the Euclidean translation similarity between query and candidate objects saturates at `0.0`.

**Parameters:**
- `weight`: `float`
- `max_distance`: `float` = `1.0`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.max_distance`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.comparators.FeatureComparator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.comparators.FeatureComparator.__init__`

#### `TranslationComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L55-L78`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L55-L78) (24 LOC)

```python
def compute_similarity(self, *, query_value: Iterable[float] | PositionAnnotation, obj_value: Iterable[float] | PositionAnnotation) -> float
```

**Explanation:** Computes similarity based on translation distance between query and object values.

**Parameters:**
- `query_value`: `Iterable[float] | PositionAnnotation` — The translation to use as a baseline for comparison.
- `obj_value`: `Iterable[float] | PositionAnnotation` — The translation to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (distance equal to or larger than `self.max_distance`) and 1.0 (completely identical).

**Implementation Details:**
- Key calls: `max`, `min`, `euclidean`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/tsdf_annotator.py:148 (TSDFAnnotator.find_tracked_object)`, `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:116 (TestUtilsComparators.test_translation_comparator)`

### Class `OrientationComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L81-L102`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L81-L102) | **Bases:** `FeatureComparator` | **Class references:** 1 prod, 2 test

Extended `FeatureComparator` that computes orientation similarity by dot product.

#### `OrientationComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L84-L102`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L84-L102) (19 LOC)

```python
def compute_similarity(self, *, query_value: Iterable[float] | npt.NDArray[np.float64], obj_value: Iterable[float] | npt.NDArray[np.float64]) -> float
```

**Explanation:** Computes similarity of both orientation quaternions by dot product.

**Parameters:**
- `query_value`: `Iterable[float] | npt.NDArray[np.float64]` — The quaternion to use as a baseline for comparison.
- `obj_value`: `Iterable[float] | npt.NDArray[np.float64]` — The quaternion to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (angle=180d) and 1.0 (angle=0d).

**Implementation Details:**
- Key calls: `np.clip`, `np.dot`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:527 (TestUtilsComparators.test_orientation_comparator)`

### Class `BboxComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L105-L127`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L105-L127) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended FeatureComparator that computes similarity based on the bounding box size difference between query and object values.

#### `BboxComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L108-L127`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L108-L127) (20 LOC)

```python
def compute_similarity(self, *, query_value: BoundingBox3DAnnotation, obj_value: BoundingBox3DAnnotation) -> float
```

**Explanation:** Computes similarity between bounding boxes based on their sizes.

**Parameters:**
- `query_value`: `BoundingBox3DAnnotation` — The bounding box to use as a baseline for comparison.
- `obj_value`: `BoundingBox3DAnnotation` — The bounding box to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (`obj_value` is 0% the size of `query_value`) and 1.0 (identical bounding box sizes).

**Implementation Details:**
- Key calls: `np.abs(sorted_obj_size - sorted_query_size).sum`, `np.abs`, `np.sort`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:153 (TestUtilsComparators.test_bbox_comparator)`

### Class `SizeComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L130-L143`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L130-L143) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended FeatureComparator that computes similarity based on the sum difference between query and object values.

#### `SizeComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L133-L143`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L133-L143) (11 LOC)

```python
def compute_similarity(self, *, query_value: list, obj_value: list) -> float
```

**Explanation:** Computes similarity of two lists based on their sum differences.

**Parameters:**
- `query_value`: `list` — The list to use as a baseline for comparison.
- `obj_value`: `list` — The list to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (sum of `obj_value` is 100% smaller or larger than sum of `query_value`) and 1.0 (identical sums).

**Implementation Details:**
- Key calls: `np.abs(sorted_obj_size - sorted_query_size).sum`, `np.abs`, `np.sort`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:176 (TestUtilsComparators.test_size_comparator)`

### Class `HistogramComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L146-L160`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L146-L160) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended FeatureComparator that computes similarity based on the cv2.HISTCMP_CORREL comparison between query and object values.

#### `HistogramComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L149-L160`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L149-L160) (12 LOC)

```python
def compute_similarity(self, *, query_value: ColorHistogram, obj_value: ColorHistogram) -> float
```

**Explanation:** Computes similarity between ColorHistogram objects based on the cv2.HISTCMP_CORREL metric.

**Parameters:**
- `query_value`: `ColorHistogram` — The histogram to use as a baseline for comparison.
- `obj_value`: `ColorHistogram` — The histogram to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (completely different) and 1.0 (identical).

**Implementation Details:**
- Key calls: `abs`, `cv2.compareHist`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:226 (TestUtilsComparators.test_histogram_comparator)`

### Class `SemanticColorComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L163-L178`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L163-L178) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended `FeatureComparator` that computes similarity based on string similarity and color ratio difference between query and object values.

#### `SemanticColorComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L166-L178`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L166-L178) (13 LOC)

```python
def compute_similarity(self, *, query_value: SemanticColor, obj_value: SemanticColor) -> float
```

**Explanation:** Computes similarity between SemanticColor objects based on the cv2.HISTCMP_CORREL metric.

**Parameters:**
- `query_value`: `SemanticColor` — The semantic color annotation to use as a baseline for comparison.
- `obj_value`: `SemanticColor` — The semantic color annotation to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (completely different colors or color ratio) and 1.0 (identical color and color ratio).

**Implementation Details:**
- Key calls: `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:259 (TestUtilsComparators.test_semantic_color_comparator)`

### Class `ClassificationComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L181-L202`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L181-L202) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended `FeatureComparator` that computes similarity based on type, classname and confidence.

#### `ClassificationComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L184-L202`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L184-L202) (19 LOC)

```python
def compute_similarity(self, *, query_value: Classification, obj_value: Classification) -> float
```

**Explanation:** Computes similarity between SemanticColor objects based on the cv2.HISTCMP_CORREL metric.

**Parameters:**
- `query_value`: `Classification` — The semantic color annotation to use as a baseline for comparison.
- `obj_value`: `Classification` — The semantic color annotation to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (completely different colors or color ratio) and 1.0 (identical color and color ratio).

**Implementation Details:**
- Key calls: `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:423 (TestUtilsComparators.test_classification_comparator)`

### Class `SIFTComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L205-L227`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L205-L227) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 0 test

Extended `FeatureComparator` that computes similarity based on SIFT features.

#### `SIFTComparator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L208-L215`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L208-L215) (8 LOC)

```python
def __init__(self, weight: float=1.0, distance_threshold: float=0.75) -> None
```

**Explanation:** Initializes `SIFTComparator` with a scoring `weight` (default `1.0`), a Lowe's ratio-test `distance_threshold` (default `0.75`), and an internal OpenCV brute-force descriptor matcher (`cv2.BFMatcher()`).

**Parameters:**
- `weight`: `float` = `1.0`
- `distance_threshold`: `float` = `0.75`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._matcher`, `self.distance_threshold`
- Key calls: `cv2.BFMatcher`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.comparators.FeatureComparator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.comparators.FeatureComparator.__init__`

#### `SIFTComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L217-L227`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L217-L227) (11 LOC)

```python
def compute_similarity(self, *, query_value: Any, obj_value: Any) -> float
```

**Explanation:** Compute similarity between SIFT annotations based on Lowe's ratio test and kNN matching ratio.

**Parameters:**
- `query_value`: `Any` — The translation to use as a baseline for comparison.
- `obj_value`: `Any` — The value to compare against query_value.

**Returns:** `float` — A similarity score between 0.0 (no similarity at all) and 1.0 (completely identical).

**Implementation Details:**
- Key calls: `len`, `max`, `self._matcher.knnMatch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 0)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`

### Class `AdditionalDataComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L230-L250`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L230-L250) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended `FeatureComparator` that computes similarity based on numerical difference or simple value comparison between query and object values.

#### `AdditionalDataComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L233-L250`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L233-L250) (18 LOC)

```python
def compute_similarity(self, *, query_value: Any, obj_value: Any) -> float
```

**Explanation:** Computes similarity between any value or object based on numerical difference or value equality.

If `query_value` and `obj_value` are numerical this FeatureComparator will normalize their numerical difference.
Otherwise a simple equality check is performed, 0.0 is returned if they are not equal, 1.0 if they are equal.

**Parameters:**
- `query_value`: `Any` — The object or value to use as a baseline for comparison.
- `obj_value`: `Any` — The object or value to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (no similarity) and 1.0 (identical values).

**Implementation Details:**
- Key calls: `isinstance`, `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:286 (TestUtilsComparators.test_additional_data_comparator)`

### Class `RoiComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L253-L263`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L253-L263) | **Bases:** `FeatureComparator` | **Class references:** 5 prod, 2 test

Extended `FeatureComparator` that computes similarity based on overlap percentage between query and object values.

#### `RoiComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L256-L263`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L256-L263) (8 LOC)

```python
def compute_similarity(self, *, query_value: Rect, obj_value: Rect) -> float
```

**Explanation:** Computes the similarity of two Region of Interests by calculating their IoU.

**Parameters:**
- `query_value`: `Rect` — The rectangle to use as a baseline for comparison.
- `obj_value`: `Rect` — The rectangle to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (no overlap) and 1.0 (100% overlap).

**Implementation Details:**
- Key calls: `_iou`, `query_value.get_corner_points`, `obj_value.get_corner_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 6, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:181 (PreviousFramePoses.take_match)`
- Test references: `test/robokudo_test/test_utils_comparators.py:321 (TestUtilsComparators.test_roi_comparator)`

### Class `MaskComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L266-L284`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L266-L284) | **Bases:** `FeatureComparator` | **Class references:** 1 prod, 2 test

Extended `FeatureComparator` that computes the IoU of two masks.

#### `MaskComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L269-L284`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L269-L284) (16 LOC)

```python
def compute_similarity(self, *, query_value: npt.NDArray, obj_value: npt.NDArray) -> float
```

**Explanation:** Computes the similarity of two masks by calculating their IoU.

**Parameters:**
- `query_value`: `npt.NDArray` — The mask to use as a baseline for comparison.
- `obj_value`: `npt.NDArray` — The mask to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (no overlap) and 1.0 (100% overlap).

**Implementation Details:**
- Key calls: `np.any`, `np.logical_or`, `np.sum`, `np.logical_and`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:361 (TestUtilsComparators.test_mask_comparator)`

### Class `ImageROIComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L287-L354`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L287-L354) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended `FeatureComparator` that computes the IoU of two images ROIs.

#### `ImageROIComparator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L290-L297`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L290-L297) (8 LOC)

```python
def __init__(self, weight: float=1.0) -> None
```

**Explanation:** Initializes `ImageROIComparator` with a scoring `weight` (default `1.0`) and composes two unit-weighted sub-comparators: `RoiComparator` for 2D bounding-box IoU and `MaskComparator` for binary instance-mask IoU.

**Parameters:**
- `weight`: `float` = `1.0`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.mask_comparator`, `self.roi_comparator`
- Key calls: `MaskComparator`, `RoiComparator`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.comparators.FeatureComparator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.comparators.FeatureComparator.__init__`

#### `ImageROIComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L299-L354`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L299-L354) (56 LOC)

```python
def compute_similarity(self, *, query_value: ImageROI, obj_value: ImageROI) -> float
```

**Explanation:** Computes a `[0.0, 1.0]` similarity score between `query_value` and `obj_value` `ImageROI` annotations by averaging bounding-box IoU (`roi_comparator`) and mask IoU (`mask_comparator`). If either mask has full-frame dimensions rather than its ROI's `(height, width)`, slices the mask using `roi.get_corner_points()`, zero-pads both cropped masks to their elementwise maximum `(height, width)` with `np.pad`, evaluates `mask_comparator.compute_similarity`, and returns `(roi_sim + mask_sim) / 2.0`.

**Contract (Docstring):** Computes the similarity of two ImageROI annotations by calculating the average IoU of both bounding boxes and masks.

**Parameters:**
- `query_value`: `ImageROI` — The ImageROI to use as a baseline for comparison.
- `obj_value`: `ImageROI` — The ImageROI to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (no overlap) and 1.0 (100% overlap).

**Implementation Details:**
- Key calls: `self.mask_comparator.compute_similarity`, `np.pad`, `max`, `obj_roi.get_corner_points`, `query_roi.get_corner_points`, `self.roi_comparator.compute_similarity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:378 (PoseComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:382 (PoseComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:505 (TestUtilsComparators.test_image_roi_comparator)`

### Class `PoseComparator`

**Source:** [`robokudo/src/robokudo/utils/comparators.py:L357-L386`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L357-L386) | **Bases:** `FeatureComparator` | **Class references:** 0 prod, 2 test

Extended `FeatureComparator` that computes the similarity of two poses.

#### `PoseComparator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L360-L369`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L360-L369) (10 LOC)

```python
def __init__(self, weight: float=1.0, max_distance: float=1.0) -> None
```

**Explanation:** Initializes `PoseComparator` with a composite similarity `weight` (default `1.0`) and delegates 6D pose comparison to two unit-weighted sub-comparators: `TranslationComparator(weight=1.0, max_distance=max_distance)` for Euclidean position similarity and `OrientationComparator(weight=1.0)` for angular orientation similarity.

**Parameters:**
- `weight`: `float` = `1.0`
- `max_distance`: `float` = `1.0`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.orientation_comparator`, `self.translation_comparator`
- Key calls: `OrientationComparator`, `TranslationComparator`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.utils.comparators.FeatureComparator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.utils.comparators.FeatureComparator.__init__`

#### `PoseComparator.compute_similarity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/comparators.py:L371-L386`](../../../../../../robokudo/src/robokudo/utils/comparators.py#L371-L386) (16 LOC)

```python
def compute_similarity(self, *, query_value: Pose, obj_value: Pose) -> float
```

**Explanation:** Computes the similarity of two poses by comparing translation and orientation values.

**Parameters:**
- `query_value`: `Pose` — The Pose to use as a baseline for comparison.
- `obj_value`: `Pose` — The Pose to compare against `query_value`.

**Returns:** `float` — A similarity score between 0.0 (no similarity at all) and 1.0 (completely identical).

**Implementation Details:**
- Key calls: `self.orientation_comparator.compute_similarity`, `self.translation_comparator.compute_similarity`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Overrides: `robokudo.utils.comparators.FeatureComparator.compute_similarity`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/utils/comparators.py:311 (ImageROIComparator.compute_similarity)`, `robokudo/src/robokudo/utils/comparators.py:351 (ImageROIComparator.compute_similarity)`
- Test references: `test/robokudo_test/test_utils_comparators.py:575 (TestUtilsComparators.test_pose_comparator)`
