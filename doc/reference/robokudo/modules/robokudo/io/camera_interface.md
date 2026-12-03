[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.camera_interface`

- **Source:** [`robokudo/src/robokudo/io/camera_interface.py`](../../../../../../robokudo/src/robokudo/io/camera_interface.py) (976 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 4 classes, 1 top-level functions, 33 total functions/methods (31 active, 0 test-only, 2 unreferenced)

## Overview

Defines the core `CameraInterface` abstraction, `ROSCameraInterface` TF-synchronized base class, `CameraFrame` ROS message decoder, `depth_convert_workaround` compressed-depth decoder, and `KinectCameraInterface` RGB-D subscriber. Handles semantic `Camera` registration and standalone `Connection6DoF` mounting inside `semantic_digital_twin` worlds.

> **Module docstring:** Camera interface module for RoboKudo.

This module provides base classes and implementations for interfacing with
various camera types in RoboKudo. It supports:

* ROS camera interfaces (raw and compressed)
* Kinect-style RGB-D cameras
* Camera calibration handling
* Transform lookups
* Synchronized data acquisition
* Thread-safe operation

The module handles:

* RGB and depth image acquisition
* Camera calibration information
* Camera-to-world transforms
* Data synchronization
* Format conversions

## Contents

- **Top-Level Functions:** [`depth_convert_workaround`](#depth_convert_workaround)
- **Classes:** [`CameraInterface`](#class-camerainterface) (14 methods), [`ROSCameraInterface`](#class-roscamerainterface) (9 methods), [`CameraFrame`](#class-cameraframe) (2 methods), [`KinectCameraInterface`](#class-kinectcamerainterface) (7 methods)

## Top-Level Functions

### `depth_convert_workaround`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L678-L724`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L678-L724) (47 LOC)

```python
def depth_convert_workaround(msg: CompressedImage) -> npt.NDArray
```

**Explanation:** Decodes a ROS `CompressedImage` encoded with `compressedDepth` transport into a uint16 millimeter depth array (raising `UnsupportedDepthCompression`, `CompressedDepthDecodingFailed`, or `UnsupportedDepthEncoding` on invalid payloads). Strips the 12-byte compressedDepth header, decodes raw pixels with `cv2.imdecode`, returns `16UC1` directly, or unpacks `(compfmt, depthQuantA, depthQuantB)` to invert inverse-depth quantization for `32FC1` before converting meters to millimeters.

**Contract (Docstring):** Decode a compressed-depth acquisition into unsigned millimeter samples.

**Parameters:**
- `msg`: `CompressedImage` — Compressed depth image message

**Returns:** `npt.NDArray` — Depth image as numpy array

**Implementation Details:**
- Key calls: `UnsupportedDepthEncoding`, `struct.unpack`, `depth_img_raw.astype`, `(depth_img_scaled * 1000).astype`, `CompressedDepthDecodingFailed`, `cv2.imdecode`, `np.frombuffer`, `UnsupportedDepthCompression`, `compr_type.strip`, `depth_fmt.strip` (+1 more)
- Raises: `CompressedDepthDecodingFailed` (If the image payload cannot be decoded.); `UnsupportedDepthCompression` (If the message uses a different transport.); `UnsupportedDepthEncoding` (If the depth representation is unsupported.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:792 (CameraFrame.from_messages)`
- Test references: `test/robokudo_test/test_compressed_depth.py:45 (test_compressed_depth_preserves_unsigned_samples)`, `test/robokudo_test/test_compressed_depth.py:61 (test_compressed_depth_converts_quantized_meters)`, `test/robokudo_test/test_compressed_depth.py:76 (test_compressed_depth_rejects_other_compression)`, `test/robokudo_test/test_compressed_depth.py:88 (test_compressed_depth_rejects_undecodable_payload)`, `test/robokudo_test/test_compressed_depth.py:100 (test_compressed_depth_rejects_unsupported_encoding)`

## Classes

### Class `CameraInterface`

**Source:** [`robokudo/src/robokudo/io/camera_interface.py:L96-L442`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L96-L442) | **Bases:** `object` | **Class references:** 14 prod, 18 test

Base class for all camera interfaces in RoboKudo.

This class defines the basic interface that all camera implementations must provide.
It handles configuration and data availability tracking.

#### `CameraInterface.standalone_mount_prefix`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L105-L109`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L105-L109) (5 LOC)

```python
@classproperty
def standalone_mount_prefix(cls) -> str
```

**Explanation:** Connection-name prefix reserved for camera bodies created by RoboKudo.

**Returns:** `str` — Returns `'robokudo_camera_mount_'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:286 (CameraInterface._standalone_mount_name)`

#### `CameraInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L111-L124`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L111-L124) (14 LOC)

```python
def __init__(self, camera_config: Any) -> None
```

**Explanation:** Initialize the camera interface.

