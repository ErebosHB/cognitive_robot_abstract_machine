[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.cv_helper`

- **Source:** [`robokudo/src/robokudo/utils/cv_helper.py`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py) (356 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 13 top-level functions, 13 total functions/methods (8 active, 5 test-only, 0 unreferenced)

## Overview

Provides OpenCV image and ROI manipulation helpers used throughout RoboKudo annotators: safe cropping (`crop_image`, `crop_image_roi`), color-to-depth image scaling (`get_scaled_color_image_for_depth_image`), RGB/BGR-to-HSV conversion, bounding-rect clamping/validation (`rect_outside_image`, `sanity_checks_bounding_rects`), center-preserving ROI/mask expansion (`adjust_roi`, `adjust_image_roi`, `adjust_mask`), and 3D-to-color pixel projection.

> **Module docstring:** OpenCV helper utilities for Robokudo.

This module provides helper functions for working with OpenCV images and operations.
It supports:

* Image cropping and ROI handling
* ROS-OpenCV image conversion
* Color space conversions
* Bounding box operations
* Image scaling and resizing
* Drawing utilities

## Contents

- **Top-Level Functions:** [`crop_image`](#crop_image), [`crop_image_roi`](#crop_image_roi), [`get_scaled_color_image_for_depth_image`](#get_scaled_color_image_for_depth_image), [`get_hsv_for_rgb_color`](#get_hsv_for_rgb_color), [`get_hsv_for_bgr_color`](#get_hsv_for_bgr_color), [`draw_rectangle_around_center`](#draw_rectangle_around_center), [`clamp_bounding_rect`](#clamp_bounding_rect), [`rect_outside_image`](#rect_outside_image), [`sanity_checks_bounding_rects`](#sanity_checks_bounding_rects), [`adjust_roi`](#adjust_roi), [`adjust_image_roi`](#adjust_image_roi), [`adjust_mask`](#adjust_mask), [`project_to_color_pixels`](#project_to_color_pixels)

## Top-Level Functions

### `crop_image`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L34-L52`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L34-L52) (19 LOC)

```python
def crop_image(image: npt.NDArray, xy: tuple, wh: tuple) -> npt.NDArray
```

**Explanation:** Crop region from image using coordinates and dimensions.

Based on https://stackoverflow.com/a/67799880

**Parameters:**
- `image`: `npt.NDArray` — Input image
- `xy`: `tuple` — Top-left corner coordinates (x,y)
- `wh`: `tuple` — Width and height of crop region (w,h)

**Returns:** `npt.NDArray` — Cropped image region

**Implementation Details:**
- Key calls: `min`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_color.py:537 (ClusterColorAnnotator.draw_visualization)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:488 (YoloAnnotator._create_hypothesis)`, `robokudo/src/robokudo/utils/cv_helper.py:63 (crop_image_roi)`
- Test references: `test/robokudo_test/test_utils_cv_helper.py:86 (TestUtilsCVHelper.test_crop_image)`

### `crop_image_roi`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L55-L65`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L55-L65) (11 LOC)

```python
def crop_image_roi(image: npt.NDArray, roi: ImageROI) -> npt.NDArray
```

**Explanation:** Crop region from image using ROI object.

**Parameters:**
- `image`: `npt.NDArray` — Input image
- `roi`: `ImageROI` — Region of interest

**Returns:** `npt.NDArray` — Cropped image region

**Implementation Details:**
- Key calls: `crop_image`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:177 (test_precision_mask_preserves_color_coordinates)`, `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:318 (test_visualize_objects_draws_roi_mask_without_mutating_source)`, `test/robokudo_test/test_utils_cv_helper.py:121 (TestUtilsCVHelper.test_crop_image_roi)`

### `get_scaled_color_image_for_depth_image`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L68-L101`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L68-L101) (34 LOC)

```python
def get_scaled_color_image_for_depth_image(cas: CAS, color_image: npt.NDArray) -> npt.NDArray
```

**Explanation:** Aligns `color_image` resolution to the depth image resolution using `cas.color_to_depth_ratio` before constructing Open3D `RGBDImage` clouds. Raises `ColorToDepthRatioMissing` if `cas.color_to_depth_ratio` is `None`, returns `color_image` unchanged when `is_identity` is `True`, and otherwise scales via `cv2.resize(..., fx=horizontal, fy=vertical, interpolation=cv2.INTER_NEAREST)`.

