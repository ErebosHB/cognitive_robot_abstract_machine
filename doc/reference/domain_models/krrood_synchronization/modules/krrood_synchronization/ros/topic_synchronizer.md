[Master Index](../../../../../README.md) / [Package Guide (`domain_models/krrood_synchronization`)](../../../README.md)

# Module `krrood_synchronization.ros.topic_synchronizer`

- **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py) (284 lines)
- **Package / Subpackage:** `domain_models/krrood_synchronization`
- **Definitions:** 1 classes, 0 top-level functions, 12 total functions/methods (11 active, 0 test-only, 1 unreferenced)

## Overview

Implements the abstract `TopicSynchronizer` combining `StreamPublisher` and `StreamReceiver` over a single ROS 2 `std_msgs.msg.String` JSON topic. Manages publisher/subscriber setup with discovery settling (`wait_until_connected`), serialized in-order publishing (`publish`), self-echo filtering, gap detection (`LostMessages`), throttled divergence logging (`_handle_reporting_divergence`), and clean teardown (`close`), serving as the base class for `semantic_digital_twin`'s `WorldSynchronizer` and `ModelReloadSynchronizer`.

> **Module docstring:** Keeping copies of a model in several processes in step over one ROS 2 topic: each copy
publishes its changes there and applies the changes the other copies publish.

## Contents