**Parameters:**
- `camera_config`: `Any` — Configuration for the camera

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_new_data`, `self.camera_config`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `robokudo.io.camera_interface.ROSCameraInterface.__init__`, `robokudo.io.camera_interface.KinectCameraInterface.__init__`, `robokudo.io.camera_without_depth_interface.OpenCVCameraWithoutDepthInterface.__init__`, `robokudo.io.file_reader_interface.FileReaderInterface.__init__`, `robokudo.io.ray_tracing_camera_interface.RayTracingCameraInterface.__init__`, `robokudo.io.ros_camera_without_depth_interface.ROSCameraWithoutDepthInterface.__init__`, `robokudo.io.storage_reader_interface.StorageReaderInterface.__init__`
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:460 (ROSCameraInterface.__init__)`, `robokudo/src/robokudo/io/camera_without_depth_interface.py:79 (OpenCVCameraWithoutDepthInterface.__init__)`, `robokudo/src/robokudo/io/file_reader_interface.py:87 (FileReaderInterface.__init__)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:40 (RayTracingCameraInterface.__init__)`, `robokudo/src/robokudo/io/storage_reader_interface.py:119 (StorageReaderInterface.__init__)`

#### `CameraInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L126-L132`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L126-L132) (7 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation:** Check if new data is available.

**Returns:** `bool` — True if new data is available, False otherwise

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `robokudo.io.camera_interface.ROSCameraInterface.has_new_data`, `robokudo.io.camera_without_depth_interface.OpenCVCameraWithoutDepthInterface.has_new_data`, `robokudo.io.file_reader_interface.FileReaderInterface.has_new_data`, `robokudo.io.ray_tracing_camera_interface.RayTracingCameraInterface.has_new_data`, `robokudo.io.rectified_depth_camera_interface.RectifiedDepthCameraInterface.has_new_data`, `robokudo.io.storage_reader_interface.StorageReaderInterface.has_new_data`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/collection_reader.py:109 (CollectionReaderAnnotator.update)`

#### `CameraInterface.adds_missing_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L134-L141`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L134-L141) (8 LOC)

```python
def adds_missing_camera(self, *, world: World) -> bool
```

**Explanation:** Whether this interface adds its camera to `world` when `world` lacks it.

**Parameters:**
- `world`: `World` — The world perception perceives into.

**Returns:** `bool` — Whether a missing camera body and `Camera` are added.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `robokudo.io.camera_interface.ROSCameraInterface.adds_missing_camera`
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:182 (CameraInterface.bind_world_T_camera)`, `robokudo/src/robokudo/io/camera_interface.py:412 (CameraInterface._register_camera)`

#### `CameraInterface.bind_world_T_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L143-L205`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L143-L205) (63 LOC)

```python
def bind_world_T_camera(self, *, world: World, reference_frame: str, camera_frame: str, world_T_camera: HomogeneousTransformationMatrix) -> HomogeneousTransformationMatrix
```

**Explanation:** Binds a numeric camera pose (`world_T_camera`) to `semantic_digital_twin` bodies in `world` after normalizing ROS frame IDs (raising `CameraFrameIsReferenceFrame` if equal or `UnknownWorldFrameError` if `reference_frame` is absent from a populated world). Leaves externally attached robot cameras untouched, returns a parent-bound matrix without creating a body when `adds_missing_camera` is false, or updates/creates a standalone `Connection6DoF` mount via `_standalone_mount` inside `world.modify_world()`.

**Contract (Docstring):** Bind a sampled camera pose to the bodies of `world`.

A camera another process attached, such as a robot's camera, keeps that
attachment. Any other camera hangs below `reference_frame` at the sampled
pose, unless `world` lacks it and `adds_missing_camera` is false.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `reference_frame`: `str` — Name of the frame the pose is measured against, such as the target frame of a TF lookup; any body of `world`, not only its root.
- `camera_frame`: `str` — Name of the camera frame.
- `world_T_camera`: `HomogeneousTransformationMatrix` — Sampled numeric camera pose.

**Returns:** `HomogeneousTransformationMatrix` — Camera pose bound to the bodies of `world`, without a child frame for a camera that has no body there.

**Implementation Details:**
- Key calls: `world.modify_world`, `HomogeneousTransformationMatrix`, `self._standalone_mount`, `self.adds_missing_camera`, `UnknownWorldFrameError`, `self._find_body_of_frame`, `CameraFrameIsReferenceFrame`, `normalize_ros_frame_id`
- Raises: `CameraFrameIsReferenceFrame` (If both frames are the same.); `FrameNamesSeveralBodies` (If a frame names several bodies.); `UnknownWorldFrameError` (If `world` has a root but no body for `reference_frame`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 8)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:302 (CameraInterface.static_world_T_camera_if_configured)`, `robokudo/src/robokudo/io/camera_interface.py:584 (ROSCameraInterface.world_T_camera_from_tf)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:137 (RayTracingCameraInterface._write_frame_to_cas)`
- Test references: `test/robokudo_test/_perception_world.py:193 (place_camera_of)`, `test/robokudo_test/test_camera_interface_observation.py:318 (test_tf_binding_places_robot_camera_where_tf_located_it)`, `test/robokudo_test/test_camera_interface_observation.py:351 (test_tf_binding_keeps_robot_camera_attached_to_the_world_frame)`, `test/robokudo_test/test_camera_interface_observation.py:855 (test_tf_binding_attaches_existing_camera_root_to_new_reference)`, `test/robokudo_test/test_camera_interface_observation.py:988 (warnings_after_comparing_with_tf)` (+3 more)

#### `CameraInterface._find_body_of_frame`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L208-L220`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L208-L220) (13 LOC)

