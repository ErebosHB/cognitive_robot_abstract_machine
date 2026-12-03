[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.sift_annotator`

- **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py) (249 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SIFTAnnotator`, a threaded local feature extraction annotator that runs OpenCV SIFT (`detectAndCompute`) inside each `ObjectHypothesis` ROI and mask, shifts keypoints into full-image coordinates, attaches `SIFTAnnotation` records, and back-projects detected keypoints into a 3D Open3D point cloud using depth and pinhole intrinsics.

> **Module docstring:** Annotator that extracts SIFT features with OpenCV.

## Contents

- **Classes:** [`SIFTAnnotator`](#class-siftannotator) (5 methods)

## Classes

### Class `SIFTAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L30-L249`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L30-L249) | **Bases:** `ThreadedAnnotator` | **Class references:** 0 prod, 3 test

Annotator for SIFT feature extraction and matching using OpenCV.

#### `SIFTAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L35-L44`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L35-L44) (10 LOC)

```python
def __init__(self, name: str='SIFTAnnotator') -> None
```

**Explanation (Inherited from `robokudo.annotators.core.ThreadedAnnotator.__init__`):** Initialize the ThreadedAnnotator.

Initializes a new instance and sets up its internal attributes.

**Parameters:**
- `name`: `str` = `'SIFTAnnotator'` — Name of the annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._feature_extractor`
- Key calls: `cv2.SIFT_create`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`

#### `SIFTAnnotator.compute`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L47-L119`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L47-L119) (73 LOC)

```python
@catch_and_raise_to_blackboard
def compute(self) -> Status
```

**Explanation:** Retrieves all `ObjectHypothesis` annotations (returning `Status.FAILURE` if none exist) alongside `CASViews.COLOR_IMAGE`, `CASViews.DEPTH_IMAGE`, `color_to_depth_ratio`, and the effective camera model. For each hypothesis, crops grayscale image and mask to the ROI, runs `self._feature_extractor.detectAndCompute`, translates keypoint coordinates back into full-image pixels, appends `SIFTAnnotation.from_cv2`, draws 2D overlays, projects all keypoints into a 3D Open3D `PointCloud` via `_keypoints_to_point_cloud`, and publishes image and cloud outputs.

**Contract (Docstring):** Compute the SIFT features of the current image and match them to the last image.

**Returns:** `Status` — The status of the computation.

**Implementation Details:**
- Key calls: `self.get_annotator_output_struct().set_geometries`, `self.get_annotator_output_struct`, `self.get_annotator_output_struct().set_image`, `self._keypoints_to_point_cloud`, `object_hypothesis.roi.roi.get_corner_points`, `self._feature_extractor.detectAndCompute`, `object_hypothesis.annotations.append`, `SIFTAnnotation.from_cv2`, `all_keypoints.extend`, `self._draw_visualization` (+7 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.ThreadedAnnotator.compute) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `robokudo.annotators.core.ThreadedAnnotator.compute`
- Test references: `test/robokudo_test/test_cas_color2depth_ratio.py:53 (test_sift_missing_ratio_records_failure)`, `test/robokudo_test/test_cas_color2depth_ratio.py:78 (test_sift_worker_missing_ratio_returns_failure)`

#### `SIFTAnnotator._draw_visualization`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L121-L142`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L121-L142) (22 LOC)

```python
def _draw_visualization(self, *, color_image: numpy_types.NDArray[numpy.uint8], visualization_image: numpy_types.NDArray[numpy.uint8], current_keypoints: Sequence[cv2.KeyPoint]) -> numpy_types.NDArray[numpy.uint8]
```

**Explanation:** Add visualizations to the image.

**Parameters:**
- `color_image`: `numpy_types.NDArray[numpy.uint8]` — The current color image.
- `visualization_image`: `numpy_types.NDArray[numpy.uint8]` — The image to add visualizations to.
- `current_keypoints`: `Sequence[cv2.KeyPoint]` — The keypoints from the current image.

**Returns:** `numpy_types.NDArray[numpy.uint8]` — The image with visualizations.

**Implementation Details:**
- Key calls: `cv2.drawKeypoints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/sift_annotator.py:105 (SIFTAnnotator.compute)`

#### `SIFTAnnotator._keypoints_to_point_cloud`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L144-L204`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L144-L204) (61 LOC)

```python
def _keypoints_to_point_cloud(self, *, keypoints: list[cv2.KeyPoint], depth_image: numpy_types.NDArray, intrinsics: PinholeCameraModel, color_to_depth_ratio: ColorToDepthRatio, depth_scale: float=1000.0, maximum_depth: float=3.0) -> open3d.geometry.PointCloud
```

**Explanation:** Projects 2D OpenCV SIFT `keypoints` into a 3D camera-frame Open3D `PointCloud` by scaling keypoint pixel coordinates into `depth_image` indices via `color_to_depth_ratio`, sampling positive depths up to `maximum_depth` (divided by `depth_scale`), and unprojecting `(u, v, z)` with `intrinsics.intrinsic_matrix`. Assigns deterministic per-keypoint RGB colors via `_keypoint_colors`.

**Contract (Docstring):** Project the keypoints to a 3D point cloud.

**Parameters:**
- `keypoints`: `list[cv2.KeyPoint]` — The keypoints to project to 3D.
- `depth_image`: `numpy_types.NDArray` — The depth image used for projection.
- `intrinsics`: `PinholeCameraModel` — The camera intrinsics used for projection.
- `color_to_depth_ratio`: `ColorToDepthRatio` — Size of the depth image relative to the color image.
- `depth_scale`: `float` = `1000.0` — The depth scale of the depth image.
- `maximum_depth`: `float` = `3.0` — The maximum depth to project.

**Returns:** `open3d.geometry.PointCloud` — The 3D point cloud.

**Implementation Details:**
- Key calls: `open3d.utility.Vector3dVector`, `numpy.array`, `open3d.geometry.PointCloud`, `self._keypoint_colors`, `round`, `spatial_points.append`, `responses.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/sift_annotator.py:111 (SIFTAnnotator.compute)`

#### `SIFTAnnotator._keypoint_colors`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L207-L249`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L207-L249) (43 LOC)

```python
@staticmethod
def _keypoint_colors(*, keypoints: list[cv2.KeyPoint], responses: numpy_types.NDArray) -> numpy_types.NDArray[numpy.float64]
```

**Explanation:** Generates reproducible RGB visualization colors in `[0, 1]` for SIFT keypoints by normalizing their response magnitudes into brightness values in `[0.4, 1.0]` and seeding a per-keypoint NumPy RNG from `hash((round(x, 1), round(y, 1), round(size, 1)))` to sample a consistent HSV hue converted via `colorsys.hsv_to_rgb`.

**Contract (Docstring):** Get RGB colors for keypoints based on their responses and angles.

**Parameters:**
- `keypoints`: `list[cv2.KeyPoint]` — The keypoints.
- `responses`: `numpy_types.NDArray` — The keypoints responses.

**Returns:** `numpy_types.NDArray[numpy.float64]` — The RGB colors.

**Implementation Details:**
- Key calls: `numpy.array`, `zip`, `hash`, `round`, `numpy.random.default_rng`, `abs`, `random_generator.uniform`, `colorsys.hsv_to_rgb`, `colors.append`, `_normalize`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/sift_annotator.py:195 (SIFTAnnotator._keypoints_to_point_cloud)`

##### `SIFTAnnotator._keypoint_colors.<locals>._normalize`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/sift_annotator.py:L220-L230`](../../../../../../robokudo/src/robokudo/annotators/sift_annotator.py#L220-L230) (11 LOC)

```python
def _normalize(response_values: numpy_types.NDArray) -> numpy_types.NDArray
```

**Explanation:** Normalize responses to their observed range.

**Parameters:**
- `response_values`: `numpy_types.NDArray`

**Returns:** `numpy_types.NDArray` — Returns `(response_values - minimum_response) / (maximum_response - minimum_response + 1e-08)`.

**Implementation Details:**
- Key calls: `response_values.min`, `response_values.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_keypoint_colors` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
