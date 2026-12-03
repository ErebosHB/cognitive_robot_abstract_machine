[Master Index](../../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../../README.md)

# Module `giskardpy.middleware.ros2.utils.asynio_utils`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/utils/asynio_utils.py`](../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/utils/asynio_utils.py) (10 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides the lightweight `wait_until_not_none` asyncio polling helper used by `GiskardActionClient.get_result` to yield cooperatively until a ROS callback populates an attribute.

## Contents

- **Top-Level Functions:** [`wait_until_not_none`](#wait_until_not_none)

## Top-Level Functions

### `wait_until_not_none`

- **Kind:** `async_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/utils/asynio_utils.py:L5-L10`](../../../../../../../../giskardpy/src/giskardpy/middleware/ros2/utils/asynio_utils.py#L5-L10) (6 LOC)

```python
async def wait_until_not_none(variable_getter: Callable[[], Any | None], check_interval: float=0.1) -> Any
```

**Explanation:** Async polling loop that repeatedly calls `variable_getter()` and sleeps `check_interval` seconds (default `0.1`) until a non-`None` value is returned, then returns that value. Used by `GiskardActionClient.get_result` to await result arrival.

**Parameters:**
- `variable_getter`: `Callable[[], Any | None]`
- `check_interval`: `float` = `0.1`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `variable_getter`, `asyncio.sleep`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/action_client.py:237 (GiskardActionClient.get_result)`