**Contract (Docstring):** Scale color image to match depth image resolution.

If the color-to-depth ratio is not 1,1, we will usually scale the color image to the
same size the depth image has. This method will get check if a conversion is
required and will return the correct size. This is usually called before
open3d.geometry.RGBDImage.create_from_color_and_depth is called, so that depth and
color image match.

**Parameters:**
- `cas`: `CAS` — The CAS holding the color-to-depth ratio.
- `color_image`: `npt.NDArray` — The color image to be adjusted

**Returns:** `npt.NDArray` — A resized copy of the color image if a resize necessary. Otherwise, the unchanged color_image is returned.

**Implementation Details:**
- Key calls: `cv2.resize`, `ColorToDepthRatioMissing`
- Raises: `ColorToDepthRatioMissing` (If color-to-depth ratio not set in CAS)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:902 (FoundationPoseAnnotator.color_and_depth_frame)`, `robokudo/src/robokudo/annotators/human_and_pose.py:368 (HumanAndPoseAnnotator._depth_frame)`, `robokudo/src/robokudo/annotators/image_cluster_extractor.py:314 (ImageClusterExtractor._prepare_images)`, `robokudo/src/robokudo/annotators/image_preprocessor.py:148 (ImagePreprocessorAnnotator.update)`, `robokudo/src/robokudo/annotators/static_object_detector.py:421 (StaticObjectDetectorAnnotator.update)`, `robokudo/src/robokudo/annotators/tsdf_annotator.py:206 (TSDFAnnotator.compute)` (+3 more)
- Test references: `test/robokudo_test/test_cas_color2depth_ratio.py:63 (test_image_scaling_missing_ratio_raises)`, `test/robokudo_test/test_exceptions.py:188 (TestRoboKudoExceptions.test_get_scaled_color_image_raises_color_to_depth_ratio_missing)`, `test/robokudo_test/test_utils_cv_helper.py:154 (TestUtilsCVHelper.test_get_scaled_color_image_for_depth_image)`, `test/robokudo_test/test_utils_cv_helper.py:167 (TestUtilsCVHelper.test_get_scaled_color_image_for_depth_image_no_depth_ratio)`

### `get_hsv_for_rgb_color`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L104-L111`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L104-L111) (8 LOC)

```python
def get_hsv_for_rgb_color(rgb: tuple[int, int, int]) -> npt.NDArray
```

**Explanation:** Convert RGB color to HSV color space.

**Parameters:**
- `rgb`: `tuple[int, int, int]` — RGB color values (r,g,b)

**Returns:** `npt.NDArray` — HSV color values

**Implementation Details:**
- Key calls: `cv2.cvtColor`, `np.uint8`, `list`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_cv_helper.py:188 (TestUtilsCVHelper.test_get_hsv_for_rgb_color)`

### `get_hsv_for_bgr_color`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L114-L121`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L114-L121) (8 LOC)

```python
def get_hsv_for_bgr_color(bgr: tuple[int, int, int]) -> npt.NDArray
```

**Explanation:** Convert BGR color to HSV color space.

**Parameters:**
- `bgr`: `tuple[int, int, int]` — BGR color values (b,g,r)

**Returns:** `npt.NDArray` — HSV color values

**Implementation Details:**
- Key calls: `cv2.cvtColor`, `np.uint8`, `list`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_cv_helper.py:209 (TestUtilsCVHelper.test_get_hsv_for_bgr_color)`

### `draw_rectangle_around_center`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L124-L146`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L124-L146) (23 LOC)

```python
def draw_rectangle_around_center(binary_image: npt.NDArray, x: int, y: int, width: int, height: int, value: int=255) -> npt.NDArray
```

**Explanation:** Draw filled rectangle centered at given point.

**Parameters:**
- `binary_image`: `npt.NDArray` — Binary image to draw on
- `x`: `int` — Center x coordinate
- `y`: `int` — Center y coordinate
- `width`: `int` — Rectangle width
- `height`: `int` — Rectangle height
- `value`: `int` = `255` — Fill value for rectangle

**Returns:** `npt.NDArray` — Image with drawn rectangle

**Implementation Details:**
- Key calls: `cv2.rectangle`, `int`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_cv_helper.py:264 (TestUtilsCVHelper.test_draw_rectangle_around_center)`

### `clamp_bounding_rect`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L149-L169`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L149-L169) (21 LOC)

