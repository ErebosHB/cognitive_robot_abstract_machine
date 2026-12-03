[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.ros2_nodes.force_torque_monitor`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py) (71 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Implements `ForceTorqueNode` (subscribing to `geometry_msgs/WrenchStamped` with NumPy force/torque vector and magnitude helpers) and `ForceImpactMonitor`, which observes `True` once the measured force norm exceeds `force_threshold`.

> **Module docstring:** Nodes that read a force-torque sensor from a ROS 2 topic.

## Contents

- **Classes:** [`ForceTorqueNode`](#class-forcetorquenode) (4 methods), [`ForceImpactMonitor`](#class-forceimpactmonitor) (1 methods)

## Classes

### Class `ForceTorqueNode`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L17-L47`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L17-L47) | **Bases:** `TopicSubscriberNode[WrenchStamped]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 3 test

Superclass for all nodes that subscribe to a ROS topic that contains force and
torque data.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `msg_type` | `WrenchStamped` | `field(init=False, default=WrenchStamped)` |  |

#### `ForceTorqueNode.force_as_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L25-L32`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L25-L32) (8 LOC)

```python
def force_as_np(self) -> np.ndarray
```

**Explanation:** Extracts the 3D linear force components `[x, y, z]` from `self.current_msg.wrench.force` as a NumPy `ndarray`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:35 (ForceTorqueNode.force_magnitude)`

#### `ForceTorqueNode.force_magnitude`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L34-L35`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L34-L35) (2 LOC)

```python
def force_magnitude(self) -> float
```

**Explanation:** Computes and returns the scalar Euclidean norm (`float(np.linalg.norm(...))`) of `self.force_as_np()`, used by `ForceImpactMonitor.on_tick` to detect contact forces exceeding `force_threshold`.

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `np.linalg.norm`, `self.force_as_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:69 (ForceImpactMonitor.on_tick)`

#### `ForceTorqueNode.torque_as_np`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L37-L44`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L37-L44) (8 LOC)

```python
def torque_as_np(self) -> np.ndarray
```

**Explanation:** Extracts the 3D torque components `[x, y, z]` from `self.current_msg.wrench.torque` as a NumPy `ndarray`.

**Returns:** `np.ndarray`

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:47 (ForceTorqueNode.torque_magnitude)`

#### `ForceTorqueNode.torque_magnitude`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L46-L47`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L46-L47) (2 LOC)

```python
def torque_magnitude(self) -> float
```

**Explanation:** Computes and returns the scalar Euclidean norm (`float(np.linalg.norm(...))`) of `self.torque_as_np()`.

**Returns:** `float`

**Implementation Details:**
- Key calls: `float`, `np.linalg.norm`, `self.torque_as_np`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ForceImpactMonitor`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L51-L71`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L51-L71) | **Bases:** `ForceTorqueNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 6 test

This node checks if the force magnitude is above `force_threshold`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `force_threshold` | `float` | *(required)* | The force magnitude above which this monitor observes true, in newtons. |

#### `ForceImpactMonitor.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:L61-L71`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py#L61-L71) (11 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_tick`):** > **Warning:** If you override this method, make sure to call `super().on_tick(context)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None` — `ObservationStateValue.UNKNOWN` until a message arrives, then whether the measured force exceeds `force_threshold`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.force_magnitude`, `self.has_msg`, `super().on_tick`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_tick, cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_tick`, `cramph.node.StatechartNode.on_tick`
