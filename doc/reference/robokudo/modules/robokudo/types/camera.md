[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.types.camera`

- **Source:** [`robokudo/src/robokudo/types/camera.py`](../../../../../../robokudo/src/robokudo/types/camera.py) (150 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (6 active, 1 test-only, 0 unreferenced)

## Overview

Defines `CameraObservation`, the ROS-independent per-frame camera state container stored in `CAS` pairing a `semantic_digital_twin` `Camera`, `effective_camera_model`, optional `world_T_camera` transform, and `timestamp_nanoseconds`, with post-init frame consistency validation and `camera_T_world` / `resolution` / `field_of_view` accessors.

> **Module docstring:** ROS-independent camera metadata for perception frames.

## Contents

- **Classes:** [`CameraObservation`](#class-cameraobservation) (7 methods)

## Classes

### Class `CameraObservation`

**Source:** [`robokudo/src/robokudo/types/camera.py:L28-L150`](../../../../../../robokudo/src/robokudo/types/camera.py#L28-L150) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 21 prod, 39 test

Describe the camera state used to produce one perception frame.

`world_T_camera` alone transforms optical-frame points into world coordinates.
The camera root is the optical frame; its sampled pose is also its replay pose. A
supplied pose must have a reference frame and identify this camera's optical root.
Frame metadata and the camera root must remain unchanged after construction; use
`copy_with_world_T_camera` to replace the sampled pose.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `camera` | `Camera` | *(required)* | Semantic camera that produced the frame. |
| `effective_camera_model` | `PinholeCameraModel` | *(required)* | Effective projection model of the delivered image. |
| `world_T_camera` | `HomogeneousTransformationMatrix \| None` | *(required)* | Sampled optical-frame pose in world coordinates, if available.  This transform alone places optical-frame points in the world. |
| `timestamp_nanoseconds` | `int` | *(required)* | Acquisition time as nanoseconds since the Unix epoch. |

#### `CameraObservation.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/types/camera.py:L61-L88`](../../../../../../robokudo/src/robokudo/types/camera.py#L61-L88) (28 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Validates structural invariants of a `CameraObservation` immediately after dataclass initialization when `world_T_camera` is provided. Rejects poses without a `reference_frame` and verifies that `pose_child` is either `camera.root` itself or an alias `Body` sharing the same prefix and normalized ROS frame ID (`normalize_ros_frame_id`) with a distinct raw name, raising `InvalidCameraObservation` on any mismatch.

**Contract (Docstring):** Validate the sampled pose's reference frame and optical camera identity.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `normalize_ros_frame_id`, `InvalidCameraObservation`
- Raises: `InvalidCameraObservation` (If a supplied pose lacks a reference frame or identifies another camera.)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CameraObservation.pose_child`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/camera.py:L91-L103`](../../../../../../robokudo/src/robokudo/types/camera.py#L91-L103) (13 LOC)

```python
@property
def pose_child(self) -> Body
```

**Explanation:** Return the sampled child, or the camera root when no child is specified.

ROS aliases differing only by leading slashes are accepted within the same name
prefix. Validation occurs when the observation is constructed.

**Returns:** `Body` — Optical camera root or its explicitly sampled ROS alias.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/io/sensor_world.py:61 (RecordedCameraWorld._copy_observation)`, `robokudo/src/robokudo/io/sensor_world.py:106 (RecordedCameraWorld._create_world)`, `robokudo/src/robokudo/io/sensor_world.py:167 (RecordedCameraWorld.apply_pose)`, `robokudo/src/robokudo/io/storage_reader_interface.py:192 (StorageReaderInterface._check_sensor_conflicts)`, `robokudo/src/robokudo/io/storage_reader_interface.py:191 (StorageReaderInterface._check_sensor_conflicts)`, `robokudo/src/robokudo/types/camera.py:75 (CameraObservation.__post_init__)`
- Test references: `test/robokudo_test/test_camera_observation.py:217 (test_observation_resolves_unspecified_child_to_camera_root)`, `test/robokudo_test/test_camera_observation.py:234 (test_observation_accepts_ros_frame_alias)`

#### `CameraObservation.resolution`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/camera.py:L106-L110`](../../../../../../robokudo/src/robokudo/types/camera.py#L106-L110) (5 LOC)

```python
@property
def resolution(self) -> CameraResolution
```

**Explanation:** Return the effective image resolution.

**Returns:** `CameraResolution` — Returns `self.effective_camera_model.resolution`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/annotators/byte_track_annotator.py:113 (ByteTrackAnnotator.update)`, `robokudo/src/robokudo/annotators/byte_track_annotator.py:112 (ByteTrackAnnotator.update)`
- Test references: `test/robokudo_test/test_camera_observation.py:75 (test_cas_exposes_camera_observation_without_copying_camera)`, `test/robokudo_test/test_yolo/_black_wall_scene.py:67 (BlackWallScene.color_image)`, `test/robokudo_test/test_yolo/_black_wall_scene.py:85 (BlackWallScene.place_in_pipeline)`, `test/robokudo_test/test_yolo/_black_wall_scene.py:105 (BlackWallScene.place_in_pipeline)`

#### `CameraObservation.field_of_view`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/types/camera.py:L113-L117`](../../../../../../robokudo/src/robokudo/types/camera.py#L113-L117) (5 LOC)

```python
@property
def field_of_view(self) -> FieldOfView
```

**Explanation:** Return the effective image field of view.

**Returns:** `FieldOfView` — Returns `self.effective_camera_model.field_of_view`.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/robokudo_test/test_camera_observation.py:76 (test_cas_exposes_camera_observation_without_copying_camera)`, `test/robokudo_test/test_ray_tracing_camera_interface.py:118 (test_interface_publishes_effective_model_for_field_of_view_camera)`, `test/robokudo_test/test_ray_tracing_camera_interface.py:122 (test_interface_publishes_effective_model_for_field_of_view_camera)`, `test/robokudo_test/test_raytracer_optical_observation.py:78 (rectangular_frame)`

#### `CameraObservation.world_T_camera_or_raise`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/camera.py:L119-L128`](../../../../../../robokudo/src/robokudo/types/camera.py#L119-L128) (10 LOC)

```python
def world_T_camera_or_raise(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Return the sampled pose or raise when the producer had none.

**Returns:** `HomogeneousTransformationMatrix` — Transform from the optical frame into the world frame.

**Implementation Details:**
- Key calls: `CameraPoseMissing`
- Raises: `CameraPoseMissing` (If the observation has no sampled pose.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 9)
- Intra-package callers: `robokudo/src/robokudo/types/camera.py:137 (CameraObservation.camera_T_world)`, `robokudo/src/robokudo/utils/annotation_conversion.py:331 (Pose2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotation_conversion.py:401 (Position2ODConverter.convert)`, `robokudo/src/robokudo/utils/annotator_helper.py:155 (get_camera_to_world_transform_matrix)`
- Test references: `test/robokudo_test/test_camera_observation.py:77 (test_cas_exposes_camera_observation_without_copying_camera)`, `test/robokudo_test/test_camera_observation.py:109 (test_camera_observation_requires_pose_for_spatial_access)`, `test/robokudo_test/test_storage.py:428 (TestStorage.test_camera_observation_roundtrip_preserves_current_frame_state)`, `test/robokudo_test/test_storage.py:430 (TestStorage.test_camera_observation_roundtrip_preserves_current_frame_state)`, `test/robokudo_test/test_storage_roundtrip_pipeline.py:202 (TestStorageRoundtripPipeline.test_store_and_replay_sensor_data_roundtrip)` (+4 more)

#### `CameraObservation.camera_T_world`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/camera.py:L131-L137`](../../../../../../robokudo/src/robokudo/types/camera.py#L131-L137) (7 LOC)

```python
@property
def camera_T_world(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Return the inverse sampled camera pose.

**Returns:** `HomogeneousTransformationMatrix` — Returns `self.world_T_camera_or_raise().inverse()`.

**Implementation Details:**
- Key calls: `self.world_T_camera_or_raise().inverse`, `self.world_T_camera_or_raise`
- Raises: `CameraPoseMissing` (If the observation has no sampled pose.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/annotators/static_object_detector.py:251 (StaticObjectDetectorAnnotator.detect_from_body)`, `robokudo/src/robokudo/utils/annotator_helper.py:167 (get_world_to_camera_transform_matrix)`
- Test references: `test/robokudo_test/test_camera_observation.py:79 (test_cas_exposes_camera_observation_without_copying_camera)`, `test/robokudo_test/test_camera_observation.py:111 (test_camera_observation_requires_pose_for_spatial_access)`

#### `CameraObservation.copy_with_world_T_camera`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/types/camera.py:L139-L150`](../../../../../../robokudo/src/robokudo/types/camera.py#L139-L150) (12 LOC)

```python
def copy_with_world_T_camera(self, *, world_T_camera: HomogeneousTransformationMatrix) -> CameraObservation
```

**Explanation:** Return a copy carrying the supplied sampled camera pose.

**Parameters:**
- `world_T_camera`: `HomogeneousTransformationMatrix` — Transform from the optical frame into the world frame.

**Returns:** `CameraObservation` — Observation containing the supplied pose.

**Implementation Details:**
- Key calls: `replace`
- Raises: `InvalidCameraObservation` (If the pose lacks a reference frame or identifies another camera.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:347 (CameraInterface.store_camera_observation)`
- Test references: `test/robokudo_test/test_camera_observation.py:142 (test_camera_observation_returns_copy_with_pose)`, `test/robokudo_test/test_camera_observation.py:185 (test_observation_rejects_pose_without_reference_frame)`, `test/robokudo_test/test_camera_observation.py:199 (test_observation_rejects_pose_for_another_camera)`, `test/robokudo_test/test_camera_observation.py:212 (test_observation_resolves_unspecified_child_to_camera_root)`, `test/robokudo_test/test_camera_observation.py:231 (test_observation_accepts_ros_frame_alias)` (+1 more)