- **Classes:** [`TopicSynchronizer`](#class-topicsynchronizer) (12 methods)

## Classes

### Class `TopicSynchronizer`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L46-L284`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L46-L284) | **Bases:** `StreamPublisher`, `StreamReceiver`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Publishes the changes of one copy of a model on a ROS topic as json, and hands the
messages of the other copies on that topic to `_handle_received_message`.

Lost messages of a publisher are logged. So is a message that cannot be applied,
after which its publisher no longer counts as caught up with until
`forget_divergence_from` is called for it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `RosNode` | *(required)* | The node the publisher and the subscriber are created on. |
| `topic_name` | `str` | *(required)* | The topic the changes are published on and received from. |
| `connection_timeout` | `timedelta` | `timedelta(seconds=5)` | How long to wait for the topic to become usable. |
| `discovery_settle_time` | `timedelta` | `timedelta(seconds=0.2)` | How long no subscriber may appear before the topic counts as connected. |
| `discovery_poll_interval` | `timedelta` | `timedelta(seconds=0.02)` | How long to wait between two looks at the subscribers of the topic while connecting. |
| `message_queue_depth` | `int` | `1000` | How many messages the publisher and the subscriber keep for a receiver that has not taken them yet; once more are waiting, the oldest are lost. |
| `publisher` | `Publisher \| None` | `field(init=False, default=None)` | Publishes the changes of this copy; `None` once closed. |
| `subscriber` | `Subscription \| None` | `field(init=False, default=None)` | Receives the changes of the other copies; `None` once closed. |

#### `TopicSynchronizer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L97-L113`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L97-L113) (17 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Dataclass post-init hook that creates the ROS 2 `std_msgs.msg.String` subscription (bound to `self.subscription_callback`) and publisher on `self.topic_name` with QoS depth `self.message_queue_depth` (default 1000), then blocks in `self.wait_until_connected()` until DDS discovery stabilizes. Invoked via `super().__post_init__()` by `semantic_digital_twin`'s `WorldSynchronizer` and `ModelReloadSynchronizer`.

**Contract (Docstring):** Create the subscriber and the publisher on `topic_name`, and wait until
the topic is usable, see `wait_until_connected`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.publisher`, `self.subscriber`
- Key calls: `self.wait_until_connected`, `self.node.create_publisher`, `self.node.create_subscription`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.world_synchronizer.ModelReloadSynchronizer.__post_init__`, `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.__post_init__`
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:138 (ModelReloadSynchronizer.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:272 (WorldSynchronizer.__post_init__)`

#### `TopicSynchronizer.wait_until_connected`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L115-L141`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L115-L141) (27 LOC)

```python
def wait_until_connected(self) -> None
```

**Explanation:** Polls `self.publisher.get_subscription_count()` every `discovery_poll_interval` (default 20 ms) up to `connection_timeout` (default 5 s), resetting the settling timer whenever the matched subscriber count changes and returning once at least one subscriber is matched and the count remains steady for `discovery_settle_time` (default 200 ms). Raises `SynchronizerNotConnectedError` if even the synchronizer's own subscription fails to match before the deadline, preventing silent initial message drops during DDS discovery.

**Contract (Docstring):** Block until what this synchronizer publishes reaches the processes that already
listen on its topic, which is taken to be once no further subscriber turned up
for `discovery_settle_time`.

**Returns:** `None`

**Implementation Details:**
- Key calls: `SynchronizerNotConnectedError`, `time.monotonic`, `self.publisher.get_subscription_count`, `self.discovery_settle_time.total_seconds`, `time.sleep`, `self.discovery_poll_interval.total_seconds`, `self.connection_timeout.total_seconds`
- Raises: `SynchronizerNotConnectedError` (If not even the subscriber of this synchronizer itself was matched in time.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:113 (TopicSynchronizer.__post_init__)`
- Test references: `test/krrood_synchronization_test/test_topic_synchronizer.py:143 (connect_with_appearing_subscribers)`

#### `TopicSynchronizer.model_id`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L147-L151`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L147-L151) (5 LOC)

```python
@property
@abstractmethod
def model_id(self) -> UUID
```

**Explanation:** The id of the model whose copy this synchronizer keeps in step.

**Returns:** `UUID`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.world_synchronizer.Synchronizer.model_id`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:157 (TopicSynchronizer.origin)`

#### `TopicSynchronizer.origin`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L154-L158`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L154-L158) (5 LOC)

```python
@cached_property
def origin(self) -> MessageOrigin
```

**Explanation:** Cached property constructing the immutable `MessageOrigin` identifying this synchronizer's stream: combines `Sender(node_name=self.node.get_name(), process_id=os.getpid())` with the subclass-provided `self.model_id`. Heavily referenced across `giskardpy` (`Giskard.create_motion_server`, `GiskardClientExecutor.client`) and `semantic_digital_twin` (`ModelReloadSynchronizer`) to tag messages, filter self-echoes, and track causal positions.

**Inherited Contract (`krrood_synchronization.stream_participants.StreamPublisher.origin`):** The publisher every message of this stream comes from.

**Returns:** `MessageOrigin`

**Implementation Details:**
- Key calls: `MessageOrigin`, `Sender`, `self.node.get_name`, `os.getpid`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 1, dynamic: 3, tests: 11)
- Overrides: `krrood_synchronization.stream_participants.StreamPublisher.origin`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:253 (Giskard.create_motion_server)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:152 (GiskardClientExecutor.client)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:159 (ModelReloadSynchronizer.publish_reload_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:295 (WorldSynchronizer.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:302 (WorldSynchronizer.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:307 (WorldSynchronizer.on_model_change)` (+2 more)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:191 (TopicSynchronizer.subscription_callback)`
- Test references: `test/krrood_synchronization_test/dataset/counter_on_topic.py:69 (CounterOnTopic.show)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:322 (test_reload_clears_the_divergence_from_the_reloaded_world)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:328 (test_reload_clears_the_divergence_from_the_reloaded_world)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:408 (test_own_echo_is_ignored_without_reading_it)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:406 (test_own_echo_is_ignored_without_reading_it)` (+6 more)

#### `TopicSynchronizer.publishing_in_order`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L161-L167`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L161-L167) (7 LOC)

```python
@contextmanager
def publishing_in_order(self) -> Iterator[None]
```

**Explanation:** Claim the turn of the caller in the stream of publications of this copy, so that
a message cannot overtake one that describes an earlier change.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.world_synchronizer.Synchronizer.publishing_in_order`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:174 (TopicSynchronizer.publish)`

#### `TopicSynchronizer.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L169-L178`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L169-L178) (10 LOC)

```python
def publish(self, *, message: Message) -> None
```

**Explanation:** Publishes a `Message` on `self.topic_name` while holding `self.publishing_in_order()` (re-entrant `_publication_lock`), atomically stamping the next monotonic sequence number via `assign_next_sequence_number`, serializing via `json.dumps(to_json(message))`, and emitting a `std_msgs.msg.String`. Guarantees that messages leave the process in strict sequence-number order without interleaving across threads. Called by `semantic_digital_twin`'s `WorldSynchronizer._publish_or_defer` and `ModelReloadSynchronizer.publish_reload_model`.

**Contract (Docstring):** Publish `message` on the topic, stamped with its position in the stream of
this synchronizer, once its turn in `publishing_in_order` has come.

**Parameters:**
- `message`: `Message`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.publishing_in_order`, `self.assign_next_sequence_number`, `self.publisher.publish`, `std_msgs.msg.String`, `json.dumps`, `to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 9)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:161 (ModelReloadSynchronizer.publish_reload_model)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:357 (WorldSynchronizer._publish_or_defer)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:354 (WorldSynchronizer._publish_or_defer)`
- Test references: `test/krrood_synchronization_test/dataset/counter_on_topic.py:67 (CounterOnTopic.show)`, `test/robokudo_test/test_process.py:354 (TestJoiningSharedWorld.test_objects_of_a_pass_are_published_once_the_world_is_released)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2004 (test_model_publish_does_not_hold_world_lock)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2010 (test_model_publish_does_not_hold_world_lock)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2033 (test_state_publish_does_not_hold_world_lock)` (+4 more)

#### `TopicSynchronizer.subscription_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L183-L198`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L183-L198) (16 LOC)

```python
@called_positionally
def subscription_callback(self, message: std_msgs.msg.String) -> None
```

**Explanation:** ROS 2 subscription callback (`@called_positionally`) invoked for every `std_msgs.msg.String` arriving on `self.topic_name`. Parses the envelope via `ReceivedMessage.from_json(content=json.loads(message.data))`, immediately drops echoes where `received.position.origin == self.origin`, records arrival via `record_received` (logging throttled warnings on `LostMessages`), and dispatches to `_handle_reporting_divergence` with `_handle_received_message`.

**Contract (Docstring):** Hand a message of another synchronizer to `_handle_received_message`; the
echo of this synchronizer's own messages is dropped unread.

**Parameters:**
- `message`: `std_msgs.msg.String` — A serialized message as it arrived on the topic.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._handle_reporting_divergence`, `self._warn_about_lost_messages`, `self.record_received`, `ReceivedMessage.from_json`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 21)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:105 (TopicSynchronizer.__post_init__)`
- Test references: `test/krrood_synchronization_test/test_topic_synchronizer.py:204 (test_a_counter_ignores_its_own_readings)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:216 (test_a_reading_already_applied_is_not_applied_again)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:219 (test_a_reading_already_applied_is_not_applied_again)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:236 (test_a_receiver_that_lost_messages_warns_about_it)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:251 (test_messages_received_in_sequence_are_not_lost)` (+16 more)

#### `TopicSynchronizer._handle_received_message`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L201-L209`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L201-L209) (9 LOC)

