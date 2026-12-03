[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_synchronization`)](../../README.md)

# Module `krrood_synchronization.messages`

- **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py) (177 lines)
- **Package / Subpackage:** `domain_models/krrood_synchronization`
- **Definitions:** 6 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the transport-agnostic identity, ordering, and message envelope types for multi-process model synchronization: frozen `Sender` (`node_name`, `process_id`), memoized-JSON `MessageOrigin` (`sender`, `model_id`), monotonic `StreamPosition`, abstract `Message`, `MessageField`, and lazy `ReceivedMessage`. Deferring payload deserialization via `ReceivedMessage` lets receivers inspect `position` immediately while instantiating domain payloads against current model state only at apply time.

> **Module docstring:** The messages of a stream, who sends them and where they sit in it.

A stream carries the changes of a model that several processes hold copies of, so that
every copy can follow the one its publisher changes.

## Contents

- **Classes:** [`Sender`](#class-sender) (0 methods), [`MessageOrigin`](#class-messageorigin) (3 methods), [`StreamPosition`](#class-streamposition) (0 methods), [`Message`](#class-message) (0 methods), [`MessageField`](#class-messagefield) (0 methods), [`ReceivedMessage`](#class-receivedmessage) (1 methods)

## Classes

### Class `Sender`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L30-L43`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L30-L43) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 24 prod, 50 test

A node of a process that sends messages.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node_name` | `str` | *(required)* | The name of the node that sends the messages. |
| `process_id` | `int` | *(required)* | The id of the process the node runs in. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MessageOrigin`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L47-L92`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L47-L92) | **Bases:** `SubclassJSONSerializer` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 19 prod, 50 test

The publisher of a stream of messages: a sender together with the copy of the model
whose changes it publishes.

Two messages come from the same stream exactly if their origins are equal.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sender` | `Sender` | *(required)* | The node that publishes the stream. |
| `model_id` | `UUID` | `field(default_factory=uuid.uuid4)` | The id of the model whose changes the stream carries.  The copies of a model in different processes may share this id. Several publishers of one process may carry the changes of the same copy. |

#### `MessageOrigin.publishes_same_model_copy_as`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L68-L77`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L68-L77) (10 LOC)

```python
def publishes_same_model_copy_as(self, *, other: MessageOrigin) -> bool
```

**Explanation:** Checks whether `self` and `other` publish changes from the same local model copy by comparing `self.sender.process_id == other.sender.process_id and self.model_id == other.model_id`. Used by `StreamReceiver.forget_divergences_from_same_model` when clearing divergences across sibling publishers sharing one process copy.

**Parameters:**
- `other`: `MessageOrigin` — Another publisher.

**Returns:** `bool` — Whether both publish the changes of the same copy of a model, which is the copy of that model in the process they both run in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py:259 (StreamReceiver.forget_divergences_from_same_model)`
- Test references: `test/krrood_synchronization_test/test_stream_participants.py:83 (test_origins_of_one_model_in_one_process_publish_the_same_copy)`, `test/krrood_synchronization_test/test_stream_participants.py:98 (test_origins_of_one_model_in_two_processes_publish_different_copies)`

#### `MessageOrigin.to_json`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L80-L85`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L80-L85) (6 LOC)

```python
@memoize
def to_json(self, **kwargs: Any) -> dict[str, Any]
```

**Explanation:** `SubclassJSONSerializer.to_json`, computed once, since every message of
the stream carries the same origin.

**Parameters:**
- `**kwargs`: `Any` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Key calls: `DataclassJSONSerializer.to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer.to_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:288 (TwoChoosingNodes.copy_in_context)`, `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:439 (ClientAndRunningStatechart.let_the_client_answer)`, `test/giskardpy_test/test_ros2_stuff/test_motion_goal.py:60 (TestMotionGoalPayload.test_the_motion_statechart_survives_the_round_trip)`

#### `MessageOrigin._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L88-L92`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L88-L92) (5 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs: Any) -> Self
```

**Explanation:** The inverse of `to_json`.

**Parameters:**
- `data`: `dict[str, Any]` — The JSON dict
- `**kwargs`: `Any` — Additional keyword arguments to pass to the constructor of the subclass.

**Returns:** `Self` — The deserialized object

**Implementation Details:**
- Key calls: `DataclassJSONSerializer.from_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`

### Class `StreamPosition`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L96-L115`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L96-L115) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 42 prod, 50 test

A position in the stream of messages that one publisher sent.

Positions of different publishers are not comparable, which is why the publisher is
part of the position.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `origin` | `MessageOrigin` | *(required)* | The publisher whose stream this position belongs to. |
| `sequence_number` | `int` | `0` | The position in the stream of that publisher.  Counts up by one per publication, starting at one. Zero is the start of the stream, before the first message. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Message`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L122-L132`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L122-L132) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 13 prod, 2 test

A message of a stream.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `StreamPosition` | *(required)* | Where this message sits in the stream of its publisher.  A message that was never published sits at the start of the stream. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MessageField`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L135-L143`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L135-L143) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The parts of a serialized message that are read without building it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ReceivedMessage`

**Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L150-L177`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L150-L177) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 2 test

A message as it arrived: its position read, everything else still json.

The rest may refer to the model it is applied to, so the receiver builds it only when
the message is applied, against the model as it is then.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `content` | `JSONData` | *(required)* | The serialized message. |
| `position` | `StreamPosition` | *(required)* | The position of the message in the stream of its publisher. |

#### `ReceivedMessage.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`domain_models/krrood_synchronization/src/krrood_synchronization/messages.py:L169-L177`](../../../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py#L169-L177) (9 LOC)

```python
@classmethod
def from_json(cls, *, content: JSONData) -> Self
```

**Explanation:** Classmethod parsing only `content[MessageField.POSITION]` via `from_json` into a `StreamPosition` while keeping the raw `content` JSON dict unparsed. Allows `TopicSynchronizer` to drop self-echoes, check sequence gaps, and buffer messages before constructing domain objects against live model state.

**Parameters:**
- `content`: `JSONData` — A serialized message.

**Returns:** `Self` — The message with its position read.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls`, `from_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within domain_models (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py:190 (TopicSynchronizer.subscription_callback)`
