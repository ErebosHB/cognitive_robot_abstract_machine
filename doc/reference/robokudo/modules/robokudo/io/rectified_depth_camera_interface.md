[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.rectified_depth_camera_interface`

- **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py) (418 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 5 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RectifiedDepthCameraInterface` alongside `DepthFrameMismatch`, `ColorDepthImages`, `RectifiedDepthFrame`, and `DepthCameraStatistics` to consume backend-agnostic rectified stereo RGB and `32FC1` metric depth streams over ROS 2 with two-stage `message_filters` synchronization, strict pinhole calibration validation, and TF/static pose binding.

> **Module docstring:** Consume rectified stereo depth independently of its inference backend.

## Contents

- **Classes:** [`DepthFrameMismatch`](#class-depthframemismatch) (0 methods), [`ColorDepthImages`](#class-colordepthimages) (1 methods), [`RectifiedDepthFrame`](#class-rectifieddepthframe) (3 methods), [`DepthCameraStatistics`](#class-depthcamerastatistics) (0 methods), [`RectifiedDepthCameraInterface`](#class-rectifieddepthcamerainterface) (6 methods)

## Classes

### Class `DepthFrameMismatch`

**Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L55-L66`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L55-L66) | **Bases:** `StrEnum` | **Class references:** 7 prod, 0 test

Reasons a stereo acquisition cannot represent aligned pinhole depth.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ColorDepthImages`

**Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L70-L89`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L70-L89) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

A ROS 2 acquisition with rectified color and depth inferred from that acquisition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `color` | `ROSImage` | *(required)* | Rectified left color image. |
| `depth` | `ROSImage` | *(required)* | Aligned metric depth image. |

#### `ColorDepthImages.header`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L85-L89`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L85-L89) (5 LOC)

```python
@property
def header(self) -> Header
```

**Explanation:** Acquisition header shared by both images.

**Returns:** `Header` — Returns `self.color.header`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 24, tests: 51)
- Intra-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:339 (RectifiedDepthCameraInterface.receive_frame)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:406 (RectifiedDepthCameraInterface._store_rectified_frame)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:415 (RectifiedDepthCameraInterface._store_rectified_frame)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:194 (camera_info)`, `test/robokudo_test/test_camera_interface_observation.py:235 (test_camera_model_conversion_preserves_ros_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:238 (test_camera_model_conversion_preserves_ros_calibration)`, `test/robokudo_test/test_camera_interface_observation.py:277 (test_ros_frame_alias_reuses_robot_optical_body)`, `test/robokudo_test/test_camera_interface_observation.py:285 (test_ros_frame_alias_reuses_robot_optical_body)` (+46 more)

### Class `RectifiedDepthFrame`

**Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L93-L185`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L93-L185) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 13 test

An exact image pair and its associated rectified calibration.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `images` | `ColorDepthImages` | *(required)* | Images sharing an acquisition timestamp. |
| `calibration` | `CameraInfo` | *(required)* | Calibration describing the rectified left image. |

#### `RectifiedDepthFrame.validate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L107-L155`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L107-L155) (49 LOC)

```python
def validate(self, *, optical_frame: str) -> None
```

**Explanation:** Validates that a synchronized rectified RGB-D triplet (`images.color`, `images.depth`, and `calibration`) conforms to RoboKudo's left-camera pinhole contract before CAS ingestion. Checks exact acquisition timestamp match between color and depth, uniform `header.frame_id == optical_frame` across all three messages, positive identical `(width, height)` dimensions, `32FC1` (`FLOAT32_SINGLE_CHANNEL`) depth encoding, unbinned full-frame ROI (`binning_x`/`binning_y` in `(0, 1)` and zeroed `roi`), finite positive focal lengths `(P[0,0], P[1,1])`, and a canonical zero-skew zero-translation projection matrix `P`. Any violation raises `InvalidCameraObservation` tagged with the specific `DepthFrameMismatch` reason.

**Contract (Docstring):** Require full-size aligned images in a standard left pinhole frame.

**Parameters:**
- `optical_frame`: `str`

**Returns:** `None`

**Implementation Details:**
- Key calls: `np.allclose`, `InvalidCameraObservation`, `np.isfinite(projection).all`, `np.isfinite`, `np.asarray(calibration.p).reshape`, `np.asarray`, `any`
- Raises: `InvalidCameraObservation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:371 (RectifiedDepthCameraInterface.set_data)`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:135 (test_rectified_depth_rejects_mismatched_acquisitions)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:314 (test_rectified_depth_rejects_incompatible_geometry)`

#### `RectifiedDepthFrame.millimeter_depth`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L157-L172`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L157-L172) (16 LOC)

```python
def millimeter_depth(self, *, bridge: CVBridgeWorkaround, max_depth: float) -> npt.NDArray[np.float32]
```

**Explanation:** Return contiguous RK depth with invalid or distant values set to zero.

