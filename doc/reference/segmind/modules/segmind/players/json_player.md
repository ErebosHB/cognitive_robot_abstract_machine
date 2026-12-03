[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.players.json_player`

- **Source:** [`segmind/src/segmind/players/json_player.py`](../../../../../../segmind/src/segmind/players/json_player.py) (150 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (4 active, 1 test-only, 1 unreferenced)

## Overview

Implements `JSONPlayer`, a concrete `FilePlayer` for replaying recorded multi-object pose trajectories stored in JSON scene dictionaries (e.g., BOP/6D-pose style outputs indexed by `scene_id` and integer frame ID). Maps numeric object IDs to world body names via `obj_id_to_name`, converts 3x3 rotation matrices `R` and translations `t` into `Pose` objects via `RotationMatrix`, and includes a `transform_to_stl` utility using `trimesh` to convert `.ply` assets to `.stl`.

## Contents

- **Classes:** [`JSONPlayer`](#class-jsonplayer) (6 methods)

## Classes

### Class `JSONPlayer`

**Source:** [`segmind/src/segmind/players/json_player.py:L24-L150`](../../../../../../segmind/src/segmind/players/json_player.py#L24-L150) | **Bases:** `FilePlayer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 3 test

Plays the episode from a JSON file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scene_id` | `int` | `1` | ID of the scene to play. |
| `mesh_scale` | `float` | `0.001` | Sets the scale of the meshes. |
| `obj_id_to_name` | `dict[int, str] \| None` | `None` | Mapping from object ID to object name. It also selects what is replayed: objects whose ID is not in this mapping are ignored, since the file may contain objects that have no body in the world. |
| `data_object_names` | `set[str]` | `field(default=None, init=False)` | The names of the objects in the file. |
| `object_meshes` | `dict[Body, Geometry]` | `field(default_factory=dict, init=False)` | Meshes of the objects in the file. |
| `correction_quaternions` | `dict[Body, np.ndarray]` | `field(default_factory=dict, init=False)` | Correction quaternions for the objects in the file. |
| `base_origin_of_objects` | `dict[Body, np.ndarray]` | `field(default_factory=dict, init=False)` | Sets the origin of the objects to the base of the robot. |
| `average_rotation_correction_matrix` | `np.ndarray \| None` | `field(default=None, init=False)` | Correction matrix for the average rotation of the objects. |

#### `JSONPlayer.get_frame_data_generator`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/json_player.py:L77-L91`](../../../../../../segmind/src/segmind/players/json_player.py#L77-L91) (15 LOC)

```python
def get_frame_data_generator(self)
```

**Explanation:** Generates the frame data from the json file.

**Returns:** the frame data generator.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.data_frames`
- Key calls: `enumerate`, `self.data_frames.items`, `FrameData`, `self.time_between_frames.total_seconds`, `dict`, `sorted`, `int`, `open`, `json.load`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.players.data_player.DataPlayer.get_frame_data_generator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.players.data_player.DataPlayer.get_frame_data_generator`

#### `JSONPlayer._pause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/json_player.py:L93-L93`](../../../../../../segmind/src/segmind/players/json_player.py#L93-L93) (1 LOC)

```python
def _pause(self)
```

**Explanation (Inherited from `segmind.episode_player.EpisodePlayer._pause`):** Perform extra functionalities when the episode player is paused.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.episode_player.EpisodePlayer._pause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.episode_player.EpisodePlayer._pause`

#### `JSONPlayer._resume`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/json_player.py:L95-L95`](../../../../../../segmind/src/segmind/players/json_player.py#L95-L95) (1 LOC)

```python
def _resume(self)
```

**Explanation (Inherited from `segmind.episode_player.EpisodePlayer._resume`):** Perform extra functionalities when the episode player is resumed.

No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.episode_player.EpisodePlayer._resume) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.episode_player.EpisodePlayer._resume`

#### `JSONPlayer.get_objects_poses`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/json_player.py:L97-L134`](../../../../../../segmind/src/segmind/players/json_player.py#L97-L134) (38 LOC)

```python
def get_objects_poses(self, frame_data: FrameData) -> dict[Body, Pose]
```

**Explanation:** Parses a single JSON `FrameData` dictionary mapping stringified integer object IDs to detection lists (`{"R": 9-element rotation matrix, "t": 3-element translation, "time": timestamp}`). Filters objects through `self.obj_id_to_name` (logging a debug skip for unmapped IDs), reshapes `R` to 3x3 to convert via `RotationMatrix(data=r).quaternion.to_np()`, constructs a `Pose.from_xyz_quaternion` with `timestamp`, and maps it to `self.world.get_body_by_name(body_name)`.

**Contract (Docstring):** Extracts the poses of the objects from the frame data.

**Parameters:**
- `frame_data`: `FrameData` — The frame data.

**Returns:** `dict[Body, Pose]` — A dictionary mapping bodies to poses.

**Implementation Details:**
- Key calls: `objects_data.items`, `obj_id_to_name.get`, `int`, `logger.debug`, `np.array(R).reshape`, `np.array`, `RotationMatrix`, `R_mat.quaternion.to_np`, `Pose.from_xyz_quaternion`, `self.world.get_body_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.players.data_player.DataPlayer.get_objects_poses) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.players.data_player.DataPlayer.get_objects_poses`

#### `JSONPlayer.get_joint_states`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/players/json_player.py:L136-L137`](../../../../../../segmind/src/segmind/players/json_player.py#L136-L137) (2 LOC)

```python
def get_joint_states(self, frame_data: FrameData) -> dict[str, float]
```

**Explanation:** Unimplemented stub method (body is `pass`) whose signature indicates intended extraction of `dict[str, float]` joint states from a JSON `FrameData` record. Currently unreferenced across the entire repository (`UNREFERENCED`) and always returns `None`.

**Parameters:**
- `frame_data`: `FrameData`

**Returns:** `dict[str, float]`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `JSONPlayer.transform_to_stl`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/players/json_player.py:L139-L150`](../../../../../../segmind/src/segmind/players/json_player.py#L139-L150) (12 LOC)

```python
def transform_to_stl(self, path: str)
```

**Explanation:** Transform ply files to stl files

**Parameters:**
- `path`: `str` — Path to ply files

**Implementation Details:**
- Key calls: `os.listdir`, `filename.lower().endswith`, `filename.lower`, `os.path.join`, `os.path.splitext`, `trimesh.load`, `mesh.export`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_episode_replay/test_json_player.py:38 (test_json_player_context)`
