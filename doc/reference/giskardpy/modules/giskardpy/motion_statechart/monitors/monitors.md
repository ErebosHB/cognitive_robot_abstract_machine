[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.monitors.monitors`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py) (121 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `LocalMinimumReached`, a convergence monitor built on `velocity_convergence_expression` that observes `True` once selected (or all active) DOF velocities fall below scaled fractions of their limits after a minimum elapsed time measured optionally from the monitor's own start cycle.

> **Module docstring:** General motion statechart monitors, such as the one that observes when the motion has
reached a local minimum.

## Contents

- **Classes:** [`LocalMinimumReached`](#class-localminimumreached) (4 methods)

## Classes

### Class `LocalMinimumReached`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:L25-L121`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py#L25-L121) | **Bases:** `MotionStatechartNode`, `EndedByOwner` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 4 prod, 42 test

Checks if the robot has reached a local minimum in the trajectory, by checking if
all velocities are below a degree of freedoms' max velocity
*`joint_convergence_threshold`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `joint_convergence_threshold` | `float` | `0.01` | If a degree of freedom velocity is below its maximum velocity * this value, it is considered as not moving. |
| `minimum_threshold` | `float` | `0.01` | Minimum value for degree of freedom velocity * joint_convergence_threshold. |
| `maximum_threshold` | `float` | `0.06` | Maximum value for degree of freedom velocity * joint_convergence_threshold. |
| `windows_size` | `int` | `1` | Windows size for joint convergence check. |
| `degrees_of_freedom` | `list[DegreeOfFreedom] \| None` | `None` | Degrees of freedom to check for convergence.  Defaults to `context.world.active_degrees_of_freedom` (every active degree of freedom) if left `None`. |
| `minimum_time` | `float` | `1.0` | Minimum elapsed control time (in seconds) before the observation can become true. |
| `measure_from_own_start` | `bool` | `True` | Whether `minimum_time` is measured from when this monitor itself started, instead of from the start of the whole motion chart.  Set this when the monitor is wrapped around one specific, possibly late-starting motion (e.g. via `cramph.composites.Parallel`) -- otherwise `minimum_time` could already be satisfied by cycles the chart spent on earlier, unrelated motions, before this one ever started. |
| `_start_cycle_variable` | `FloatVariable \| None` | `field(init=False, default=None, repr=False)` | Control-cycle count at which this monitor actually started running, set in `on_start` when `measure_from_own_start` is True. |

#### `LocalMinimumReached.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:L86-L87`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py#L86-L87) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (MotionControlContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `LocalMinimumReached.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:L89-L94`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py#L89-L94) (6 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.context.float_variable_data.set_value`, `self.context.tick_variable.evaluate`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`

#### `LocalMinimumReached.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:L96-L106`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py#L96-L106) (11 LOC)

```python
def set_up(self) -> None
```

**Explanation:** Register the variable holding the tick this monitor started on, if it measures
from its own start.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._start_cycle_variable`
- Key calls: `FloatVariable`, `self.context.float_variable_data.register_expression`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`

#### `LocalMinimumReached.build_artifacts`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py:L108-L121`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/monitors/monitors.py#L108-L121) (14 LOC)

```python
def build_artifacts(self) -> NodeArtifacts
```

**Explanation (Inherited from `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`):** Describe this node in terms of constraints, observation and debug expressions.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — The artifacts describing this node. It is normal for nodes that don't directly affect the motion to return empty artifacts.

**Implementation Details:**
- Key calls: `NodeArtifacts`, `velocity_convergence_expression`, `EmptyDegreesOfFreedomError`
- Raises: `EmptyDegreesOfFreedomError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build_artifacts) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.graph_node.MotionStatechartNode.build_artifacts`, `cramph.node.StatechartNode.build_artifacts`
