[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.non_maxima_suppression`

- **Source:** [`robokudo/src/robokudo/utils/non_maxima_suppression.py`](../../../../../../robokudo/src/robokudo/utils/non_maxima_suppression.py) (154 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 3 top-level functions, 3 total functions/methods (1 active, 2 test-only, 0 unreferenced)

## Overview

Implements pixel-inclusive 2D bounding-box IoU (`_iou`) alongside class-agnostic (`non_max_suppression_`) and per-class (`class_based_nms`) greedy non-maximum suppression filters for object-detection predictions.

> **Module docstring:** Non-Maxima-Suppression (NMS) implementation for object detection.

This module provides NMS implementations for filtering overlapping bounding boxes.

:module: non_maxima_suppression :synopsis: Non-Maxima-Suppression for object detection
:moduleauthor: Lennart Heinbokel

:Created:     2023-02-02

## Contents

- **Top-Level Functions:** [`_iou`](#_iou), [`non_max_suppression_`](#non_max_suppression_), [`class_based_nms`](#class_based_nms)

## Top-Level Functions

### `_iou`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/non_maxima_suppression.py:L15-L47`](../../../../../../robokudo/src/robokudo/utils/non_maxima_suppression.py#L15-L47) (33 LOC)

```python
def _iou(box1: tuple[int, int, int, int], box2: tuple[int, int, int, int]) -> float
```

**Explanation:** Calculates the discrete pixel-inclusive Intersection over Union (`[0, 1]`) between two 2D bounding boxes given in `(x1, y1, x2, y2)` corner format. Computes overlapping box extents `(xA, yA, xB, yB)`, adds `+ 1` pixel width/height to both intersection and individual box areas (`max(0, xB - xA + 1) * max(0, yB - yA + 1)`), and divides intersection area by union area.

**Contract (Docstring):** Calculate the intersection over union (IoU) of two bounding boxes.

:Example:

.. code-block:: python

    box1 = (10, 10, 20, 20)
    box2 = (15, 15, 25, 25)
    iou = _iou(box1, box2)  # Returns overlap ratio

**Parameters:**
- `box1`: `tuple[int, int, int, int]` — First bounding box coordinates (x1, y1, x2, y2) where: * x1, y1: coordinates of the top-left corner * x2, y2: coordinates of the bottom-right corner
- `box2`: `tuple[int, int, int, int]` — Second bounding box coordinates in the same format as box1

**Returns:** `float` — The intersection over union value [0,1]

**Implementation Details:**
- Key calls: `float`, `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/comparators.py:263 (RoiComparator.compute_similarity)`, `robokudo/src/robokudo/utils/non_maxima_suppression.py:87 (non_max_suppression_)`, `robokudo/src/robokudo/utils/non_maxima_suppression.py:151 (class_based_nms)`

### `non_max_suppression_`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/non_maxima_suppression.py:L50-L92`](../../../../../../robokudo/src/robokudo/utils/non_maxima_suppression.py#L50-L92) (43 LOC)

```python
def non_max_suppression_(predictions: list[tuple[tuple[int, int, int, int], float, str]], confidence_treshold: float=0.5, iou_threshold: float=0.4) -> list[tuple[tuple[int, int, int, int], float, str]]
```

**Explanation:** Applies class-agnostic greedy non-maximum suppression to a list of `(box_xyxy, confidence, label)` detection tuples. Filters out predictions at or below `confidence_treshold`, sorts remaining detections by descending confidence, and retains each detection whose pixel-inclusive `_iou` with every already-accepted box does not exceed `iou_threshold` (currently `TEST_ONLY`).

**Contract (Docstring):** Perform non-maxima suppression (NMS) on object detection results.

:Example:

.. code-block:: python

    predictions = [
        ((10, 10, 20, 20), 0.9, "person"),
        ((15, 15, 25, 25), 0.8, "person")
    ]
    filtered = non_max_suppression_(predictions)

**Parameters:**
- `predictions`: `list[tuple[tuple[int, int, int, int], float, str]]` — List of tuples, where each tuple contains: * bounding box coordinates (x1, y1, x2, y2) * confidence score * class label
- `confidence_treshold`: `float` = `0.5` — Minimum confidence score for a box to be considered
- `iou_threshold`: `float` = `0.4` — IoU threshold above which boxes are considered to overlap

**Returns:** `list[tuple[tuple[int, int, int, int], float, str]]` — Filtered list of predictions after applying NMS

**Implementation Details:**
- Key calls: `_iou`, `output.append`, `sorted`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/robokudo_test/test_utils_non_maxima_suppression.py:12 (TestUtilsNonMaximaSuppression.test_non_max_suppression)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:22 (TestUtilsNonMaximaSuppression.test_non_max_suppression_empty_predictions)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:30 (TestUtilsNonMaximaSuppression.test_non_max_suppression_class_suppression)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:45 (TestUtilsNonMaximaSuppression.test_non_max_suppression_confidence_threshold)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:64 (TestUtilsNonMaximaSuppression.test_non_max_suppression_iou_threshold)`

### `class_based_nms`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/non_maxima_suppression.py:L95-L154`](../../../../../../robokudo/src/robokudo/utils/non_maxima_suppression.py#L95-L154) (60 LOC)

```python
def class_based_nms(predictions: list[tuple[tuple[int, int, int, int], float, str]], confidence_threshold: float=0.5, iou_threshold: float=0.4) -> list[tuple[tuple[int, int, int, int], float, str]]
```

**Explanation:** Applies greedy non-maximum suppression independently per class label over `(box_xyxy, confidence, label)` predictions so overlapping detections of different classes do not suppress each other. Discards entries with confidence at or below `confidence_threshold`, partitions detections by `prediction[2]`, iteratively picks the highest-confidence remaining box for each class, and removes any same-class box whose `_iou` exceeds `iou_threshold` (currently `TEST_ONLY`).

**Contract (Docstring):** Perform class-based non-maximum suppression (NMS) on object detection results.

:Example:

.. code-block:: python

    predictions = [
        ((10, 10, 20, 20), 0.9, "person"),
        ((15, 15, 25, 25), 0.8, "car")
    ]
    filtered = class_based_nms(predictions)

> **Note:**
    This function performs NMS independently for each class, which prevents
    boxes of different classes from suppressing each other.

**Parameters:**
- `predictions`: `list[tuple[tuple[int, int, int, int], float, str]]` — List of tuples, where each tuple contains: * bounding box coordinates (x1, y1, x2, y2) * confidence score * class label
- `confidence_threshold`: `float` = `0.5` — Minimum confidence score for a box to be considered
- `iou_threshold`: `float` = `0.4` — IoU threshold above which boxes are considered to overlap

**Returns:** `list[tuple[tuple[int, int, int, int], float, str]]` — Filtered list of predictions after applying class-based NMS

**Implementation Details:**
- Key calls: `sorted`, `output.append`, `_iou`, `class_predictions.remove`, `set`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/robokudo_test/test_utils_non_maxima_suppression.py:72 (TestUtilsNonMaximaSuppression.test_class_based_nms)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:82 (TestUtilsNonMaximaSuppression.test_class_based_nms_empty_predictions)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:91 (TestUtilsNonMaximaSuppression.test_class_based_nms_class_suppression)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:107 (TestUtilsNonMaximaSuppression.test_class_based_nms_confidence_threshold)`, `test/robokudo_test/test_utils_non_maxima_suppression.py:126 (TestUtilsNonMaximaSuppression.test_class_based_nms_iou_threshold)`
