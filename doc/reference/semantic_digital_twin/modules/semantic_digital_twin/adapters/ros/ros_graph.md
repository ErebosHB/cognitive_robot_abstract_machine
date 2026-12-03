[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.ros_graph`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py) (333 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 2 top-level functions, 16 total functions/methods (15 active, 1 test-only, 0 unreferenced)

## Overview

Implements `RosGraph` for ROS 2 graph introspection, topic discovery (`publisher_of_node_with_type`, `unique_publisher_of_type`), transient `wait_for_message` / `robot_description`, service calls (`call_service`), and remote parameter queries (`get_parameters`).

> **Module docstring:** Finding topics, waiting for messages and calling services and parameters on a ROS 2
graph, through a node someone else owns.

`RosGraph` only uses a node: it never creates, spins or destroys one. Whoever runs
the process owns the node, for example `semantic_digital_twin.adapters.ros.background_node`
or an application that registers its own node in
`semantic_digital_twin.adapters.ros.node_registry.ROSNodeRegistry`.

## Contents

- **Top-Level Functions:** [`message_type_name`](#message_type_name), [`wait_for_future_to_complete`](#wait_for_future_to_complete)
- **Classes:** [`_MessageInbox`](#class-_messageinbox) (1 methods), [`RosGraph`](#class-rosgraph) (13 methods)

## Top-Level Functions

### `message_type_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L42-L48`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L42-L48) (7 LOC)

```python
def message_type_name(message_type: type) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `message_type`: `type` — A generated message, service or action class.

**Returns:** `str` — The name ROS 2 gives the type, e.g. `std_msgs/msg/String`.

**Implementation Details:**
- Key calls: `message_type.__module__.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:246 (RosGraph._topics_of_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:270 (RosGraph._first_topic_of_node)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:283 (RosGraph._unique_topic)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:23 (test_a_message_type_is_named_the_way_ros_names_it)`, `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:24 (test_a_message_type_is_named_the_way_ros_names_it)`

### `wait_for_future_to_complete`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L51-L61`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L51-L61) (11 LOC)

```python
def wait_for_future_to_complete(future: Future) -> None
```

**Explanation:** Block until `future` is done or ROS shuts down.

The future is completed by the executor that spins the node it belongs to, so this
must not be called from one of that node's callbacks.

**Parameters:**
- `future`: `Future` — The future to wait for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `rclpy.ok`, `future.done`, `sleep`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (7 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 7)
- Test references: `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:406 (TestActionServerEvents.test_cancel_with_new_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:427 (TestActionServerEvents.test_cancel_with_new_goal)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:450 (TestActionServerEvents.test_interrupt)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:453 (TestActionServerEvents.test_interrupt)`, `test/giskardpy_test/test_ros2_stuff/test_integration_pr2.py:485 (TestActionServerEvents.test_a_goal_whose_client_stops_announcing_itself_is_aborted)` (+2 more)

## Classes

### Class `_MessageInbox`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L68-L92`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L68-L92) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Keeps the first message a subscription receives.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `received` | `threading.Event` | `field(default_factory=threading.Event)` | Set once the first message arrived. |
| `message` | `Any` | `None` | The first message, `None` until it arrived. |

#### `_MessageInbox.receive`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L83-L92`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L83-L92) (10 LOC)

```python
def receive(self, message: Any) -> None
```

**Explanation:** Subscription callback that keeps `message` if it is the first one.

**Parameters:**
- `message`: `Any` — A message of the subscription.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.message`
- Key calls: `self.received.set`, `self.received.is_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:136 (RosGraph.wait_for_message)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:443 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:526 (test_a_choice_skipping_nodes_the_statechart_never_got_is_rejected)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:106 (ClientAnsweringFromTheControlLoop.apply)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:311 (test_a_child_out_of_step_with_the_statechart_aborts_the_goal)`, `test/giskardpy_test/test_ros2_stuff/test_child_choices.py:338 (test_a_choice_for_another_goal_is_not_taken)` (+1 more)

### Class `RosGraph`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L99-L333`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L99-L333) | **Decorators:** `@dataclass` | **Class references:** 18 prod, 10 test

