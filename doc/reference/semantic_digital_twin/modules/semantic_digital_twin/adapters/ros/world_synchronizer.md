[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.world_synchronizer`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py) (586 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 28 total functions/methods (27 active, 1 test-only, 0 unreferenced)

## Overview

Implements `Synchronizer`, `ModelReloadSynchronizer`, and `WorldSynchronizer` to replicate `World` model modifications and incremental DoF state diffs across multiple ROS 2 processes with buffering, ordering, and divergence reporting.

> **Module docstring:** Keeping worlds in several processes in step over ROS: each world publishes its model and
state changes, and applies the changes the other worlds publish.

## Contents

- **Classes:** [`Synchronizer`](#class-synchronizer) (3 methods), [`ModelReloadSynchronizer`](#class-modelreloadsynchronizer) (6 methods), [`WorldSynchronizer`](#class-worldsynchronizer) (19 methods)

## Classes

### Class `Synchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L59-L97`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L59-L97) | **Bases:** `TopicSynchronizer`, `WorldEntityWithClassBasedID` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 1 test

Keeps a world in step with its copies in other processes over a ROS topic.

Every published message carries its position in this synchronizer's stream, and
every applied message is remembered per publisher, so that two processes can tell
each other what to catch up with without comparing world models they cannot compare.

#### `Synchronizer.model_id`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L69-L70`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L69-L70) (2 LOC)

```python
@property
def model_id(self) -> UUID
```

**Explanation (Inherited from `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.model_id`):** The id of the model whose copy this synchronizer keeps in step.

Read-only property returning `self._world._id`.

**Returns:** `UUID` — Returns `self._world._id`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.model_id) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.model_id`

#### `Synchronizer.publishing_in_order`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L73-L79`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L73-L79) (7 LOC)

```python
@contextmanager
def publishing_in_order(self) -> Iterator[None]
```

**Explanation:** `TopicSynchronizer.publishing_in_order`, but in the stream of publications
of the whole world, which every synchronizer of the world shares.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self._world.get_world_model_manager().publishing_in_order`, `self._world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.publishing_in_order) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.publishing_in_order`

#### `Synchronizer.build_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L81-L97`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L81-L97) (17 LOC)

```python
def build_message(self, *, received: ReceivedMessage) -> Message
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `received`: `ReceivedMessage` — A message of another synchronizer.

**Returns:** `Message` — The message built against the world as it is now.

