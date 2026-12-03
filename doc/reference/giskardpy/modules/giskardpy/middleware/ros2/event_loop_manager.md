[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.event_loop_manager`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/event_loop_manager.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/event_loop_manager.py) (12 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides a module-scoped `asyncio` event loop accessor (`get_event_loop`) used by `GiskardActionClient.send_goal` to synchronously drive async result-waiting coroutines (`get_result`), lazily recreating and installing a fresh event loop if the current one was closed.

## Contents

- **Top-Level Functions:** [`get_event_loop`](#get_event_loop)

## Top-Level Functions

### `get_event_loop`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/event_loop_manager.py:L7-L12`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/event_loop_manager.py#L7-L12) (6 LOC)

```python
def get_event_loop()
```

**Explanation:** Returns the module-level `asyncio` event loop `_loop` used to bridge synchronous ROS 2 action client calls with async result coroutines, transparently creating and setting a new event loop if `_loop.is_closed()` is true.

**Implementation Details:**
- Key calls: `_loop.is_closed`, `asyncio.new_event_loop`, `asyncio.set_event_loop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:220 (GiskardActionClient.send_goal)`