The ROS 2 graph as seen from one node: its topics, messages, services and
parameters.

Messages and service responses arrive through the executor that spins the node, so
the methods must not be called from one of the node's callbacks.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | `field(default_factory=lambda: ROSNodeRegistry().get())` | The node that looks at the graph, the node registered for the process by default. |

#### `RosGraph.wait_for_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L115-L144`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L115-L144) (30 LOC)

```python
def wait_for_message(self, message_type: type, topic: str, *, qos_profile: QoSProfile | None=None, timeout: timedelta | None=None) -> Any
```

**Explanation:** Subscribes transiently to `topic` with `message_type` and `qos_profile` (default depth 10), blocks on an internal `_MessageInbox` event until the first message arrives or `timeout` elapses, destroys the subscription, and returns the message or raises `NoMessageReceivedError`.

**Contract (Docstring):** Wait for the next message on a topic.

**Parameters:**
- `message_type`: `type` — The message type of the topic.
- `topic`: `str` — The topic to wait on.
- `qos_profile`: `QoSProfile | None` = `None` — The quality of service of the subscription, a depth of 10 if `None`.
- `timeout`: `timedelta | None` = `None` — How long to wait, forever if `None`.

**Returns:** `Any` — The message.

**Implementation Details:**
- Key calls: `NoMessageReceivedError`, `self.node.destroy_subscription`, `inbox.received.wait`, `timeout.total_seconds`, `self.node.create_subscription`, `QoSProfile`, `_MessageInbox`
- Raises: `NoMessageReceivedError` (If no message arrives in time.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/tools/joystick_e_stop.py:73 (main)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:157 (RosGraph.robot_description)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:94 (test_waiting_for_a_message_nobody_publishes_raises)`

#### `RosGraph.robot_description`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L146-L157`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L146-L157) (12 LOC)

```python
def robot_description(self, topic: str='/robot_description') -> str
```

**Explanation:** Waits for a latched `std_msgs.msg.String` robot URDF description on `topic` (default `/robot_description`) using a `TRANSIENT_LOCAL` QoS profile and returns its `.data` string. Actively used by `giskardpy` robot launch scripts.

**Contract (Docstring):** Wait for the robot description a robot state publisher latches on `topic`.

**Parameters:**
- `topic`: `str` = `'/robot_description'` — The topic the description is published on.

**Returns:** `str` — The robot description.

**Implementation Details:**
- Key calls: `self.wait_for_message`, `QoSProfile`, `self.node.get_logger().info`, `self.node.get_logger`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/daisy/daisy_velocity.py:27 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/hsr/hsr_velocity.py:27 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/stretch/stretch_velocity.py:27 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/iai_robots/tracy/tracy_velocity.py:27 (create_giskard)`, `giskardpy/src/giskardpy/middleware/ros2/scripts/tutorial/universal_robot_velocity.py:39 (create_giskard)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_launcher_robot_description.py:83 (published_robot_description)`, `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:86 (test_a_latched_robot_description_is_received)`

#### `RosGraph.publisher_of_node_with_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L161-L175`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L161-L175) (15 LOC)

```python
def publisher_of_node_with_type(self, node_name: str, topic_type: type, namespace: str='/') -> str
```

**Explanation:** Queries the ROS 2 graph via `get_publisher_names_and_types_by_node(node_name, namespace)` and returns the first topic published by that node matching `topic_type`, raising `TopicNotFoundError` if none matches.

**Parameters:**
- `node_name`: `str` — The name of the node that publishes the topic.
- `topic_type`: `type` — The message type of the topic.
- `namespace`: `str` = `'/'` — The namespace of the node.

**Returns:** `str` — The first topic of `topic_type` the node publishes.

**Implementation Details:**
- Key calls: `self._first_topic_of_node`, `self.node.get_publisher_names_and_types_by_node`
- Raises: `TopicNotFoundError` (If the node publishes no topic of that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:164 (ControllerManager.joint_state_topic_of)`

#### `RosGraph.subscriber_of_node_with_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L177-L191`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L177-L191) (15 LOC)

```python
def subscriber_of_node_with_type(self, node_name: str, topic_type: type, namespace: str='/') -> str
```

