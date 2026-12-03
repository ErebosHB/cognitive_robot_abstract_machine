[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.type_conversion`

- **Source:** [`robokudo/src/robokudo/utils/type_conversion.py`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py) (206 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 8 top-level functions, 8 total functions/methods (4 active, 2 test-only, 2 unreferenced)

## Overview

Provides conversion helpers bridging RoboKudo annotations (`PoseAnnotation`, `PositionAnnotation`, `BoundingBox3DAnnotation`), ROS `geometry_msgs` (`Pose`, `PoseStamped`), NumPy 4x4 matrices, Open3D `OrientedBoundingBox`, and ROS/OpenCV images via a shared `CVBridgeWorkaround` instance.

> **Module docstring:** Type conversion utilities for Robokudo.

This module provides functions for converting between different type representations:

* Robokudo annotations to ROS geometry messages
* Pose and position annotations to transform matrices

The module supports bidirectional conversion between:
* Geometry messages (Pose, PoseStamped)
* Robokudo annotation types
* Transform matrices

## Contents

- **Top-Level Functions:** [`get_geometry_msgs_pose_from_position_annotation`](#get_geometry_msgs_pose_from_position_annotation), [`get_geometry_msgs_pose_from_pose_annotation`](#get_geometry_msgs_pose_from_pose_annotation), [`get_geometry_msgs_pose_stamped_from_pose_annotation`](#get_geometry_msgs_pose_stamped_from_pose_annotation), [`get_geometry_msgs_pose_stamped_from_position_annotation`](#get_geometry_msgs_pose_stamped_from_position_annotation), [`get_transform_matrix_from_pose_annotation`](#get_transform_matrix_from_pose_annotation), [`get_o3d_obb_from_bounding_box_annotation`](#get_o3d_obb_from_bounding_box_annotation), [`convert_ros_to_cv_image`](#convert_ros_to_cv_image), [`convert_cv_to_ros_image`](#convert_cv_to_ros_image)

## Top-Level Functions

### `get_geometry_msgs_pose_from_position_annotation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L44-L63`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L44-L63) (20 LOC)

```python
def get_geometry_msgs_pose_from_position_annotation(position_annotation: PositionAnnotation) -> Pose
```

**Explanation:** Convert position annotation to ROS Pose message.

Creates a Pose with position from annotation and identity quaternion.

**Parameters:**
- `position_annotation`: `PositionAnnotation` — Position annotation to convert

**Returns:** `Pose` — ROS Pose message

**Implementation Details:**
- Key calls: `float`, `Pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/type_conversion.py:122 (get_geometry_msgs_pose_stamped_from_position_annotation)`
- Test references: `test/robokudo_test/test_utils_type_conversion.py:24 (TestUtilsTypeConversion.test_get_geometry_msgs_pose_from_position_annotation)`

### `get_geometry_msgs_pose_from_pose_annotation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L66-L83`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L66-L83) (18 LOC)

```python
def get_geometry_msgs_pose_from_pose_annotation(pose_annotation: PoseAnnotation) -> Pose
```

**Explanation:** Convert pose annotation to ROS Pose message.

**Parameters:**
- `pose_annotation`: `PoseAnnotation` — Pose annotation to convert

**Returns:** `Pose` — ROS Pose message

**Implementation Details:**
- Key calls: `Pose`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/type_conversion.py:99 (get_geometry_msgs_pose_stamped_from_pose_annotation)`
- Test references: `test/robokudo_test/test_utils_type_conversion.py:40 (TestUtilsTypeConversion.test_get_geometry_msgs_pose_from_pose_annotation)`

### `get_geometry_msgs_pose_stamped_from_pose_annotation`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L86-L104`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L86-L104) (19 LOC)

```python
def get_geometry_msgs_pose_stamped_from_pose_annotation(pose_annotation: PoseAnnotation, header: Header) -> PoseStamped
```

**Explanation:** Convert pose annotation to ROS PoseStamped message.

**Parameters:**
- `pose_annotation`: `PoseAnnotation` — Pose annotation to convert
- `header`: `Header` — Header to use for stamped pose

**Returns:** `PoseStamped` — ROS PoseStamped message

**Implementation Details:**
- Key calls: `get_geometry_msgs_pose_from_pose_annotation`, `PoseStamped`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_type_conversion.py:61 (TestUtilsTypeConversion.test_get_geometry_msgs_pose_stamped_from_pose_annotation)`

### `get_geometry_msgs_pose_stamped_from_position_annotation`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L107-L127`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L107-L127) (21 LOC)

