[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.motion_statechart.ros2_nodes.topics`

- **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py) (180 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 5 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Defines generic ROS 2 topic statechart primitives (`TopicNode`, `TopicSubscriberNode`, `TopicPublisherNode`, `WaitForMessage`, `PublishOnStart`) that obtain the ROS 2 node from `RosContextExtension`, latch latest subscriber messages on `on_tick`, or publish a message on `on_start`.

> **Module docstring:** Motion statechart nodes that subscribe or publish to ROS 2 topics.

## Contents

- **Classes:** [`TopicNode`](#class-topicnode) (2 methods), [`TopicSubscriberNode`](#class-topicsubscribernode) (6 methods), [`TopicPublisherNode`](#class-topicpublishernode) (1 methods), [`WaitForMessage`](#class-waitformessage) (1 methods), [`PublishOnStart`](#class-publishonstart) (3 methods)

## Classes

### Class `TopicNode`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L27-L58`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L27-L58) | **Bases:** `MotionStatechartNode`, `EndedByOwner`, `Generic[MsgType]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 2 test

Superclass for nodes that use ROS topics.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | *(required)* | Name of the ROS topic to subscribe to. |
| `msg_type` | `type[MsgType]` | *(required)* | Type of the ROS message. |
| `qos_profile` | `QoSProfile` | `field(default_factory=lambda: QoSProfile(depth=10))` | QoS profile to use when subscribing to the topic. |
| `ros2_node` | `Node` | `field(init=False)` |  |

#### `TopicNode.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L50-L51`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L50-L51) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (RosContextExtension,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `TopicNode.set_up`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L53-L58`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L53-L58) (6 LOC)

```python
def set_up(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.set_up`):** Called once per context, when this node is first built in it, before
`build_artifacts`. Register what this node reads from `context`
here, such as float variables, because `build` may run more than once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.ros2_node`
- Key calls: `self.context.require_extension`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.set_up`
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.set_up`, `giskardpy.motion_statechart.ros2_nodes.topics.TopicPublisherNode.set_up`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:88 (TopicSubscriberNode.set_up)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:130 (TopicPublisherNode.set_up)`

### Class `TopicSubscriberNode`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L62-L113`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L62-L113) | **Bases:** `TopicNode[MsgType]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 3 prod, 2 test

Superclass for all nodes that subscribe to a ROS topic.

This node will automatically create a subscriber on set up and cache the last
message in `current_msg` on_tick.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_subscriber` | `Subscription` | `field(init=False)` | Internal ROS subscription object. |
| `__last_msg` | `MsgType \| None` | `field(init=False, default=None)` | The callback updates this variable.  Don't use it directly, use `current_msg` instead. |
| `current_msg` | `MsgType \| None` | `field(init=False, default=None)` | __last_msg is copied to this variable on every tick while this node is RUNNING. |

#### `TopicSubscriberNode.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L87-L94`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L87-L94) (8 LOC)

```python
def set_up(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.set_up`):** Called once per context, when this node is first built in it, before
`build_artifacts`. Register what this node reads from `context`
here, such as float variables, because `build` may run more than once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._subscriber`
- Key calls: `self.ros2_node.create_subscription`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.topics.TopicNode.set_up, cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.topics.TopicNode.set_up`, `cramph.node.StatechartNode.set_up`

#### `TopicSubscriberNode.callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L97-L98`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L97-L98) (2 LOC)

```python
@called_positionally
def callback(self, msg: MsgType)
```

**Explanation:** ROS 2 subscription callback that stores the most recently received message in `self.__last_msg` for synchronous latching into `self.current_msg` on the next statechart tick.

**Parameters:**
- `msg`: `MsgType`

**Implementation Details:**
- Mutates state: `self.__last_msg`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:92 (TopicSubscriberNode.set_up)`

#### `TopicSubscriberNode.has_msg`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L100-L101`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L100-L101) (2 LOC)

```python
def has_msg(self) -> bool
```

**Explanation:** Returns `True` if `self.current_msg` has been populated with at least one latched message on the current or an earlier tick.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:67 (ForceImpactMonitor.on_tick)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:146 (WaitForMessage.on_tick)`

#### `TopicSubscriberNode.clear_msg`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L103-L104`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L103-L104) (2 LOC)

```python
def clear_msg(self)
```

**Explanation:** Resets `self.__last_msg` to `None`, invoked in `on_reset()` so a restarted subscriber node waits for fresh messages.

