[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.world_updates`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py) (250 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 4 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Implements stream-position-based world synchronization barriers between Giskard (`IncomingWorldUpdates`, `OutgoingWorldUpdates`) and its clients (`ClientWorldUpdates`, `CatchingUpWithGiskard`). Ensures Giskard applies buffered state updates during control cycles while deferring structural model changes until idle, tracks goal-scoped published sequence numbers, and enforces catch-up timeouts before reading or acting on synchronized worlds.

> **Module docstring:** The world updates Giskard and its clients exchange around a goal, and what each side has
to catch up with before it may read the world.

## Contents

- **Classes:** [`IncomingWorldUpdates`](#class-incomingworldupdates) (5 methods), [`OutgoingWorldUpdates`](#class-outgoingworldupdates) (2 methods), [`ClientWorldUpdates`](#class-clientworldupdates) (2 methods), [`CatchingUpWithGiskard`](#class-catchingupwithgiskard) (1 methods)

## Classes

### Class `IncomingWorldUpdates`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L30-L99`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L30-L99) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 11 test

The world updates other processes sent to Giskard.

The updates arrive on a ros thread but are applied on the thread that owns the
world, so that the world cannot change in the middle of a control cycle. This class
answers the questions the loops of Giskard have about them: what may be applied right
now, whether the structure of the world is about to change, and whether the world
caught up with a given publisher.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_synchronizer` | `WorldSynchronizer` | *(required)* | Delivers the model and state updates of other processes. |
| `model_reload_synchronizer` | `ModelReloadSynchronizer \| None` | `None` | Delivers requests to replace the whole world model.  `None` when no database is configured, in which case a reload cannot be received. |

#### `IncomingWorldUpdates.has_pending_model_change`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L54-L65`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L54-L65) (12 LOC)

```python
@property
def has_pending_model_change(self) -> bool
```

**Explanation:** Whether a change of the structure of the world is waiting to be applied.

Anything compiled against the current structure becomes invalid once it is, so a
running motion has to end before it can be applied.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:120 (ControlLoop.apply_world_updates)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1609 (TestWorldUpdatesDuringGoals.test_the_buffered_modification_is_applied_by_the_next_idle_cycle)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1613 (TestWorldUpdatesDuringGoals.test_the_buffered_modification_is_applied_by_the_next_idle_cycle)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:195 (TestPendingModelChange.test_a_buffered_modification_is_a_pending_model_change)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:203 (TestPendingModelChange.test_a_pending_reload_is_a_pending_model_change)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:210 (TestPendingModelChange.test_nothing_is_pending_without_a_reload_synchronizer)` (+1 more)

#### `IncomingWorldUpdates.apply_state_updates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L67-L71`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L67-L71) (5 LOC)

```python
def apply_state_updates(self) -> None
```

**Explanation:** Apply the state that arrived before the next model change.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.world_synchronizer.apply_missed_state_updates`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:119 (ControlLoop.apply_world_updates)`

#### `IncomingWorldUpdates.apply_all`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L73-L82`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L73-L82) (10 LOC)

```python
def apply_all(self) -> None
```

**Explanation:** Apply everything that was received.

Only safe while nothing is compiled against the structure of the world.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.model_reload_synchronizer.apply_pending_reload`, `self.world_synchronizer.apply_missed_messages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:224 (MotionServer.run_idle_cycle)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:287 (MotionServer.wait_for_required_world_updates)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:219 (TestPendingModelChange.test_applying_everything_also_applies_a_pending_reload)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:230 (TestPendingModelChange.test_applying_everything_works_without_a_reload_synchronizer)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:599 (TestRealWorldUpdatesDuringAMotion.test_a_model_modification_terminates_the_motion_before_it_is_applied)`

#### `IncomingWorldUpdates.has_applied`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L84-L89`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L84-L89) (6 LOC)

```python
def has_applied(self, *, position: StreamPosition) -> bool
```

**Explanation:** Whether everything the publisher of `position` sent up to it was applied to
the world.

**Parameters:**
- `position`: `StreamPosition`

**Returns:** `bool` — Returns `self.world_synchronizer.has_applied(position=position)`.

**Implementation Details:**
- Key calls: `self.world_synchronizer.has_applied`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:251 (ChildSentByClient.has_choice_for)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:288 (MotionServer.wait_for_required_world_updates)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:255 (TestCatchingUp.test_the_position_to_catch_up_with_reaches_the_synchronizer)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:266 (TestCatchingUp.test_a_position_that_was_not_reached_is_reported_as_such)`

#### `IncomingWorldUpdates.divergence_from`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L91-L99`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L91-L99) (9 LOC)

```python
def divergence_from(self, *, publisher: MessageOrigin) -> DivergedFromPublisherError | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `publisher`: `MessageOrigin` — Another process.

**Returns:** `DivergedFromPublisherError | None` — The first failure to apply an update of `publisher` to the world, or `None` if every update of it was applied.

**Implementation Details:**
- Key calls: `self.world_synchronizer.divergence_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:290 (MotionServer.wait_for_required_world_updates)`

### Class `OutgoingWorldUpdates`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L103-L139`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L103-L139) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 9 test

The changes of Giskard's world that the running goal published to other processes.

