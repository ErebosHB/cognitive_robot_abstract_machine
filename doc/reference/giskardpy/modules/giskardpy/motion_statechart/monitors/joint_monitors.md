[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.joint_monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py) (52 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Implements `JointPositionReached`, which observes `True` once an `ActiveConnection1DOF` is within `threshold` of a target position, automatically using `shortest_angular_distance` for unlimited continuous revolute joints.

> **Module docstring:** Monitors of the positions of joints.

## Contents

- **Classes:** [`JointPositionReached`](#class-jointpositionreached) (1 methods)

## Classes

### Class `JointPositionReached`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:L23-L52`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py#L23-L52) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `HasThresholdParameter` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 9 test

Monitors if a joint position is reached within a certain threshold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `connection` | `ActiveConnection1DOF` | *(required)* | Monitored joint connection. |
| `position` | `float` | *(required)* | Target position to monitor. |

#### `JointPositionReached.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py:L38-L52`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/joint_monitors.py#L38-L52) (15 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — The observation that the connection is within the threshold of the target position, measured along the shortest angle for a revolute connection without position limits.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `sm.abs`, `isinstance`, `self.connection.dof.has_position_limits`, `sm.shortest_angular_distance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