```python
def clamp_bounding_rect(bounding_rect: cv2t.Rect, image_width: int, image_height: int) -> cv2t.Rect
```

**Explanation:** Clamp bounding rectangle to image boundaries.

**Parameters:**
- `bounding_rect`: `cv2t.Rect` — Input bounding rectangle (x,y,w,h)
- `image_width`: `int` — Image width
- `image_height`: `int` — Image height

**Returns:** `cv2t.Rect` — Clamped bounding rectangle

**Implementation Details:**
- Key calls: `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:289 (StaticObjectDetectorAnnotator.detect_from_body)`
- Test references: `test/robokudo_test/test_utils_cv_helper.py:298 (TestUtilsCVHelper.test_clamp_bounding_rect)`

### `rect_outside_image`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L172-L208`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L172-L208) (37 LOC)

```python
def rect_outside_image(bounding_rect: cv2t.Rect, image_width: int, image_height: int) -> bool
```

**Explanation:** Determines whether a 2D bounding rectangle `(x, y, w, h)` lies entirely outside an image of dimensions `(image_width, image_height)`. Uses a separating-axis test on the four image borders (`rect_right <= 0`, `rect_left >= image_width`, `rect_bottom <= 0`, or `rect_top >= image_height`), treating zero-area border-touching rectangles as outside.

**Contract (Docstring):** Check whether a bounding rectangle is completely outside an image.

A bounding rectangle is considered outside if it has no overlapping area with the
image. Rectangles that only touch the image border (zero-area intersection) are
treated as outside.

**Parameters:**
- `bounding_rect`: `cv2t.Rect` — Bounding rectangle to check (x, y, w, h)
- `image_width`: `int` — Image width
- `image_height`: `int` — Image height

**Returns:** `bool` — True if the bounding rectangle lies completely outside the image, False otherwise

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:283 (StaticObjectDetectorAnnotator.detect_from_body)`

### `sanity_checks_bounding_rects`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L211-L233`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L211-L233) (23 LOC)

```python
def sanity_checks_bounding_rects(bounding_rect: cv2t.Rect, image_width: int, image_height: int) -> bool
```

**Explanation:** Check if bounding rectangle is valid for image dimensions.

Check basic rules of a boundingRect to reject bad ones. Might happen if projections
are done on objects that are out-of-view etc.

**Parameters:**
- `bounding_rect`: `cv2t.Rect` — Bounding rectangle to check (x,y,w,h)
- `image_width`: `int` — Image width
- `image_height`: `int` — Image height

**Returns:** `bool` — True if rules have been passed, False otherwise

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_cv_helper.py:335 (TestUtilsCVHelper.test_sanity_checks_bounding_rects)`

### `adjust_roi`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L236-L281`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L236-L281) (46 LOC)

```python
def adjust_roi(image: npt.NDArray, roi: tuple[int, int, int, int], offset: int) -> tuple[int, int, int, int]
```

**Explanation:** Grows or shrinks an `(x, y, width, height)` bounding box symmetrically around its center by `offset` pixels on every side while clamping the result to remain within `image`'s `(height, width)` bounds. Enforces minimum dimensions of 1x1 (`max(1, dim + 2 * offset)`), shifts overflowing top-left coordinates back inside image bounds, and trims excess width/height if the expanded ROI exceeds the full image span.

**Contract (Docstring):** Adjusts the ROI by a given offset while respecting image boundaries, keeping the
same center point.

**Parameters:**
- `image`: `npt.NDArray` — The image (OpenCV format).
- `roi`: `tuple[int, int, int, int]` — A tuple (x, y, width, height) representing the bounding box.
- `offset`: `int` — The amount by which to grow or shrink the ROI (can be negative).

**Returns:** `tuple[int, int, int, int]` — A tuple (new_x, new_y, new_width, new_height) representing the adjusted ROI.

**Implementation Details:**
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/cv_helper.py:304 (adjust_image_roi)`
- Test references: `test/robokudo_test/test_utils_cv_helper.py:354 (TestUtilsCVHelper.test_adjust_roi_within_boundaries)`, `test/robokudo_test/test_utils_cv_helper.py:390 (TestUtilsCVHelper.test_adjust_roi_boundary_conditions)`

### `adjust_image_roi`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L284-L310`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L284-L310) (27 LOC)

```python
def adjust_image_roi(image: npt.NDArray, image_roi: ImageROI, offset: int) -> None
```

