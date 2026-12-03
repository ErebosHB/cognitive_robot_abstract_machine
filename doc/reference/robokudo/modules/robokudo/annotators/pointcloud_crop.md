[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.pointcloud_crop`

- **Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py) (175 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PointcloudCropAnnotator`, which crops `CASViews.CLOUD` to an axis-aligned 3D bounding box defined by `(min_x..max_z)` either in camera coordinates or after transforming to world coordinates (`relative_to_world`). Overwrites `CASViews.CLOUD` by reference and projects the cropped cloud back onto the color image as a blended overlay mask.

> **Module docstring:** Point cloud cropping and visualization.

This module provides an annotator for:

* Cropping point clouds using axis-aligned bounding boxes
* Supporting both sensor and world coordinate frames
* Generating and visualizing point cloud masks
* Combining masks with color images

> **Note:**
   Cropping can be done in either sensor coordinates (default) or world coordinates.

## Contents

- **Classes:** [`PointcloudCropAnnotator`](#class-pointcloudcropannotator) (2 methods), [`PointcloudCropAnnotator.Descriptor`](#class-pointcloudcropannotatordescriptor) (0 methods), [`PointcloudCropAnnotator.Descriptor.Parameters`](#class-pointcloudcropannotatordescriptorparameters) (1 methods)

## Classes

### Class `PointcloudCropAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py:L42-L175`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py#L42-L175) | **Bases:** `BaseAnnotator` | **Class references:** 34 prod, 16 test

Point cloud cropping using axis-aligned bounding boxes.

Crop a subset of points from a pointcloud data based on min/max X,Y,Z values.
The crop is either done in sensor coordinates (default) or relative to the world frame.

> **Warning:**
   When using world coordinates, requires valid camera-to-world transform in CAS.

#### `PointcloudCropAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py:L102-L119`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py#L102-L119) (18 LOC)

```python
def __init__(self, name: str='PointcloudCropAnnotator', descriptor: PointcloudCropAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the point cloud cropper.

**Parameters:**
- `name`: `str` = `'PointcloudCropAnnotator'` — Name of this annotator instance
- `descriptor`: `PointcloudCropAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.color`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Test references: `test/robokudo_test/test_query.py:50 (QueryWorkerThread.__init__)`

#### `PointcloudCropAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py:L122-L175`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py#L122-L175) (54 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Retrieves `CASViews.CLOUD`, `CASViews.COLOR_IMAGE`, `pointcloud_camera_model`, and `color_to_depth_ratio`, optionally transforms the cloud to world coordinates when `relative_to_world` is `True`, crops it with an Open3D `AxisAlignedBoundingBox`, and transforms it back to camera coordinates if needed. Replaces `CASViews.CLOUD` by reference (`set_ref`), projects the cropped cloud onto a scaled 2D mask via `get_mask_from_pointcloud`, blends it 50/50 with the color image, and publishes both outputs.

**Contract (Docstring):** Crop the cloud in the selected frame and publish its visualization.

**Returns:** `Status` — Processing status, with failures recorded on the blackboard.

**Implementation Details:**
- Mutates state: `self.color`, `self.feedback_message`
- Key calls: `default_timer`, `self.get_annotator_output_struct().set_image`, `self.get_annotator_output_struct`, `cv2.addWeighted`, `get_mask_from_pointcloud`, `self.get_annotator_output_struct().set_geometries`, `self.get_cas().set_ref`, `self.get_cas`, `transform_cloud_from_world_to_camera`, `cloud.crop` (+4 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
- Test references: `test/robokudo_test/test_pointcloud_crop.py:137 (test_world_relative_crop_succeeds_when_the_transform_is_available)`, `test/robokudo_test/test_pointcloud_crop.py:149 (test_world_relative_crop_actually_crops_the_cloud)`, `test/robokudo_test/test_pointcloud_crop.py:164 (test_world_relative_crop_fails_without_a_camera_to_world_transform)`

### Class `PointcloudCropAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py:L53-L100`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py#L53-L100) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for point cloud cropping.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PointcloudCropAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py:L58-L97`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py#L58-L97) | **Class references:** 1 prod, 0 test

Parameters for configuring point cloud cropping.

#### `PointcloudCropAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/pointcloud_crop.py:L63-L97`](../../../../../../robokudo/src/robokudo/annotators/pointcloud_crop.py#L63-L97) (35 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Sets default 3D axis-aligned crop bounds (`min_x = -2.0`, `max_x = 2.0`, `min_y = -2.0`, `max_y = 2.0`, `min_z = -9.0`, `max_z = 3.0` meters) and `relative_to_world = False` (cropping in sensor coordinates unless transformed to world coordinates).

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.max_x`, `self.max_y`, `self.max_z`, `self.min_x`, `self.min_y`, `self.min_z`, `self.relative_to_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