**Parameters:**
- `bridge`: `CVBridgeWorkaround`
- `max_depth`: `float`

**Returns:** `npt.NDArray[np.float32]` — Returns `depth`.

**Implementation Details:**
- Key calls: `np.isfinite`, `bridge.imgmsg_to_cv2`, `np.empty`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:393 (RectifiedDepthCameraInterface._store_rectified_frame)`

#### `RectifiedDepthFrame.rectified_calibration`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L174-L185`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L174-L185) (12 LOC)

```python
def rectified_calibration(self) -> CameraInfo
```

**Explanation:** Return camera information describing the undistorted pixel grid.

**Returns:** `CameraInfo` — Returns `calibration`.

**Implementation Details:**
- Key calls: `np.eye(3).reshape(-1).tolist`, `np.eye(3).reshape`, `np.eye`, `len`, `np.asarray(calibration.p).reshape(3, 4)[:, :3].reshape(-1).tolist`, `np.asarray(calibration.p).reshape(3, 4)[:, :3].reshape`, `np.asarray(calibration.p).reshape`, `np.asarray`, `deepcopy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:387 (RectifiedDepthCameraInterface._store_rectified_frame)`

### Class `DepthCameraStatistics`

**Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L192-L212`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L192-L212) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Counts of synchronized and discarded depth frames.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `matched_frames` | `int` | `0` | Image pairs associated with calibration. |
| `replaced_frames` | `int` | `0` | Pending frames superseded before consumption. |
| `missing_transforms` | `int` | `0` | Frames discarded because acquisition-time TF was unavailable. |
| `obsolete_frames` | `int` | `0` | Repeated or out-of-order acquisitions discarded. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RectifiedDepthCameraInterface`

**Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L216-L418`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L216-L418) | **Bases:** `ROSCameraInterface` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 10 test

Deliver rectified images with aligned depth converted to millimeters.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera_config` | `StereoCameraConfig` | *(required)* | Topic, synchronization and transform configuration. |
| `node` | `Node \| None` | `None` | ROS node; the registered RK node is used when omitted. |
| `statistics` | `DepthCameraStatistics` | `field(default_factory=DepthCameraStatistics, init=False)` | Frame acceptance and drop counts. |
| `color_subscriber` | `Subscriber` | `field(init=False)` | Raw rectified image subscription. |
| `depth_subscriber` | `Subscriber` | `field(init=False)` | Metric depth subscription. |
| `camera_info_subscriber` | `Subscriber` | `field(init=False)` | Per-frame calibration subscription. |
| `image_synchronizer` | `TimeSynchronizer` | `field(init=False)` | Exact acquisition matching for RGB and depth. |
| `calibration_synchronizer` | `TimeSynchronizer` | `field(init=False)` | Calibration association with exact image pairs. |
| `image_pairs` | `SimpleFilter` | `field(default_factory=SimpleFilter, init=False)` | Matched image pairs awaiting calibration. |
| `pending_frame` | `RectifiedDepthFrame \| None` | `field(default=None, init=False)` | Latest frame awaiting pipeline consumption. |
| `lock` | `Lock` | `field(default_factory=Lock, init=False)` | Protects pending-frame replacement and consumption. |
| `bridge` | `CVBridgeWorkaround` | `field(default_factory=CVBridgeWorkaround, init=False)` | Converts ROS image payloads into arrays. |
| `last_timestamp` | `int` | `field(default=-1, init=False)` | Newest acquisition accepted for delivery, in nanoseconds. |

#### `RectifiedDepthCameraInterface.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L276-L325`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L276-L325) (50 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes the ROS 2 subscription and two-stage message synchronization pipeline for rectified stereo depth streams. Creates bounded-history `message_filters.Subscriber` instances for `topic_color`, `topic_depth`, and `topic_camera_info` using per-stream QoS reliability settings, synchronizes color and depth with exact `TimeSynchronizer` feeding `receive_images`, and pairs the resulting `image_pairs` stream with `camera_info_subscriber` using either exact `TimeSynchronizer` (`calibration_tolerance == 0`) or `ApproximateTimeSynchronizer` feeding `receive_frame`.

**Contract (Docstring):** Subscribe with bounded histories and acquisition-based matching.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.calibration_synchronizer`, `self.camera_info_subscriber`, `self.color_subscriber`, `self.depth_subscriber`, `self.image_synchronizer`
- Key calls: `self.calibration_synchronizer.registerCallback`, `TimeSynchronizer`, `ApproximateTimeSynchronizer`, `self.image_synchronizer.registerCallback`, `Subscriber`, `QoSProfile`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RectifiedDepthCameraInterface.receive_images`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L328-L332`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L328-L332) (5 LOC)

```python
@called_positionally
def receive_images(self, color: ROSImage, depth: ROSImage) -> None
```

**Explanation:** Associate an exact image pair with its per-frame calibration.

**Parameters:**
- `color`: `ROSImage`
- `depth`: `ROSImage`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.image_pairs.signalMessage`, `ColorDepthImages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:313 (RectifiedDepthCameraInterface.__post_init__)`

