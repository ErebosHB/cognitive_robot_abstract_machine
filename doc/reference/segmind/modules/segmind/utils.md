[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.utils`

- **Source:** [`segmind/src/segmind/utils.py`](../../../../../segmind/src/segmind/utils.py) (45 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Defines `PropagatingThread`, an abstract dataclass-compatible `threading.Thread` base class (`eq=False` to preserve thread identity hashing) that provides cooperative cancellation through `kill_event` (`threading.Event`) and stores an `exception` slot. Subclassed by `EpisodePlayer` to run episode playback on a background thread.

## Contents

- **Classes:** [`PropagatingThread`](#class-propagatingthread) (5 methods)

## Classes

### Class `PropagatingThread`

**Source:** [`segmind/src/segmind/utils.py:L12-L45`](../../../../../segmind/src/segmind/utils.py#L12-L45) | **Bases:** `threading.Thread`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

A dataclass-compatible thread base that supports cooperative stopping via a kill event.
`eq=False` preserves identity-based hashing, which `threading.Thread` requires
when registering instances internally on initialization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `exception` | `Exception \| None` | `field(default=None, init=False)` | Exception that was raised in the thread. |

#### `PropagatingThread.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/utils.py:L24-L26`](../../../../../segmind/src/segmind/utils.py#L24-L26) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Bridges `@dataclass` construction with `threading.Thread` initialization by invoking `super().__init__()` (which registers the thread object using identity-based hashing preserved by `eq=False`) and creating `self.kill_event = threading.Event()` for cooperative cancellation.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.kill_event`
- Key calls: `threading.Event`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.players.data_player.DataPlayer.__post_init__`, `segmind.players.data_player.FilePlayer.__post_init__`
- Intra-package callers: `segmind/src/segmind/players/data_player.py:71 (DataPlayer.__post_init__)`

#### `PropagatingThread.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/utils.py:L28-L30`](../../../../../segmind/src/segmind/utils.py#L28-L30) (3 LOC)

```python
def run(self)
```

**Explanation:** Overrides `threading.Thread.run` to clear `self.exception = None` and dispatch execution to the subclass's abstract `_run()` method. Subclassed by `EpisodePlayer.run`, which sets `_status = PlayerStatus.PLAYING` before calling `super().run()`.

**Implementation Details:**
- Mutates state: `self.exception`
- Key calls: `self._run`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.episode_player.EpisodePlayer.run`
- Intra-package callers: `segmind/src/segmind/episode_player.py:107 (EpisodePlayer.run)`

#### `PropagatingThread._run`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/utils.py:L33-L34`](../../../../../segmind/src/segmind/utils.py#L33-L34) (2 LOC)

```python
@abstractmethod
def _run(self)
```

**Explanation:** Abstract thread body hook that concrete `PropagatingThread` subclasses (such as `DataPlayer`) implement to perform their background work loop while polling `self.kill_event`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.players.data_player.DataPlayer._run`
- Intra-package callers: `segmind/src/segmind/utils.py:30 (PropagatingThread.run)`

#### `PropagatingThread.stop`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/utils.py:L36-L41`](../../../../../segmind/src/segmind/utils.py#L36-L41) (6 LOC)

```python
def stop(self)
```

**Explanation:** Stop the event detector.

**Implementation Details:**
- Key calls: `self._join`, `self.kill_event.set`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `PropagatingThread._join`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/utils.py:L44-L45`](../../../../../segmind/src/segmind/utils.py#L44-L45) (2 LOC)

```python
@abstractmethod
def _join(self, timeout=None)
```

**Explanation:** Abstract cleanup hook invoked by `PropagatingThread.stop()` after setting `self.kill_event`, intended to join the thread and release subclass resources. Implemented by `EpisodePlayer._join` to remove the singleton entry from `EpisodePlayer._instances`.

**Parameters:**
- `timeout` = `None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `segmind.episode_player.EpisodePlayer._join`
- Intra-package callers: `segmind/src/segmind/episode_player.py:221 (EpisodePlayer._join)`, `segmind/src/segmind/utils.py:41 (PropagatingThread.stop)`
