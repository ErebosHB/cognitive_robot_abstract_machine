[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.image_cluster_extractor`

- **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py) (510 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 7 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ImageClusterExtractor`, an HSV color-thresholding segmentation annotator that segments colored objects (with full hue-seam wraparound support and query-driven color bound switching), extracts top-N outer contours above a minimum pixel area, erodes contour masks, projects masked RGB-D pixels into Open3D point clouds with optional statistical outlier removal, and publishes `ObjectHypothesis` annotations.

> **Module docstring:** Extract object clusters using hue, saturation, and value bounds and depth images.

## Contents

- **Classes:** [`ColorName`](#class-colorname) (0 methods), [`ColorRangeBound`](#class-colorrangebound) (0 methods), [`ImageClusters`](#class-imageclusters) (0 methods), [`ImageClusterExtractor`](#class-imageclusterextractor) (10 methods), [`ImageClusterExtractor.ViewMode`](#class-imageclusterextractorviewmode) (0 methods), [`ImageClusterExtractor.Descriptor`](#class-imageclusterextractordescriptor) (0 methods), [`ImageClusterExtractor.Descriptor.Parameters`](#class-imageclusterextractordescriptorparameters) (1 methods)

## Classes

### Class `ColorName`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L35-L48`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L35-L48) | **Bases:** `StrEnum` | **Class references:** 6 prod, 6 test

Names identifying configured color segmentation ranges.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ColorRangeBound`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L51-L58`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L51-L58) | **Bases:** `StrEnum` | **Class references:** 10 prod, 12 test

Identify the lower and upper channel bounds of a color range.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImageClusters`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L63-L73`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L63-L73) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Object hypotheses and visualization data extracted from an image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_hypotheses` | `list[ObjectHypothesis]` | `field(default_factory=list)` | Objects whose point clouds meet the minimum size. |
| `point_clouds` | `list[open3d.geometry.PointCloud]` | `field(default_factory=list)` | Point clouds for all selected contours. |
| `depth_mask` | `npt.NDArray \| None` | `None` | Color visualization of the last selected contour's depth mask. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImageClusterExtractor`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L79-L510`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L79-L510) | **Bases:** `BaseAnnotator` | **Class references:** 3 prod, 18 test

Extract object clusters from images using color segmentation.

This annotator performs the following steps:

* Converts RGB image to hue, saturation, and value color space
* Applies hue, saturation, and value thresholding based on configured parameters
* Detects and filters contours based on size
* Generates point clouds from depth data for each contour
* Creates ObjectHypothesis annotations with ROIs and masks
* Provides visualization of detected clusters

The hue, saturation, and value thresholds can be adjusted dynamically based on color queries.

#### `ImageClusterExtractor.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L179-L197`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L179-L197) (19 LOC)

```python
def __init__(self, name: str='ImageClusterExtractor', descriptor: ImageClusterExtractor.Descriptor | None=None) -> None
```

**Explanation:** Create the extractor without input images, showing masked objects.

**Parameters:**
- `name`: `str` = `'ImageClusterExtractor'` — Name of the annotator instance
- `descriptor`: `ImageClusterExtractor.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.camera_intrinsics`, `self.color`, `self.depth`, `self.display_mode`, `self.query`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `ImageClusterExtractor.adjust_color_bounds_to_query`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L199-L220`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L199-L220) (22 LOC)

```python
def adjust_color_bounds_to_query(self) -> None
```

**Explanation:** Select color bounds matching the first color in the current query.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.query`
- Key calls: `len`, `self.get_cas().get`, `self.get_cas`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:274 (ImageClusterExtractor.update)`

#### `ImageClusterExtractor._threshold_color_image`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L222-L261`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L222-L261) (40 LOC)

```python
def _threshold_color_image(self, *, minimum_hue_saturation_value: Color, maximum_hue_saturation_value: Color) -> npt.NDArray
```