```python
@abstractmethod
def _handle_received_message(self, *, received: ReceivedMessage) -> None
```

**Explanation:** Apply or keep a message of another synchronizer that this copy does not contain
yet.

**Parameters:**
- `received`: `ReceivedMessage` — The message, not yet built against the model.

**Returns:** `None`

**Implementation Details:**
- Raises: `DataclassException` (If the message cannot be applied to this copy.); `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Overridden by: `semantic_digital_twin.adapters.ros.world_synchronizer.ModelReloadSynchronizer._handle_received_message`, `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer._handle_received_message`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:197 (TopicSynchronizer.subscription_callback)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2799 (test_message_arriving_during_a_drain_stays_buffered)`

#### `TopicSynchronizer._handle_reporting_divergence`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L211-L240`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L211-L240) (30 LOC)

```python
def _handle_reporting_divergence(self, *, received: ReceivedMessage, handle: Callable[..., None], error_throttle_period: float=1.0) -> None
```

**Explanation:** Deduplicates and applies a `ReceivedMessage`: returns immediately if `self.contains(position=received.position)` is already true, otherwise invokes `handle(received=received)` inside a `try/except DataclassException` block. If `handle` raises a `DataclassException`, it wraps the failure in `DivergedFromPublisherError(position=received.position, raised_from=error)`, records it via `self.record_divergence`, and logs a throttled ROS error (default 1 s) warning that the local copy may have diverged. Called both by `subscription_callback` and directly by `WorldSynchronizer._apply_leading_messages` when draining deferred messages.

