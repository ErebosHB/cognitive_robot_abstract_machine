[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.collision_monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py) (138 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Provides `ExternalCollisionDistanceMonitor` and `SelfCollisionDistanceMonitor`, which register target collision groups on `MotionControlContext`'s collision variable managers and observe `True` whenever the ranked contact distance symbol falls below `distance_threshold`.

> **Module docstring:** Monitors observing how close the collision groups of a robot come to other objects or to
each other.

## Contents

- **Classes:** [`ExternalCollisionDistanceMonitor`](#class-externalcollisiondistancemonitor) (2 methods), [`SelfCollisionDistanceMonitor`](#class-selfcollisiondistancemonitor) (2 methods)

## Classes

### Class `ExternalCollisionDistanceMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:L27-L77`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py#L27-L77) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 8 test

Monitors the distance to the closest external object for a specific collision group
of a body. Turns True if the distance falls below `distance_threshold`.

> **Note:** the input bodies are only used to look up the collision groups.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `Body` | *(required)* | The robot body to monitor. |
| `distance_threshold` | `float` | *(required)* | The distance in meters below which this monitor turns True. |
| `collision_index` | `int` | `0` | Index of the closest collision (0 = closest, 1 = second closest, etc.). |

#### `ExternalCollisionDistanceMonitor.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:L49-L56`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py#L49-L56) (8 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Differs from `cramph.node.StatechartNode.required_context_extensions` in
also requiring the
`giskardpy.motion_statechart.context.MotionControlContext` that holds
the collision managers.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `ExternalCollisionDistanceMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:L58-L77`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py#L58-L77) (20 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — An observation that is True while the `collision_index`-th closest external contact of the group of `body` is closer than `distance_threshold`.

**Implementation Details:**
- Key calls: `MotionNodeArtifacts`, `manager.get_contact_distance_symbol`, `AvoidedExternalContact`, `manager.get_collision_group`, `manager.register_group_of_body`, `self.context.require_extension(extension_type=MotionControlContext).get_or_create_external_collision_manager`, `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`

### Class `SelfCollisionDistanceMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:L84-L138`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py#L84-L138) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 5 test

Monitors the distance between the collision groups of two robot bodies.

Turns True if the distance falls below `distance_threshold`.

> **Note:** the input bodies are only used to look up the collision groups.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `body_a` | `Body` | *(required)* | First robot body to monitor. |
| `body_b` | `Body` | *(required)* | Second robot body to monitor. |
| `distance_threshold` | `float` | *(required)* | The distance in meters below which this monitor turns True. |

#### `SelfCollisionDistanceMonitor.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:L109-L116`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py#L109-L116) (8 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Differs from `cramph.node.StatechartNode.required_context_extensions` in
also requiring the
`giskardpy.motion_statechart.context.MotionControlContext` that holds
the collision managers.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `SelfCollisionDistanceMonitor.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py:L118-L138`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/collision_monitors.py#L118-L138) (21 LOC)

```python
def build_artifacts(self) -> MotionNodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `MotionNodeArtifacts` — An observation that is True while the closest contact between the groups of `body_a` and `body_b` is closer than `distance_threshold`.

**Implementation Details:**
- Key calls: `MotionNodeArtifacts`, `manager.get_contact_distance_symbol`, `manager.avoided_contacts_of`, `manager.body_pair_to_group_pair`, `manager.register_groups_of_body_combination`, `self.context.require_extension(extension_type=MotionControlContext).get_or_create_self_collision_manager`, `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