**Explanation:** Queries the ROS 2 graph via `get_subscriber_names_and_types_by_node(node_name, namespace)` and returns the first topic subscribed to by that node matching `topic_type`, raising `TopicNotFoundError` if none matches.

**Parameters:**
- `node_name`: `str` — The name of the node that subscribes to the topic.
- `topic_type`: `type` — The message type of the topic.
- `namespace`: `str` = `'/'` — The namespace of the node.

**Returns:** `str` — The first topic of `topic_type` the node subscribes to.

**Implementation Details:**
- Key calls: `self._first_topic_of_node`, `self.node.get_subscriber_names_and_types_by_node`
- Raises: `TopicNotFoundError` (If the node subscribes to no topic of that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:154 (ControllerManager.command_topic_of)`

#### `RosGraph.publishers_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L193-L204`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L193-L204) (12 LOC)

```python
def publishers_of_type(self, topic_type: type) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `topic_type`: `type` — The message type of the topics.

**Returns:** `list[str]` — The topics of `topic_type` that some node publishes.

**Implementation Details:**
- Key calls: `self._topics_of_type`, `self.node.get_topic_names_and_types`, `self.node.get_publishers_info_by_topic`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:226 (RosGraph.unique_publisher_of_type)`

#### `RosGraph.subscribers_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L206-L217`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L206-L217) (12 LOC)

```python
def subscribers_of_type(self, topic_type: type) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `topic_type`: `type` — The message type of the topics.

**Returns:** `list[str]` — The topics of `topic_type` that some node subscribes to.

**Implementation Details:**
- Key calls: `self._topics_of_type`, `self.node.get_topic_names_and_types`, `self.node.get_subscriptions_info_by_topic`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:235 (RosGraph.unique_subscriber_of_type)`

#### `RosGraph.unique_publisher_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L219-L226`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L219-L226) (8 LOC)

```python
def unique_publisher_of_type(self, topic_type: type) -> str
```

**Explanation:** Returns the single topic name published by any node in the ROS 2 graph with message type `topic_type`, delegating to `_unique_topic` which raises `TopicNotFoundError` if none exists or `AmbiguousTopicError` if multiple match.

**Parameters:**
- `topic_type`: `type` — The message type of the topic.

**Returns:** `str` — The only topic of `topic_type` that some node publishes.

**Implementation Details:**
- Key calls: `self._unique_topic`, `self.publishers_of_type`
- Raises: `AmbiguousTopicError` (If nodes publish several topics of that type.); `TopicNotFoundError` (If no node publishes a topic of that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:178 (ClosedLoopRobotInterfaceConfig.sync_odometry_topic)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:59 (test_looking_for_the_publisher_of_a_type_nobody_publishes_raises)`, `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:68 (test_looking_for_the_publisher_of_a_type_two_topics_carry_raises)`

#### `RosGraph.unique_subscriber_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L228-L235`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L228-L235) (8 LOC)

```python
def unique_subscriber_of_type(self, topic_type: type) -> str
```

**Explanation:** Returns the single topic name subscribed to by any node in the ROS 2 graph with message type `topic_type`, delegating to `_unique_topic` which raises `TopicNotFoundError` or `AmbiguousTopicError` unless exactly one matches.

**Parameters:**
- `topic_type`: `type` — The message type of the topic.

**Returns:** `str` — The only topic of `topic_type` that some node subscribes to.

**Implementation Details:**
- Key calls: `self._unique_topic`, `self.subscribers_of_type`
- Raises: `AmbiguousTopicError` (If nodes subscribe to several topics of that type.); `TopicNotFoundError` (If no node subscribes to a topic of that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/robot_interface_config.py:282 (ClosedLoopRobotInterfaceConfig.add_drive_velocity_command_topic)`

#### `RosGraph._topics_of_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L238-L251`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L238-L251) (14 LOC)

```python
@staticmethod
def _topics_of_type(topic_names_and_types: TopicNamesAndTypes, topic_type: type) -> list[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `topic_names_and_types`: `TopicNamesAndTypes` — The topics to look through.
- `topic_type`: `type` — The message type to look for.

**Returns:** `list[str]` — The topics whose type is `topic_type`.

**Implementation Details:**
- Key calls: `message_type_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:200 (RosGraph.publishers_of_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:213 (RosGraph.subscribers_of_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:267 (RosGraph._first_topic_of_node)`

#### `RosGraph._first_topic_of_node`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L254-L272`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L254-L272) (19 LOC)

```python
@classmethod
def _first_topic_of_node(cls, topic_names_and_types: TopicNamesAndTypes, topic_type: type, node_name: str) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `topic_names_and_types`: `TopicNamesAndTypes` — The topics of the node called `node_name`.
- `topic_type`: `type` — The message type to look for.
- `node_name`: `str` — The name of the node the topics belong to.

**Returns:** `str` — The first topic whose type is `topic_type`.

**Implementation Details:**
- Key calls: `TopicNotFoundError`, `message_type_name`, `cls._topics_of_type`
- Raises: `TopicNotFoundError` (If no topic has that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:171 (RosGraph.publisher_of_node_with_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:187 (RosGraph.subscriber_of_node_with_type)`

#### `RosGraph._unique_topic`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L275-L288`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L275-L288) (14 LOC)

```python
@staticmethod
def _unique_topic(topics: list[str], topic_type: type) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `topics`: `list[str]` — The topics of `topic_type` that were found.
- `topic_type`: `type` — The message type that was looked for.

**Returns:** `str` — The only topic in `topics`.

**Implementation Details:**
- Key calls: `len`, `AmbiguousTopicError`, `TopicNotFoundError`, `message_type_name`
- Raises: `AmbiguousTopicError` (If `topics` holds several topics.); `TopicNotFoundError` (If `topics` is empty.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:226 (RosGraph.unique_publisher_of_type)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:235 (RosGraph.unique_subscriber_of_type)`

#### `RosGraph.call_service`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L292-L317`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L292-L317) (26 LOC)

```python
def call_service(self, service_type: type, service_name: str, request: Any, wait_timeout: timedelta=timedelta(seconds=10)) -> Any
```

**Explanation:** Creates a transient ROS 2 service client for `(service_type, service_name)`, waits up to `wait_timeout` (default 10 s) for availability (destroying the client and raising `ServiceUnavailableError` on timeout), invokes `client.call(request)`, destroys the client, and returns the response.

**Contract (Docstring):** Call a service and wait for its response.

**Parameters:**
- `service_type`: `type` — The type of the service.
- `service_name`: `str` — The name of the service.
- `request`: `Any` — The request to send.
- `wait_timeout`: `timedelta` = `timedelta(seconds=10)` — How long to wait for the service to become available.

**Returns:** `Any` — The response of the service.

**Implementation Details:**
- Key calls: `self.node.destroy_client`, `client.call`, `client.wait_for_service`, `wait_timeout.total_seconds`, `ServiceUnavailableError`, `self.node.get_logger().info`, `self.node.get_logger`, `self.node.create_client`
- Raises: `ServiceUnavailableError` (If the service does not become available in time.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:102 (ControllerManager.active_controllers)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:329 (RosGraph.get_parameters)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:119 (test_calling_a_service_returns_its_response)`, `test/semantic_digital_twin_test/test_ros/test_ros_graph.py:129 (test_calling_a_service_that_nobody_offers_raises)`

#### `RosGraph.get_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py:L319-L333`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/ros_graph.py#L319-L333) (15 LOC)

```python
def get_parameters(self, node_name: str, parameter_names: list[str]) -> GetParameters.Response
```

**Explanation:** Fetches parameter values for `parameter_names` from `node_name` by calling its standard `<node_name>/get_parameters` `rcl_interfaces.srv.GetParameters` service via `self.call_service`.

**Parameters:**
- `node_name`: `str` — The node whose parameters are read, including its namespace.
- `parameter_names`: `list[str]` — The parameters to read.

**Returns:** `GetParameters.Response` — The values of the parameters, in the order of `parameter_names`.

**Implementation Details:**
- Key calls: `self.call_service`, `GetParameters.Request`
- Raises: `ServiceUnavailableError` (If the node does not offer its parameters in time.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/controller_manager.py:141 (ControllerManager.joints_of)`
