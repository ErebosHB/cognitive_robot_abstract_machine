[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.cycle_counter`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/cycle_counter.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/cycle_counter.py) (25 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CycleCounter`, a lightweight monotonic counter shared between Giskard's idle loop and active `ControlLoop`. Both loops call `tick()` at the end of each cycle so tests and observers can wait for server progress without needing to know whether a motion goal is actively executing.

## Contents

- **Classes:** [`CycleCounter`](#class-cyclecounter) (1 methods)

## Classes

### Class `CycleCounter`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/cycle_counter.py:L7-L25`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/cycle_counter.py#L7-L25) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 9 test

Counts how often the motion server made progress.

Both the idle loop and the control loop tick it, so an observer can wait for the
server to make progress without knowing whether it is currently waiting for a goal
or executing one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `completed_cycles` | `int` | `0` | Number of cycles the motion server completed, monotonically increasing. |

#### `CycleCounter.tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/cycle_counter.py:L21-L25`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/cycle_counter.py#L21-L25) (5 LOC)

```python
def tick(self) -> None
```

**Explanation:** Record that one cycle was completed.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.completed_cycles`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:108 (ControlLoop.run_cycle)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:226 (MotionServer.run_idle_cycle)`