```python
def get_geometry_msgs_pose_stamped_from_position_annotation(position_annotation: PositionAnnotation, header: Header) -> PoseStamped
```

**Explanation:** Convert position annotation to ROS PoseStamped message.

Creates a PoseStamped with position from annotation and identity quaternion.

**Parameters:**
- `position_annotation`: `PositionAnnotation` — Position annotation to convert
- `header`: `Header` — Header to use for stamped pose

**Returns:** `PoseStamped` — ROS PoseStamped message

**Implementation Details:**
- Key calls: `get_geometry_msgs_pose_from_position_annotation`, `PoseStamped`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_type_conversion.py:85 (TestUtilsTypeConversion.test_get_geometry_msgs_pose_stamped_from_position_annotation)`

### `get_transform_matrix_from_pose_annotation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L130-L158`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L130-L158) (29 LOC)

```python
def get_transform_matrix_from_pose_annotation(pose_annotation: PoseAnnotation) -> npt.NDArray
```

**Explanation:** Converts a RoboKudo `PoseAnnotation` (`rotation` quaternion `[x, y, z, w]` and `translation` `[x, y, z]`) into a 4x4 homogeneous NumPy transformation matrix by calling `get_rotation_matrix_from_q` and `get_transform_matrix`.

**Contract (Docstring):** Convert pose annotation to 4x4 transform matrix.

**Parameters:**
- `pose_annotation`: `PoseAnnotation` — Pose annotation to convert

**Returns:** `npt.NDArray` — 4x4 homogeneous transform matrix

**Implementation Details:**
- Key calls: `get_transform_matrix`, `get_rotation_matrix_from_q`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:233 (ObjectHypothesisVisualizer.update)`, `robokudo/src/robokudo/utils/type_conversion.py:177 (get_o3d_obb_from_bounding_box_annotation)`
- Test references: `test/robokudo_test/test_utils_type_conversion.py:107 (TestUtilsTypeConversion.test_get_transform_matrix_from_pose_annotation)`

### `get_o3d_obb_from_bounding_box_annotation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L161-L180`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L161-L180) (20 LOC)

```python
def get_o3d_obb_from_bounding_box_annotation(bounding_box_annotation: BoundingBox3DAnnotation) -> open3d.geometry.OrientedBoundingBox
```

**Explanation:** Convert a bounding box annotation to an open3d oriented bounding box.

**Parameters:**
- `bounding_box_annotation`: `BoundingBox3DAnnotation` — Bounding box annotation to convert

**Returns:** `open3d.geometry.OrientedBoundingBox` — Open3D OrientedBoundingBox representation of bounding box annotation

**Implementation Details:**
- Key calls: `create_oriented_bounding_box`, `get_transform_matrix_from_pose_annotation`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/object_hypothesis_visualizer.py:220 (ObjectHypothesisVisualizer.update)`

### `convert_ros_to_cv_image`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L183-L192`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L183-L192) (10 LOC)

```python
def convert_ros_to_cv_image(ros_image: Image) -> npt.NDArray
```

**Explanation:** Convert ROS image message to OpenCV image.

**Parameters:**
- `ros_image`: `Image` — ROS image message

**Returns:** `npt.NDArray` — OpenCV image array

**Implementation Details:**
- Key calls: `_CV_BRIDGE_WORKAROUND.imgmsg_to_cv2`
- Raises: `ValueError` (If conversion fails)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `convert_cv_to_ros_image`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/utils/type_conversion.py:L195-L206`](../../../../../../robokudo/src/robokudo/utils/type_conversion.py#L195-L206) (12 LOC)

```python
def convert_cv_to_ros_image(cv_image: npt.NDArray) -> Image
```

**Explanation:** Convert OpenCV image to ROS image message.

**Parameters:**
- `cv_image`: `npt.NDArray` — OpenCV image array

**Returns:** `Image` — ROS image message

**Implementation Details:**
- Key calls: `_CV_BRIDGE_WORKAROUND.cv2_to_imgmsg`
- Raises: `ValueError` (If conversion fails)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