**Implementation Details:**
- Key calls: `WorldEntityWithIDKwargsTracker.from_world`, `from_json`, `tracker.create_kwargs`, `WorldUpdateReferencesUnknownEntityError`
- Raises: `WorldUpdateReferencesUnknownEntityError` (If the message refers to an entity the world does not have.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:164 (ModelReloadSynchronizer._handle_received_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:394 (WorldSynchronizer._handle_received_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:572 (WorldSynchronizer._apply_leading_messages)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2684 (test_a_model_modification_republishes_the_whole_state)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3324 (test_a_modification_leaves_as_one_update_with_the_state_written_in_it)`

### Class `ModelReloadSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L101-L200`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L101-L200) | **Bases:** `Synchronizer` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 10 test

Synchronizes the model reloading process across different systems using ROS
messaging. The database must be the same across the different processes, otherwise
the synchronizer will fail.

Use this when you did changes to the model that cannot be communicated via the
ModelSynchronizer and hence need to force all processes to load your world model.
Note that this may take a couple of seconds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `session` | `Session` | `None` | The session used to perform persistence interaction. |
| `topic_name` | `str` | `'/semantic_digital_twin/reload_model'` |  |
| `defer_incoming_reloads` | `bool` | `False` | If `True`, an incoming reload is remembered instead of applied on the receiving thread.  Use this when another thread owns the world and has to decide itself when it may be replaced, for example a controller that must not have the world changed under a running motion. |
| `pending_reload` | `LoadModel \| None` | `field(default=None, init=False, repr=False)` | The reload that was received but not applied yet.  Only the most recent one is kept, because a reload replaces the whole world model and therefore makes every earlier request obsolete. |

#### `ModelReloadSynchronizer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L137-L138`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L137-L138) (2 LOC)

```python
def __post_init__(self)
```

**Explanation (Inherited from `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.__post_init__`):** Create the subscriber and the publisher on `topic_name`, and wait until
the topic is usable, see `wait_until_connected`.

Runs post-initialization validation and derived-state setup after dataclass construction.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`

#### `ModelReloadSynchronizer.has_pending_reload`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L141-L145`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L141-L145) (5 LOC)

```python
@property
def has_pending_reload(self) -> bool
```

**Explanation:** Read-only property returning `True` when a deferred full-world reload message is queued in `self.pending_reload` waiting for `apply_pending_reload()`.

**Contract (Docstring):** Whether a reload is waiting to be applied.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:65 (IncomingWorldUpdates.has_pending_model_change)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2762 (test_deferred_model_reload_is_only_applied_on_demand)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2756 (test_deferred_model_reload_is_only_applied_on_demand)`

#### `ModelReloadSynchronizer.publish_reload_model`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L147-L161`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L147-L161) (15 LOC)

```python
def publish_reload_model(self)
```

**Explanation:** Save the current world model to the database and publish the primary key to the
ROS topic such that other processes can subscribe to the model changes and
update their worlds.

**Implementation Details:**
- Key calls: `self.publish`, `LoadModel`, `StreamPosition`, `self.session.commit`, `self.session.add`, `to_dao`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:325 (test_reload_clears_the_divergence_from_the_reloaded_world)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:319 (test_model_reload)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:366 (test_a_reloaded_world_keeps_the_ones_listening_to_it)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2755 (test_deferred_model_reload_is_only_applied_on_demand)`

#### `ModelReloadSynchronizer._handle_received_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L163-L168`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L163-L168) (6 LOC)

```python
def _handle_received_message(self, *, received: ReceivedMessage) -> None
```

**Explanation (Inherited from `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer._handle_received_message`):** Apply or keep a message of another synchronizer that this copy does not contain
yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `received`: `ReceivedMessage` — The message, not yet built against the model.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.pending_reload`
- Key calls: `self.apply_reload`, `self.build_message`
- Raises: `DataclassException` (If the message cannot be applied to this copy.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer._handle_received_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer._handle_received_message`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2799 (test_message_arriving_during_a_drain_stays_buffered)`

#### `ModelReloadSynchronizer.apply_pending_reload`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L170-L178`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L170-L178) (9 LOC)

```python
def apply_pending_reload(self)
```

**Explanation:** Consumes and applies a previously deferred reload message in `self.pending_reload` via `self.apply_reload(message)`, returning immediately as a no-op when no reload is pending.

**Contract (Docstring):** Apply the reload that was deferred, if there is one.

**Implementation Details:**
- Mutates state: `self.pending_reload`
- Key calls: `self.apply_reload`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:82 (IncomingWorldUpdates.apply_all)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2759 (test_deferred_model_reload_is_only_applied_on_demand)`

#### `ModelReloadSynchronizer.apply_reload`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L180-L200`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L180-L200) (21 LOC)

```python
def apply_reload(self, msg: LoadModel)
```

**Explanation:** Update the world with the new model by fetching it from the database.

**Parameters:**
- `msg`: `LoadModel` — The message containing the primary key of the model to be fetched.

**Implementation Details:**
- Key calls: `WorldSynchronizer.all_callbacks_of_this_type_from_world`, `synchronizer.forget_divergences_from_same_model`, `self.record_applied`, `self._world._replace_with`, `self.session.scalars(query).one().from_dao`, `self.session.scalars(query).one`, `self.session.scalars`, `select(WorldMappingDAO).where`, `select`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:168 (ModelReloadSynchronizer._handle_received_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:178 (ModelReloadSynchronizer.apply_pending_reload)`

### Class `WorldSynchronizer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L204-L586`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L204-L586) | **Bases:** `Synchronizer`, `ModelChangeCallback`, `StateChangeCallback` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 19 prod, 50 test

Single `/world_sync` topic synchronizer for ordered model + state delivery.

Publishing both model and state updates on the **same** ROS topic provides DDS FIFO
ordering guarantees — a model update published before a state update will always be
received first, eliminating the cross-topic race that causes `KeyError` when state
messages arrive before the model update that introduced the referenced DOF UUIDs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `topic_name` | `str` | `'/semantic_digital_twin/world_sync'` |  |
| `defer_incoming_updates` | `bool` | `False` | If `True`, incoming messages are buffered instead of applied on the subscription thread.  Outgoing publishing is unaffected, unlike with `pause()`. Use this when another thread owns the world and has to decide itself when an update may be applied, for example a controller that must not have the world changed under a running motion. |
| `missed_messages` | `list[ReceivedMessage]` | `field(default_factory=list, init=False, repr=False)` | Buffer for messages that were received but not applied yet, each built against the world only when it is applied, so it may refer to what an earlier one introduces.  These messages can be applied later by calling `apply_missed_messages()` or, up to the next model modification, `apply_missed_state_updates()`. |
| `_missed_message_lock` | `threading.Lock` | `field(default_factory=threading.Lock, init=False, repr=False)` | Guards `missed_messages`.  The subscription thread appends while the owning thread drains. Deliberately not `_world_lock`: receiving a message must never wait for the world. |

#### `WorldSynchronizer.of_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L248-L263`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L248-L263) (16 LOC)

```python
@classmethod
def of_world(cls, world: World) -> WorldSynchronizer
```

**Explanation:** Looks up the unique `WorldSynchronizer` attached to `world` via `all_callbacks_of_this_type_from_world`. Raises `WorldHasNoSynchronizerError` if none is registered or `WorldHasMultipleSynchronizersError` if more than one is attached.

**Contract (Docstring):** The synchronizer that publishes the changes of `world`.

**Parameters:**
- `world`: `World`

**Returns:** `WorldSynchronizer`

**Implementation Details:**
- Key calls: `len`, `WorldHasMultipleSynchronizersError`, `WorldHasNoSynchronizerError`, `cls.all_callbacks_of_this_type_from_world`
- Raises: `WorldHasMultipleSynchronizersError` (If several synchronizers publish the changes of the world, leaving it undecided which stream to refer to.); `WorldHasNoSynchronizerError` (If the world publishes its changes nowhere.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 10)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:129 (GiskardClientExecutor.__post_init__)`, `robokudo/src/robokudo/process.py:168 (RoboKudo.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_joining.py:175 (caught_up)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:204 (TestJoiningAServedWorld.test_joined_world_is_the_served_world)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:214 (TestJoiningAServedWorld.test_joining_publishes_nothing)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:215 (TestJoiningAServedWorld.test_joining_publishes_nothing)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:229 (TestJoiningAServedWorld.test_change_after_joining_reaches_the_joined_world)` (+5 more)

#### `WorldSynchronizer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L265-L273`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L265-L273) (9 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Connect to the topic and start listening to the changes of the world.

**Returns:** `None`

**Implementation Details:**
- Key calls: `ModelChangeCallback.__post_init__`, `Synchronizer.__post_init__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.__post_init__, semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__, semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.__post_init__`, `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`, `semantic_digital_twin.callbacks.callback.ModelChangeCallback.__post_init__`, `semantic_digital_twin.callbacks.callback.StateChangeCallback.__post_init__`

#### `WorldSynchronizer.on_model_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L275-L312`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L275-L312) (38 LOC)

```python
def on_model_change(self, *, publish_changes: bool | None=None, **kwargs: Any) -> None
```

**Explanation:** Model-change callback that packages the latest `model_modification_blocks[-1]` together with a full `WorldStateUpdate` snapshot of all DoF positions into a `WorldUpdate` and publishes or defers it when `publish_changes=True` (raising `MissingPublishChangesKWARG` if `publish_changes` is `None`). Updates `previous_world_state` after queuing.

**Contract (Docstring):** Send the modification block the world just recorded to the other synchronizers,
together with every position, including those written inside the block.

Implements
`semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`.

**Parameters:**
- `publish_changes`: `bool | None` = `None` — Whether this modification may leave the world.
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_previous_world_state`, `self._publish_or_defer`, `WorldUpdate`, `StreamPosition`, `WorldStateUpdate`, `list`, `positions.keys`, `positions.values`, `self._world.state.to_uuid_position_dict`, `ModificationBlock` (+2 more)
- Raises: `MissingPublishChangesKWARG` (If the notification did not say whether to publish.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.ModelChangeCallback.on_model_change`

#### `WorldSynchronizer.on_state_change`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L314-L345`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L314-L345) (32 LOC)

```python
def on_state_change(self, *, publish_changes: bool | None=None, **kwargs: Any) -> None
```

**Explanation:** State-change callback that computes changed DoF positions via `compute_state_changes()` when `publish_changes=True` (raising `MissingPublishChangesKWARG` if `None`), wraps them into a `WorldUpdate` with `WorldStateUpdate`, publishes or defers the message if non-empty, and rebases `previous_world_state`.

**Contract (Docstring):** Send the positions that moved since the last message to the other synchronizers.

Implements
`semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`.

**Parameters:**
- `publish_changes`: `bool | None` = `None` — Whether this state change may leave the world.
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.update_previous_world_state`, `self._publish_or_defer`, `WorldUpdate`, `StreamPosition`, `WorldStateUpdate`, `list`, `changes.keys`, `changes.values`, `self.compute_state_changes`, `MissingPublishChangesKWARG`
- Raises: `MissingPublishChangesKWARG` (If the notification did not say whether to publish.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.StateChangeCallback.on_state_change`

#### `WorldSynchronizer._publish_or_defer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L347-L357`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L347-L357) (11 LOC)

```python
def _publish_or_defer(self, update: WorldUpdate) -> None
```

**Explanation:** Publish `update` now, or, while a modification of the world is ending, once
that modification has released the world lock, in the order the updates came.

**Parameters:**
- `update`: `WorldUpdate`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.get_world_model_manager().pending_publications.append`, `self._world.get_world_model_manager`, `self.publish`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:311 (WorldSynchronizer.on_model_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:344 (WorldSynchronizer.on_state_change)`

#### `WorldSynchronizer.compute_state_changes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L359-L385`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L359-L385) (27 LOC)

```python
def compute_state_changes(self) -> dict[UUID, float]
```

**Explanation:** Compares `world.state.positions` against `self.previous_world_state_data` using `np.isclose(..., rtol=1e-8, atol=1e-12, equal_nan=True)` and returns a `{UUID: float}` dict of only the changed DoFs (or all DoFs if the state vector shape changed).

**Contract (Docstring):** Return only DOF positions that changed since the last snapshot.

**Returns:** `dict[UUID, float]`

**Implementation Details:**
- Key calls: `float`, `np.nonzero`, `np.any`, `np.isclose`, `zip`, `self._world.state.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:332 (WorldSynchronizer.on_state_change)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:837 (test_compute_state_changes_no_changes)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:847 (test_compute_state_changes_single_change)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:861 (test_compute_state_changes_shape_change_full_snapshot)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:873 (test_compute_state_changes_nan_handling)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1497 (test_state_diff_during_concurrent_dof_add_remove_is_consistent)`

#### `WorldSynchronizer._handle_received_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L387-L394`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L387-L394) (8 LOC)

```python
def _handle_received_message(self, *, received: ReceivedMessage) -> None
```

**Explanation (Inherited from `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer._handle_received_message`):** Apply or keep a message of another synchronizer that this copy does not contain
yet.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `received`: `ReceivedMessage` — The message, not yet built against the model.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.apply_message`, `self.build_message`, `self.missed_messages.append`
- Raises: `DataclassException` (If the message cannot be applied to this copy.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer._handle_received_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer._handle_received_message`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2799 (test_message_arriving_during_a_drain_stays_buffered)`

#### `WorldSynchronizer.stop_deferring_incoming_updates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L396-L404`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L396-L404) (9 LOC)

```python
def stop_deferring_incoming_updates(self) -> None
```

**Explanation:** Apply the buffered messages, and every later message as it arrives, in the order
they were published.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.defer_incoming_updates`
- Key calls: `self.apply_missed_messages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:250 (join_shared_world)`

#### `WorldSynchronizer.has_buffered_model_modification`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L407-L419`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L407-L419) (13 LOC)

```python
@property
def has_buffered_model_modification(self) -> bool
```

**Explanation:** Thread-safe property (guarded by `_missed_message_lock`) returning `True` if any message queued in `self.missed_messages` carries a model modification, letting callers detect when compiled world structures are invalidated.

**Contract (Docstring):** Whether any buffered message carries a model modification.

A model modification invalidates anything compiled against the current world
structure, so an owner of the world uses this to decide whether it can keep
going.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `any`, `WorldUpdate.carries_model_modification`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:61 (IncomingWorldUpdates.has_pending_model_change)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:453 (test_deferred_updates_building_on_each_other_are_applied)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2650 (test_state_updates_are_applied_up_to_the_next_model_modification)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2638 (test_state_updates_are_applied_up_to_the_next_model_modification)`

#### `WorldSynchronizer.apply_message`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L421-L439`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L421-L439) (19 LOC)

```python
def apply_message(self, message: WorldUpdate) -> None
```

**Explanation:** Apply the model change of `message` and then its state, as one modification.

No other thread and no callback of the world sees the new model without the
state that came with it. A state that cannot be applied leaves the model
untouched too.

**Parameters:**
- `message`: `WorldUpdate`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.modify_world`, `self._check_state_update`, `self._apply_model`, `self._apply_state`, `self.record_applied`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:394 (WorldSynchronizer._handle_received_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:571 (WorldSynchronizer._apply_leading_messages)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2240 (test_apply_missed_messages_is_atomic_against_concurrent_modify)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2249 (test_apply_missed_messages_is_atomic_against_concurrent_modify)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2258 (test_apply_missed_messages_is_atomic_against_concurrent_modify)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2327 (test_combined_update_model_and_state_applied_atomically)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2458 (DelayedApplyWorldSynchronizer.apply_message)`

#### `WorldSynchronizer._apply_model`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L441-L447`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L441-L447) (7 LOC)

```python
def _apply_model(self, modification_block_message: ModificationBlock)
```

**Explanation:** Applies the model and recompiles the world structure before applying the new
state.

**Parameters:**
- `modification_block_message`: `ModificationBlock`

**Implementation Details:**
- Key calls: `self._world.modify_world`, `modification_block_message.modifications.apply`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:436 (WorldSynchronizer.apply_message)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2316 (test_combined_update_model_and_state_applied_atomically)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2325 (test_combined_update_model_and_state_applied_atomically)`

#### `WorldSynchronizer._check_state_update`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L449-L486`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L449-L486) (38 LOC)

```python
def _check_state_update(self, *, state_update: WorldStateUpdate, modification_block: ModificationBlock | None=None) -> None
```

**Explanation:** Validates an incoming `WorldStateUpdate` against the world's current DoF IDs adjusted for any `AddDegreeOfFreedomModification`/`RemoveDegreeOfFreedomModification` in the accompanying `modification_block`. Raises `StateUpdateContainsUnknownDegreesOfFreedomError` for unknown IDs and `StateUpdateContainsNonNumericValuesError` for non-`Real` values.

**Parameters:**
- `state_update`: `WorldStateUpdate` — A received state.
- `modification_block`: `ModificationBlock | None` = `None` — The model modification received with it, whose degrees of freedom the state may already refer to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `StateUpdateContainsNonNumericValuesError`, `isinstance`, `StateUpdateContainsUnknownDegreesOfFreedomError`, `known_identifiers.add`, `known_identifiers.discard`, `set`, `self._world.state.keys`
- Raises: `StateUpdateContainsNonNumericValuesError` (If a value is not a number.); `StateUpdateContainsUnknownDegreesOfFreedomError` (If the state refers to a degree of freedom the world will not hold.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:431 (WorldSynchronizer.apply_message)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:498 (WorldSynchronizer._apply_state)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3391 (test_received_positions_land_on_the_degrees_of_freedom_they_name)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3403 (test_received_positions_land_on_the_degrees_of_freedom_they_name)`

#### `WorldSynchronizer._apply_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L488-L507`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L488-L507) (20 LOC)

```python
def _apply_state(self, state_update_message: WorldStateUpdate) -> None
```

**Explanation:** Write the received positions to the degrees of freedom they name and announce
them to the state change callbacks of the world.

**Parameters:**
- `state_update_message`: `WorldStateUpdate`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._world.notify_state_change`, `self._check_state_update`, `np.asarray`, `self.update_previous_world_state`
- Raises: `StateUpdateContainsNonNumericValuesError` (If a value is not a number.); `StateUpdateContainsUnknownDegreesOfFreedomError` (If the state refers to a degree of freedom the world does not hold.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:438 (WorldSynchronizer.apply_message)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1673 (test_world_synchronizer_ordering_no_key_error_after_model_change)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1681 (test_world_synchronizer_ordering_no_key_error_after_model_change)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1885 (test_apply_state_with_unknown_identifier_raises)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1894 (test_apply_state_with_unknown_identifier_raises)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:3420 (test_received_positions_land_on_the_degrees_of_freedom_they_name)`

#### `WorldSynchronizer.apply_missed_messages`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L509-L516`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L509-L516) (8 LOC)

```python
def apply_missed_messages(self)
```

**Explanation:** Drains and applies all currently buffered messages in `self.missed_messages` via `_apply_leading_messages`, raising `ApplyMissedMessagesWhileWorldIsBeingModifiedError` if called inside `world.modify_world()`.

**Contract (Docstring):** Apply every buffered message.

**Implementation Details:**
- Key calls: `self._apply_leading_messages`, `len`
- Raises: `ApplyMissedMessagesWhileWorldIsBeingModifiedError` (If called while a `modify_world` context is active on this synchronizer's world.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 11)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:79 (IncomingWorldUpdates.apply_all)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:404 (WorldSynchronizer.stop_deferring_incoming_updates)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:363 (test_buffered_update_that_cannot_be_applied_keeps_the_rest_of_the_batch)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:380 (test_buffered_update_that_cannot_be_applied_is_reported)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:456 (test_deferred_updates_building_on_each_other_are_applied)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:586 (test_callback_pausing)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1101 (test_skipping_incorrect_message)` (+6 more)

#### `WorldSynchronizer.apply_missed_state_updates`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L518-L529`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L518-L529) (12 LOC)

```python
def apply_missed_state_updates(self)
```

**Explanation:** Applies only the leading contiguous run of state-only buffered messages up to (but not including) the next buffered model modification, preserving message ordering while deferring structural changes.

**Contract (Docstring):** Apply the buffered messages up to the next model modification.

Everything from that modification onwards stays buffered, so the order in which
the messages were published survives. Use this to keep consuming state while a
model modification cannot be applied yet.

**Implementation Details:**
- Key calls: `self._apply_leading_messages`, `self._count_leading_state_only_messages`
- Raises: `ApplyMissedMessagesWhileWorldIsBeingModifiedError` (If called while a `modify_world` context is active on this synchronizer's world.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:71 (IncomingWorldUpdates.apply_state_updates)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2627 (test_state_updates_are_applied_up_to_the_next_model_modification)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2720 (test_draining_state_updates_leaves_nothing_behind_without_model_modifications)`

#### `WorldSynchronizer._count_leading_state_only_messages`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L531-L539`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L531-L539) (9 LOC)

```python
def _count_leading_state_only_messages(self) -> int
```

**Explanation:** Number of buffered messages before the first one carrying a model modification.

**Returns:** `int`

**Implementation Details:**
- Key calls: `enumerate`, `WorldUpdate.carries_model_modification`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:529 (WorldSynchronizer.apply_missed_state_updates)`

#### `WorldSynchronizer._apply_leading_messages`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L541-L574`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L541-L574) (34 LOC)

```python
def _apply_leading_messages(self, count: int)
```

**Explanation:** Atomically pops the first `count` messages from `self.missed_messages` in place under `_missed_message_lock` (raising `ApplyMissedMessagesWhileWorldIsBeingModifiedError` if `world_is_being_modified`) and applies each message sequentially under `World._world_lock` with divergence reporting so model-change callbacks fire before subsequent state updates.

**Contract (Docstring):** Apply the first `count` buffered messages.

Each message is applied independently so that model-change notifications fire
between messages, which is required for state messages that follow model
messages (`compiled_all_fks` must exist before `notify_state_change` is
called).

A message that cannot be applied is reported as in `subscription_callback`
and does not keep the messages after it from being applied.

**Parameters:**
- `count`: `int`

**Implementation Details:**
- Key calls: `self._handle_reporting_divergence`, `self.apply_message`, `self.build_message`, `len`, `ApplyMissedMessagesWhileWorldIsBeingModifiedError`
- Raises: `ApplyMissedMessagesWhileWorldIsBeingModifiedError` (If called while a `modify_world` context is active on this synchronizer's world.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:516 (WorldSynchronizer.apply_missed_messages)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:529 (WorldSynchronizer.apply_missed_state_updates)`

#### `WorldSynchronizer.resume`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L576-L582`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L576-L582) (7 LOC)

```python
def resume(self)
```

**Explanation:** Resume publishing and subscribing.

Missed messages are NOT applied automatically.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().resume`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback.resume`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:245 (join_shared_world)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:585 (test_callback_pausing)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1848 (test_apply_missed_messages_interleaved_model_and_state)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1921 (test_apply_missed_messages_inside_modify_world_raises)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:2237 (test_apply_missed_messages_is_atomic_against_concurrent_modify)`

#### `WorldSynchronizer.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:L584-L586`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py#L584-L586) (3 LOC)

```python
def close(self)
```

**Explanation:** Stops world callbacks via `self.stop()` and closes underlying ROS 2 publishers/subscriptions via `super().close()`. Called cross-package by `giskardpy` and `robokudo` on shutdown.

**Inherited Contract (`krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.close`):** Destroy the publisher and the subscriber; nothing is published or received from
then on.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().close`, `super`, `self.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 1, dynamic: 0, tests: 93)
- Overrides: `krrood_synchronization.ros.topic_synchronizer.TopicSynchronizer.close`
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:378 (Giskard.close_world_model_ros_interface)`, `robokudo/src/robokudo/process.py:292 (RoboKudo.close)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:236 (join_shared_world)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:100 (test_update_a_receiver_cannot_apply_does_not_raise)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:120 (test_receiver_keeps_applying_after_an_update_it_cannot_apply)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:121 (test_receiver_keeps_applying_after_an_update_it_cannot_apply)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:157 (test_receiver_does_not_report_caught_up_with_a_publisher_it_diverged_from)`, `test/semantic_digital_twin_test/test_ros/test_synchronizer_survives_bad_updates.py:158 (test_receiver_does_not_report_caught_up_with_a_publisher_it_diverged_from)` (+88 more)