**Explanation:** Thresholds `self.hue_saturation_value_image` between normalized `minimum_hue_saturation_value` and `maximum_hue_saturation_value` converted to OpenCV `HSV_FULL` tuples. When `min.hue <= max.hue`, performs a single `cv2.inRange`; when `min.hue > max.hue` (wraparound across the red seam), combines `[0..max.hue]` and `[min.hue..255]` masks with `cv2.bitwise_or`.

**Contract (Docstring):** Select pixels within normalized hue, saturation, and value bounds, including hue wraparound.

**Parameters:**
- `minimum_hue_saturation_value`: `Color` — Lower channel bounds.
- `maximum_hue_saturation_value`: `Color` — Upper channel bounds; a lower hue selects a wrapped range.

**Returns:** `npt.NDArray` — Binary mask with inclusive channel bounds.

**Implementation Details:**
- Key calls: `cv2.bitwise_or`, `cv2.inRange`, `maximum_hue_saturation_value.to_opencv_hue_saturation_value_full`, `minimum_hue_saturation_value.to_opencv_hue_saturation_value_full`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:275 (ImageClusterExtractor.update)`
- Test references: `test/robokudo_test/test_image_cluster_extractor.py:31 (test_threshold_accepts_normalized_hue_saturation_value)`, `test/robokudo_test/test_image_cluster_extractor.py:103 (TestHueThresholds.test_contiguous_range_does_not_wrap)`, `test/robokudo_test/test_image_cluster_extractor.py:121 (TestHueThresholds.test_wrapped_range_matches_both_sides_of_the_hue_seam)`, `test/robokudo_test/test_image_cluster_extractor.py:144 (TestHueThresholds.test_wrapped_range_still_respects_saturation_and_value_bounds)`

#### `ImageClusterExtractor.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L264-L302`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L264-L302) (39 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Executes one full color-cluster extraction tick: scales and fetches RGB-D inputs via `_prepare_images`, converts to `HSV_FULL`, adapts color thresholds to any active CAS query (`adjust_color_bounds_to_query`), thresholds the image (`_threshold_color_image`), extracts top outer contours (`_select_contours`), projects contours into 3D point clouds and CAS `ObjectHypothesis` entries (`_extract_clusters`), draws hypothesis overlays onto either the color-masked image or eroded depth mask (`_draw_hypotheses`), and publishes image and cloud outputs.

**Contract (Docstring):** Detect object clusters and publish their annotations and visualization.

**Returns:** `Status` — Status of the behavior after update

**Implementation Details:**
- Mutates state: `self.feedback_message`, `self.hue_saturation_value_image`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `self._draw_hypotheses`, `cv2.bitwise_and`, `self._extract_clusters`, `self._select_contours`, `self._threshold_color_image`, `self.adjust_color_bounds_to_query` (+2 more)
- Raises: `ImageContourMissing` (If the color threshold produces no contours.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

#### `ImageClusterExtractor._prepare_images`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L305-L326`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L305-L326) (22 LOC)

```python
def _prepare_images(self) -> npt.NDArray
```

**Explanation:** Load color and depth images and align the projection intrinsics.

**Returns:** `npt.NDArray` — BGR color image resized to the depth image resolution.

**Implementation Details:**
- Mutates state: `self.camera_intrinsics`, `self.color`, `self.depth`
- Key calls: `Open3DCameraModelAdapter.to_intrinsic`, `cas.require_camera_observation().effective_camera_model.scaled`, `cas.require_camera_observation`, `get_scaled_color_image_for_depth_image`, `self.get_cas`, `self.get_cas().get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:270 (ImageClusterExtractor.update)`

#### `ImageClusterExtractor._select_contours`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L328-L361`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L328-L361) (34 LOC)

```python
def _select_contours(self, *, color_mask: npt.NDArray) -> list[npt.NDArray]
```