```python
@staticmethod
def _find_body_of_frame(*, world: World, frame: str) -> Body | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `frame`: `str` — The name of a ROS frame.

**Returns:** `Body | None` — The body of `world` that `frame` names, or None if it names none.

**Implementation Details:**
- Key calls: `len`, `FrameNamesSeveralBodies`, `tuple`, `str`, `find_bodies_for_ros_frame`
- Raises: `FrameNamesSeveralBodies` (If `frame` names several bodies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:174 (CameraInterface.bind_world_T_camera)`, `robokudo/src/robokudo/io/camera_interface.py:175 (CameraInterface.bind_world_T_camera)`, `robokudo/src/robokudo/io/camera_interface.py:380 (CameraInterface._resolve_or_create_camera)`

#### `CameraInterface._standalone_mount`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L222-L266`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L222-L266) (45 LOC)

```python
def _standalone_mount(self, *, world: World, reference_frame: str, camera_frame: str, reference_body: Body | None, camera_body: Body | None) -> Connection6DoF | None
```

**Explanation:** Resolves or creates the adjustable `Connection6DoF` mount connecting `reference_body` to `camera_body` in `world`. Returns the existing mount if RoboKudo created it under the same parent, returns `None` if another subsystem (e.g., robot URDF) already attached the camera, or creates missing bodies and a new standalone `Connection6DoF` inside `world.modify_world()`.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `reference_frame`: `str` — Name of the frame the camera pose is measured against.
- `camera_frame`: `str` — Name of the camera frame.
- `reference_body`: `Body | None` — The body of `reference_frame`, or None if `world` lacks it.
- `camera_body`: `Body | None` — The body of `camera_frame`, or None if `world` lacks it.

**Returns:** `Connection6DoF | None` — The adjustable mount perception places the camera with below the reference frame: the one it created earlier, or a new one, adding the bodies `world` lacks; None if another process attached the camera.

**Implementation Details:**
- Key calls: `world.modify_world`, `Body`, `PrefixedName`, `world.add_body`, `Connection6DoF.create_with_dofs`, `self._standalone_mount_name`, `world.add_connection`, `self.is_mounted_standalone`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:187 (CameraInterface.bind_world_T_camera)`

#### `CameraInterface.is_mounted_standalone`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L269-L278`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L269-L278) (10 LOC)

```python
@classmethod
def is_mounted_standalone(cls, *, camera_body: Body) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `camera_body`: `Body`

**Returns:** `bool` — Whether `camera_body` hangs on the adjustable mount perception created for it, rather than on an attachment another process made.

**Implementation Details:**
- Key calls: `cls._standalone_mount_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:247 (CameraInterface._standalone_mount)`, `robokudo/src/robokudo/io/camera_interface.py:609 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`

#### `CameraInterface._standalone_mount_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L281-L287`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L281-L287) (7 LOC)

```python
@staticmethod
def _standalone_mount_name(*, camera_body: Body) -> PrefixedName
```

**Explanation:** Identify the adjustable mount created for one standalone camera.

**Parameters:**
- `camera_body`: `Body`

**Returns:** `PrefixedName` — Returns `PrefixedName(name=f'{CameraInterface.standalone_mount_prefix}{camera_body.id}')`.

**Implementation Details:**
- Key calls: `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:263 (CameraInterface._standalone_mount)`, `robokudo/src/robokudo/io/camera_interface.py:277 (CameraInterface.is_mounted_standalone)`, `robokudo/src/robokudo/io/camera_interface.py:427 (CameraInterface._register_camera)`

#### `CameraInterface.static_world_T_camera_if_configured`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L289-L307`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L289-L307) (19 LOC)

```python
def static_world_T_camera_if_configured(self, *, world: World, camera_frame: str) -> HomogeneousTransformationMatrix | None
```

**Explanation:** Return the configured static camera pose bound to `world`.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `camera_frame`: `str` — Optical frame identifying the camera in `world`.

**Returns:** `HomogeneousTransformationMatrix | None` — Camera pose in the configured world frame, or `None` if disabled.

