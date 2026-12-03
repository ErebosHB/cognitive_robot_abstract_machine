[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.ros_camera_without_depth_interface`

- **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py) (319 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ROSCameraWithoutDepthInterface`, a ROS 2 RGB-only camera driver synchronizing color images and `CameraInfo` via `ApproximateTimeSynchronizer`. Supports discrete 90° CCW/CW and 180° image rotation while analytically transforming camera intrinsics (`K`) and tangential lens distortion coefficients (`p1, p2`).

> **Module docstring:** ROS camera interface for RGB-only cameras in RoboKudo.

This module provides an interface for ROS cameras that only provide RGB images
without depth information. It supports:

* Synchronized RGB image and camera info subscription
* Image rotation with intrinsics adjustment
* Transform lookup between camera and world frames
* Thread-safe data handling

The module is used for cameras like:

* Hand cameras on robotic arms
* Standard USB cameras with ROS drivers
* Network cameras with ROS interfaces

## Contents

- **Classes:** [`ROSCameraWithoutDepthInterface`](#class-roscamerawithoutdepthinterface) (7 methods)

## Classes

### Class `ROSCameraWithoutDepthInterface`

**Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L52-L319`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L52-L319) | **Bases:** `ROSCameraInterface` | **Class references:** 0 prod, 10 test

A ROS camera interface for RGB-only cameras.

This class handles cameras that provide only RGB images without depth data. It
synchronizes RGB images with camera calibration information and supports image
rotation with proper intrinsics adjustment.

#### `ROSCameraWithoutDepthInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L61-L99`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L61-L99) (39 LOC)

```python
def __init__(self, camera_config: Any) -> None
```

**Explanation:** Initializes an RGB-only ROS camera interface on top of `ROSCameraInterface` by subscribing to `camera_config.topic_color` (`Image`) and `camera_config.topic_camera_info` (`CameraInfo`) via `message_filters.Subscriber`. Registers `self.callback` on an `ApproximateTimeSynchronizer` (`queue_size=10`, `slop=0.4`) and sets `self.color_to_depth_ratio` to the identity `ColorToDepthRatio()` since no depth stream is present.

**Contract (Docstring):** Initialize the RGB-only camera interface.

Sets up ROS subscribers and synchronization for RGB image and camera info
topics. Also initializes internal data structures and thread safety.

**Parameters:**
- `camera_config`: `Any` — Configuration for the camera interface

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.camera_info_subscriber`, `self.color_subscriber`, `self.color_to_depth_ratio`
- Key calls: `logger.info`, `ColorToDepthRatio`, `synchronizer.registerCallback`, `message_filters.ApproximateTimeSynchronizer`, `message_filters.Subscriber`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.ROSCameraInterface.__init__, robokudo.io.camera_interface.CameraInterface.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.ROSCameraInterface.__init__`, `robokudo.io.camera_interface.CameraInterface.__init__`

#### `ROSCameraWithoutDepthInterface.rotate_camera_intrinsics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L101-L160`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L101-L160) (60 LOC)

```python
def rotate_camera_intrinsics(self, *, intrinsic_matrix: npt.NDArray, image_size: tuple[int, int], rotation: ImageRotation=ImageRotation.COUNTERCLOCKWISE_90) -> tuple[npt.NDArray, tuple[int, int]]
```

**Explanation:** Transforms a 3x3 pinhole intrinsic matrix `K` and `(width, height)` image dimensions to account for a 90-degree counterclockwise, 90-degree clockwise, or 180-degree (`ImageRotation.HALF_TURN`) image rotation. Swaps `fx`/`fy` and dimensions for quarter-turns while remapping principal point coordinates `(cx, cy)` against `width - 1.0` or `height - 1.0` according to the pixel-coordinate permutation, returning `(rotated_intrinsics, new_size)`. Raises `UnsupportedImageRotation` for any unrecognized rotation enum value.

**Contract (Docstring):** Adjust camera intrinsics matrix for image rotation.

Computes the new camera intrinsics matrix and image dimensions after applying a
rotation to the image. Supports 90° counter-clockwise, 90° clockwise, and 180°
rotations.

**Parameters:**
- `intrinsic_matrix`: `npt.NDArray` — Original camera intrinsic matrix of shape (3, 3)
- `image_size`: `tuple[int, int]` — Original image dimensions as (width, height)
- `rotation`: `ImageRotation` = `ImageRotation.COUNTERCLOCKWISE_90` — Rotation applied to the image.

**Returns:** `tuple[npt.NDArray, tuple[int, int]]` — Tuple of (new intrinsics matrix, new image dimensions)

**Implementation Details:**
- Key calls: `np.array`, `UnsupportedImageRotation`
- Raises: `UnsupportedImageRotation` (If the image rotation is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:233 (ROSCameraWithoutDepthInterface.rotate_image_and_intrinsics)`
- Test references: `test/robokudo_test/test_image_rotation.py:83 (test_intrinsics_reject_unsupported_rotation)`

#### `ROSCameraWithoutDepthInterface.rotate_camera_distortion`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L163-L205`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L163-L205) (43 LOC)

```python
@staticmethod
def rotate_camera_distortion(*, coefficients: Sequence[float], distortion_model: str, rotation: ImageRotation) -> tuple[float, ...]
```

**Explanation:** Re-expresses ROS lens distortion coefficients in the axis convention of a rotated image. For distortion models without tangential terms (`plumb_bob` and `rational_polynomial` excluded), it returns the original tuple unchanged; otherwise it requires at least 4 coefficients (raising `InvalidCameraObservation` if missing) and rotates the tangential pair `(p1, p2)` at indices 2 and 3 into `(-p2, p1)` for 90° CCW, `(p2, -p1)` for 90° CW, or `(-p1, -p2)` for 180°. Raises `UnsupportedImageRotation` if `rotation` is not a valid `ImageRotation` member.

**Contract (Docstring):** Express lens distortion in the rotated image-axis convention.

**Parameters:**
- `coefficients`: `Sequence[float]` — ROS distortion coefficients for the original image.
- `distortion_model`: `str` — ROS distortion model name.
- `rotation`: `ImageRotation` — Rotation applied to the delivered image.

**Returns:** `tuple[float, ...]` — Distortion coefficients matching the rotated image axes.

**Implementation Details:**
- Key calls: `tuple`, `list`, `len`, `InvalidCameraObservation`, `UnsupportedImageRotation`
- Raises: `InvalidCameraObservation` (If tangential terms are missing.); `UnsupportedImageRotation` (If the image rotation is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:287 (ROSCameraWithoutDepthInterface.rotate_color_image_and_calibration)`
- Test references: `test/robokudo_test/test_image_rotation.py:66 (test_image_rotation_updates_tangential_distortion)`, `test/robokudo_test/test_image_rotation.py:112 (test_distortion_rejects_unsupported_rotation)`

#### `ROSCameraWithoutDepthInterface.rotate_image_and_intrinsics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L207-L238`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L207-L238) (32 LOC)

```python
def rotate_image_and_intrinsics(self, *, image: npt.NDArray, intrinsic_matrix: npt.NDArray, rotation: ImageRotation=ImageRotation.COUNTERCLOCKWISE_90) -> tuple[npt.NDArray, npt.NDArray, tuple[int, int]]
```

**Explanation:** Applies an OpenCV discrete rotation (`cv2.ROTATE_90_COUNTERCLOCKWISE`, `cv2.ROTATE_90_CLOCKWISE`, or `cv2.ROTATE_180`) to `image` and computes the matching transformed pinhole intrinsic matrix and `(width, height)` tuple via `rotate_camera_intrinsics`. Returns `(rotated_image, rotated_intrinsics, new_size)` and raises `UnsupportedImageRotation` for unsupported rotation modes.

**Contract (Docstring):** Rotate an image and adjust its camera intrinsics accordingly.

**Parameters:**
- `image`: `npt.NDArray` — Input image to rotate
- `intrinsic_matrix`: `npt.NDArray` — Camera intrinsics matrix
- `rotation`: `ImageRotation` = `ImageRotation.COUNTERCLOCKWISE_90` — Rotation applied to the image.

**Returns:** `tuple[npt.NDArray, npt.NDArray, tuple[int, int]]` — Tuple of (rotated image, new intrinsics matrix, new dimensions)

**Implementation Details:**
- Key calls: `self.rotate_camera_intrinsics`, `cv2.rotate`, `UnsupportedImageRotation`
- Raises: `UnsupportedImageRotation` (If the image rotation is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:278 (ROSCameraWithoutDepthInterface.rotate_color_image_and_calibration)`
- Test references: `test/robokudo_test/test_image_rotation.py:30 (test_image_rotation_matches_intrinsics)`, `test/robokudo_test/test_image_rotation.py:96 (test_image_rejects_unsupported_rotation)`

#### `ROSCameraWithoutDepthInterface.callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L241-L258`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L241-L258) (18 LOC)

```python
@called_positionally
def callback(self, color_data: Image, camera_info: CameraInfo | None=None) -> None
```

**Explanation:** Make the synchronized RGB image and camera info messages the latest frame.

> **Note:** A frame arriving while the previous frame is read is dropped.

**Parameters:**
- `color_data`: `Image` — RGB image message
- `camera_info`: `CameraInfo | None` = `None` — Camera calibration info message, defaults to None

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.store_frame`, `CameraFrame.from_messages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:89 (ROSCameraWithoutDepthInterface.__init__)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:1122 (test_rgb_only_reader_keeps_receiving_after_an_undecodable_frame)`

#### `ROSCameraWithoutDepthInterface.rotate_color_image_and_calibration`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L260-L292`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L260-L292) (33 LOC)

```python
def rotate_color_image_and_calibration(self, *, color_image: npt.NDArray, camera_info: CameraInfo, rotation: ImageRotation) -> npt.NDArray
```

**Explanation:** Rotates `color_image` by `rotation` via `rotate_image_and_intrinsics` and mutates `camera_info` in place so its calibration remains geometrically consistent with the rotated frame. Updates `camera_info.width`, `camera_info.height`, flattened `camera_info.k`, and tangential-adjusted `camera_info.d` (via `rotate_camera_distortion`), returning the rotated image array.

**Contract (Docstring):** Rotate `color_image` and adapt the image size, intrinsics and distortion of
`camera_info` to the rotated image.

**Parameters:**
- `color_image`: `npt.NDArray` — The color image `camera_info` calibrates.
- `camera_info`: `CameraInfo` — The calibration, changed in place.
- `rotation`: `ImageRotation` — Rotation applied to the image.

**Returns:** `npt.NDArray` — The rotated color image.

**Implementation Details:**
- Key calls: `self.rotate_camera_distortion`, `rotated_intrinsics.flatten`, `self.rotate_image_and_intrinsics`, `np.array(camera_info.k).reshape`, `np.array`
- Raises: `UnsupportedImageRotation` (If the image rotation is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:308 (ROSCameraWithoutDepthInterface.set_data)`

#### `ROSCameraWithoutDepthInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:L294-L319`](../../../../../../robokudo/src/robokudo/io/ros_camera_without_depth_interface.py#L294-L319) (26 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Thread-safely transfers the most recently synchronized RGB frame into `cas` under `self.lock`, returning immediately if `_has_new_data` is `False`. If `camera_config.rotate_image` is configured, rotates `color_image` and mutates `frame.camera_info` in place via `rotate_color_image_and_calibration`; then writes `CASViews.COLOR_IMAGE`, `None` for `CASViews.DEPTH_IMAGE`, an identity `ColorToDepthRatio()`, publishes the semantic `CameraObservation` via `store_latest_frame_observation`, and clears `_has_new_data`.

**Contract (Docstring):** Put the latest color image and camera observation into the CAS, rotating the
image and adapting its calibration if a rotation is configured.

**Parameters:**
- `cas`: `CAS` — Common Analysis Structure to update
- `world`: `World` — The world perception perceives into

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_new_data`
- Key calls: `self.rotate_color_image_and_calibration`, `cas.set`, `ColorToDepthRatio`, `self.store_latest_frame_observation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:532 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:571 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:608 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:644 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:680 (test_rgb_only_reader_stores_camera_observation)` (+3 more)