**Implementation Details:**
- Mutates state: `self.__last_msg`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:113 (TopicSubscriberNode.on_reset)`

#### `TopicSubscriberNode.on_tick`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L106-L110`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L106-L110) (5 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation:** > **Warning:** If you override this method, make sure to call `super().on_tick(context)`.

**Returns:** `ObservationStateValue | None` — An optional observation state overwrite

**Implementation Details:**
- Mutates state: `self.current_msg`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`
- Overridden by: `giskardpy.motion_statechart.ros2_nodes.force_torque_monitor.ForceImpactMonitor.on_tick`, `giskardpy.motion_statechart.ros2_nodes.topics.WaitForMessage.on_tick`
- Intra-package callers: `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/force_torque_monitor.py:66 (ForceImpactMonitor.on_tick)`, `giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:145 (WaitForMessage.on_tick)`

#### `TopicSubscriberNode.on_reset`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L112-L113`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L112-L113) (2 LOC)

```python
def on_reset(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_reset`):** Triggered when the node transitions from any state to NOT_STARTED.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.clear_msg`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_reset) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_reset`

### Class `TopicPublisherNode`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L117-L135`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L117-L135) | **Bases:** `TopicNode[MsgType]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 1 prod, 2 test

Superclass for all nodes that publish to a ROS topic.

This node will automatically create a publisher on set up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_publisher` | `Publisher` | `field(init=False)` | Internal ROS publisher object. |

#### `TopicPublisherNode.set_up`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L129-L135`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L129-L135) (7 LOC)

```python
def set_up(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.set_up`):** Called once per context, when this node is first built in it, before
`build_artifacts`. Register what this node reads from `context`
here, such as float variables, because `build` may run more than once.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._publisher`
- Key calls: `self.ros2_node.create_publisher`, `super().set_up`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.topics.TopicNode.set_up, cramph.node.StatechartNode.set_up) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.topics.TopicNode.set_up`, `cramph.node.StatechartNode.set_up`

### Class `WaitForMessage`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L139-L148`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L139-L148) | **Bases:** `TopicSubscriberNode[MsgType]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 5 test

This node will turn to True once a message was received on its topic.

#### `WaitForMessage.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L144-L148`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L144-L148) (5 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation (Inherited from `giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_tick`):** > **Warning:** If you override this method, make sure to call `super().on_tick(context)`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `ObservationStateValue | None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.has_msg`, `super().on_tick`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_tick, cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `giskardpy.motion_statechart.ros2_nodes.topics.TopicSubscriberNode.on_tick`, `cramph.node.StatechartNode.on_tick`

### Class `PublishOnStart`

**Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L152-L180`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L152-L180) | **Bases:** `TopicPublisherNode[MsgType]` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 6 test

This node will publish its message when on_start is called.

This is not repeated on every tick, but will be repeated after a reset, if the node
is started again.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `msg` | `MsgType` | *(required)* | Message to publish. |
| `msg_type` | `type[MsgType]` | `field(init=False)` | Init=False, because we can figure out the type from the msg parameter. |

#### `PublishOnStart.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L170-L172`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L170-L172) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Calls `super().__post_init__()` and infers `self.msg_type = type(self.msg)` automatically from the provided ROS message instance.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.msg_type`
- Key calls: `type`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.__post_init__`

#### `PublishOnStart.build`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L174-L177`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L174-L177) (4 LOC)

```python
def build(self) -> NodeArtifacts
```

**Explanation (Inherited from `cramph.node.StatechartNode.build`):** Called when the statechart compiles this node, and again every time the
kinematic structure of the world changes, so that expressions reading the
structure follow it. Anything registered in `context` belongs in
`set_up`.
> **Warning:** Don't create other nodes within this function.
> **Warning:** An override must return `super().build()`, otherwise
    `set_up` and `build_artifacts` never run.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `NodeArtifacts` — A NodeArtifacts instance that describes this node.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `sm.Scalar.const_true`, `super().build`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.build) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.build`

#### `PublishOnStart.on_start`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py:L179-L180`](../../../../../../../giskardpy/src/giskardpy/motion_statechart/ros2_nodes/topics.py#L179-L180) (2 LOC)

```python
def on_start(self) -> None
```

**Explanation (Inherited from `cramph.node.StatechartNode.on_start`):** Triggered when the node transitions from NOT_STARTED to RUNNING.
> **Warning:** This method is called inside a control loop, make sure it is fast.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._publisher.publish`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_start) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_start`
