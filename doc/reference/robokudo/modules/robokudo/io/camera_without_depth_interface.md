[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.camera_without_depth_interface`

- **Source:** [`robokudo/src/robokudo/io/camera_without_depth_interface.py`](../../../../../../robokudo/src/robokudo/io/camera_without_depth_interface.py) (244 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `OpenCVCameraWithoutDepthInterface` (and related RGB-only interfaces) for ingesting USB webcams, video files, network streams, or static image files via `cv2.VideoCapture` with configurable loop playback, contrast normalization, and synthetic calibration metadata.

> **Module docstring:** OpenCV camera interface for RGB-only devices in RoboKudo.

This module provides an interface for OpenCV-compatible cameras and video sources
that only provide RGB data without depth information. It supports:

* Live camera streams
* Video file playback
* Single image loading
* Contrast/brightness normalization
* Configurable looping behavior

The module is used for:

* USB webcams
* IP cameras
* Video file playback
* Image sequence processing

## Contents

- **Classes:** [`OpenCVCameraWithoutDepthInterface`](#class-opencvcamerawithoutdepthinterface) (3 methods)

## Classes

### Class `OpenCVCameraWithoutDepthInterface`

**Source:** [`robokudo/src/robokudo/io/camera_without_depth_interface.py:L52-L244`](../../../../../../robokudo/src/robokudo/io/camera_without_depth_interface.py#L52-L244) | **Bases:** `CameraInterface` | **Class references:** 2 prod, 2 test

An openCV camera without depth information.

An OpenCV-based interface for RGB-only cameras and video sources.

This class handles various types of RGB input sources through OpenCV:
* Live camera feeds (USB webcams, IP cameras)
* Video file playback
* Single image or image sequence loading

Supports features like:
* Automatic input type detection
* Configurable frame looping
* Image normalization
* Static camera calibration

#### `OpenCVCameraWithoutDepthInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/camera_without_depth_interface.py:L70-L119`](../../../../../../robokudo/src/robokudo/io/camera_without_depth_interface.py#L70-L119) (50 LOC)

```python
def __init__(self, camera_config: Any) -> None
```

**Explanation:** Opens `cv2.VideoCapture(camera_config.device, camera_config.api_preference)` (raising `IOError` if opening fails), classifies the stream as `TYPE_VIDEO`, `TYPE_CAMERA`, or `TYPE_IMAGE` from `CAP_PROP_FRAME_COUNT`, and initializes loop playback counters (`_loop_counter`) and single-image backup storage.

**Contract (Docstring):** Initialize the OpenCV camera interface.

Opens the video capture device and configures stream parameters based on the
input type (camera/video/image).

**Parameters:**
- `camera_config`: `Any` — Configuration for the camera

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._backup_color`, `self._loop_counter`, `self.device_driver_flag`, `self.stream_type`, `self.video_capture`
- Key calls: `logger.info`, `self.video_capture.get`, `self.video_capture.isOpened`, `IOError`, `'Could not open video stream/file:<{}>.'.format`, `cv2.VideoCapture`, `super().__init__`, `super`
- Raises: `IOError` (If video stream/file cannot be opened)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.__init__`

#### `OpenCVCameraWithoutDepthInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_without_depth_interface.py:L121-L136`](../../../../../../robokudo/src/robokudo/io/camera_without_depth_interface.py#L121-L136) (16 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation:** Check if new frame data is available.

For video/camera streams, attempts to grab the next frame. For single images,
checks if backup image is available.

**Returns:** `bool` — True if new data is available, False otherwise

**Implementation Details:**
- Mutates state: `self._has_new_data`
- Key calls: `self.video_capture.grab`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.has_new_data`
- Intra-package callers: `robokudo/src/robokudo/io/camera_without_depth_interface.py:148 (OpenCVCameraWithoutDepthInterface.set_data)`

#### `OpenCVCameraWithoutDepthInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/camera_without_depth_interface.py:L138-L244`](../../../../../../robokudo/src/robokudo/io/camera_without_depth_interface.py#L138-L244) (107 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Retrieves the next frame from `self.video_capture` (or `_backup_color` in single-image loop mode), handles end-of-stream rewinding (`CAP_PROP_POS_FRAMES = 0`) or single-image caching according to `_loop_counter`, optionally applies min-max contrast normalization (`normalize_rgb`), writes color, optional synthetic depth, and `color_to_depth_ratio` to the CAS, and stores an unposed `CameraObservation` (`world_T_camera=None`).

**Contract (Docstring):** Put the next frame of the video, camera or images and its camera data into the
CAS, looping over videos and images and normalizing contrast and brightness if
configured.

**Parameters:**
- `cas`: `CAS` — Common Analysis Structure to update
- `world`: `World` — The world perception perceives into; the camera is registered there without a pose, since its pose is unknown

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._backup_color`, `self._has_new_data`, `self._loop_counter`
- Key calls: `self.store_camera_observation`, `RosCameraModelAdapter.from_camera_info`, `cas.set`, `InvalidCameraObservation`, `CameraDataMissing`, `cv2.normalize`, `self.video_capture.get`, `self.video_capture.set`, `logger.debug`, `'loaded frame {} of {}'.format` (+3 more)
- Raises: `CameraDataMissing`; `InvalidCameraObservation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:532 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:571 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:608 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:644 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:680 (test_rgb_only_reader_stores_camera_observation)` (+3 more)