**Contract (Docstring):** Handle a received message this copy does not `contains` yet; log one that
cannot be applied and stop counting its publisher as caught up with.

> **Warning:** A message that fails part-way stays applied as far as it got.

**Parameters:**
- `received`: `ReceivedMessage` — The message to handle.
- `handle`: `Callable[..., None]` — What to do with the message, called with `received=`.
- `error_throttle_period`: `float` = `1.0` — The fewest seconds between two logged errors.

**Returns:** `None`

**Implementation Details:**
- Key calls: `handle`, `DivergedFromPublisherError`, `self.record_divergence`, `self.node.get_logger().error`, `self.node.get_logger`, `divergence.error_message`, `self.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:569 (WorldSynchronizer._apply_leading_messages)`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:196 (TopicSynchronizer.subscription_callback)`

#### `TopicSynchronizer._warn_about_lost_messages`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L242-L259`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L242-L259) (18 LOC)

```python
def _warn_about_lost_messages(self, *, lost: LostMessages, warning_throttle_period: float=1.0) -> None
```

**Explanation:** Warn that messages of another synchronizer were lost.

Only what changed is published, so this copy may differ from the publisher's in
what the lost messages carried.

**Parameters:**
- `lost`: `LostMessages` — The messages that never arrived.
- `warning_throttle_period`: `float` = `1.0` — The fewest seconds between two warnings.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node.get_logger().warning`, `self.node.get_logger`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:195 (TopicSynchronizer.subscription_callback)`

#### `TopicSynchronizer.contained_positions`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L262-L270`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L262-L270) (9 LOC)

```python
@property
def contained_positions(self) -> list[StreamPosition]
```

**Explanation:** Property returning the list of `StreamPosition` high-water marks contained in this local model copy: all remote `applied_positions` plus `self.latest_published_position` if `published_sequence_number > 0`. Currently unreferenced in production code (designed for snapshot/handoff summaries).

**Contract (Docstring):** The position of the last change of each publisher this copy contains: its own
publications and what it applied of the others.

**Returns:** `list[StreamPosition]`

**Implementation Details:**
- Key calls: `positions.append`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `TopicSynchronizer.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:L274-L284`](../../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py#L274-L284) (11 LOC)

```python
def close(self) -> None
```

**Explanation:** Tears down the ROS 2 communication endpoints by destroying `self.subscriber` via `self.node.destroy_subscription` and `self.publisher` via `self.node.destroy_publisher` if non-`None`, resetting both fields to `None`. Safe to call multiple times; invoked during shutdown by `Giskard.close_world_model_ros_interface` and `WorldSynchronizer.close`.

**Contract (Docstring):** Destroy the publisher and the subscriber; nothing is published or received from
then on.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.publisher`, `self.subscriber`
- Key calls: `self.node.destroy_publisher`, `self.node.destroy_subscription`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 6)
- Overridden by: `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.close`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:380 (Giskard.close_world_model_ros_interface)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:586 (WorldSynchronizer.close)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:327 (test_model_reload)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:328 (test_model_reload)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:384 (test_a_reloaded_world_keeps_the_ones_listening_to_it)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:383 (test_a_reloaded_world_keeps_the_ones_listening_to_it)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2765 (test_deferred_model_reload_is_only_applied_on_demand)` (+1 more)