**Implementation Details:**
- Key calls: `self.bind_world_T_camera`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/file_reader_interface.py:264 (RGBDFileReaderInterface.set_data)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:401 (RectifiedDepthCameraInterface._store_rectified_frame)`
- Test references: `test/robokudo_test/test_collection_reader.py:268 (PlacesItsFixedCamera.set_data)`

#### `CameraInterface.store_camera_observation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L309-L355`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L309-L355) (47 LOC)

```python
def store_camera_observation(self, *, cas: CAS, world: World, camera_model: PinholeCameraModel, camera_frame: str, timestamp_nanoseconds: int, modalities: tuple[CameraModality, ...], world_T_camera: HomogeneousTransformationMatrix | None) -> None
```

**Explanation:** Normalizes `camera_frame`, resolves or constructs the semantic `Camera` annotation via `_resolve_or_create_camera`, ensures `world_T_camera.child_frame` matches `camera.root`, registers the camera in `world` (`_register_camera`), and stores the resulting `CameraObservation` on `cas.camera_observation`.

**Contract (Docstring):** Store semantic identity and effective calibration for a camera frame.

**Parameters:**
- `cas`: `CAS` — CAS receiving the observation.
- `world`: `World` — The world perception perceives into.
- `camera_model`: `PinholeCameraModel` — Effective calibration of the delivered image.
- `camera_frame`: `str` — Optical frame associated with the calibration.
- `timestamp_nanoseconds`: `int` — Acquisition time in nanoseconds since the epoch.
- `modalities`: `tuple[CameraModality, ...]` — Kinds of image data delivered by the interface.
- `world_T_camera`: `HomogeneousTransformationMatrix | None` — Sampled camera pose, if available.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._register_camera`, `observation.copy_with_world_T_camera`, `HomogeneousTransformationMatrix`, `CameraObservation`, `self._resolve_or_create_camera`, `normalize_ros_frame_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 7)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:652 (ROSCameraInterface.store_latest_frame_observation)`, `robokudo/src/robokudo/io/camera_without_depth_interface.py:234 (OpenCVCameraWithoutDepthInterface.set_data)`, `robokudo/src/robokudo/io/file_reader_interface.py:267 (RGBDFileReaderInterface.set_data)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:130 (RayTracingCameraInterface._write_frame_to_cas)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:408 (RectifiedDepthCameraInterface._store_rectified_frame)`
- Test references: `test/robokudo_test/_perception_world.py:186 (place_camera_of)`, `test/robokudo_test/test_camera_interface_observation.py:281 (test_ros_frame_alias_reuses_robot_optical_body)`, `test/robokudo_test/test_camera_interface_observation.py:378 (test_mismatched_pose_child_is_rejected_at_acquisition)`, `test/robokudo_test/test_camera_interface_observation.py:417 (test_camera_observation_reuses_camera_rooted_in_stream_frame)`, `test/robokudo_test/test_camera_interface_observation.py:446 (test_camera_observation_creates_standalone_camera_without_world_pose)` (+2 more)

#### `CameraInterface._resolve_or_create_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L357-L399`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L357-L399) (43 LOC)

```python
def _resolve_or_create_camera(self, *, world: World, camera_frame: str, camera_model: PinholeCameraModel, modalities: tuple[CameraModality, ...]) -> Camera
```

**Explanation:** Looks up the `Body` matching normalized `camera_frame` in `world` (constructing an unregistered `Body` if absent) and checks existing `Camera` semantic annotations targeting that body. Raises `CameraAnnotationAmbiguous` if multiple cameras annotate the same body, returns the existing `Camera` if present, or constructs a new `Camera` carrying `camera_model` and `modalities`.

**Contract (Docstring):** Resolve the camera annotating the body of the stream frame, or construct an
unregistered camera for that body, or for a new standalone body if `world`
lacks one.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `camera_frame`: `str` — Optical frame associated with the image stream.
- `camera_model`: `PinholeCameraModel` — First trustworthy calibration for a new camera.
- `modalities`: `tuple[CameraModality, ...]` — Kinds of image data produced by a new camera.

**Returns:** `Camera` — Camera annotation representing the physical image source.

