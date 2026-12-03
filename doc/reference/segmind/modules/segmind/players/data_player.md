[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.players.data_player`

- **Source:** [`segmind/src/segmind/players/data_player.py`](../../../../../../segmind/src/segmind/players/data_player.py) (172 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 3 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines `FrameData`, `FrameDataGenerator`, abstract `DataPlayer`, and abstract `FilePlayer` for driving a `World` from sequential pose streams. `DataPlayer._run` iterates through `frame_data_generator`, honors `kill_event` and pause state, updates `parent_connection.origin` for every matching collidable body in `self.world` via `process_objects_data`, enforces frame pacing (`time_between_frames` and optional `use_realtime`), and transitions `status` to `STOPPED` upon exhaustion; `FilePlayer` adds `file_path`, default sibling `models` directory resolution, and `position_shift`.

## Contents

- **Classes:** [`FrameData`](#class-framedata) (0 methods), [`DataPlayer`](#class-dataplayer) (6 methods), [`FilePlayer`](#class-fileplayer) (1 methods)

## Classes

### Class `FrameData`

**Source:** [`segmind/src/segmind/players/data_player.py:L23-L41`](../../../../../../segmind/src/segmind/players/data_player.py#L23-L41) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 0 test

A dataclass to store the frame data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `time` | `float` | *(required)* | The time of the frame. |
| `objects_data` | `dict[str, float]` | *(required)* | The objects data which contains the poses of the objects. |
| `frame_idx` | `int` | *(required)* | The frame index. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DataPlayer`

**Source:** [`segmind/src/segmind/players/data_player.py:L48-L145`](../../../../../../segmind/src/segmind/players/data_player.py#L48-L145) | **Bases:** `EpisodePlayer`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 1 prod, 0 test

Abstract class for players that play the episode from a data source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `frame_callbacks` | `list[Callable[[float], None]]` | `field(default_factory=list, hash=False, compare=False)` | Callbacks that will be called every time a new frame is processed. |
| `sync_robot_only` | `bool` | `False` | If True, only the robot will be synchronized. |
| `frame_data_generator` | `FrameDataGenerator` | `field(init=False)` | The generator that yields frame data for playback. |

#### `DataPlayer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/players/data_player.py:L70-L72`](../../../../../../segmind/src/segmind/players/data_player.py#L70-L72) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the underlying `PropagatingThread` via `super().__post_init__()` and eagerly constructs `self.frame_data_generator` by invoking the subclass's `get_frame_data_generator()`. Prepares the player so starting its thread immediately enters `_run()` with an open frame iterator.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.frame_data_generator`
- Key calls: `self.get_frame_data_generator`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `segmind.utils.PropagatingThread.__post_init__`
- Overridden by: `segmind.players.data_player.FilePlayer.__post_init__`
- Intra-package callers: `segmind/src/segmind/players/data_player.py:170 (FilePlayer.__post_init__)`

#### `DataPlayer.reset`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/players/data_player.py:L74-L81`](../../../../../../segmind/src/segmind/players/data_player.py#L74-L81) (8 LOC)

```python
def reset(self)
```

**Explanation:** Reset the player to its initial state.

**Implementation Details:**
- Mutates state: `self.frame_callbacks`, `self.frame_data_generator`, `self.ready`
- Key calls: `self.get_frame_data_generator`, `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `segmind/src/segmind/event_logger.py:100 (EventLogger.reset)`

#### `DataPlayer.get_frame_data_generator`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/players/data_player.py:L84-L87`](../../../../../../segmind/src/segmind/players/data_player.py#L84-L87) (4 LOC)

```python
@abstractmethod
def get_frame_data_generator(self) -> FrameDataGenerator
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `FrameDataGenerator` — the frame data generator.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `segmind.players.csv_player.CSVEpisodePlayer.get_frame_data_generator`, `segmind.players.json_player.JSONPlayer.get_frame_data_generator`
- Intra-package callers: `segmind/src/segmind/players/data_player.py:72 (DataPlayer.__post_init__)`, `segmind/src/segmind/players/data_player.py:81 (DataPlayer.reset)`

#### `DataPlayer._run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/data_player.py:L89-L122`](../../../../../../segmind/src/segmind/players/data_player.py#L89-L122) (34 LOC)

```python
def _run(self)
```

**Explanation:** Implements the background playback loop for `DataPlayer`, iterating over `self.frame_data_generator` until exhausted, killed (`kill_event`), or stopped (`PlayerStatus.STOPPED`). On each frame it blocks while paused (`_wait_if_paused`), sleeps `time_between_frames`, calls `process_objects_data(frame_data)` to write body poses into `self.world`, sets `self.ready = True` (which sets `_status = STOPPED` if `stop_after_ready=True`), optionally enforces real-time pacing via `_wait_to_maintain_frame_rate` when `use_realtime=True`, and finally marks `_status = PlayerStatus.STOPPED` on exit.

**Contract (Docstring):** Starts the episode player and processes the frames, while also setting the time
between frames.

**Implementation Details:**
- Mutates state: `self._status`, `self.ready`
- Key calls: `self.kill_event.is_set`, `self._wait_if_paused`, `time.time`, `time.sleep`, `self.time_between_frames.total_seconds`, `self.process_objects_data`, `timedelta`, `self._wait_to_maintain_frame_rate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.utils.PropagatingThread._run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.utils.PropagatingThread._run`

#### `DataPlayer.process_objects_data`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/players/data_player.py:L124-L135`](../../../../../../segmind/src/segmind/players/data_player.py#L124-L135) (12 LOC)

```python
def process_objects_data(self, frame_data: FrameData)
```

**Explanation:** Process the objects data, by extracting and setting the poses of objects.

**Parameters:**
- `frame_data`: `FrameData` — The frame data.

**Implementation Details:**
- Key calls: `self.get_objects_poses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/players/data_player.py:110 (DataPlayer._run)`

#### `DataPlayer.get_objects_poses`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/players/data_player.py:L138-L145`](../../../../../../segmind/src/segmind/players/data_player.py#L138-L145) (8 LOC)

```python
@abstractmethod
def get_objects_poses(self, frame_data: FrameData) -> dict[Body, Pose]
```

**Explanation:** Get the poses of the objects.

**Parameters:**
- `frame_data`: `FrameData` — The frame data.

**Returns:** `dict[Body, Pose]` — The poses of the objects.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.players.csv_player.CSVEpisodePlayer.get_objects_poses`, `segmind.players.json_player.JSONPlayer.get_objects_poses`
- Intra-package callers: `segmind/src/segmind/players/data_player.py:130 (DataPlayer.process_objects_data)`

### Class `FilePlayer`

**Source:** [`segmind/src/segmind/players/data_player.py:L149-L172`](../../../../../../segmind/src/segmind/players/data_player.py#L149-L172) | **Bases:** `DataPlayer`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

Plays the episode from a file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `file_path` | `str` | `''` | The path to the file. |
| `models_dir` | `str \| None` | `None` | The directory containing the models. |
| `position_shift` | `Vector3 \| None` | `None` | Position shift that needs to be applied to the objects. |

#### `FilePlayer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/players/data_player.py:L169-L172`](../../../../../../segmind/src/segmind/players/data_player.py#L169-L172) (4 LOC)

```python
def __post_init__(self)
```

**Explanation:** Calls `super().__post_init__()` to initialize thread state and the frame data generator, then defaults `self.models_dir` to the sibling `models` directory next to `self.file_path` (`os.path.join(os.path.dirname(self.file_path), "models")`) whenever `models_dir` was not explicitly supplied.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.models_dir`
- Key calls: `os.path.join`, `os.path.dirname`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.players.data_player.DataPlayer.__post_init__, segmind.utils.PropagatingThread.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.players.data_player.DataPlayer.__post_init__`, `segmind.utils.PropagatingThread.__post_init__`
