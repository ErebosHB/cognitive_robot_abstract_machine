[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.grasp_clutter_6d_dataset.schema`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py) (416 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 4 classes, 1 top-level functions, 8 total functions/methods (7 active, 1 test-only, 0 unreferenced)

## Overview

Defines `GraspClutter6DCameraInfo`, `GraspClutter6DObjectPose`, `GraspClutter6DFrame`, and `GraspClutter6DScene` to parse BOP-style JSON annotations (converting millimeters to meters) and build MuJoCo-compatible `World` frames.

## Contents

- **Top-Level Functions:** [`_millimeters_to_meters`](#_millimeters_to_meters)
- **Classes:** [`GraspClutter6DCameraInfo`](#class-graspclutter6dcamerainfo) (1 methods), [`GraspClutter6DObjectPose`](#class-graspclutter6dobjectpose) (1 methods), [`GraspClutter6DFrame`](#class-graspclutter6dframe) (0 methods), [`GraspClutter6DScene`](#class-graspclutter6dscene) (5 methods)

## Top-Level Functions

### `_millimeters_to_meters`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L38-L48`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L38-L48) (11 LOC)

```python
def _millimeters_to_meters(value: npt.ArrayLike) -> np.ndarray
```

**Explanation:** GraspClutter6D's BOP-format JSON files (and its mesh files) give every length in
millimeters; the rest of this package works in meters (SI). Centralized here so the
conversion factor exists exactly once instead of as a magic number repeated at every
call site.

**Parameters:**
- `value`: `npt.ArrayLike` — A length, or array of lengths, in millimeters.

