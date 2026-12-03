[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.cv`

- **Source:** [`robokudo/src/robokudo/types/cv.py`](../../../../../../robokudo/src/robokudo/types/cv.py) (258 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 7 classes, 0 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Defines computer-vision primitive data types used across annotators and CAS annotations: `Point2D`, `Points3D`, `Rect` (with corner-point conversion helpers), `ColorToDepthRatio` (scaling between RGB and depth grids), `ImageROI` (mask + rectangle), `BoundingBox3D`, and OpenCV-convertible `KeyPoint`.

> **Module docstring:** Computer vision types for Robokudo.

This module provides types for computer vision operations including:

* 2D and 3D point representations
* Rectangle and region of interest definitions
* 3D bounding box specifications

The types support integration with:
* OpenCV for image processing
* Open3D for point cloud handling
* Transform system for poses

## Contents

- **Classes:** [`Point2D`](#class-point2d) (0 methods), [`Points3D`](#class-points3d) (0 methods), [`Rect`](#class-rect) (3 methods), [`ColorToDepthRatio`](#class-colortodepthratio) (4 methods), [`ImageROI`](#class-imageroi) (0 methods), [`BoundingBox3D`](#class-boundingbox3d) (0 methods), [`KeyPoint`](#class-keypoint) (2 methods)

## Classes

### Class `Point2D`

**Source:** [`robokudo/src/robokudo/types/cv.py:L32-L46`](../../../../../../robokudo/src/robokudo/types/cv.py#L32-L46) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 22 test

2D point representation.

Represents a point in 2D image coordinates.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x` | `int` | `0` | X coordinate |
| `y` | `int` | `0` | Y coordinate |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Points3D`

**Source:** [`robokudo/src/robokudo/types/cv.py:L50-L59`](../../../../../../robokudo/src/robokudo/types/cv.py#L50-L59) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

3D point cloud container.

Wraps an Open3D point cloud for 3D point operations.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `points` | `o3d.geometry.PointCloud` | `None` | The actual Open3D point cloud object |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Rect`

**Source:** [`robokudo/src/robokudo/types/cv.py:L63-L102`](../../../../../../robokudo/src/robokudo/types/cv.py#L63-L102) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 30 prod, 35 test

2D rectangle representation.

Defines a rectangle by its top-left corner position and dimensions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `pos` | `Point2D` | `field(default_factory=Point2D)` | Top-left corner position |
| `width` | `int` | `0` | Rectangle width in pixels |
| `height` | `int` | `0` | Rectangle height in pixels |

#### `Rect.from_corner_points`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L85-L94`](../../../../../../robokudo/src/robokudo/types/cv.py#L85-L94) (10 LOC)

```python
@classmethod
def from_corner_points(cls, *, x1: float, y1: float, x2: float, y2: float) -> Rect
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `x1`: `float` — Horizontal coordinate of the top-left corner.
- `y1`: `float` — Vertical coordinate of the top-left corner.
- `x2`: `float` — Horizontal coordinate of the bottom-right corner.
- `y2`: `float` — Vertical coordinate of the bottom-right corner.

**Returns:** `Rect` — The rectangle between the pixels containing the two corners.

**Implementation Details:**
- Key calls: `cls`, `Point2D`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:404 (HumanAndPoseAnnotator._hypothesis)`, `robokudo/src/robokudo/annotators/human_and_pose.py:471 (HumanAndPoseAnnotator._shrink_box)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:375 (YoloAnnotator._detect)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:432 (YoloAnnotator._color_image_region)`, `robokudo/src/robokudo/types/cv.py:142 (ColorToDepthRatio.depth_region)`
- Test references: `test/robokudo_test/test_color_to_depth_ratio.py:46 (test_depth_region_scales_each_corner)`, `test/robokudo_test/test_color_to_depth_ratio.py:48 (test_depth_region_scales_each_corner)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:118 (PersonScene.person_box_in)`, `test/robokudo_test/test_yolo/test_human_and_pose.py:129 (PersonScene.person_box_shrunk_by)`

#### `Rect.get_corner_points`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L96-L98`](../../../../../../robokudo/src/robokudo/types/cv.py#L96-L98) (3 LOC)

```python
def get_corner_points(self) -> tuple[int, int, int, int]
```

**Explanation:** Get the rectangle as a tuple of (x1, y1, x2, y2).

**Returns:** `tuple[int, int, int, int]` — Returns `(self.pos.x, self.pos.y, self.pos.x + self.width, self.pos.y + self.height)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 7, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:1031 (FoundationPoseAnnotator.is_plausible_track)`, `robokudo/src/robokudo/annotators/human_and_pose.py:129 (DepthFrame.box_cloud)`, `robokudo/src/robokudo/annotators/static_object_detector.py:565 (StaticObjectDetectorAnnotator.get_cloud_from_2d_bb_roi)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:431 (YoloAnnotator._color_image_region)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:503 (YoloAnnotator._detection_mask)`, `robokudo/src/robokudo/annotators/yolo_annotator.py:510 (YoloAnnotator._detection_mask)` (+4 more)
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:254 (test_detect_objects_creates_classified_hypotheses_without_publishing)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:301 (test_hypothesis_region_is_detection_bounding_box)`, `test/robokudo_test/test_yolo/test_yolo_annotator.py:476 (test_region_detected_on_smaller_depth_resolution_is_in_color_pixels)`

#### `Rect.as_tuple`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/types/cv.py:L100-L102`](../../../../../../robokudo/src/robokudo/types/cv.py#L100-L102) (3 LOC)

```python
def as_tuple(self) -> tuple[int, int, int, int]
```

**Explanation:** Get the rectangle as a tuple of (x, y, w, h).

**Returns:** `tuple[int, int, int, int]` — Returns `(self.pos.x, self.pos.y, self.width, self.height)`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_open_vocabulary_object_detection_annotator.py:221 (test_precision_bounding_box_uses_segment_anything_mask_color_coordinates)`

### Class `ColorToDepthRatio`

**Source:** [`robokudo/src/robokudo/types/cv.py:L106-L157`](../../../../../../robokudo/src/robokudo/types/cv.py#L106-L157) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 36 prod, 50 test

Size of the depth image relative to the color image of the same camera.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `horizontal` | `float` | `1.0` | Depth image width divided by color image width. |
| `vertical` | `float` | `1.0` | Depth image height divided by color image height. |

#### `ColorToDepthRatio.is_identity`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L122-L126`](../../../../../../robokudo/src/robokudo/types/cv.py#L122-L126) (5 LOC)

```python
@property
def is_identity(self) -> bool
```

**Explanation:** Whether the depth image has the resolution of the color image.

**Returns:** `bool` — Returns `self.horizontal == 1.0 and self.vertical == 1.0`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/utils/annotator_helper.py:282 (resize_mask)`, `robokudo/src/robokudo/utils/cv_helper.py:93 (get_scaled_color_image_for_depth_image)`
- Test references: `test/robokudo_test/test_color_to_depth_ratio.py:25 (test_default_ratio_is_identity)`, `test/robokudo_test/test_color_to_depth_ratio.py:29 (test_ratio_scaling_one_axis_is_not_identity)`

#### `ColorToDepthRatio.depth_pixel`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L128-L134`](../../../../../../robokudo/src/robokudo/types/cv.py#L128-L134) (7 LOC)

```python
def depth_pixel(self, *, x: float, y: float) -> Point2D
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `x`: `float` — Horizontal position in color image pixels.
- `y`: `float` — Vertical position in color image pixels.

**Returns:** `Point2D` — The depth image pixel at that position.

**Implementation Details:**
- Key calls: `Point2D`, `int`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/human_and_pose.py:147 (DepthFrame.disc_cloud)`
- Test references: `test/robokudo_test/test_color_to_depth_ratio.py:39 (test_depth_pixel_truncates_to_containing_pixel)`

#### `ColorToDepthRatio.depth_region`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L136-L147`](../../../../../../robokudo/src/robokudo/types/cv.py#L136-L147) (12 LOC)

```python
def depth_region(self, *, region: Rect) -> Rect
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `region`: `Rect` — A region in color image pixels.

**Returns:** `Rect` — The depth image pixels covering the same region.

**Implementation Details:**
- Key calls: `Rect.from_corner_points`, `region.get_corner_points`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/foundation_pose.py:973 (FoundationPoseAnnotator.depth_image_mask)`, `robokudo/src/robokudo/annotators/human_and_pose.py:129 (DepthFrame.box_cloud)`, `robokudo/src/robokudo/annotators/static_object_detector.py:565 (StaticObjectDetectorAnnotator.get_cloud_from_2d_bb_roi)`, `robokudo/src/robokudo/annotators/tsdf_annotator.py:186 (TSDFAnnotator.compute)`
- Test references: `test/robokudo_test/test_color_to_depth_ratio.py:48 (test_depth_region_scales_each_corner)`, `test/robokudo_test/test_foundation_pose.py:888 (test_object_mask_is_placed_at_depth_image_resolution)`

#### `ColorToDepthRatio.color_pixels`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L149-L157`](../../../../../../robokudo/src/robokudo/types/cv.py#L149-L157) (9 LOC)

```python
def color_pixels(self, *, depth_pixels: npt.NDArray[np.int_]) -> npt.NDArray[np.int_]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `depth_pixels`: `npt.NDArray[np.int_]` — The (x, y) of depth image pixels, one pixel per row.

**Returns:** `npt.NDArray[np.int_]` — The (x, y) of the color image pixel at each of those pixels, one pixel per row.

**Implementation Details:**
- Key calls: `(depth_pixels * (1 / self.horizontal, 1 / self.vertical)).astype`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:91 (generate_roi_with_mask_from_points)`, `robokudo/src/robokudo/utils/cv_helper.py:354 (project_to_color_pixels)`, `robokudo/src/robokudo/utils/o3d_helper.py:136 (get_2d_corner_points_from_3d_bb)`, `robokudo/src/robokudo/utils/o3d_helper.py:162 (project_points_to_image)`
- Test references: `test/robokudo_test/test_color_to_depth_ratio.py:63 (test_color_pixels_scale_each_axis)`

### Class `ImageROI`

**Source:** [`robokudo/src/robokudo/types/cv.py:L161-L177`](../../../../../../robokudo/src/robokudo/types/cv.py#L161-L177) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 14 prod, 18 test

Image region of interest.

Defines a region of interest in an image using:
* Binary mask for arbitrary shapes
* Rectangle for bounding region

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mask` | `npt.NDArray` | `None` | Binary opencv mask image |
| `roi` | `Rect` | `field(default_factory=Rect)` | Rectangular region of interest |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BoundingBox3D`

**Source:** [`robokudo/src/robokudo/types/cv.py:L181-L207`](../../../../../../robokudo/src/robokudo/types/cv.py#L181-L207) | **Bases:** `Type` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 3 test

3D oriented bounding box.

Represents a 3D box with:
* Dimensions along each axis
* 6-DOF pose defining orientation and position

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `x_length` | `float` | `0.0` | Box length along x-axis |
| `y_length` | `float` | `0.0` | Box length along y-axis |
| `z_length` | `float` | `0.0` | Box length along z-axis |
| `pose` | `Pose` | `field(default_factory=Pose)` | Box pose in 3D space |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KeyPoint`

**Source:** [`robokudo/src/robokudo/types/cv.py:L211-L258`](../../../../../../robokudo/src/robokudo/types/cv.py#L211-L258) | **Bases:** `Point2D` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A key point in an image.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `size` | `float` | *(required)* | Diameter of the keypoint. |
| `angle` | `float` | *(required)* | Orientation of the keypoint. |
| `response` | `float` | *(required)* | Strength of the keypoint. |
| `octave` | `int` | *(required)* | Pyramid octave the keypoint was detected in. |
| `class_id` | `int` | *(required)* | Object class ID. |

#### `KeyPoint.from_cv`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L230-L243`](../../../../../../robokudo/src/robokudo/types/cv.py#L230-L243) (14 LOC)

```python
@classmethod
def from_cv(cls, *, keypoint: cv2.KeyPoint) -> KeyPoint
```

**Explanation:** Create a keypoint from an OpenCV keypoint.

**Parameters:**
- `keypoint`: `cv2.KeyPoint`

**Returns:** `KeyPoint` — The created keypoint.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/types/annotation.py:339 (SIFTAnnotation.from_cv2)`

#### `KeyPoint.to_cv`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/cv.py:L245-L258`](../../../../../../robokudo/src/robokudo/types/cv.py#L245-L258) (14 LOC)

```python
def to_cv(self) -> cv2.KeyPoint
```

**Explanation:** Convert the RoboKudo keypoint to an OpenCV keypoint.

**Returns:** `cv2.KeyPoint` — The cv2 equivalent of the keypoint.

**Implementation Details:**
- Key calls: `cv2.KeyPoint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/types/annotation.py:344 (SIFTAnnotation.cv2_keypoints)`