**Explanation:** Extracts contours from `color_mask` using `cv2.findContours(RETR_TREE, CHAIN_APPROX_SIMPLE)`, raising `ImageContourMissing` if none are found. Filters to top-level outer contours (`hierarchy[0][i][3] == -1`) whose pixel area exceeds `contour_min_size`, and returns the largest `num_of_objects` contours.

**Contract (Docstring):** Select the largest outer contours that exceed the configured minimum area.

**Parameters:**
- `color_mask`: `npt.NDArray` — Binary image marking pixels within the selected color range.

**Returns:** `list[npt.NDArray]` — Outer contours passing the configured area and count limits.

**Implementation Details:**
- Key calls: `enumerate`, `sorted`, `np.asarray`, `cv2.contourArea`, `len`, `ImageContourMissing`, `cv2.findContours`
- Raises: `ImageContourMissing` (If the mask contains no contours.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:279 (ImageClusterExtractor.update)`
- Test references: `test/robokudo_test/test_image_cluster_extraction.py:39 (test_contour_selection_rejects_an_empty_mask)`, `test/robokudo_test/test_image_cluster_extraction.py:57 (test_contour_selection_keeps_the_largest_outer_contour)`

#### `ImageClusterExtractor._create_point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L364-L399`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L364-L399) (36 LOC)

```python
def _create_point_cloud(self, *, resized_color: npt.NDArray, contour_mask: npt.NDArray, maximum_depth: float=9.0) -> open3d.geometry.PointCloud
```

**Explanation:** Converts `resized_color` from BGR to RGB, zeroes out `self.depth` outside pixels where `contour_mask == 255`, creates an Open3D `RGBDImage` truncated at `maximum_depth`, and back-projects it into a camera-frame `PointCloud` using `self.camera_intrinsics`. Applies `remove_statistical_outlier` when `descriptor.parameters.outlier_removal` is enabled.

**Contract (Docstring):** Project the masked depth image and apply configured outlier removal.

**Parameters:**
- `resized_color`: `npt.NDArray` — BGR color image aligned with the depth image.
- `contour_mask`: `npt.NDArray` — Mask selecting contour pixels with a value of 255.
- `maximum_depth`: `float` = `9.0` — Depth truncation distance in meters.

**Returns:** `open3d.geometry.PointCloud` — Colored point cloud in the camera frame, filtered if configured.

**Implementation Details:**
- Key calls: `cloud.remove_statistical_outlier`, `open3d.geometry.PointCloud.create_from_rgbd_image`, `open3d.geometry.RGBDImage.create_from_color_and_depth`, `open3d.geometry.Image`, `np.where`, `cv2.cvtColor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:435 (ImageClusterExtractor._extract_clusters)`
- Test references: `test/robokudo_test/test_image_cluster_extraction.py:76 (test_point_cloud_excludes_masked_depth_pixels)`

#### `ImageClusterExtractor._extract_clusters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L401-L457`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L401-L457) (57 LOC)

```python
def _extract_clusters(self, *, resized_color: npt.NDArray, contours: list[npt.NDArray], erosion_kernel_size: int=5) -> ImageClusters
```

**Explanation:** For each selected contour, fills a binary mask, erodes it with a square `erosion_kernel_size` kernel for `erosion_iterations` to strip noisy boundary depth pixels, and projects the masked region into a 3D point cloud via `_create_point_cloud`. Discards clouds with fewer than `min_points_threshold` points and wraps accepted clusters into `ObjectHypothesis` objects with 2D bounding rectangles appended directly to `CAS.annotations`.

**Contract (Docstring):** Create contour point clouds and annotate those meeting the minimum size.

**Parameters:**
- `resized_color`: `npt.NDArray` — BGR color image aligned with the depth image.
- `contours`: `list[npt.NDArray]` — Object contours in depth image pixel coordinates.
- `erosion_kernel_size`: `int` = `5` — Width and height of the erosion kernel in pixels.

**Returns:** `ImageClusters` — Contour point clouds, accepted object hypotheses, and depth visualization.

**Implementation Details:**
- Key calls: `enumerate`, `np.zeros_like`, `cv2.drawContours`, `np.ones`, `cv2.erode`, `cv2.cvtColor`, `self._create_point_cloud`, `clusters.point_clouds.append`, `len`, `ObjectHypothesis` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:280 (ImageClusterExtractor.update)`
- Test references: `test/robokudo_test/test_image_cluster_extraction.py:104 (test_cluster_annotation_requires_minimum_points)`, `test/robokudo_test/test_image_cluster_extraction.py:133 (test_renamed_extractor_hypotheses_name_its_class)`

#### `ImageClusterExtractor._draw_hypotheses`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L460-L499`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L460-L499) (40 LOC)

```python
def _draw_hypotheses(self, *, visualization_image: npt.NDArray, object_hypotheses: list[ObjectHypothesis]) -> npt.NDArray
```

**Explanation:** Draws red bounding rectangles and `ROI-<id>(<num_points>)` labels onto `visualization_image` for each extracted `ObjectHypothesis` using `cv2.putText` and `cv2.rectangle`.

**Contract (Docstring):** Draw object identifiers, point counts, and bounding rectangles.

**Parameters:**
- `visualization_image`: `npt.NDArray` — BGR image on which to draw the annotations.
- `object_hypotheses`: `list[ObjectHypothesis]` — Objects supplying identifiers, point counts, and bounds.

**Returns:** `npt.NDArray` — Visualization image with the object annotations drawn on it.

**Implementation Details:**
- Key calls: `cv2.putText`, `len`, `cv2.rectangle`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/image_cluster_extractor.py:291 (ImageClusterExtractor.update)`

#### `ImageClusterExtractor.key_callback`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L501-L510`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L501-L510) (10 LOC)