**Explanation:** Mutates an `ImageROI` annotation in place by expanding or shrinking its inner `roi` rectangle by `offset` pixels around its center while respecting `image` boundaries. Extracts `(pos.x, pos.y, width, height)`, delegates boundary-clamped computation to `adjust_roi`, and writes the adjusted coordinates and dimensions back onto `image_roi.roi`.

**Contract (Docstring):** Adjusts the ImageROI's ROI by a given offset while respecting image boundaries,
keeping the same center point. This method uses the adjust_roi function.

**Parameters:**
- `image`: `npt.NDArray` — The image this ROI is relative to. Necessary to respect the boundaries properly.
- `image_roi`: `ImageROI` — An object of type ImageROI.
- `offset`: `int` — The amount by which to grow or shrink the ROI (can be negative).

**Returns:** `None` — None. The ImageROI's ROI is adjusted in place.

**Implementation Details:**
- Key calls: `adjust_roi`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/roi_adjuster.py:77 (ROIAdjusterAnnotator.update)`
- Test references: `test/robokudo_test/test_utils_cv_helper.py:433 (TestUtilsCVHelper.test_adjust_image_roi_within_boundaries)`, `test/robokudo_test/test_utils_cv_helper.py:475 (TestUtilsCVHelper.test_adjust_image_roi_boundary_conditions)`

### `adjust_mask`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L313-L339`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L313-L339) (27 LOC)

```python
def adjust_mask(mask: npt.NDArray, offset: int, fill_value: int=0) -> npt.NDArray
```

**Explanation:** Expands or shrinks a 2D ROI-sized binary `mask` by `offset` pixels along all four edges to stay aligned with an adjusted ROI. For positive `offset`, allocates a larger array filled with `fill_value` and copies `mask` into the centered slice `[offset:offset+height, offset:offset+width]`; for negative `offset`, crops symmetrically to at least `1x1`; for zero `offset`, returns `mask` unchanged.

**Contract (Docstring):** Adjusts the mask by a given offset.

When expanding, the new areas are filled with the specified fill value.

**Parameters:**
- `mask`: `npt.NDArray` — The mask corresponding to the ROI (same dimensions as the ROI).
- `offset`: `int` — The amount by which to grow or shrink the mask (can be negative).
- `fill_value`: `int` = `0` — The value to fill new areas when expanding the mask.

**Returns:** `npt.NDArray` — The adjusted mask.

**Implementation Details:**
- Key calls: `np.full`, `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/annotators/roi_adjuster.py:82 (ROIAdjusterAnnotator.update)`
- Test references: `test/robokudo_test/test_utils_cv_helper.py:514 (TestUtilsCVHelper.test_adjust_mask)`, `test/robokudo_test/test_utils_cv_helper.py:520 (TestUtilsCVHelper.test_adjust_mask_shrink_empty_mask)`, `test/robokudo_test/test_utils_cv_helper.py:526 (TestUtilsCVHelper.test_adjust_mask_unchanged_random_mask)`, `test/robokudo_test/test_utils_cv_helper.py:534 (TestUtilsCVHelper.test_adjust_mask_expand_random_mask)`, `test/robokudo_test/test_utils_cv_helper.py:549 (TestUtilsCVHelper.test_adjust_mask_shrink_random_mask)`

### `project_to_color_pixels`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_helper.py:L342-L356`](../../../../../../robokudo/src/robokudo/utils/cv_helper.py#L342-L356) (15 LOC)

```python
def project_to_color_pixels(points: npt.NDArray[np.float64], camera_model: PinholeCameraModel, color_to_depth_ratio: ColorToDepthRatio) -> npt.NDArray[np.int_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `points`: `npt.NDArray[np.float64]` — Points in front of the camera in the camera frame, one point per row.
- `camera_model`: `PinholeCameraModel` — Calibration of the camera at depth image resolution.
- `color_to_depth_ratio`: `ColorToDepthRatio` — Scale from color to depth image resolution.

**Returns:** `npt.NDArray[np.int_]` — The (x, y) color image pixel of each point, one pixel per row.

**Implementation Details:**
- Key calls: `color_to_depth_ratio.color_pixels`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:408 (PoseVisualization.draw_bounding_box)`, `robokudo/src/robokudo/annotators/foundation_pose.py:465 (PoseVisualization.draw_line)`
- Test references: `test/robokudo_test/test_utils_cv_helper.py:590 (test_points_are_projected_to_color_pixels)`
