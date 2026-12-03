[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.io.sensor_world`

- **Source:** [`robokudo/src/robokudo/io/sensor_world.py`](../../../../../../robokudo/src/robokudo/io/sensor_world.py) (182 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `RecordedCameraWorld`, which extracts only a recorded `Camera` semantic annotation and its direct kinematic reference frames from a MongoDB world snapshot, installs them cleanly into a live reasoning `World` without clobbering existing scene entities, and updates camera poses via `apply_pose`.

> **Module docstring:** Restore recorded camera context for sensor replay.

## Contents

- **Classes:** [`RecordedCameraWorld`](#class-recordedcameraworld) (5 methods)

## Classes

### Class `RecordedCameraWorld`

**Source:** [`robokudo/src/robokudo/io/sensor_world.py:L25-L182`](../../../../../../robokudo/src/robokudo/io/sensor_world.py#L25-L182) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 18 test

Restore the recorded camera and its pose for reprocessing sensor data.

Camera identities are retained while unrelated entities from the recorded world,
including previous perception results, are excluded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `observation` | `CameraObservation` | *(required)* | Recorded camera state that identifies the sensor context. |

#### `RecordedCameraWorld.project`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/sensor_world.py:L38-L48`](../../../../../../robokudo/src/robokudo/io/sensor_world.py#L38-L48) (11 LOC)

```python
def project(self) -> World
```

**Explanation:** Project an isolated optical camera and its sampled pose into a sensor world.

**Returns:** `World` — World containing only the camera and its direct pose frames.

**Implementation Details:**
- Key calls: `self.apply_pose`, `self._create_world`, `self._copy_observation`
- Raises: `InvalidCameraObservation` (If sampled pose frames are inconsistent.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `robokudo/src/robokudo/io/sensor_world.py:140 (RecordedCameraWorld.install)`
- Test references: `test/robokudo_test/test_camera_replay.py:170 (test_sensor_world_projection_excludes_inferred_entities)`, `test/robokudo_test/test_camera_replay.py:353 (test_camera_pose_child_must_match_camera_root)`, `test/robokudo_test/test_camera_replay.py:366 (test_camera_pose_requires_a_reference_frame)`, `test/robokudo_test/test_camera_replay.py:500 (test_sensor_projection_copies_camera_data_and_sampled_pose)`, `test/robokudo_test/test_raytracer_optical_observation.py:165 (test_sensor_projection_preserves_optical_root_pose)` (+2 more)

#### `RecordedCameraWorld._copy_observation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/sensor_world.py:L50-L93`](../../../../../../robokudo/src/robokudo/io/sensor_world.py#L50-L93) (44 LOC)

```python
def _copy_observation(self) -> CameraObservation
```

**Explanation:** Produces a detached copy of `self.observation` whose `Camera`, `Body` frames (`root`, `pose_child`, and `reference_frame`), camera model, and `HomogeneousTransformationMatrix` preserve their recorded UUIDs and names while severing references to the original recorded `World` bodies and geometry. Validates against an aliased degenerate pose where `reference_frame` is `camera.root` while `pose_child` differs (raising `InvalidCameraObservation`), and deep-copies camera metadata and frame names into fresh `Body` objects ready for insertion into an isolated sensor world.

**Contract (Docstring):** Copy camera metadata and pose frames while preserving their recorded identities.

**Returns:** `CameraObservation` — Observation detached from the recorded world's bodies and geometry.

**Implementation Details:**
- Key calls: `replace`, `HomogeneousTransformationMatrix`, `Body`, `deepcopy`, `Camera`, `tuple`, `InvalidCameraObservation`
- Raises: `InvalidCameraObservation` (If the sampled pose cannot describe the camera.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/sensor_world.py:45 (RecordedCameraWorld.project)`

#### `RecordedCameraWorld._create_world`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/sensor_world.py:L96-L129`](../../../../../../robokudo/src/robokudo/io/sensor_world.py#L96-L129) (34 LOC)

```python
@staticmethod
def _create_world(*, observation: CameraObservation) -> World
```

**Explanation:** Constructs a minimal standalone `semantic_digital_twin` `World` containing only the detached `Camera` semantic annotation and its direct kinematic chain (`reference`, `pose_child`, and `camera.root`). Inside `sensor_world.modify_world()`, adds each distinct body, connects consecutive distinct pairs in `(reference, pose_child, root)` with freshly created `Connection6DoF.create_with_dofs` mounts named `<child>_T_<parent>`, and registers the `Camera` annotation.

**Contract (Docstring):** Attach the observation's camera and direct pose frames to a new world.

**Parameters:**
- `observation`: `CameraObservation` — Isolated camera metadata and sampled frame references.

**Returns:** `World` — Sensor world with identity mounts ready to receive the sampled pose.

**Implementation Details:**
- Key calls: `sensor_world.modify_world`, `sensor_world.add_body`, `pairwise`, `sensor_world.add_connection`, `Connection6DoF.create_with_dofs`, `PrefixedName`, `sensor_world.add_semantic_annotation`, `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/io/sensor_world.py:46 (RecordedCameraWorld.project)`

#### `RecordedCameraWorld.install`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/sensor_world.py:L131-L153`](../../../../../../robokudo/src/robokudo/io/sensor_world.py#L131-L153) (23 LOC)

```python
def install(self, *, reasoning_world: World) -> Camera
```

**Explanation:** Merge the sensor context and bind the camera to its merged root body.

**Parameters:**
- `reasoning_world`: `World` — Destination world receiving the recorded sensor context.

**Returns:** `Camera` — Recorded camera bound to its root body in the destination world.

**Implementation Details:**
- Key calls: `reasoning_world.modify_world`, `isinstance`, `InvalidCameraObservation`, `reasoning_world.get_kinematic_structure_entity_by_id`, `reasoning_world.get_semantic_annotation_by_id`, `reasoning_world.merge_world`, `self.project`
- Raises: `InvalidCameraObservation` (If the merged camera or root has an invalid type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/io/storage_reader_interface.py:154 (StorageReaderInterface._restore_sensor_world)`
- Test references: `test/robokudo_test/test_camera_replay.py:200 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_camera_replay.py:276 (test_later_frame_updates_same_camera_connection)`, `test/robokudo_test/test_camera_replay.py:325 (test_missing_pose_merges_camera_into_existing_world)`, `test/robokudo_test/test_storage.py:410 (TestStorage.test_camera_observation_roundtrip_preserves_current_frame_state)`

#### `RecordedCameraWorld.apply_pose`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/io/sensor_world.py:L156-L182`](../../../../../../robokudo/src/robokudo/io/sensor_world.py#L156-L182) (27 LOC)

```python
@staticmethod
def apply_pose(*, world: World, observation: CameraObservation) -> None
```

**Explanation:** Applies the recorded `observation.world_T_camera` transform directly onto `pose_child.parent_connection.origin` inside `world.modify_world()`. Returns immediately as a no-op if `world_T_camera` is `None` or if `reference_frame is pose_child`. Verifies that `pose_child.parent_connection` exists and is parented to `pose.reference_frame`, raising `InvalidCameraObservation` if the kinematic link is missing or mismatched.

**Contract (Docstring):** Apply the sampled optical pose directly to the camera root.

**Parameters:**
- `world`: `World` — World containing the camera connection to update.
- `observation`: `CameraObservation` — Recorded camera observation supplying the pose and its child frame.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `HomogeneousTransformationMatrix`, `InvalidCameraObservation`
- Raises: `InvalidCameraObservation` (If the pose child is not connected to its reference frame.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `robokudo/src/robokudo/io/sensor_world.py:47 (RecordedCameraWorld.project)`, `robokudo/src/robokudo/io/storage_reader_interface.py:306 (StorageReaderInterface.set_data)`
- Test references: `test/robokudo_test/test_camera_replay.py:206 (test_full_snapshot_replays_only_camera_context)`, `test/robokudo_test/test_camera_replay.py:251 (test_replay_resolves_leading_slash_pose_frame_alias)`, `test/robokudo_test/test_camera_replay.py:306 (test_later_frame_updates_same_camera_connection)`, `test/robokudo_test/test_raytracer_optical_observation.py:207 (test_replayed_optical_pose_updates_camera_root)`