**Implementation Details:**
- Key calls: `Camera`, `PrefixedName`, `len`, `CameraAnnotationAmbiguous`, `tuple`, `str`, `world.get_semantic_annotations_by_type`, `Body`, `self._find_body_of_frame`, `normalize_ros_frame_id`
- Raises: `CameraAnnotationAmbiguous` (If several cameras annotate the body of the stream frame.); `FrameNamesSeveralBodies` (If the stream frame names several bodies.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:332 (CameraInterface.store_camera_observation)`

#### `CameraInterface._register_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L401-L430`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L401-L430) (30 LOC)

```python
def _register_camera(self, *, world: World, camera: Camera) -> None
```

**Explanation:** Registers a semantic `Camera` in `world` if it is not already registered and `adds_missing_camera(world=world)` is `True`. Inside `world.modify_world()`, adds an unattached `camera.root` body, connects it to `world.root` with an unconstrained standalone `Connection6DoF` if `world` already has a root, and calls `world.add_semantic_annotation(camera)`.

**Contract (Docstring):** Register a validated stream camera and connect a new optical root to `world`.

Nothing is registered when `adds_missing_camera` is false.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `camera`: `Camera` — Semantic camera whose observation has passed frame validation.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_body`, `world.add_connection`, `Connection6DoF.create_with_dofs`, `self._standalone_mount_name`, `world.add_semantic_annotation`, `self.adds_missing_camera`, `world.find_world_entity_with_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:354 (CameraInterface.store_camera_observation)`

#### `CameraInterface.set_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L432-L442`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L432-L442) (11 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> bool | None
```

**Explanation:** Populate the CAS with one acquisition, placing the camera in `world`.

Return `False` when an acquisition is discarded; `None` or `True`
indicates successful delivery.

**Parameters:**
- `cas`: `CAS` — The CAS where the data should be placed in
- `world`: `World` — The world perception perceives into

**Returns:** `bool | None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 9)
- Overridden by: `robokudo.io.camera_interface.KinectCameraInterface.set_data`, `robokudo.io.camera_without_depth_interface.OpenCVCameraWithoutDepthInterface.set_data`, `robokudo.io.file_reader_interface.RGBDFileReaderInterface.set_data`, `robokudo.io.ray_tracing_camera_interface.RayTracingCameraInterface.set_data`, `robokudo.io.rectified_depth_camera_interface.RectifiedDepthCameraInterface.set_data`, `robokudo.io.ros_camera_without_depth_interface.ROSCameraWithoutDepthInterface.set_data`, `robokudo.io.storage_reader_interface.StorageReaderInterface.set_data`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/annotators/collection_reader.py:132 (CollectionReaderAnnotator.update)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:532 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:571 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:608 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:644 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:680 (test_rgb_only_reader_stores_camera_observation)` (+4 more)

### Class `ROSCameraInterface`

**Source:** [`robokudo/src/robokudo/io/camera_interface.py:L445-L675`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L445-L675) | **Bases:** `CameraInterface` | **Class references:** 5 prod, 21 test

Base class for ROS-based camera interfaces.

This class extends the base camera interface with ROS-specific functionality like
transform lookups and camera intrinsics handling.

#### `ROSCameraInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L453-L503`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L453-L503) (51 LOC)

```python
def __init__(self, camera_config: TfComponent, node: Node | None=None) -> None
```

**Explanation:** Initializes a ROS-backed camera interface by acquiring a ROS 2 `Node` (either passed in or via `ROSNodeRegistry().get()`), normalizing `tf_from`/`tf_to` frame names when `lookup_viewpoint` is enabled, initializing `latest_frame`, a thread `Lock`, and—when `lookup_viewpoint` is true—a `TFWrapper` for TF2 queries.

**Contract (Docstring):** Initialize the ROS camera interface.

**Parameters:**
- `camera_config`: `TfComponent` — Configuration for the ROS camera
- `node`: `Node | None` = `None` — A ROS node for transform lookups

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._world_T_camera`, `self.latest_frame`, `self.lock`, `self.lookup_viewpoint`, `self.node`, `self.tf_from`, `self.tf_to`, `self.tf_wrapper`
- Key calls: `TFWrapper`, `Lock`, `normalize_ros_frame_id`, `ROSNodeRegistry().get`, `ROSNodeRegistry`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.__init__`
- Overridden by: `robokudo.io.camera_interface.KinectCameraInterface.__init__`, `robokudo.io.ros_camera_without_depth_interface.ROSCameraWithoutDepthInterface.__init__`
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:826 (KinectCameraInterface.__init__)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:280 (RectifiedDepthCameraInterface.__post_init__)`, `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:70 (ROSCameraWithoutDepthInterface.__init__)`

#### `ROSCameraInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L505-L517`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L505-L517) (13 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation:** Check `CameraInterface.has_new_data`, dropping a new frame for which TF
provides no camera pose at its acquisition time as `lookup_transform`
waits for it.

**Returns:** `bool` — True if new data is available, False otherwise

**Implementation Details:**
- Mutates state: `self._has_new_data`
- Key calls: `self.lookup_transform`, `Time.from_msg`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.has_new_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `robokudo.io.camera_interface.CameraInterface.has_new_data`
- Overridden by: `robokudo.io.rectified_depth_camera_interface.RectifiedDepthCameraInterface.has_new_data`
- Test references: `test/robokudo_test/test_kinect_camera_interface.py:196 (read_frame)`, `test/robokudo_test/test_kinect_camera_interface.py:248 (TestCameraPoseAtAcquisitionTime.test_frame_without_a_camera_pose_is_dropped)`, `test/robokudo_test/test_kinect_camera_interface.py:256 (TestCameraPoseAtAcquisitionTime.test_frame_replacing_a_checked_frame_is_placed_at_its_own_pose)`

#### `ROSCameraInterface.store_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L519-L529`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L519-L529) (11 LOC)

```python
def store_frame(self, *, frame: CameraFrame) -> None
```

**Explanation:** Make `frame` the latest frame, or drop it while the latest frame is read.

**Parameters:**
- `frame`: `CameraFrame`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_new_data`, `self.latest_frame`
- Key calls: `self.lock.release`, `self.lock.acquire`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:946 (KinectCameraInterface.callback)`, `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:254 (ROSCameraWithoutDepthInterface.callback)`

#### `ROSCameraInterface.adds_missing_camera`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L531-L539`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L531-L539) (9 LOC)

```python
def adds_missing_camera(self, *, world: World) -> bool
```

**Explanation:** Unlike `CameraInterface.adds_missing_camera`, leave a camera located
through TF to the processes `world` is synchronized with.

**Parameters:**
- `world`: `World` — The world perception perceives into.

**Returns:** `bool` — Whether a missing camera body and `Camera` are added.

**Implementation Details:**
- Key calls: `WorldSynchronizer.all_callbacks_of_this_type_from_world`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.adds_missing_camera) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.CameraInterface.adds_missing_camera`

#### `ROSCameraInterface.lookup_transform`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L541-L564`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L541-L564) (24 LOC)

```python
def lookup_transform(self, *, timestamp: Time | None=None) -> bool
```