A client reading its world while or after Giskard runs its goal first has to catch
up with them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_synchronizer` | `PublicationProgress` | *(required)* | Publishes the changes of Giskard's world. |
| `_published_sequence_number_before_goal` | `int` | `field(init=False, default=0)` | How far Giskard's world had published when the running goal was accepted. |

#### `OutgoingWorldUpdates.start_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L121-L127`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L121-L127) (7 LOC)

```python
def start_goal(self) -> None
```

**Explanation:** Count only what is published from now on as a change of the running goal.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._published_sequence_number_before_goal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:243 (MotionServer.execute_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_child_choice_exchange.py:418 (ClientAndRunningStatechart.start)`

#### `OutgoingWorldUpdates.published_position_of_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L129-L139`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L129-L139) (11 LOC)

```python
def published_position_of_goal(self) -> StreamPosition | None
```

**Explanation:** The position Giskard's world published up to while the goal was running, or
`None` if the goal published nothing.

**Returns:** `StreamPosition | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/feedback_publisher.py:191 (ActionFeedbackPublisher.create_states)`

### Class `ClientWorldUpdates`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L146-L193`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L146-L193) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 12 test

Keeps the world of a client in step with Giskard around a goal.

A goal is built against a world the client may just have changed, and executing it
changes that world again, so both sides have to be told what to catch up with.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_synchronizer` | `WorldSynchronizer` | *(required)* | Publishes the changes of the client's world and receives those of Giskard. |
| `timeout` | `timedelta` | `timedelta(seconds=30)` | How long to wait for one of the changes Giskard made during a goal. |
| `poll_interval` | `timedelta` | `timedelta(seconds=0.01)` | The time between two looks at what the world caught up with. |
| `clock` | `Callable[[], float]` | `field(default=time.monotonic, kw_only=True, repr=False)` | Reads the time the waiting is measured with. |

#### `ClientWorldUpdates.required_position`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L174-L181`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L174-L181) (8 LOC)

```python
def required_position(self) -> StreamPosition | None
```

**Explanation:** The position a goal built on this world requires, or `None` if this world
never published a change.

**Returns:** `StreamPosition | None`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:257 (GiskardClientExecutor._send_action_goal_choosing_children)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:320 (GiskardClientExecutor._create_goal_message)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:290 (TestClientWorldUpdates.test_a_world_that_published_nothing_requires_nothing)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:296 (TestClientWorldUpdates.test_a_goal_requires_the_last_change_of_this_world)`

#### `ClientWorldUpdates.wait_for_the_changes_of_a_goal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L183-L193`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L183-L193) (11 LOC)

```python
def wait_for_the_changes_of_a_goal(self, *, result: dict[str, Any]) -> None
```

**Explanation:** Wait until the changes Giskard made while executing a goal reached this world.

**Parameters:**
- `result`: `dict[str, Any]` — The result of the goal.

**Returns:** `None`

**Implementation Details:**
- Key calls: `catching_up.has_applied_the_changes_reported_in`, `sleep`, `self.poll_interval.total_seconds`, `CatchingUpWithGiskard`
- Raises: `GiskardWorldUpdateNotReceivedError` (If they do not arrive within `timeout`.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:301 (GiskardClientExecutor._take_over_result)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:305 (TestClientWorldUpdates.test_a_result_without_changes_is_not_waited_for)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:319 (TestClientWorldUpdates.test_the_changes_of_a_goal_are_waited_for)`, `test/giskardpy_test/test_ros2_stuff/test_world_updates.py:344 (TestClientWorldUpdates.test_changes_that_never_arrive_are_reported)`

### Class `CatchingUpWithGiskard`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L197-L250`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L197-L250) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The world of a client catching up with the changes Giskard reports to have published
while executing a goal.

Giskard keeps publishing while the client catches up, so a report can name a later
change than the one before. The client counts as cut off only when one reported
change does not reach its world within `ClientWorldUpdates.timeout`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_updates` | `ClientWorldUpdates` | *(required)* | The world that catches up. |
| `_awaited_position` | `StreamPosition \| None` | `field(default=None, init=False)` | The earliest reported change the world has not applied yet, or `None` if it applied every reported change. |
| `_waiting_since` | `float` | `field(default=0.0, init=False)` | The time, on the clock of `world_updates`, at which `_awaited_position` was reported. |

#### `CatchingUpWithGiskard.has_applied_the_changes_reported_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/world_updates.py:L224-L250`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/world_updates.py#L224-L250) (27 LOC)

```python
def has_applied_the_changes_reported_in(self, *, report: dict[str, Any]) -> bool
```

**Explanation:** Extracts `MotionStatechartPayloadKey.PUBLISHED_POSITION` from a goal feedback or result `report` and checks `world_synchronizer.has_applied`. Returns `True` immediately if no position was published or it is already applied; otherwise tracks the earliest unapplied `_awaited_position` and `_waiting_since` timestamp and raises `GiskardWorldUpdateNotReceivedError` once elapsed time reaches `world_updates.timeout`.

**Parameters:**
- `report`: `dict[str, Any]` — A feedback or the result of a goal.

**Returns:** `bool` — Whether the changes Giskard reports to have published while executing the goal reached the world.

**Implementation Details:**
- Mutates state: `self._awaited_position`, `self._waiting_since`
- Key calls: `GiskardWorldUpdateNotReceivedError`, `timedelta`, `self.world_updates.clock`, `synchronizer.has_applied`, `from_json`, `report.get`
- Raises: `GiskardWorldUpdateNotReceivedError` (If a reported change did not reach the world within the timeout.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/child_choices.py:391 (ChildChoiceClient.answer)`, `giskardpy/src/giskardpy/middleware/ros2/world_updates.py:192 (ClientWorldUpdates.wait_for_the_changes_of_a_goal)`
