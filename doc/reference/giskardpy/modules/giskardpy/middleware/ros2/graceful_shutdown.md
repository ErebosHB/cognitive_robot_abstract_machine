[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.graceful_shutdown`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py) (51 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `GracefulShutdownSignals` context manager used by `Giskard.live` to temporarily route both `SIGINT` and `SIGTERM` into `KeyboardInterrupt` and restore the previous handlers on exit, ensuring ROS 2 launch escalation stops the robot uniformly.

## Contents

- **Classes:** [`GracefulShutdownSignals`](#class-gracefulshutdownsignals) (3 methods)

## Classes

### Class `GracefulShutdownSignals`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py:L15-L51`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py#L15-L51) | **Bases:** `AbstractContextManager` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 6 test

Turns SIGINT and SIGTERM into a `KeyboardInterrupt` for the duration of a
`with` block, and restores whatever handlers were installed before on exit.

A ROS2 launch file sends SIGINT first and escalates to SIGTERM if the process does
not exit in time. Handling both the same way lets the robot stop the same way
regardless of which one arrives.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_original_sigint_handler` | `SignalHandler` | `field(init=False, default=None)` | The SIGINT handler that was installed before entering the `with` block. |
| `_original_sigterm_handler` | `SignalHandler` | `field(init=False, default=None)` | The SIGTERM handler that was installed before entering the `with` block. |

#### `GracefulShutdownSignals.__enter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py:L35-L42`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py#L35-L42) (8 LOC)

```python
def __enter__(self) -> GracefulShutdownSignals
```

**Explanation:** Installs `_raise_keyboard_interrupt` as the handler for both `signal.SIGINT` and `signal.SIGTERM`, saving the previously registered handlers so `__exit__` can restore them.

**Returns:** `GracefulShutdownSignals`

**Implementation Details:**
- Mutates state: `self._original_sigint_handler`, `self._original_sigterm_handler`
- Key calls: `signal.signal`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GracefulShutdownSignals.__exit__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py:L44-L46`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py#L44-L46) (3 LOC)

```python
def __exit__(self, exception_type, exception, traceback) -> None
```

**Explanation:** Restores the original `SIGINT` and `SIGTERM` signal handlers saved by `__enter__` upon leaving the `with` block.

**Parameters:**
- `exception_type`
- `exception`
- `traceback`

**Returns:** `None`

**Implementation Details:**
- Key calls: `signal.signal`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GracefulShutdownSignals._raise_keyboard_interrupt`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py:L50-L51`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py#L50-L51) (2 LOC)

```python
@staticmethod
@called_positionally
def _raise_keyboard_interrupt(signum: int, frame: FrameType | None) -> None
```

**Explanation:** Static signal handler callback that unconditionally raises `KeyboardInterrupt`, allowing `Giskard.live` and `MotionServer.live` to stop the robot uniformly on either `SIGINT` or `SIGTERM`.

**Parameters:**
- `signum`: `int`
- `frame`: `FrameType | None`

**Returns:** `None`

**Implementation Details:**
- Raises: `KeyboardInterrupt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py:37 (GracefulShutdownSignals.__enter__)`, `giskardpy/src/giskardpy/middleware/ros2/graceful_shutdown.py:40 (GracefulShutdownSignals.__enter__)`