**Explanation:** Cache a camera pose when the requested TF sample is available, waiting for it at
most the configured camera pose timeout.

**Parameters:**
- `timestamp`: `Time | None` = `None` — Acquisition time, or the latest sample when omitted.

**Returns:** `bool` — Whether lookup is disabled or a sample was available.

**Implementation Details:**
- Mutates state: `self._world_T_camera`
- Key calls: `self.tf_wrapper.lookup_transform`, `self.tf_wrapper.wait_for_transform`, `Duration`, `self.camera_config.camera_pose_timeout.total_seconds`, `Time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:514 (ROSCameraInterface.has_new_data)`, `robokudo/src/robokudo/io/camera_interface.py:582 (ROSCameraInterface.world_T_camera_from_tf)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:374 (RectifiedDepthCameraInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:894 (test_unavailable_transform_returns_false)`, `test/robokudo_test/test_camera_interface_observation.py:906 (test_available_transform_updates_pose)`, `test/robokudo_test/test_camera_interface_observation.py:943 (test_disabled_lookup_does_not_access_buffer)`, `test/robokudo_test/test_camera_interface_observation.py:957 (test_transform_lookup_errors_propagate)`

#### `ROSCameraInterface.world_T_camera_from_tf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L566-L593`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L566-L593) (28 LOC)

```python
def world_T_camera_from_tf(self, *, world: World, timestamp: builtin_interfaces.msg.Time) -> HomogeneousTransformationMatrix | None
```

**Explanation:** Returns `None` when `lookup_viewpoint` is disabled; otherwise ensures `_world_T_camera` holds a TF transform stamped at `timestamp` via `lookup_transform` (raising `CameraPoseMissing` on failure). Converts the ROS transform into a `semantic_digital_twin` matrix via `TransformToSemDTConverter.convert`, binds it into `world` with `bind_world_T_camera`, checks kinematic consistency via `warn_if_world_disagrees_with_tf`, and returns the bound pose.

**Contract (Docstring):** Return the camera pose TF provides at `timestamp`, bound to `world`.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `timestamp`: `builtin_interfaces.msg.Time` — Acquisition time of the frame the camera pose is for.

**Returns:** `HomogeneousTransformationMatrix | None` — Bound camera pose, or `None` when TF lookup is disabled.