#### `RectifiedDepthCameraInterface.receive_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L335-L351`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L335-L351) (17 LOC)

```python
@called_positionally
def receive_frame(self, images: ColorDepthImages, calibration: CameraInfo) -> None
```

**Explanation:** Retain the newest synchronized acquisition for pipeline consumption.

**Parameters:**
- `images`: `ColorDepthImages`
- `calibration`: `CameraInfo`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._has_new_data`, `self.last_timestamp`, `self.pending_frame`
- Key calls: `RectifiedDepthFrame`, `Time.from_msg`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 8)
- Intra-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:325 (RectifiedDepthCameraInterface.__post_init__)`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:84 (test_rectified_depth_uses_projection_and_millimeters)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:112 (test_rectified_depth_preprocessor_preserves_metric_pointcloud)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:147 (test_rectified_depth_keeps_newest_frame)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:148 (test_rectified_depth_keeps_newest_frame)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:166 (test_rectified_depth_records_configured_static_pose)` (+3 more)

#### `RectifiedDepthCameraInterface.has_new_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L353-L358`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L353-L358) (6 LOC)

```python
def has_new_data(self) -> bool
```

**Explanation:** Unlike `ROSCameraInterface.has_new_data`, defer TF checks to consumption.

**Returns:** `bool` — Returns `self._has_new_data`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.has_new_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `robokudo.io.camera_interface.ROSCameraInterface.has_new_data`, `robokudo.io.camera_interface.CameraInterface.has_new_data`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:93 (test_rectified_depth_uses_projection_and_millimeters)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:197 (test_rectified_depth_matches_delayed_depth_exactly)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:199 (test_rectified_depth_matches_delayed_depth_exactly)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:219 (test_rectified_depth_accepts_old_acquisition)`

#### `RectifiedDepthCameraInterface.set_data`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L360-L379`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L360-L379) (20 LOC)

```python
def set_data(self, *, cas: CAS, world: World) -> bool
```

**Explanation:** Return `False` from `ROSCameraInterface.set_data` when a frame is dropped.

**Parameters:**
- `cas`: `CAS` — The CAS where the data should be placed in
- `world`: `World` — The world perception perceives into

**Returns:** `bool`

**Implementation Details:**
- Mutates state: `self._has_new_data`, `self.pending_frame`
- Key calls: `self._store_rectified_frame`, `self.lookup_transform`, `frame.validate`, `Time.from_msg`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.io.camera_interface.CameraInterface.set_data) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Overrides: `robokudo.io.camera_interface.CameraInterface.set_data`
- Test references: `test/robokudo_test/test_rectified_depth_camera_interface.py:86 (test_rectified_depth_uses_projection_and_millimeters)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:113 (test_rectified_depth_preprocessor_preserves_metric_pointcloud)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:168 (test_rectified_depth_records_configured_static_pose)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:221 (test_rectified_depth_accepts_old_acquisition)`, `test/robokudo_test/test_rectified_depth_camera_interface.py:242 (test_rectified_depth_accepts_delayed_consumption)` (+1 more)

#### `RectifiedDepthCameraInterface._store_rectified_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/rectified_depth_camera_interface.py:L381-L418`](../../../../../../robokudo/src/robokudo/io/rectified_depth_camera_interface.py#L381-L418) (38 LOC)

```python
def _store_rectified_frame(self, *, cas: CAS, world: World, frame: RectifiedDepthFrame) -> None
```

**Explanation:** Converts a validated `RectifiedDepthFrame` into CAS views and a semantic `CameraObservation`. Derives the rectified calibration (`frame.rectified_calibration()`), converts color to contiguous `BGR8` via `CvBridge` and depth to millimeter arrays capped at `camera_config.max_depth`, and stores `CASViews.COLOR_IMAGE`, `CASViews.DEPTH_IMAGE`, and an identity `ColorToDepthRatio()`. Resolves `world_T_camera` either from a configured static transform (`static_world_T_camera_if_configured`) or TF lookup at the frame timestamp (`world_T_camera_from_tf`), then commits the `CameraObservation` via `store_camera_observation` with `(COLOR, DEPTH)` modalities.

**Contract (Docstring):** Populate RK image views and the acquisition-time camera pose.

**Parameters:**
- `cas`: `CAS`
- `world`: `World`
- `frame`: `RectifiedDepthFrame`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.store_camera_observation`, `RosCameraModelAdapter.from_camera_info`, `Time.from_msg`, `self.world_T_camera_from_tf`, `self.static_world_T_camera_if_configured`, `self.validate_camera_frame_for_tf`, `cas.set`, `ColorToDepthRatio`, `frame.millimeter_depth`, `np.ascontiguousarray` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:378 (RectifiedDepthCameraInterface.set_data)`