**Returns:** `np.ndarray` — `value` converted to meters.

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:91 (GraspClutter6DCameraInfo.from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:135 (GraspClutter6DObjectPose.from_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:240 (GraspClutter6DScene.create_world)`

## Classes

### Class `GraspClutter6DCameraInfo`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L52-L106`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L52-L106) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Camera parameters of one frame, parsed from one entry of a scene's
`scene_camera.json`, following the BOP dataset format
(https://github.com/thodan/bop_toolkit).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_of_view` | `FieldOfView` | *(required)* | This camera's field of view, estimated from the frame's `cam_K` intrinsics matrix - every other camera in this package (e.g. `semantic_digital_twin.robots.pr2.PR2KinectV1`) only ever stores a `FieldOfView`, never a raw intrinsics matrix, so `cam_K` is used only transiently, to derive this, rather than kept as a field of its own. `scene_camera.json` does not give the image resolution directly, so this assumes the principal point sits at the image center (`width = 2 * cx`, `height = 2 * cy`) - a common approximation, not a value read from the dataset itself. |
| `depth_scale` | `float` | *(required)* | Multiply this frame's raw depth image values by this factor to get millimeters. |
| `camera_T_world` | `HomogeneousTransformationMatrix \| None` | `None` | This frame's world-to-camera transform (`cam_R_w2c`/`cam_t_w2c` bundled together): rotates/translates a point given in the dataset's world frame into this camera's frame. Not yet bound to a reference/child frame - that only exists once a world is being built (see `GraspClutter6DScene._add_world_frame`). `None` if the scene defines no world frame, in which case object poses are only meaningful relative to the camera. |

#### `GraspClutter6DCameraInfo.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L85-L106`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L85-L106) (22 LOC)

```python
@classmethod
def from_json(cls, data: dict) -> Self
```

**Explanation:** Deserializes a GraspClutter6D `scene_camera.json` entry into a `GraspClutter6DCameraInfo` instance. It converts optional `cam_R_w2c` and millimeter `cam_t_w2c` extrinsics into a meter-scale `HomogeneousTransformationMatrix`, extracts the 3x3 intrinsic matrix `cam_K` to derive horizontal and vertical `FieldOfView` angles via `2 * arctan(c / f)`, and records `depth_scale`.

**Parameters:**
- `data`: `dict`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `FieldOfView`, `np.arctan`, `float`, `np.array(data['cam_K'], dtype=float).reshape`, `np.array`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`, `_millimeters_to_meters`, `RotationMatrix` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:224 (GraspClutter6DScene.from_directory)`

### Class `GraspClutter6DObjectPose`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L110-L140`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L110-L140) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

One object's ground-truth pose in one frame, parsed from one entry of a scene's
`scene_gt.json`, following the BOP dataset format.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_id` | `int` | *(required)* | 1-indexed object id, matching the `obj_%06d` numbering of the dataset's model files and `models_info.json` keys. |
| `camera_T_object` | `HomogeneousTransformationMatrix` | *(required)* | This object's pose (`cam_R_m2c`/`cam_t_m2c` bundled together) relative to the camera. Not yet bound to a reference/child frame - `GraspClutter6DScene` rebinds it to the actual camera/object bodies once they exist, e.g. `HomogeneousTransformationMatrix(data=pose.camera_T_object, reference_frame=camera_body, child_frame=object_body)`. |

#### `GraspClutter6DObjectPose.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L131-L140`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L131-L140) (10 LOC)

```python
@classmethod
def from_json(cls, data: dict) -> Self
```

**Explanation:** Deserializes a single ground-truth object pose entry from GraspClutter6D's `scene_gt.json` into a `GraspClutter6DObjectPose`. It reads `obj_id` as an integer and constructs `camera_T_object` as a `HomogeneousTransformationMatrix` from the 3x3 rotation matrix `cam_R_m2c` and millimeter-to-meter converted translation `cam_t_m2c`.

**Parameters:**
- `data`: `dict`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `int`, `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`, `_millimeters_to_meters`, `RotationMatrix`, `np.array(data['cam_R_m2c'], dtype=float).reshape`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:226 (GraspClutter6DScene.from_directory)`

### Class `GraspClutter6DFrame`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L144-L162`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L144-L162) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

One annotated camera frame of a scene: its camera parameters and the ground-truth pose
of every object visible in it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `image_id` | `str` | *(required)* | The frame's id, exactly as given by `scene_camera.json`/`scene_gt.json` (e.g. `"1"`). GraspClutter6D numbers its four physical cameras (RealSense D415/D435, Azure Kinect, Zivid) and their viewpoints into one flat sequence of frames per scene, so this id does not by itself say which physical camera captured it. |
| `camera` | `GraspClutter6DCameraInfo` | *(required)* | This frame's camera parameters. |
| `object_poses` | `list[GraspClutter6DObjectPose]` | `field(default_factory=list)` | The ground-truth pose of every object visible in this frame. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspClutter6DScene`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L166-L416`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L166-L416) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 10 test

One scene of the GraspClutter6D dataset (https://sites.google.com/view/graspclutter6d),
parsed from its BOP-format `scene_camera.json`/`scene_gt.json`.

> **Important:**
    GraspClutter6D's `models_info.json` gives each object's geometric bounds only
    (diameter and bounding box), not a semantic name - `create_world`'s
    `object_names` parameter must be supplied separately if named semantic
    annotations are wanted.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_id` | `str` | *(required)* | The scene's id, e.g. `"000005"`. |
| `directory` | `Path` | *(required)* | The scene's own extracted folder, directly containing `scene_camera.json`/`scene_gt.json`. |
| `frames` | `list[GraspClutter6DFrame]` | `field(default_factory=list)` | Every frame of this scene. Each frame carries its own `image_id` - see `frame`. |

#### `GraspClutter6DScene.frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L187-L198`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L187-L198) (12 LOC)

```python
def frame(self, image_id: str) -> GraspClutter6DFrame
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `image_id`: `str` — The frame id to look up, e.g. `"1"`.

**Returns:** `GraspClutter6DFrame` — The matching frame.

**Implementation Details:**
- Key calls: `GraspClutter6DImageNotFoundError`
- Raises: `GraspClutter6DImageNotFoundError` (if no frame in `self.frames` has this id.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:277 (GraspClutter6DScene.create_world)`
- Test references: `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:86 (test_from_directory_parses_frames_and_poses)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:95 (test_from_directory_parses_frames_and_poses)`

#### `GraspClutter6DScene.from_directory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L201-L232`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L201-L232) (32 LOC)

```python
@classmethod
def from_directory(cls, scene_id: str, directory: Path) -> Self
```

**Explanation:** Loads a `GraspClutter6DScene` from an extracted scene directory by verifying that both `scene_camera.json` and `scene_gt.json` exist (raising `GraspClutter6DSceneFilesMissingError` otherwise). It parses both JSON files and builds a list of `GraspClutter6DFrame` records pairing each `image_id`'s `GraspClutter6DCameraInfo` with its list of `GraspClutter6DObjectPose` ground-truth annotations.

**Contract (Docstring):** Parse a scene from its extracted directory.

**Parameters:**
- `scene_id`: `str` — The scene's id, e.g. `"000005"`.
- `directory`: `Path` — The scene's own extracted folder.

**Returns:** `Self` — The parsed scene.

**Implementation Details:**
- Key calls: `cls`, `GraspClutter6DFrame`, `GraspClutter6DCameraInfo.from_json`, `GraspClutter6DObjectPose.from_json`, `gt_json.get`, `camera_json.items`, `json.loads`, `gt_file.read_text`, `camera_file.read_text`, `camera_file.is_file` (+2 more)
- Raises: `GraspClutter6DSceneFilesMissingError` (if `scene_camera.json`/ `scene_gt.json` are not both found in `directory`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 9)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/loader.py:306 (GraspClutter6DDatasetLoader.load_scene)`
- Test references: `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:78 (test_from_directory_missing_files_raises)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:83 (test_from_directory_parses_frames_and_poses)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:112 (test_create_world_unknown_frame_raises)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:119 (test_create_world_missing_model_raises)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:129 (test_create_world_places_objects_relative_to_camera)` (+4 more)

#### `GraspClutter6DScene.create_world`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L234-L305`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L234-L305) (72 LOC)

```python
def create_world(self, image_id: str, models_directory: Path, *, with_world_frame: bool=False, mesh_unit_scale: float=float(_millimeters_to_meters(1.0)), object_names: dict[int, str] | None=None) -> World
```

**Explanation:** Builds a `World` for a single GraspClutter6D frame (`image_id`) using object meshes from `models_directory`. It creates a root `camera` body (and optionally reparents it under a `map` body via `_add_world_frame` when `with_world_frame=True`, raising `GraspClutter6DMissingWorldFrameError` if `camera_T_world` is absent), then calls `_create_object_in_world` for every ground-truth object pose, attaching each object's `Connection6DoF` directly to `world.root` so MuJoCo free-joint rules are satisfied.

**Contract (Docstring):** Build a `semantic_digital_twin.world.World` for one frame of this scene.

Every object's pose is computed from its `cam_R_m2c`/`cam_t_m2c` ground truth
relative to the camera - this is always present and unambiguous, unlike the
scene's optional world frame - but its `semantic_digital_twin.world_description.connections.Connection6DoF`
is attached directly to `world.root` (the camera body itself, or the `map` body
when `with_world_frame` adds one), not to the camera body when that is a
different, non-root body: MuJoCo requires a free joint (what Connection6DoF
becomes when this world is mirrored into a simulator) to sit directly on the
world root.

**Parameters:**
- `image_id`: `str` — The frame to build, one of `self.frames`' `image_id`s.
- `models_directory`: `Path` — The extracted `models`/`models_eval`/`models_m` directory containing this frame's objects' `obj_%06d.ply` mesh files.
- `with_world_frame`: `bool` = `False` — If True, also add a `map` root body and place the camera under it via the inverse of the frame's `camera_T_world` (world-to-camera transform). If False (the default), the camera body itself is the world's root - regardless of whether the frame carries a `camera_T_world`, since object poses are always camera-relative and so meaningful either way.
- `mesh_unit_scale`: `float` = `float(_millimeters_to_meters(1.0))` — Factor applied to every loaded mesh's vertices. The default assumes millimeter-unit meshes (the `models`/`models_eval` archives); pass `1.0` when using the meter-unit `models_m`/`models_obj_m` archives.
- `object_names`: `dict[int, str] | None` = `None` — Optional `object_id -> name` lookup for the semantic annotation added to each object (see the class docstring for why this is not in the dataset itself). Objects without an entry get a generic `f"object_{object_id:06d}"` name.

**Returns:** `World` — The built world.

**Implementation Details:**
- Key calls: `enumerate`, `self._create_object_in_world`, `self._add_world_frame`, `GraspClutter6DMissingWorldFrameError`, `World.create_with_root_body`, `self.frame`
- Raises: `GraspClutter6DImageNotFoundError` (if `image_id` is not in `self.frames`.); `GraspClutter6DMissingWorldFrameError` (if `with_world_frame` is True but the frame's camera has no `camera_T_world` to build one from.); `GraspClutter6DObjectModelNotFoundError` (if an object's mesh file is not found in `models_directory`.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:114 (test_create_world_unknown_frame_raises)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:121 (test_create_world_missing_model_raises)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:130 (test_create_world_places_objects_relative_to_camera)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:165 (test_create_world_with_world_frame_positions_camera)`, `test/semantic_digital_twin_test/test_grasp_clutter_6d/test_schema.py:190 (test_create_world_without_world_frame_flag_ignores_available_transform)` (+2 more)

#### `GraspClutter6DScene._add_world_frame`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L307-L340`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L307-L340) (34 LOC)

```python
def _add_world_frame(self, world: World, camera_info: GraspClutter6DCameraInfo, camera_body: Body) -> Body
```

**Explanation:** Inserts a `map` root body above `camera_body` in `world` when building a GraspClutter6D frame with an explicit world frame. It inverts `camera_info.camera_T_world` to obtain `map_T_camera` and adds `map_body` plus a `FixedConnection` from `map_body` to `camera_body` inside a `world.modify_world()` block.

**Contract (Docstring):** Add a `map` root body and place `camera_body` under it via the inverse of the
frame's world-to-camera transform.

**Parameters:**
- `world`: `World` — The world `camera_body` was already added to.
- `camera_info`: `GraspClutter6DCameraInfo` — The frame's camera parameters, with `camera_T_world` present.
- `camera_body`: `Body` — The already-added camera body.

**Returns:** `Body` — The new `map` body.

**Implementation Details:**
- Key calls: `world.modify_world`, `FixedConnection.create_with_dofs`, `world.add_body`, `world.add_connection`, `camera_T_map.inverse`, `HomogeneousTransformationMatrix`, `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:290 (GraspClutter6DScene.create_world)`

#### `GraspClutter6DScene._create_object_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:L342-L416`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py#L342-L416) (75 LOC)

```python
def _create_object_in_world(self, world: World, pose: GraspClutter6DObjectPose, index: int, camera_body: Body, root_body: Body, image_id: str, models_directory: Path, mesh_unit_scale: float, object_names: dict[int, str] | None) -> Body
```

**Explanation:** Instantiates one GraspClutter6D object body in `world` from `models_directory / obj_{id:06d}.ply`, raising `GraspClutter6DObjectModelNotFoundError` if the mesh file is missing. It transforms the camera-relative `pose.camera_T_object` into `root_body`'s frame via `world.transform`, scales the loaded `trimesh` mesh by `mesh_unit_scale` for both visual and collision geometry, connects the body directly to `root_body` with a `Connection6DoF`, and attaches a `NaturalLanguageDescription` semantic annotation.

**Contract (Docstring):** Create one object's body, mesh, connection to `root_body`, and semantic
annotation in `world`.

**Parameters:**
- `world`: `World`
- `pose`: `GraspClutter6DObjectPose`
- `index`: `int` — This object's position in the frame's `object_poses`, used to keep two instances of the same `object_id` in one frame distinct.
- `camera_body`: `Body` — The frame's camera body - always used to compute the object's pose from its ground-truth `cam_R_m2c`/`cam_t_m2c`, since that is always available and unambiguous.
- `root_body`: `Body` — The body the object's `Connection6DoF` is actually attached to. Must be `world.root` (`camera_body` itself when there is no `map` frame, or the `map` body otherwise) - MuJoCo requires a free joint (what Connection6DoF becomes when this world is mirrored for `semantic_digital_twin.adapters.mujoco_video_recording.MujocoVideoRecorder`/ `semantic_digital_twin.adapters.multi_sim.MujocoSim`) to sit directly on the world root; attaching it one level deeper (e.g. to `camera_body` while a separate `map` body is the actual root) raises "free joint can only be used on top level".
- `image_id`: `str`
- `models_directory`: `Path`
- `mesh_unit_scale`: `float`
- `object_names`: `dict[int, str] | None`

**Returns:** `Body`

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_semantic_annotation`, `NaturalLanguageDescription`, `Connection6DoF.create_with_dofs`, `world.add_body`, `world.add_connection`, `ShapeCollection`, `Mesh.from_trimesh`, `HomogeneousTransformationMatrix`, `loaded_mesh.apply_scale` (+8 more)
- Raises: `GraspClutter6DObjectModelNotFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/grasp_clutter_6d_dataset/schema.py:293 (GraspClutter6DScene.create_world)`
