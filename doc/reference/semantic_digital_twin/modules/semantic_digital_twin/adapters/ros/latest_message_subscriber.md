[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.latest_message_subscriber`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py) (126 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (5 active, 1 test-only, 0 unreferenced)

## Overview

Implements `LatestMessageSubscriber` and `TopicMessageDistributor` to multiplex a single ROS 2 topic subscription across multiple consumers while retaining only the latest message.

## Contents

- **Classes:** [`TopicMessageDistributor`](#class-topicmessagedistributor) (1 methods), [`LatestMessageSubscriber`](#class-latestmessagesubscriber) (5 methods)

## Classes

### Class `TopicMessageDistributor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L19-L36`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L19-L36) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 2 prod, 0 test

The callback of a subscription that several readers of a topic share.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `receivers` | `list[Callable[[Any], None]]` | `field(default_factory=list)` | What each message of the subscription is handed to. |

#### `TopicMessageDistributor.__call__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L29-L36`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L29-L36) (8 LOC)

```python
def __call__(self, message: Any) -> None
```

**Explanation:** Hand the message to every receiver.

**Parameters:**
- `message`: `Any` — The message the subscription received.

**Returns:** `None`

**Implementation Details:**
- Key calls: `tuple`, `receiver`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `LatestMessageSubscriber`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L43-L126`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L43-L126) | **Bases:** `Generic[MessageType]`, `SubClassSafeGeneric`, `HasROS2Node`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Subscribes to a topic and keeps the most recently received message.

Subscribers of the same topic and message type on one node share a subscription, but
each keeps its own message.

Subclasses name the type of their messages by binding the generic parameter, as in
`LatestMessageSubscriber[Odometry]`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | `field(kw_only=True)` | Name of the topic the messages are read from. |
| `latest_message` | `MessageType \| None` | `field(init=False, default=None)` | The most recently received message, or `None` if nothing was received yet. |
| `subscription` | `Subscription` | `field(init=False)` | The subscription feeding `latest_message`, shared with the other subscribers of this topic on `node`. |

#### `LatestMessageSubscriber.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L72-L75`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L72-L75) (4 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Normalizes `self.topic_name` to begin with a leading `/` and attaches to an existing shared subscription or creates a new ROS 2 subscription via `_join_or_create_subscription()`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.subscription`, `self.topic_name`
- Key calls: `self._join_or_create_subscription`, `self.topic_name.startswith`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `LatestMessageSubscriber._join_or_create_subscription`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L77-L96`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L77-L96) (20 LOC)

```python
def _join_or_create_subscription(self) -> Subscription
```

**Explanation:** Implementation defined in source.

**Returns:** `Subscription` — The subscription of this topic and message type that `node` already shares, with this subscriber added to it, or else a new one.

**Implementation Details:**
- Key calls: `self.node.create_subscription`, `self.message_type`, `TopicMessageDistributor`, `self.node.get_logger().info`, `self.node.get_logger`, `isinstance`, `subscription.callback.receivers.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:75 (LatestMessageSubscriber.__post_init__)`

#### `LatestMessageSubscriber.message_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L99-L109`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L99-L109) (11 LOC)

```python
@classmethod
def message_type(cls) -> type[MessageType]
```

**Explanation:** The type of the messages published on `topic_name`.

**Returns:** `type[MessageType]` — Returns `message_types[0]`.

**Implementation Details:**
- Key calls: `isinstance`, `UnboundMessageTypeError`, `cls.get_generic_type_parameters`
- Raises: `UnboundMessageTypeError` (If the class does not bind the generic parameter.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:85 (LatestMessageSubscriber._join_or_create_subscription)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:92 (LatestMessageSubscriber._join_or_create_subscription)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_controller_manager_discovery.py:524 (test_a_diff_drive_controller_is_commanded_on_its_topic_in_its_message_type)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:259 (test_joint_state_synchronizers_read_joint_state_messages)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:260 (test_joint_state_synchronizers_read_joint_state_messages)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:264 (test_odometry_synchronizer_reads_odometry_messages)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:268 (test_the_source_of_a_part_reads_the_same_messages_as_the_synchronizer_it_is)` (+5 more)

#### `LatestMessageSubscriber.buffer_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L111-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L111-L115) (5 LOC)

```python
def buffer_message(self, message: MessageType) -> None
```

**Explanation:** Keep the message as the most recently received one.

**Parameters:**
- `message`: `MessageType`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.latest_message`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:88 (LatestMessageSubscriber._join_or_create_subscription)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:94 (LatestMessageSubscriber._join_or_create_subscription)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:124 (LatestMessageSubscriber.close)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:123 (LatestMessageSubscriber.close)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:613 (test_a_reader_of_another_message_type_does_not_join_the_subscription)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:192 (test_subscribed_source_reports_the_reading_of_its_latest_scan)`, `test/semantic_digital_twin_test/test_ros/test_laser_scan_converter.py:206 (test_a_subscribed_source_reports_a_scan_without_changing_the_lidar)`

#### `LatestMessageSubscriber.close`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py:L117-L126`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/latest_message_subscriber.py#L117-L126) (10 LOC)

```python
def close(self) -> None
```

**Explanation:** Stop receiving messages, destroying the subscription once no subscriber is left
on it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node.destroy_subscription`, `receivers.remove`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:475 (test_closing_the_source_of_a_base_destroys_its_subscription)`, `test/semantic_digital_twin_test/test_ros/test_input_synchronization.py:628 (test_a_reader_leaves_a_subscription_it_did_not_create_alone)`
