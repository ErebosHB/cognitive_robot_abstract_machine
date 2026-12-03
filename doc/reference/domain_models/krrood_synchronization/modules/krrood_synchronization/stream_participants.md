[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_synchronization`)](../../README.md)

# Module `krrood_synchronization.stream_participants`

- **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py) (262 lines)
- **Package / Subpackage:** `domain_models/krrood_synchronization`
- **Definitions:** 4 classes, 0 top-level functions, 13 total functions/methods (12 active, 1 test-only, 0 unreferenced)

## Overview

Implements thread-safe publication sequencing and per-publisher reception tracking independent of ROS: `PublicationProgress` interface, `StreamPublisher` (guarded by `threading.RLock`), `LostMessages` gap descriptor, and `StreamReceiver` (tracking `_received_sequence_numbers`, `_applied_sequence_numbers`, and `_divergences`). Directly drives causal consistency checks across `semantic_digital_twin`, `giskardpy`, and ROS-free statechart reporting in `cramph`.

> **Module docstring:** What a process that publishes or receives a stream of messages keeps track of: how far
it published, and how far it caught up with every other publisher.

## Contents

- **Classes:** [`PublicationProgress`](#class-publicationprogress) (1 methods), [`StreamPublisher`](#class-streampublisher) (3 methods), [`LostMessages`](#class-lostmessages) (0 methods), [`StreamReceiver`](#class-streamreceiver) (9 methods)

## Classes

### Class `PublicationProgress`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L19-L38`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L19-L38) | **Bases:** `Interface` | **Class references:** 3 prod, 0 test

Reports how far its own changes were published to the other processes.

Whoever hands out a `StreamPosition` of its own stream tells others what they
have to catch up with before they may read the model it publishes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `published_sequence_number` | `int` | *(required)* | Position of the message that was published last, zero before the first one. |

#### `PublicationProgress.latest_published_position`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L34-L38`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L34-L38) (5 LOC)

```python
@property
@abstractmethod
def latest_published_position(self) -> StreamPosition
```

**Explanation:** Abstract property on the `PublicationProgress` interface returning the `StreamPosition` (`origin` + `published_sequence_number`) of the most recent message published by this participant (sequence number 0 before the first publication). Used by `giskardpy`'s `OutgoingWorldUpdates.published_position_of_goal` to attach causal barriers to motion goals.

**Contract (Docstring):** The position of the last published message, together with its publisher.

**Returns:** `StreamPosition`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 12)
- Overridden by: `krrood_synchronization.stream_participants.StreamPublisher.latest_published_position`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:139 (OutgoingWorldUpdates.published_position_of_goal)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:108 (test_nothing_is_published_at_first)`, `test/krrood_synchronization_test/test_stream_participants.py:138 (test_latest_published_position_is_the_last_numbered_message)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:194 (test_a_reading_reaches_the_other_counter_on_the_topic)`, `test/robokudo_test/test_process.py:323 (TestJoiningSharedWorld.test_counts_the_changes_it_joined_with_as_applied)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:176 (caught_up)` (+7 more)

### Class `StreamPublisher`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L42-L86`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L42-L86) | **Bases:** `PublicationProgress`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Publishes a stream of messages and numbers each message by its position in it.

Thread-safe: messages may be numbered on several threads while others read how far it
published.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `published_sequence_number` | `int` | `field(default=0, init=False)` | Position of the message that was numbered last. |
| `_publication_lock` | `threading.RLock` | `field(default_factory=threading.RLock, init=False, repr=False)` | Keeps two messages from being given the same position. |

#### `StreamPublisher.origin`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L64-L68`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L64-L68) (5 LOC)

```python
@property
@abstractmethod
def origin(self) -> MessageOrigin
```

**Explanation:** The publisher every message of this stream comes from.

**Returns:** `MessageOrigin`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 7, tests: 1)
- Overridden by: `cramph.reported_statechart.NodeStatesPublisher.origin`, `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.origin`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:73 (StreamPublisher.latest_published_position)`
- Test references: `test/krrood_synchronization_test/dataset/counter_peers.py:52 (CounterPeer.read_counter)`

#### `StreamPublisher.latest_published_position`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L71-L74`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L71-L74) (4 LOC)

```python
@property
def latest_published_position(self) -> StreamPosition
```

**Explanation:** Concrete implementation of `PublicationProgress.latest_published_position` returning `StreamPosition(origin=self.origin, sequence_number=self.published_sequence_number)`. Used by `giskardpy`'s `ClientWorldUpdates.required_position` and `TopicSynchronizer.contained_positions` to advertise how far a publisher has advanced.

**Inherited Contract (`krrood_synchronization.stream_participants.PublicationProgress.latest_published_position`):** The position of the last published message, together with its publisher.

**Returns:** `StreamPosition`