**Implementation Details:**
- Key calls: `self.warn_if_world_disagrees_with_tf`, `self.bind_world_T_camera`, `TransformToSemDTConverter.convert`, `self.lookup_transform`, `Time.from_msg`, `CameraPoseMissing`
- Raises: `CameraPoseMissing` (If TF provides no camera pose at `timestamp`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:661 (ROSCameraInterface.store_latest_frame_observation)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:405 (RectifiedDepthCameraInterface._store_rectified_frame)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:925 (test_cached_sample_is_bound_as_the_camera_pose)`, `test/robokudo_test/test_camera_interface_observation.py:1104 (test_camera_pose_requires_a_sampled_transform)`

#### `ROSCameraInterface.warn_if_world_disagrees_with_tf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L595-L635`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L595-L635) (41 LOC)

```python
def warn_if_world_disagrees_with_tf(self, *, world: World, world_T_camera: HomogeneousTransformationMatrix) -> None
```

**Explanation:** For externally mounted cameras (skipping standalone mounts), queries the latest TF transform and computes the relative pose error between `world`'s kinematic tree (`camera_body.global_transform`) and TF. Logs a warning reporting positional (m) and angular (deg) divergence whenever either exceeds `tolerated_camera_pose_distance` or `tolerated_camera_pose_angle`.

**Contract (Docstring):** Log a warning if the world currently places a camera another process attached
farther from TF's latest camera pose than the configured tolerances allow.

**Parameters:**
- `world`: `World` — The world perception perceives into.
- `world_T_camera`: `HomogeneousTransformationMatrix` — Camera pose bound to `world`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `logger.warning`, `math.degrees`, `float`, `disagreement.position.norm`, `HomogeneousTransformationMatrix`, `np.linalg.inv`, `latest_world_T_camera.to_np`, `world_T_camera.reference_frame.global_transform.to_np`, `camera_body.global_transform.to_np`, `TransformToSemDTConverter.convert` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:592 (ROSCameraInterface.world_T_camera_from_tf)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:997 (warnings_after_comparing_with_tf)`

#### `ROSCameraInterface.store_latest_frame_observation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L637-L664`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L637-L664) (28 LOC)

```python
def store_latest_frame_observation(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Extracts `camera_frame` from `self.latest_frame.camera_info` (falling back to `camera_config.tf_from`), validates it against TF settings (`validate_camera_frame_for_tf`), converts `camera_info` to a `PinholeCameraModel` via `RosCameraModelAdapter.from_camera_info`, fetches `world_T_camera_from_tf`, and commits the complete `CameraObservation` into `cas` via `store_camera_observation`.

**Contract (Docstring):** Store the camera observation of `latest_frame` in `cas`, with the camera
pose TF provides at its acquisition time bound to `world`.

**Parameters:**
- `cas`: `CAS` — The CAS of the pass the frame is read into.
- `world`: `World` — The world perception perceives into.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.store_camera_observation`, `RosCameraModelAdapter.from_camera_info`, `Time.from_msg`, `self.world_T_camera_from_tf`, `self.validate_camera_frame_for_tf`
- Raises: `CameraPoseMissing` (If TF provides no camera pose at the acquisition time.); `InvalidCameraObservation` (If the optical frame of the image differs from the configured TF source.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:974 (KinectCameraInterface.set_data)`, `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:317 (ROSCameraWithoutDepthInterface.set_data)`

#### `ROSCameraInterface.validate_camera_frame_for_tf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L666-L675`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L666-L675) (10 LOC)

```python
def validate_camera_frame_for_tf(self, *, camera_frame: str) -> None
```

**Explanation:** Require the image optical frame to match the configured TF source.

**Parameters:**
- `camera_frame`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `normalize_ros_frame_id`, `InvalidCameraObservation`
- Raises: `InvalidCameraObservation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:651 (ROSCameraInterface.store_latest_frame_observation)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:400 (RectifiedDepthCameraInterface._store_rectified_frame)`

### Class `CameraFrame`

**Source:** [`robokudo/src/robokudo/io/camera_interface.py:L731-L803`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L731-L803) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 10 test

The decoded images of one frame a ROS camera delivered, with its calibration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color_image` | `npt.NDArray` | *(required)* | The color image, in BGR channel order. |
| `depth_image` | `npt.NDArray \| None` | `None` | The depth image; None for a camera without depth. |
| `camera_info` | `CameraInfo \| None` | `None` | The calibration of the camera; None if the camera delivered none. |
| `timestamp` | `builtin_interfaces.msg.Time` | *(required)* | Acquisition time of the color image. |

#### `CameraFrame.modalities`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L757-L763`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L757-L763) (7 LOC)

```python
@property
def modalities(self) -> tuple[CameraModality, ...]
```

**Explanation:** The kinds of image data the frame holds.

**Returns:** `tuple[CameraModality, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 6)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/camera_interface.py:660 (ROSCameraInterface.store_latest_frame_observation)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:136 (RayTracingCameraInterface._write_frame_to_cas)`, `robokudo/src/robokudo/io/sensor_world.py:76 (RecordedCameraWorld._copy_observation)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:647 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:683 (test_rgb_only_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:831 (test_opencv_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_replay.py:213 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_storage_roundtrip_pipeline.py:188 (TestStorageRoundtripPipeline.test_store_and_replay_sensor_data_roundtrip)` (+1 more)

#### `CameraFrame.from_messages`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L766-L803`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L766-L803) (38 LOC)

```python
@classmethod
def from_messages(cls, *, color_data: Image | CompressedImage, depth_data: Image | CompressedImage | None=None, camera_info: CameraInfo | None=None) -> CameraFrame
```

**Explanation:** Factory classmethod decoding raw or compressed ROS `color_data` (BGR8 via `CVBridgeWorkaround` or `cv2.imdecode`) and optional `depth_data` (`32FC1` via `CVBridgeWorkaround` or `depth_convert_workaround` for `CompressedImage`) into a `CameraFrame` stamped with `color_data.header.stamp`.

**Contract (Docstring):** Decode the messages of one frame.

**Parameters:**
- `color_data`: `Image | CompressedImage` — The color image message.
- `depth_data`: `Image | CompressedImage | None` = `None` — The depth image message; None for a camera without depth.
- `camera_info`: `CameraInfo | None` = `None` — The calibration message.

**Returns:** `CameraFrame` — The frame the messages carry.

**Implementation Details:**
- Key calls: `cls`, `isinstance`, `depth_convert_workaround`, `bridge.imgmsg_to_cv2`, `cv2.imdecode`, `np.frombuffer`, `CVBridgeWorkaround`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:947 (KinectCameraInterface.callback)`, `robokudo/src/robokudo/io/ros_camera_without_depth_interface.py:255 (ROSCameraWithoutDepthInterface.callback)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:1145 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_camera_interface_observation.py:1164 (TestCameraFrameFromMessages.test_frame_without_depth_image_has_no_depth)`

### Class `KinectCameraInterface`

**Source:** [`robokudo/src/robokudo/io/camera_interface.py:L809-L976`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L809-L976) | **Bases:** `ROSCameraInterface` | **Class references:** 8 prod, 21 test

Interface for Kinect-style RGB-D cameras using ROS.

This class implements a camera interface for RGB-D cameras that publish color and
depth images through ROS topics. It supports both raw and compressed image formats.

#### `KinectCameraInterface.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L817-L865`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L817-L865) (49 LOC)

```python
def __init__(self, camera_config: Any) -> None
```

**Explanation:** Creates `message_filters.Subscriber` handles for color (`CompressedImage` or `Image`), depth (`CompressedImage` or `Image`), and `CameraInfo` topics from `camera_config`, wires them into an `ApproximateTimeSynchronizer` (`queue_size=10`, `slop=0.4` s) calling `self.callback`, and logs the subscribed topics.

**Contract (Docstring):** Initialize the Kinect camera interface.

Sets up ROS subscribers and synchronization for color, depth, and camera info
topics.

**Parameters:**
- `camera_config`: `Any` — Configuration for the Kinect camera

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.camera_info_subscriber`, `self.color_subscriber`, `self.color_to_depth_ratio`, `self.depth_subscriber`
- Key calls: `logger.info`, `ts.registerCallback`, `ApproximateTimeSynchronizer`, `Subscriber`, `self.compressed_depth_configured`, `self.compressed_color_configured`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.ROSCameraInterface.__init__, robokudo.io.camera_interface.CameraInterface.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.io.camera_interface.ROSCameraInterface.__init__`, `robokudo.io.camera_interface.CameraInterface.__init__`

#### `KinectCameraInterface.compressed_depth_configured`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L867-L876`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L867-L876) (10 LOC)

```python
def compressed_depth_configured(self) -> bool
```

**Explanation:** Check if compressed depth images are configured.

**Returns:** `bool` — True if compressed depth is configured, False otherwise

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:838 (KinectCameraInterface.__init__)`

#### `KinectCameraInterface.compressed_color_configured`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L878-L887`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L878-L887) (10 LOC)