```python
def key_callback(self, *, key: int) -> None
```

**Explanation:** Handle keyboard input to change visualization mode.

**Parameters:**
- `key`: `int` — ASCII value of pressed key

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.display_mode`
- Key calls: `ord`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.key_callback) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.key_callback`

### Class `ImageClusterExtractor.ViewMode`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L95-L108`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L95-L108) | **Class references:** 0 prod, 0 test

Visualization modes for the annotator output.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `masked_object` | `int` | `1` | Show masked RGB image of detected objects. |
| `depth_mask` | `int` | `2` | Show depth mask of detected objects. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImageClusterExtractor.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L110-L177`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L110-L177) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for ImageClusterExtractor.

Parameters:

* hue, saturation, and value thresholding ranges
* Contour filtering parameters
* Point cloud generation settings
* Color name to hue, saturation, and value range mappings
* Outlier removal parameters

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ImageClusterExtractor.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L123-L174`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L123-L174) | **Class references:** 1 prod, 0 test

Parameter class containing all configurable settings.

#### `ImageClusterExtractor.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/image_cluster_extractor.py:L128-L174`](../../../../../../robokudo/src/robokudo/annotators/image_cluster_extractor.py#L128-L174) (47 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Configures default HSV color segmentation, morphological filtering, and 3D point-cloud filtering parameters for `ImageClusterExtractor`. Sets default blue bounds (`H=[150,200]`) plus wrapped red bounds (`H=[245..255, 0..15]`) in `color_ranges`, `erosion_iterations = 2`, `contour_min_size = 1000`, `num_of_objects = 2`, statistical outlier removal (`nb_neighbors = 20`, `std_ratio = 2.0`), and `min_points_threshold = 62`.

**Contract (Docstring):** Initialize default parameter values.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.color_ranges`, `self.contour_min_size`, `self.erosion_iterations`, `self.maximum_hue_saturation_value`, `self.min_points_threshold`, `self.minimum_hue_saturation_value`, `self.num_of_objects`, `self.outlier_removal`, `self.outlier_removal_nb_neighbors`, `self.outlier_removal_std_ratio`
- Key calls: `Color.from_opencv_hue_saturation_value_full`, `dict`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