**Implementation Details:**
- Key calls: `StreamPosition`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 18)
- Overrides: `krrood_synchronization.stream_participants.PublicationProgress.latest_published_position`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:181 (ClientWorldUpdates.required_position)`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:269 (TopicSynchronizer.contained_positions)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:108 (test_nothing_is_published_at_first)`, `test/krrood_synchronization_test/test_stream_participants.py:138 (test_latest_published_position_is_the_last_numbered_message)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:194 (test_a_reading_reaches_the_other_counter_on_the_topic)`, `test/robokudo_test/test_process.py:323 (TestJoiningSharedWorld.test_counts_the_changes_it_joined_with_as_applied)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:156 (test_receiver_does_not_report_caught_up_with_a_publisher_it_diverged_from)` (+13 more)

#### `StreamPublisher.assign_next_sequence_number`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L76-L86`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L76-L86) (11 LOC)

```python
def assign_next_sequence_number(self, *, message: Message) -> None
```

**Explanation:** Thread-safely increments `self.published_sequence_number` under `self._publication_lock` and updates `message.position` via `dataclasses.replace(..., sequence_number=self.published_sequence_number)`. Must be invoked immediately before transmission in send order; called by `TopicSynchronizer.publish` and directly by `cramph`'s ROS-free `NodeStatesPublisher.report`.

**Contract (Docstring):** Give `message` the position after the message numbered last.

Call it right before `message` is sent, in the order the messages are sent.

**Parameters:**
- `message`: `Message`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.published_sequence_number`
- Key calls: `replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 1)
- Cross-package callers: `cramph/src/cramph/reported_statechart.py:201 (NodeStatesPublisher.report)`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:175 (TopicSynchronizer.publish)`
- Test references: `test/krrood_synchronization_test/dataset/counter_peers.py:54 (CounterPeer.read_counter)`

### Class `LostMessages`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L93-L111`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L93-L111) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Messages of a publisher that never arrived, found because a later one did.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `publisher` | `MessageOrigin` | *(required)* | The publisher whose messages were lost. |
| `first_sequence_number` | `int` | *(required)* | The position of the first lost message. |
| `last_sequence_number` | `int` | *(required)* | The position of the last lost message. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StreamReceiver`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L115-L262`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L115-L262) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 2 test

Receives the streams of other publishers and remembers, per publisher, how far it
received them, how far it applied them and which message it could not apply.

Thread-safe: messages may be received and applied on different threads while others
ask how far it caught up.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_received_sequence_numbers` | `dict[MessageOrigin, int]` | `field(default_factory=dict, init=False, repr=False)` | The position of the message received last, per publisher. |
| `_applied_sequence_numbers` | `dict[MessageOrigin, int]` | `field(default_factory=dict, init=False, repr=False)` | The highest position applied so far, per publisher. |
| `_divergences` | `dict[MessageOrigin, DivergedFromPublisherError]` | `field(default_factory=dict, init=False, repr=False)` | The first message that could not be applied, per publisher this copy may differ from since. |
| `_reception_lock` | `threading.RLock` | `field(default_factory=threading.RLock, init=False, repr=False)` | Guards the received and applied positions and the divergences. |

#### `StreamReceiver.record_received`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L153-L171`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L153-L171) (19 LOC)

```python
def record_received(self, *, position: StreamPosition) -> LostMessages | None
```

**Explanation:** Thread-safely updates `_received_sequence_numbers[position.origin]` under `self._reception_lock` and compares `position.sequence_number` against `last_received`. Returns `None` for the first message or contiguous/older sequence numbers (`<= last_received + 1`), or returns a `LostMessages` range `(last_received + 1 .. position.sequence_number - 1)` when a gap is detected.

**Contract (Docstring):** Remember that the message at `position` arrived.

**Parameters:**
- `position`: `StreamPosition` — The position of a message just received.

**Returns:** `LostMessages | None` — The messages of its publisher between the one received before and this one, or `None` if none are missing.

**Implementation Details:**
- Key calls: `LostMessages`, `self._received_sequence_numbers.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:193 (TopicSynchronizer.subscription_callback)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:152 (test_first_message_of_a_publisher_reveals_no_loss)`, `test/krrood_synchronization_test/test_stream_participants.py:161 (test_consecutive_messages_reveal_no_loss)`, `test/krrood_synchronization_test/test_stream_participants.py:163 (test_consecutive_messages_reveal_no_loss)`, `test/krrood_synchronization_test/test_stream_participants.py:174 (test_gap_in_the_stream_reveals_the_lost_messages)`, `test/krrood_synchronization_test/test_stream_participants.py:176 (test_gap_in_the_stream_reveals_the_lost_messages)` (+1 more)

#### `StreamReceiver.record_applied`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L173-L184`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L173-L184) (12 LOC)