```python
def compressed_color_configured(self) -> bool
```

**Explanation:** Check if compressed color images are configured.

**Returns:** `bool` — True if compressed color is configured, False otherwise

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:830 (KinectCameraInterface.__init__)`

#### `KinectCameraInterface.get_node`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L889-L890`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L889-L890) (2 LOC)

```python
def get_node(self) -> rclpy.node.Node
```

**Explanation:** Unreferenced accessor on `KinectCameraInterface` that returns the underlying `rclpy.node.Node` (`self.node`) created during `ROSCameraInterface` initialization.

**Returns:** `rclpy.node.Node`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `KinectCameraInterface.blackhole_callback`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L892-L899`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L892-L899) (8 LOC)

```python
def blackhole_callback(self, *, data: Any) -> None
```

**Explanation:** This callback is just a dummy to receive data coming from a workaround
subscription to handle problems with the ApproximateTimeSynchronizer.

**Parameters:**
- `data`: `Any` — Dummy data

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `KinectCameraInterface.callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L902-L950`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L902-L950) (49 LOC)

```python
@called_positionally
def callback(self, color_data: Image | CompressedImage, depth_data: Image | CompressedImage | None=None, camera_info: CameraInfo | None=None) -> None
```

**Explanation:** Synchronized ROS callback receiving color, depth, and camera-info messages; logs inter-message timestamp skew when `DEBUG` logging is active, raises `CameraDataMissing` if `depth_data` is `None`, decodes the bundle via `CameraFrame.from_messages`, and stores it via `self.store_frame`.

**Contract (Docstring):** Make the synchronized color, depth and camera info messages the latest frame.

> **Note:** A frame arriving while the previous frame is read is dropped.

**Parameters:**
- `color_data`: `Image | CompressedImage` — Color image message
- `depth_data`: `Image | CompressedImage | None` = `None` — Depth image message
- `camera_info`: `CameraInfo | None` = `None` — Camera calibration message

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.store_frame`, `CameraFrame.from_messages`, `CameraDataMissing`, `logger.isEnabledFor`, `logger.debug`, `Time`
- Raises: `CameraDataMissing` (If the frame has no depth image.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:855 (KinectCameraInterface.__init__)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:1122 (test_rgb_only_reader_keeps_receiving_after_an_undecodable_frame)`, `test/robokudo_test/test_kinect_camera_interface.py:72 (receive_a_frame)`, `test/robokudo_test/test_kinect_camera_interface.py:132 (TestUndecodableFrame.test_camera_keeps_receiving_after_a_frame_without_depth)`

#### `KinectCameraInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/camera_interface.py:L952-L976`](../../../../../../robokudo/src/robokudo/io/camera_interface.py#L952-L976) (25 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> None
```

**Explanation:** Acquires `self.lock` and, if `_has_new_data` is true, writes the buffered `latest_frame` into `cas` (`COLOR_IMAGE`, `DEPTH_IMAGE`, and `COLOR_TO_DEPTH_RATIO`), cropping color images and `camera_info.height` to `1280x960` when `camera_config.hi_res_mode` is enabled. Finalizes by calling `store_latest_frame_observation(cas=cas, world=world)` and clearing `_has_new_data`.

**Contract (Docstring):** Put `latest_frame` into `cas` as `CameraInterface.set_data` does,
with its color image and calibration cropped to 1280x960 in high-resolution
mode, unless no new frame has arrived since the last call.

**Parameters:**
- `cas`: `CAS` — The CAS where the data should be placed in
- `world`: `World` — The world perception perceives into

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_new_data`, `self.color_to_depth_ratio`
- Key calls: `cas.set`, `self.store_latest_frame_observation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:532 (test_live_reader_rejects_tf_source_for_a_different_optical_frame)`, `test/robokudo_test/test_camera_interface_observation.py:571 (test_live_reader_uses_robot_optical_body_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:608 (test_live_reader_creates_isolated_camera_mount_for_tf_pose)`, `test/robokudo_test/test_camera_interface_observation.py:644 (test_rgbd_reader_stores_camera_observation)`, `test/robokudo_test/test_camera_interface_observation.py:680 (test_rgb_only_reader_stores_camera_observation)` (+6 more)
