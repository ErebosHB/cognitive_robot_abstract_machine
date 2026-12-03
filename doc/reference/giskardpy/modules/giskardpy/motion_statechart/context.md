[Master Index](../../../../README.md) / [Package Guide (`giskardpy`)](../../../README.md)

# Module `giskardpy.motion_statechart.context`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py) (113 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Defines `MotionControlContext` (`cramph.context.ContextExtension`), supplying motion statechart nodes with `QPControllerConfig` and lazily created, shared `SelfCollisionVariableManager` and `ExternalCollisionVariableManager` instances registered as consumers on `world.collision_manager`, plus automatic cleanup when a run finishes.

## Contents

- **Classes:** [`MotionControlContext`](#class-motioncontrolcontext) (5 methods)

## Classes

### Class `MotionControlContext`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py:L20-L113`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py#L20-L113) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 26 prod, 12 test

What motion statechart nodes need from motion control while they are built and
ticked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `qp_controller_config` | `QPControllerConfig` | *(required)* | The configuration of the QP controller that turns the constraints of the nodes into commands. |
| `self_collision_manager` | `SelfCollisionVariableManager \| None` | `field(init=False, default=None, repr=False, compare=False)` | The self collision variable manager shared by all self collision avoidance nodes, None until one of them requests it. |
| `external_collision_manager` | `ExternalCollisionVariableManager \| None` | `field(init=False, default=None, repr=False, compare=False)` | The external collision variable manager shared by all external collision avoidance nodes, None until one of them requests it. |

#### `MotionControlContext.get_or_create_self_collision_manager`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py:L48-L62`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py#L48-L62) (15 LOC)

```python
def get_or_create_self_collision_manager(self, *, context: StatechartContext) -> SelfCollisionVariableManager
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `context`: `StatechartContext` — The context this extension belongs to.

**Returns:** `SelfCollisionVariableManager` — `self_collision_manager`, created in `context` on first request.

**Implementation Details:**
- Mutates state: `self.self_collision_manager`
- Key calls: `SelfCollisionVariableManager`, `context.world.collision_manager.add_collision_consumer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:124 (SelfCollisionDistanceMonitor.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:635 (_SelfCollisionAvoidanceTask.build)`

#### `MotionControlContext.get_or_create_external_collision_manager`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py:L64-L79`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py#L64-L79) (16 LOC)

```python
def get_or_create_external_collision_manager(self, *, context: StatechartContext) -> ExternalCollisionVariableManager
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `context`: `StatechartContext` — The context this extension belongs to.

**Returns:** `ExternalCollisionVariableManager` — `external_collision_manager`, created in `context` on first request.

**Implementation Details:**
- Mutates state: `self.external_collision_manager`
- Key calls: `ExternalCollisionVariableManager`, `context.world.collision_manager.add_collision_consumer`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:64 (ExternalCollisionDistanceMonitor.build_artifacts)`, `giskardpy/src/giskardpy/motion_statechart/tasks/collision_avoidance.py:368 (_ExternalCollisionAvoidanceTask.build)`

#### `MotionControlContext._registered_collision_variable_managers`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py:L82-L95`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py#L82-L95) (14 LOC)

```python
@property
def _registered_collision_variable_managers(self) -> list[BaseCollisionVariableManager]
```

**Explanation:** Read-only property returning `[manager for manager in (self.self_collision_manager, self.external_collision_manager) if manager is not None]`.

**Returns:** `list[BaseCollisionVariableManager]` — The collision variable managers that nodes have requested so far.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/context.py:103 (MotionControlContext.requires_collision_checking)`, `giskardpy/src/giskardpy/motion_statechart/context.py:110 (MotionControlContext.cleanup)`

#### `MotionControlContext.requires_collision_checking`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py:L98-L103`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py#L98-L103) (6 LOC)

```python
@property
def requires_collision_checking(self) -> bool
```

**Explanation:** Read-only property returning `len(self._registered_collision_variable_managers) > 0`.

**Returns:** `bool` — True if a node requested a collision variable manager and therefore needs collisions to be computed in every control cycle.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `giskardpy/src/giskardpy/motion_control.py:106 (MotionControl.before_tick)`

#### `MotionControlContext.cleanup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/context.py:L105-L113`](../../../../../../giskardpy/src/giskardpy/motion_statechart/context.py#L105-L113) (9 LOC)

```python
def cleanup(self) -> None
```

**Explanation:** Removes the collision variable managers from the collision manager they were
added to.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.external_collision_manager`, `self.self_collision_manager`
- Key calls: `manager.collision_manager.remove_collision_consumer`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.context.ContextExtension.cleanup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.context.ContextExtension.cleanup`