```python
def record_applied(self, *, position: StreamPosition) -> None
```

**Explanation:** Thread-safely advances the high-water mark `_applied_sequence_numbers[position.origin]` under `self._reception_lock` to `max(previous, position.sequence_number)`. Called only after a message (or full model snapshot) has actually been applied—never on mere buffering—by `cramph`'s `NodeStatesReceiver.take_over`, `semantic_digital_twin`'s `join_shared_world`, and `ModelReloadSynchronizer.apply_reload`.

**Contract (Docstring):** Remember that everything up to `position` was applied.

Call it when a message is applied rather than when it is received, so that a
buffered message does not count as caught up with.

**Parameters:**
- `position`: `StreamPosition`

**Returns:** `None`

**Implementation Details:**
- Key calls: `max`, `self._applied_sequence_numbers.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `cramph/src/cramph/reported_statechart.py:232 (NodeStatesReceiver.take_over)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:249 (join_shared_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:193 (ModelReloadSynchronizer.apply_reload)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:439 (WorldSynchronizer.apply_message)`
- Test references: `test/krrood_synchronization_test/dataset/counter_on_topic.py:78 (CounterOnTopic._handle_received_message)`, `test/krrood_synchronization_test/test_stream_participants.py:218 (test_applied_message_covers_the_messages_before_it)`, `test/krrood_synchronization_test/test_stream_participants.py:229 (test_applying_an_older_message_does_not_move_back)`, `test/krrood_synchronization_test/test_stream_participants.py:230 (test_applying_an_older_message_does_not_move_back)`, `test/krrood_synchronization_test/test_stream_participants.py:242 (test_streams_of_different_publishers_are_kept_apart)` (+7 more)

#### `StreamReceiver.has_applied`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L186-L197`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L186-L197) (12 LOC)

```python
def has_applied(self, *, position: StreamPosition) -> bool
```

**Explanation:** Thread-safely checks whether this receiver is causally caught up with `position` without divergence. Under `self._reception_lock`, returns `False` immediately if `position.origin` has a recorded divergence in `self._divergences`, and otherwise delegates to `self.contains(position=position)` (treating unseen publishers as at sequence number 0). Powers `giskardpy`'s causal barriers in `IncomingWorldUpdates.has_applied` and `CatchingUpWithGiskard.has_applied_the_changes_reported_in`.

**Contract (Docstring):** Whether everything up to `position` was applied.

A publisher never heard from counts as being at the start of its stream. A
publisher a message of which could not be applied is not caught up with, see
`divergence_from`.

**Parameters:**
- `position`: `StreamPosition`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.contains`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (3 sites) (cross-pkg: 3, intra-pkg: 0, dynamic: 0, tests: 27)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:89 (IncomingWorldUpdates.has_applied)`, `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:234 (CatchingUpWithGiskard.has_applied_the_changes_reported_in)`, `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:239 (CatchingUpWithGiskard.has_applied_the_changes_reported_in)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:187 (test_start_of_an_unknown_stream_counts_as_applied)`, `test/krrood_synchronization_test/test_stream_participants.py:198 (test_message_of_an_unknown_stream_is_not_applied)`, `test/krrood_synchronization_test/test_stream_participants.py:209 (test_received_message_is_not_applied_before_it_is_recorded_so)`, `test/krrood_synchronization_test/test_stream_participants.py:220 (test_applied_message_covers_the_messages_before_it)`, `test/krrood_synchronization_test/test_stream_participants.py:232 (test_applying_an_older_message_does_not_move_back)` (+22 more)

#### `StreamReceiver.contains`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L199-L209`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L199-L209) (11 LOC)

```python
def contains(self, *, position: StreamPosition) -> bool
```

**Explanation:** Thread-safely checks whether `_applied_sequence_numbers.get(position.origin, 0) >= position.sequence_number` under `self._reception_lock`, ignoring divergence state so duplicate/stale messages are never re-applied. Used by `TopicSynchronizer._handle_reporting_divergence`, `StreamReceiver.has_applied`, and `cramph`'s `NodeStatesReceiver.take_over`.

**Contract (Docstring):** Whether this copy already holds the change published at `position`, so that
its message must not be applied again.

Unlike `has_applied`, a publisher this copy diverged from is not treated
differently.

**Parameters:**
- `position`: `StreamPosition`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self._applied_sequence_numbers.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `cramph/src/cramph/reported_statechart.py:229 (NodeStatesReceiver.take_over)`
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:228 (TopicSynchronizer._handle_reporting_divergence)`, `domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:197 (StreamReceiver.has_applied)`

#### `StreamReceiver.applied_positions`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L212-L221`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L212-L221) (10 LOC)

```python
@property
def applied_positions(self) -> list[StreamPosition]
```

**Explanation:** The highest position applied so far of each publisher, see
`record_applied`.

