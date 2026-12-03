[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.episode_player`

- **Source:** [`segmind/src/segmind/episode_player.py`](../../../../../segmind/src/segmind/episode_player.py) (221 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 2 classes, 0 top-level functions, 16 total functions/methods (15 active, 0 test-only, 1 unreferenced)

## Overview

Defines `SingletonABCMeta` and the abstract `EpisodePlayer` base class (a singleton `PropagatingThread` subclass) for replaying recorded episodes into a `semantic_digital_twin` `World`. Manages player lifecycle state (`PlayerStatus`), readiness signaling (`stop_after_ready`), pause/resume hooks and cooperative wait loops (`_wait_if_paused`, `_wait_to_maintain_frame_rate`), and class-level `pause_resume` / `pause_resume_with_condition` decorators guarded by a shared `RLock`.

## Contents

- **Classes:** [`SingletonABCMeta`](#class-singletonabcmeta) (0 methods), [`EpisodePlayer`](#class-episodeplayer) (14 methods)

## Classes

### Class `SingletonABCMeta`

**Source:** [`segmind/src/segmind/episode_player.py:L20-L26`](../../../../../segmind/src/segmind/episode_player.py#L20-L26) | **Bases:** `SingletonMeta`, `ABCMeta` | **Class references:** 0 prod, 0 test

Combines `SingletonMeta` with `abc.ABCMeta`.

A class's metaclass must be a subclass of the metaclass of each of its bases, so
`SingletonMeta` on its own cannot be used with an abstract base class.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `EpisodePlayer`

**Source:** [`segmind/src/segmind/episode_player.py:L30-L221`](../../../../../segmind/src/segmind/episode_player.py#L30-L221) | **Bases:** `PropagatingThread`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 0 test

The EpisodePlayer class is a base class for all episode players.
It provides common functionality and properties for episode players.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World \| None` | `None` | The world associated with the episode player. |
| `time_between_frames` | `datetime.timedelta \| None` | `field(default_factory=lambda: datetime.timedelta(seconds=0.01))` | The time between frames of the episode player. |
| `use_realtime` | `bool` | `False` | Whether to use realtime or fixed time step. |
| `stop_after_ready` | `bool` | `False` | If True, the episode player will stop after it is ready. |
| `pause_resume_lock` | `ClassVar[RLock]` | `field(default=RLock(), init=False)` | A lock for pausing and resuming the episode player. |
| `_ready` | `bool` | `field(default=False, init=False)` | Whether the episode player is ready to start playing. |
| `_status` | `PlayerStatus` | `field(default=PlayerStatus.CREATED, init=False)` | The status of the episode player. |

#### `EpisodePlayer.status`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L74-L80`](../../../../../segmind/src/segmind/episode_player.py#L74-L80) (7 LOC)

```python
@property
def status(self) -> PlayerStatus
```

**Explanation:** Retrieves the current status of the episode player.

**Returns:** `PlayerStatus` — The current status.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `segmind/src/segmind/episode_player.py:141 (EpisodePlayer._wait_if_paused)`

#### `EpisodePlayer.ready`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L83-L89`](../../../../../segmind/src/segmind/episode_player.py#L83-L89) (7 LOC)

```python
@property
def ready(self) -> bool
```

**Explanation:** Retrieves the ready status of the episode player.

**Returns:** `bool` — The ready status.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/players/data_player.py:79 (DataPlayer.reset)`, `segmind/src/segmind/players/data_player.py:112 (DataPlayer._run)`

#### `EpisodePlayer.ready[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L92-L100`](../../../../../segmind/src/segmind/episode_player.py#L92-L100) (9 LOC)

```python
@ready.setter
def ready(self, value: bool)
```

**Explanation:** Sets the ready status of the episode player.

**Parameters:**
- `value`: `bool` — The ready status.

**Implementation Details:**
- Mutates state: `self._ready`, `self._status`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/players/data_player.py:79 (DataPlayer.reset)`, `segmind/src/segmind/players/data_player.py:112 (DataPlayer._run)`

#### `EpisodePlayer.run`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/episode_player.py:L102-L107`](../../../../../segmind/src/segmind/episode_player.py#L102-L107) (6 LOC)

```python
def run(self)
```

**Explanation:** Starts the episode player.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._status`
- Key calls: `super().run`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.utils.PropagatingThread.run) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.utils.PropagatingThread.run`

#### `EpisodePlayer.pause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L109-L114`](../../../../../segmind/src/segmind/episode_player.py#L109-L114) (6 LOC)

```python
def pause(self)
```

**Explanation:** Pause the episode player frame processing.

**Implementation Details:**
- Mutates state: `self._status`
- Key calls: `self._pause`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `segmind/src/segmind/episode_player.py:192 (EpisodePlayer.pause_resume_with_condition.decorator.wrapper)`

#### `EpisodePlayer._pause`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L117-L121`](../../../../../segmind/src/segmind/episode_player.py#L117-L121) (5 LOC)

```python
@abstractmethod
def _pause(self)
```

**Explanation:** Perform extra functionalities when the episode player is paused.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.players.csv_player.CSVEpisodePlayer._pause`, `segmind.players.json_player.JSONPlayer._pause`
- Intra-package callers: `segmind/src/segmind/episode_player.py:114 (EpisodePlayer.pause)`

#### `EpisodePlayer.resume`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L123-L128`](../../../../../segmind/src/segmind/episode_player.py#L123-L128) (6 LOC)

```python
def resume(self)
```

**Explanation:** Resume the episode player frame processing.

**Implementation Details:**
- Mutates state: `self._status`
- Key calls: `self._resume`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `segmind/src/segmind/episode_player.py:194 (EpisodePlayer.pause_resume_with_condition.decorator.wrapper)`

#### `EpisodePlayer._resume`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L131-L135`](../../../../../segmind/src/segmind/episode_player.py#L131-L135) (5 LOC)

```python
@abstractmethod
def _resume(self)
```

**Explanation:** Perform extra functionalities when the episode player is resumed.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.players.csv_player.CSVEpisodePlayer._resume`, `segmind.players.json_player.JSONPlayer._resume`
- Intra-package callers: `segmind/src/segmind/episode_player.py:128 (EpisodePlayer.resume)`

#### `EpisodePlayer._wait_if_paused`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L137-L142`](../../../../../segmind/src/segmind/episode_player.py#L137-L142) (6 LOC)

```python
def _wait_if_paused(self)
```

**Explanation:** Wait if the episode player is paused.

**Implementation Details:**
- Key calls: `self.kill_event.is_set`, `time.sleep`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/players/data_player.py:100 (DataPlayer._run)`

#### `EpisodePlayer._wait_to_maintain_frame_rate`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L144-L159`](../../../../../segmind/src/segmind/episode_player.py#L144-L159) (16 LOC)

```python
def _wait_to_maintain_frame_rate(self, last_processing_time: float, delta_time: datetime.timedelta | None=None)
```

**Explanation:** Wait to maintain the frame rate of the episode player.

**Parameters:**
- `last_processing_time`: `float` — The time of the last processing.
- `delta_time`: `datetime.timedelta | None` = `None` — The delta time.

**Implementation Details:**
- Key calls: `time.sleep`, `(delta_time - elapsed_time).total_seconds`, `datetime.timedelta`, `time.time`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/players/data_player.py:119 (DataPlayer._run)`

#### `EpisodePlayer.get_instance`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L162-L170`](../../../../../segmind/src/segmind/episode_player.py#L162-L170) (9 LOC)

```python
@classmethod
def get_instance(cls) -> EpisodePlayer
```

**Explanation:** Retrieves the singleton instance of the player.

**Returns:** `EpisodePlayer` — The singleton instance.

**Implementation Details:**
- Key calls: `RuntimeError`
- Raises: `RuntimeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/episode_player.py:188 (EpisodePlayer.pause_resume_with_condition.decorator.wrapper)`

#### `EpisodePlayer.pause_resume_with_condition`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L173-L200`](../../../../../segmind/src/segmind/episode_player.py#L173-L200) (28 LOC)

```python
@classmethod
def pause_resume_with_condition(cls, condition: Callable[[Any], bool]) -> Callable
```

**Explanation:** Classmethod decorator factory that wraps a callable so that, whenever `condition(*args, **kwargs)` evaluates to `True`, the singleton `EpisodePlayer` instance is paused before execution and resumed afterward. Delegates wrapping to the nested `decorator` and `wrapper` functions and serves as the implementation behind the unconditional `pause_resume` decorator.

**Contract (Docstring):** A decorator that pauses the player before the decorated function call if
the condition is met, then resumes it afterward.

**Parameters:**
- `condition`: `Callable[[Any], bool]` — The condition to check before pausing the player.

**Returns:** `Callable` — The wrapped callable.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/episode_player.py:211 (EpisodePlayer.pause_resume)`

##### `EpisodePlayer.pause_resume_with_condition.<locals>.decorator`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L182-L198`](../../../../../segmind/src/segmind/episode_player.py#L182-L198) (17 LOC)

```python
def decorator(func: Callable) -> Callable
```

**Explanation:** Inner decorator closure returned by `EpisodePlayer.pause_resume_with_condition` that binds the target callable `func` using `functools.wraps(func)` and returns `wrapper`.

**Parameters:**
- `func`: `Callable`

**Returns:** `Callable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `pause_resume_with_condition` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `EpisodePlayer.pause_resume_with_condition.decorator.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/episode_player.py:L184-L196`](../../../../../segmind/src/segmind/episode_player.py#L184-L196) (13 LOC)

```python
@wraps(func)
def wrapper(*args, **kwargs) -> Any
```

**Explanation:** Execution wrapper that checks `condition(*args, **kwargs)` and invokes `func` directly when false. When true, it acquires `cls.pause_resume_lock`, fetches the singleton player via `cls.get_instance()`, returns `func(*args, **kwargs)` directly if the player is not `PlayerStatus.PLAYING`, or otherwise calls `instance.pause()`, executes `func`, calls `instance.resume()`, and returns the result.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `cls.get_instance`, `func`, `logger.debug`, `instance.pause`, `instance.resume`, `condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `pause_resume_with_condition.decorator` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EpisodePlayer.pause_resume`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/episode_player.py:L203-L211`](../../../../../segmind/src/segmind/episode_player.py#L203-L211) (9 LOC)

```python
@classmethod
def pause_resume(cls, func: Callable) -> Callable
```

**Explanation:** A decorator that unconditionally pauses the player before the decorated
function call and resumes it afterward.

**Parameters:**
- `func`: `Callable` — The callable to wrap.

**Returns:** `Callable` — The wrapped callable.

**Implementation Details:**
- Key calls: `cls.pause_resume_with_condition(lambda *args, **kwargs: True)`, `cls.pause_resume_with_condition`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EpisodePlayer._join`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/episode_player.py:L213-L221`](../../../../../segmind/src/segmind/episode_player.py#L213-L221) (9 LOC)

```python
def _join(self, timeout=None)
```

**Explanation:** Joins the episode player thread and removes the instance from the singleton dictionary.

**Parameters:**
- `timeout` = `None` — The timeout.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super()._join`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.utils.PropagatingThread._join) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.utils.PropagatingThread._join`
