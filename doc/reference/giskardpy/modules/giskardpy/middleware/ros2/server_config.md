[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.server_config`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/server_config.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/server_config.py) (19 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `GiskardServerConfig` dataclass holding server lifecycle parameters for `Giskard`, specifically `idle_frequency` (default 20.0 Hz) controlling how frequently `MotionServer` polls for goals and synchronizes world inputs while idle.

> **Module docstring:** Configuration of the goal lifecycle of the Giskard motion server.

## Contents

- **Classes:** [`GiskardServerConfig`](#class-giskardserverconfig) (0 methods)

## Classes

### Class `GiskardServerConfig`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/server_config.py:L11-L19`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/server_config.py#L11-L19) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 21 prod, 30 test

Configures the goal lifecycle of the Giskard motion server.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `idle_frequency` | `float` | `20.0` | Frequency in hertz at which Giskard waits for goals. |

*No methods defined directly on this class (pure data/enum/marker class).*