**Returns:** `list[StreamPosition]` — Returns `[StreamPosition(origin=publisher, sequence_number=sequence_number) for publisher, sequence_number in self._applied_sequence_numbers.items()]`.

**Implementation Details:**
- Key calls: `StreamPosition`, `self._applied_sequence_numbers.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:267 (TopicSynchronizer.contained_positions)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:251 (test_nothing_is_applied_at_first)`, `test/krrood_synchronization_test/test_stream_participants.py:265 (test_applied_positions_name_the_highest_position_of_each_publisher)`

#### `StreamReceiver.record_divergence`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L223-L229`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L223-L229) (7 LOC)

```python
def record_divergence(self, *, divergence: DivergedFromPublisherError) -> None
```

**Explanation:** Remember that a message could not be applied, unless an earlier message of the
same publisher could not be applied either.

**Parameters:**
- `divergence`: `DivergedFromPublisherError`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._divergences.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:236 (TopicSynchronizer._handle_reporting_divergence)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:297 (test_applied_change_of_a_diverged_publisher_stays_contained)`, `test/krrood_synchronization_test/test_stream_participants.py:314 (test_divergence_stops_counting_the_publisher_as_caught_up)`, `test/krrood_synchronization_test/test_stream_participants.py:332 (test_first_divergence_from_a_publisher_is_kept)`, `test/krrood_synchronization_test/test_stream_participants.py:333 (test_first_divergence_from_a_publisher_is_kept)`, `test/krrood_synchronization_test/test_stream_participants.py:344 (test_forgotten_divergence_counts_the_publisher_as_caught_up)` (+2 more)

#### `StreamReceiver.divergence_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L231-L240`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L231-L240) (10 LOC)

```python
def divergence_from(self, *, publisher: MessageOrigin) -> DivergedFromPublisherError | None
```

**Explanation:** Thread-safely looks up and returns the first `DivergedFromPublisherError` recorded for `publisher` in `self._divergences` (or `None` if every message since the last full catch-up succeeded). Queried by `giskardpy`'s `IncomingWorldUpdates.divergence_from` so clients and motion servers can surface synchronization failures instead of waiting forever on a broken causal barrier.

**Parameters:**
- `publisher`: `MessageOrigin` — Another publisher.

**Returns:** `DivergedFromPublisherError | None` — The first message of `publisher` that could not be applied since this copy last caught up with it in full, or `None` if every one was applied.

**Implementation Details:**
- Key calls: `self._divergences.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 12)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:99 (IncomingWorldUpdates.divergence_from)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:335 (test_first_divergence_from_a_publisher_is_kept)`, `test/krrood_synchronization_test/test_stream_participants.py:375 (test_replaced_model_forgets_divergences_from_every_publisher_of_it)`, `test/krrood_synchronization_test/test_stream_participants.py:393 (test_replaced_model_keeps_divergences_from_other_models)`, `test/krrood_synchronization_test/test_topic_synchronizer.py:286 (test_a_message_that_cannot_be_applied_is_remembered)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:196 (test_owner_is_told_why_an_update_could_not_be_applied)` (+7 more)

#### `StreamReceiver.forget_divergence_from`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L242-L248`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L242-L248) (7 LOC)

```python
def forget_divergence_from(self, *, publisher: MessageOrigin) -> None
```

**Explanation:** Count `publisher` as caught up with again, once this copy was made equal to
the publisher's, for example by fetching it again.

**Parameters:**
- `publisher`: `MessageOrigin`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._divergences.pop`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:348 (test_forgotten_divergence_counts_the_publisher_as_caught_up)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:174 (test_receiver_caught_up_again_once_divergence_is_forgotten)`

#### `StreamReceiver.forget_divergences_from_same_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:L250-L262`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py#L250-L262) (13 LOC)

```python
def forget_divergences_from_same_model(self, *, publisher: MessageOrigin) -> None
```

**Explanation:** Thread-safely removes from `self._divergences` every diverged `MessageOrigin` for which `diverged.publishes_same_model_copy_as(other=publisher)` holds (same OS `process_id` and same `model_id`). Called after replacing the local model copy with a fresh full snapshot from that process (e.g., on model reload), clearing divergences for all sibling publishers sharing that remote copy at once.

**Contract (Docstring):** Count every publisher that shares its copy of the model with `publisher` as
caught up with again, once this copy was replaced by that copy.

**Parameters:**
- `publisher`: `MessageOrigin`

**Returns:** `None`

**Implementation Details:**
- Key calls: `diverged.publishes_same_model_copy_as`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:198 (ModelReloadSynchronizer.apply_reload)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:372 (test_replaced_model_forgets_divergences_from_every_publisher_of_it)`, `test/krrood_synchronization_test/test_stream_participants.py:389 (test_replaced_model_keeps_divergences_from_other_models)`
