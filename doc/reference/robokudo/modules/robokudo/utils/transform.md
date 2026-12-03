[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.transform`

- **Source:** [`robokudo/src/robokudo/utils/transform.py`](../../../../../../robokudo/src/robokudo/utils/transform.py) (343 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 16 top-level functions, 16 total functions/methods (12 active, 4 test-only, 0 unreferenced)

## Overview

Provides ROS- and NumPy-based 3D transformation math independent of RoboKudo annotation types: conversions between 4x4 homogeneous matrices, ROS `Pose` messages, quaternions, Euler angles, and rotation matrices, axis-angle rotations, plane-equation frame construction (`get_transform_from_plane_equation`), axis-reordering (`construct_rotation_matrix`), and direction-vector basis construction.

> **Module docstring:** Transformation utilities for RoboKudo.

This module provides conversion methods for common transformation calculations.
It operates on ROS types and NumPy data structures, independent of RK Annotation Types.
For RK Annotation type conversions, see `robokudo.utils.type_conversion`.

The module supports:

* Converting between ROS poses and transformation matrices
* Working with rotation matrices, quaternions and Euler angles
* Handling coordinate frame transformations
* Constructing transformations from geometric primitives

Dependencies:

* NumPy for numerical operations
* TF for transformation calculations
* ROS geometry_msgs for pose data types

## Contents

- **Top-Level Functions:** [`get_pose_from_transform_matrix`](#get_pose_from_transform_matrix), [`get_transform_matrix_from_pose`](#get_transform_matrix_from_pose), [`get_transform_matrix`](#get_transform_matrix), [`get_transform_matrix_from_translation`](#get_transform_matrix_from_translation), [`quaternion_about_axis`](#quaternion_about_axis), [`get_transform_matrix_for_rotation_around_axis`](#get_transform_matrix_for_rotation_around_axis), [`get_transform_matrix_from_q`](#get_transform_matrix_from_q), [`get_rotation_matrix_from_euler_angles`](#get_rotation_matrix_from_euler_angles), [`get_rotation_matrix_from_q`](#get_rotation_matrix_from_q), [`get_quaternion_from_rotation_matrix`](#get_quaternion_from_rotation_matrix), [`get_quaternion_from_transform_matrix`](#get_quaternion_from_transform_matrix), [`get_translation_from_transform_matrix`](#get_translation_from_transform_matrix), [`get_rotation_from_transform_matrix`](#get_rotation_from_transform_matrix), [`get_transform_from_plane_equation`](#get_transform_from_plane_equation), [`construct_rotation_matrix`](#construct_rotation_matrix), [`get_rotation_matrix_from_direction_vector`](#get_rotation_matrix_from_direction_vector)

## Top-Level Functions

### `get_pose_from_transform_matrix`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/transform.py:L36-L58`](../../../../../../robokudo/src/robokudo/utils/transform.py#L36-L58) (23 LOC)

```python
def get_pose_from_transform_matrix(transform: npt.NDArray) -> Pose
```

**Explanation:** Get a ROS geometry_msgs Pose from a 4x4 transformation matrix.

**Parameters:**
- `transform`: `npt.NDArray` — 4x4 transformation matrix

**Returns:** `Pose` — Equivalent pose

**Implementation Details:**
- Key calls: `Rotation.from_matrix(rotation).as_quat`, `Rotation.from_matrix`, `Pose`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/robokudo_test/test_utils_transforms.py:70 (TestUtilsTransforms.test_get_pose_from_transform_matrix_valid_rotations)`, `test/robokudo_test/test_utils_transforms.py:91 (TestUtilsTransforms.test_get_pose_from_transform_matrix_valid_translations)`, `test/robokudo_test/test_utils_transforms.py:105 (TestUtilsTransforms.test_get_pose_from_transform_matrix_invalid_matrix)`

### `get_transform_matrix_from_pose`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/transform.py:L61-L89`](../../../../../../robokudo/src/robokudo/utils/transform.py#L61-L89) (29 LOC)

```python
def get_transform_matrix_from_pose(pose: Pose) -> npt.NDArray
```

**Explanation:** Converts a ROS `geometry_msgs.msg.Pose` into a 4x4 homogeneous NumPy transformation matrix. Extracts the `[x, y, z, w]` quaternion and `[x, y, z]` position arrays, converts the quaternion to a 3x3 rotation matrix via `scipy.spatial.transform.Rotation.from_quat`, and composes them with `get_transform_matrix` (currently `TEST_ONLY`).

**Contract (Docstring):** Get a 4x4 transformation matrix from a ROS geometry_msgs Pose.

**Parameters:**
- `pose`: `Pose` — Equivalent pose

**Returns:** `npt.NDArray` — 4x4 transformation matrix

**Implementation Details:**
- Key calls: `get_transform_matrix`, `Rotation.from_quat(orientation).as_matrix`, `Rotation.from_quat`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/robokudo_test/test_utils_transforms.py:123 (TestUtilsTransforms.test_get_transform_matrix_from_pose_valid_rotations)`, `test/robokudo_test/test_utils_transforms.py:137 (TestUtilsTransforms.test_get_transform_matrix_from_pose_valid_translations)`, `test/robokudo_test/test_utils_transforms.py:153 (TestUtilsTransforms.test_get_transform_matrix_from_pose_invalid_rotations)`

### `get_transform_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L92-L103`](../../../../../../robokudo/src/robokudo/utils/transform.py#L92-L103) (12 LOC)

```python
def get_transform_matrix(rotation: Iterable, translation: Iterable) -> npt.NDArray
```

**Explanation:** Create a 4x4 transformation matrix from rotation and translation.

**Parameters:**
- `rotation`: `Iterable` — 3x3 rotation matrix
- `translation`: `Iterable` — 3D translation vector

**Returns:** `npt.NDArray` — 4x4 homogeneous transformation matrix

**Implementation Details:**
- Key calls: `np.eye`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_pose_bb.py:248 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_bb.py:223 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_pca.py:132 (ClusterPosePCAAnnotator.update)`, `robokudo/src/robokudo/annotators/pointcloud_cluster_extractor.py:436 (PointCloudClusterExtractor.compute)`, `robokudo/src/robokudo/annotators/size_bb.py:140 (SizeBBAnnotator.update)`, `robokudo/src/robokudo/utils/o3d_helper.py:87 (position_bounding_box_relative_to_target)` (+3 more)
- Test references: `test/robokudo_test/test_utils_transforms.py:165 (TestUtilsTransforms.test_get_transform_matrix_valid_rotations)`, `test/robokudo_test/test_utils_transforms.py:174 (TestUtilsTransforms.test_get_transform_matrix_valid_translations)`

### `get_transform_matrix_from_translation`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/transform.py:L106-L115`](../../../../../../robokudo/src/robokudo/utils/transform.py#L106-L115) (10 LOC)

```python
def get_transform_matrix_from_translation(translation: npt.NDArray) -> npt.NDArray
```

**Explanation:** Create a 4x4 transformation matrix from translation only.

**Parameters:**
- `translation`: `npt.NDArray` — 3D translation vector

**Returns:** `npt.NDArray` — 4x4 homogeneous transformation matrix with identity rotation

**Implementation Details:**
- Key calls: `np.eye`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/robokudo_test/test_utils_transforms.py:181 (TestUtilsTransforms.test_get_transform_matrix_from_translation)`

### `quaternion_about_axis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L118-L128`](../../../../../../robokudo/src/robokudo/utils/transform.py#L118-L128) (11 LOC)

```python
def quaternion_about_axis(angle: float, axis: tuple[int, int, int]) -> npt.NDArray
```

**Explanation:** Create a 4x4 transformation matrix for rotation around an axis.

**Parameters:**
- `angle`: `float` — Rotation angle in radians
- `axis`: `tuple[int, int, int]` — 3D vector defining rotation axis

**Returns:** `npt.NDArray` — 4x4 homogeneous transformation matrix

**Implementation Details:**
- Key calls: `Rotation.from_rotvec(rotation_vector).as_quat`, `Rotation.from_rotvec`, `np.array`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/transform.py:141 (get_transform_matrix_for_rotation_around_axis)`
- Test references: `test/robokudo_test/test_utils_transforms.py:309 (TestUtilsTransforms.test_quaternion_about_axis)`

### `get_transform_matrix_for_rotation_around_axis`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L131-L142`](../../../../../../robokudo/src/robokudo/utils/transform.py#L131-L142) (12 LOC)

```python
def get_transform_matrix_for_rotation_around_axis(angle: float, axis: tuple[int, int, int]) -> npt.NDArray
```

**Explanation:** Create 4x4 transformation matrix for rotation around arbitrary axis.

**Parameters:**
- `angle`: `float` — Rotation angle in radians
- `axis`: `tuple[int, int, int]` — 3D vector defining rotation axis

**Returns:** `npt.NDArray` — 4x4 homogeneous transformation matrix

**Implementation Details:**
- Key calls: `get_transform_matrix_from_q`, `np.array`, `quaternion_about_axis`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/icp_pose_refinement.py:221 (ICPPoseRefinementAnnotator.compute)`
- Test references: `test/robokudo_test/test_utils_transforms.py:356 (TestUtilsTransforms.test_get_transform_matrix_for_rotation_around_axis)`

### `get_transform_matrix_from_q`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L145-L161`](../../../../../../robokudo/src/robokudo/utils/transform.py#L145-L161) (17 LOC)

```python
def get_transform_matrix_from_q(quaternion: npt.NDArray | list[float] | tuple[float, float, float, float], translation: npt.NDArray | list[float] | tuple[float, float, float]) -> npt.NDArray
```

**Explanation:** Create a 4x4 transformation matrix from quaternion and translation.

**Parameters:**
- `quaternion`: `npt.NDArray | list[float] | tuple[float, float, float, float]` — Rotation quaternion [x,y,z,w]
- `translation`: `npt.NDArray | list[float] | tuple[float, float, float]` — 3D translation vector

**Returns:** `npt.NDArray` — 4x4 homogeneous transformation matrix

**Implementation Details:**
- Key calls: `r.as_matrix`, `np.eye`, `Rotation.from_quat`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/annotators/icp_pose_refinement.py:212 (ICPPoseRefinementAnnotator.compute)`, `robokudo/src/robokudo/annotators/object_pose_visualizer.py:75 (ObjectPoseVisualizer.update)`, `robokudo/src/robokudo/annotators/tsdf_annotator.py:264 (TSDFAnnotator.compute)`, `robokudo/src/robokudo/utils/annotator_helper.py:58 (transform_pose_from_camera_to_world)`, `robokudo/src/robokudo/utils/annotator_helper.py:87 (transform_pose_from_world_to_camera)`, `robokudo/src/robokudo/utils/transform.py:142 (get_transform_matrix_for_rotation_around_axis)`
- Test references: `test/robokudo_test/test_foundation_pose.py:348 (annotation_matrix)`, `test/robokudo_test/test_foundation_pose.py:705 (test_pose_annotation_reaches_the_world_through_the_camera_pose_of_the_cas)`, `test/robokudo_test/test_utils_transforms.py:194 (TestUtilsTransforms.test_get_transform_matrix_from_q_valid_rotations)`, `test/robokudo_test/test_utils_transforms.py:205 (TestUtilsTransforms.test_get_transform_matrix_from_q_valid_translations)`, `test/robokudo_test/test_utils_transforms.py:218 (TestUtilsTransforms.test_get_transform_matrix_from_q_invalid_quaternion)`

### `get_rotation_matrix_from_euler_angles`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L164-L176`](../../../../../../robokudo/src/robokudo/utils/transform.py#L164-L176) (13 LOC)

```python
def get_rotation_matrix_from_euler_angles(x: float, y: float, z: float) -> npt.NDArray
```

**Explanation:** Create a 3x3 rotation matrix from Euler angles.

> **Note:**
   Applies rotations in X,Y,Z order.

**Parameters:**
- `x`: `float` — Rotation around X axis in radians
- `y`: `float` — Rotation around Y axis in radians
- `z`: `float` — Rotation around Z axis in radians

**Returns:** `npt.NDArray` — 3x3 rotation matrix

**Implementation Details:**
- Key calls: `Rotation.from_euler('xyz', [x, y, z]).as_matrix`, `Rotation.from_euler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:538 (StaticObjectDetectorAnnotator.get_rotation_list_based_on_parameters)`
- Test references: `test/robokudo_test/test_utils_transforms.py:469 (TestUtilsTransforms.test_get_rotation_matrix_from_euler_angles)`

### `get_rotation_matrix_from_q`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L179-L186`](../../../../../../robokudo/src/robokudo/utils/transform.py#L179-L186) (8 LOC)

```python
def get_rotation_matrix_from_q(quaternion: npt.NDArray) -> npt.NDArray
```

**Explanation:** Create a 3x3 rotation matrix from quaternion.

**Parameters:**
- `quaternion`: `npt.NDArray` — Rotation quaternion [x,y,z,w]

**Returns:** `npt.NDArray` — 3x3 rotation matrix

**Implementation Details:**
- Key calls: `Rotation.from_quat(quaternion).as_matrix`, `Rotation.from_quat`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/math_helper.py:294 (intersecting_cuboids)`, `robokudo/src/robokudo/utils/type_conversion.py:140 (get_transform_matrix_from_pose_annotation)`

### `get_quaternion_from_rotation_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L189-L200`](../../../../../../robokudo/src/robokudo/utils/transform.py#L189-L200) (12 LOC)

```python
def get_quaternion_from_rotation_matrix(rotation_matrix: npt.NDArray) -> npt.NDArray
```

**Explanation:** Convert a 3x3 rotation matrix to quaternion.

**Parameters:**
- `rotation_matrix`: `npt.NDArray` — 3x3 rotation matrix

**Returns:** `npt.NDArray` — Rotation quaternion [x,y,z,w]

**Implementation Details:**
- Key calls: `Rotation.from_matrix(T).as_quat`, `Rotation.from_matrix`, `np.eye`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_pose_bb.py:267 (ClusterPoseBBAnnotator.update)`, `robokudo/src/robokudo/annotators/cluster_pose_pca.py:138 (ClusterPosePCAAnnotator.update)`, `robokudo/src/robokudo/annotators/static_object_detector.py:541 (StaticObjectDetectorAnnotator.get_rotation_list_based_on_parameters)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:398 (CylinderFitAdapter.to_annotation)`, `robokudo/src/robokudo/utils/shape_estimator_adapters.py:491 (CuboidFitAdapter.to_annotation)`
- Test references: `test/robokudo_test/test_utils_transforms.py:233 (TestUtilsTransforms.test_get_quaternion_from_rotation_matrix)`, `test/robokudo_test/test_utils_transforms.py:240 (TestUtilsTransforms.test_get_quaternion_from_rotation_matrix_invalid_rotation_matrix)`, `test/robokudo_test/test_utils_transforms.py:260 (TestUtilsTransforms.test_get_quaternion_from_transform_matrix_invalid_rotation_matrix)`

### `get_quaternion_from_transform_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L203-L210`](../../../../../../robokudo/src/robokudo/utils/transform.py#L203-L210) (8 LOC)

```python
def get_quaternion_from_transform_matrix(transform_matrix: npt.NDArray) -> npt.NDArray
```

**Explanation:** Extract quaternion from 4x4 transformation matrix.

**Parameters:**
- `transform_matrix`: `npt.NDArray` — 4x4 homogeneous transformation matrix

**Returns:** `npt.NDArray` — Rotation quaternion [x,y,z,w]

**Implementation Details:**
- Key calls: `Rotation.from_matrix(transform_matrix[:3, :3]).as_quat`, `Rotation.from_matrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/icp_pose_refinement.py:305 (ICPPoseRefinementAnnotator.compute)`, `robokudo/src/robokudo/utils/annotator_helper.py:65 (transform_pose_from_camera_to_world)`, `robokudo/src/robokudo/utils/annotator_helper.py:93 (transform_pose_from_world_to_camera)`
- Test references: `test/robokudo_test/test_utils_transforms.py:253 (TestUtilsTransforms.test_get_quaternion_from_transform_matrix)`

### `get_translation_from_transform_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L213-L220`](../../../../../../robokudo/src/robokudo/utils/transform.py#L213-L220) (8 LOC)

```python
def get_translation_from_transform_matrix(transform_matrix: npt.NDArray) -> npt.NDArray
```

**Explanation:** Extract translation from 4x4 transformation matrix.

**Parameters:**
- `transform_matrix`: `npt.NDArray` — 4x4 homogeneous transformation matrix

**Returns:** `npt.NDArray` — 3D translation vector [x,y,z]

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/icp_pose_refinement.py:302 (ICPPoseRefinementAnnotator.compute)`, `robokudo/src/robokudo/utils/annotator_helper.py:67 (transform_pose_from_camera_to_world)`, `robokudo/src/robokudo/utils/annotator_helper.py:95 (transform_pose_from_world_to_camera)`, `robokudo/src/robokudo/utils/o3d_helper.py:111 (create_oriented_bounding_box)`
- Test references: `test/robokudo_test/test_utils_transforms.py:269 (TestUtilsTransforms.test_get_translation_from_transform_matrix)`

### `get_rotation_from_transform_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L223-L230`](../../../../../../robokudo/src/robokudo/utils/transform.py#L223-L230) (8 LOC)

```python
def get_rotation_from_transform_matrix(transform_matrix: npt.NDArray) -> npt.NDArray
```

**Explanation:** Extract rotation matrix from 4x4 transformation matrix.

**Parameters:**
- `transform_matrix`: `npt.NDArray` — 4x4 homogeneous transformation matrix

**Returns:** `npt.NDArray` — 3x3 rotation matrix

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/o3d_helper.py:112 (create_oriented_bounding_box)`
- Test references: `test/robokudo_test/test_utils_transforms.py:282 (TestUtilsTransforms.test_get_rotation_from_transform_matrix)`

### `get_transform_from_plane_equation`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L233-L270`](../../../../../../robokudo/src/robokudo/utils/transform.py#L233-L270) (38 LOC)

```python
def get_transform_from_plane_equation(plane_equation: npt.NDArray) -> npt.NDArray
```

**Explanation:** Builds a 4x4 homogeneous transform matrix aligning the local Z-axis with the plane `a*x + b*y + c*z + d = 0` and placing its origin at the closest point on the plane `(-d / ||n||) * unit_normal`. Handles near-vertical normals (`sqrt(nx^2 + ny^2) < 1e-6`) with the identity rotation, constructs an analytical orthonormal basis from `(un_x, un_y, un_z)` otherwise, and returns `get_transform_matrix(inv(plane_rotation), plane_translation)`.

**Contract (Docstring):** Create transformation matrix from plane equation.

Creates a transformation that aligns with the plane defined by ax + by + cz + d = 0.
The transformation's Z axis aligns with the plane normal.

**Parameters:**
- `plane_equation`: `npt.NDArray` — Plane coefficients [a,b,c,d]

**Returns:** `npt.NDArray` — 4x4 homogeneous transformation matrix

**Implementation Details:**
- Key calls: `get_transform_matrix`, `np.linalg.inv`, `np.eye`, `np.array`, `math.sqrt`, `np.linalg.norm`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/annotators/plane.py:192 (PlaneAnnotator.compute)`
- Test references: `test/robokudo_test/test_utils_transforms.py:492 (TestUtilsTransforms.test_get_transform_from_plane_equation)`

### `construct_rotation_matrix`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/transform.py:L273-L308`](../../../../../../robokudo/src/robokudo/utils/transform.py#L273-L308) (36 LOC)

```python
def construct_rotation_matrix(pose_orientation: npt.NDArray, axis_order: tuple[int, int, int]) -> npt.NDArray
```

**Explanation:** Constructs a right-handed 3x3 rotation matrix by permuting columns of `pose_orientation` according to `axis_order` (a 3-tuple of indices from `{0, 1, 2}`). Validates length and index membership (`ValueError`), copies the first two requested basis columns directly, and computes the third column as their cross product `cross(col[axis_order[0]], col[axis_order[1]])` to guarantee orthogonality and proper handedness.

**Contract (Docstring):** Construct rotation matrix with reordered axes.

Creates a rotation matrix by reordering the axes from an input orientation.
Useful for switching coordinate axes, e.g. exchanging Z with X axis.

> **Note:**
   The third axis is computed as cross product of first two to ensure orthogonality.

**Parameters:**
- `pose_orientation`: `npt.NDArray` — Input 3x3 rotation matrix
- `axis_order`: `tuple[int, int, int]` — Tuple [a,b,c] specifying axis order (0=X, 1=Y, 2=Z)

**Returns:** `npt.NDArray` — Reordered 3x3 rotation matrix

**Implementation Details:**
- Key calls: `enumerate`, `np.cross`, `np.zeros`, `set(axis_order).issubset`, `set`, `ValueError`, `len`
- Raises: `ValueError` (If axis order contains invalid elements (not 0, 1, 2) or does not have exactly 3 elements.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/cluster_pose_bb.py:134 (ClusterPoseBBAnnotator.adjust_bb_orientation_by_bb_size)`
- Test references: `test/robokudo_test/test_utils_transforms.py:552 (TestUtilsTransforms.test_construct_rotation_matrix)`, `test/robokudo_test/test_utils_transforms.py:565 (TestUtilsTransforms.test_construct_rotation_matrix_invalid_axis_order)`

### `get_rotation_matrix_from_direction_vector`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/transform.py:L311-L343`](../../../../../../robokudo/src/robokudo/utils/transform.py#L311-L343) (33 LOC)

```python
def get_rotation_matrix_from_direction_vector(direction: npt.NDArray, up_hint: npt.NDArray=np.array([0, 0, 1])) -> npt.NDArray
```

**Explanation:** Constructs a right-handed 3x3 rotation matrix whose X-axis aligns with `direction` and whose Y/Z axes are derived using `up_hint` (default `[0, 0, 1]`). Raises `ValueError` for a zero-length direction vector, switches `up_hint` to `[0, 1, 0]` if `|dot(x_axis, up_hint)| > 0.99` to avoid collinearity, derives normalized `z_axis = cross(x_axis, up_hint)` and `y_axis = cross(z_axis, x_axis)`, and stacks `(x_axis, y_axis, z_axis)` as columns (currently `TEST_ONLY`).

**Contract (Docstring):** Construct a rotation matrix whose x-axis points along the given direction.

The y and z axes are constructed using an up vector hint.

**Parameters:**
- `direction`: `npt.NDArray` — A 3D vector representing the direction.
- `up_hint`: `npt.NDArray` = `np.array([0, 0, 1])` — A 3D vector hinting the up direction, default is [0, 0, 1].

**Returns:** `npt.NDArray` — A 3x3 rotation matrix.

**Implementation Details:**
- Key calls: `np.column_stack`, `np.linalg.norm`, `np.cross`, `abs`, `np.dot`, `np.array`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/robokudo_test/test_utils_transforms.py:580 (TestUtilsTransforms.test_get_rotation_matrix_from_direction_vector)`, `test/robokudo_test/test_utils_transforms.py:588 (TestUtilsTransforms.test_get_rotation_matrix_from_direction_vector_invalid_vector)`
