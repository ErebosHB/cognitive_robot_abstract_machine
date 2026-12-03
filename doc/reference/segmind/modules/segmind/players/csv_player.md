[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.players.csv_player`

- **Source:** [`segmind/src/segmind/players/csv_player.py`](../../../../../../segmind/src/segmind/players/csv_player.py) (97 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CSVEpisodePlayer`, a concrete `FilePlayer` that streams episode frames from a CSV table using `pandas.read_csv`. It discovers object names from `<name>:position_0..2` / `<name>:quaternion_0..3` column prefixes, converts the CSV quaternion ordering (swapping index 0 and 3 to translate WXYZ to XYZW), applies optional `position_shift`, and resolves each named `Body` in `self.world`.

## Contents

- **Classes:** [`CSVEpisodePlayer`](#class-csvepisodeplayer) (4 methods)

## Classes

### Class `CSVEpisodePlayer`

**Source:** [`segmind/src/segmind/players/csv_player.py:L15-L97`](../../../../../../segmind/src/segmind/players/csv_player.py#L15-L97) | **Bases:** `FilePlayer` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 0 prod, 4 test

Plays the episode from a CSV file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_frames` | `pd.DataFrame` | `field(default=None, init=False, hash=False, compare=False)` | The data frames of the CSV file. |
| `data_object_names` | `set[str]` | `field(default=None, init=False, hash=False, compare=False)` | The names of the objects in the CSV file. |

#### `CSVEpisodePlayer.get_frame_data_generator`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/csv_player.py:L34-L48`](../../../../../../segmind/src/segmind/players/csv_player.py#L34-L48) (15 LOC)

```python
def get_frame_data_generator(self)
```

**Explanation:** Reads the CSV file and generates the frame data.

**Returns:** the frame data generator.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Mutates state: `self.data_frames`, `self.data_object_names`
- Key calls: `enumerate`, `self.data_frames.iterrows`, `FrameData`, `float`, `objects_data.to_dict`, `v.split`, `pd.read_csv`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.players.data_player.DataPlayer.get_frame_data_generator) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.players.data_player.DataPlayer.get_frame_data_generator`

#### `CSVEpisodePlayer._pause`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/csv_player.py:L50-L53`](../../../../../../segmind/src/segmind/players/csv_player.py#L50-L53) (4 LOC)

```python
def _pause(self)
```

**Explanation:** Pauses the episode player.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.episode_player.EpisodePlayer._pause) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.episode_player.EpisodePlayer._pause`

#### `CSVEpisodePlayer._resume`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/csv_player.py:L55-L58`](../../../../../../segmind/src/segmind/players/csv_player.py#L55-L58) (4 LOC)

```python
def _resume(self)
```

**Explanation:** Resumes the episode player.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.episode_player.EpisodePlayer._resume) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.episode_player.EpisodePlayer._resume`

#### `CSVEpisodePlayer.get_objects_poses`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/csv_player.py:L60-L97`](../../../../../../segmind/src/segmind/players/csv_player.py#L60-L97) (38 LOC)

```python
def get_objects_poses(self, frame_data: FrameData) -> dict[Body, Pose]
```

**Explanation:** Extracts a `dict[Body, Pose]` for a single CSV `FrameData` row by iterating over `self.data_object_names` and reading `<obj_name>:position_0..2` and `<obj_name>:quaternion_0..3`. Swaps quaternion components 0 and 3 to convert WXYZ ordering from the CSV into XYZW expected by `Pose.from_xyz_quaternion`, tags `obj_pose.timestamp = frame_data.time`, adds `self.position_shift` if configured, and maps the pose to `self.world.get_body_by_name(obj_name)`.

**Contract (Docstring):** Extracts the poses of the objects from the frame data.

**Parameters:**
- `frame_data`: `FrameData` — The frame data.

**Returns:** `dict[Body, Pose]` — A dictionary mapping bodies to poses.

**Implementation Details:**
- Key calls: `range`, `Pose.from_xyz_quaternion`, `self.world.get_body_by_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.players.data_player.DataPlayer.get_objects_poses) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.players.data_player.DataPlayer.get_objects_poses`
