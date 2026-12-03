[Master Index](../../../../../README.md) / [Package Guide (`giskardpy`)](../../../../README.md)

# Module `giskardpy.middleware.ros2.client_presence`

- **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py) (379 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 4 classes, 0 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Provides client liveness detection (`HeartbeatNode`, `ClientHeartbeatPublisher`, `HeartbeatPresence`, `ClientWatchdog`) so Giskard halts a running robot motion if its client process crashes or stalls. Both publisher and subscriber run on dedicated single-threaded `rclpy` heartbeat nodes spun on isolated daemon threads so heavy control-loop or client callbacks cannot delay heartbeats.

> **Module docstring:** Heartbeats by which Giskard tells whether the client of a goal is still there.

## Contents

- **Classes:** [`HeartbeatNode`](#class-heartbeatnode) (2 methods), [`ClientHeartbeatPublisher`](#class-clientheartbeatpublisher) (4 methods), [`HeartbeatPresence`](#class-heartbeatpresence) (8 methods), [`ClientWatchdog`](#class-clientwatchdog) (4 methods)

## Classes

### Class `HeartbeatNode`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L31-L84`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L31-L84) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A node that carries nothing but heartbeats and is spun by a thread of its own.

Heartbeats must keep flowing while the node they speak for is busy: its executor
can be out of free threads for seconds, and a heartbeat that waits behind its other
callbacks makes a present client look gone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner` | `Node` | *(required)* | The node the heartbeats speak for. |
| `node` | `Node` | `field(init=False)` | The node the heartbeats are sent or received on. |
| `executor` | `SingleThreadedExecutor` | `field(init=False)` | Executor that serves nothing but `node`. |
| `thread` | `Thread` | `field(init=False)` | Thread that spins `executor`. |

#### `HeartbeatNode.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L60-L74`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L60-L74) (15 LOC)

```python
def __post_init__(self)
```

**Explanation:** Creates a dedicated ROS 2 node named `<owner>_heartbeat` in the owner's context and namespace (with parameter services disabled), attaches it to a private `SingleThreadedExecutor`, and starts a daemon `Thread` spinning that executor so heartbeats stay responsive even when the owner's executor is saturated.

**Implementation Details:**
- Mutates state: `self.executor`, `self.node`, `self.thread`
- Key calls: `self.thread.start`, `Thread`, `self.node.get_name`, `self.executor.add_node`, `SingleThreadedExecutor`, `rclpy.create_node`, `self.owner.get_name`, `self.owner.get_namespace`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HeartbeatNode.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L76-L84`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L76-L84) (9 LOC)

```python
def stop(self) -> None
```

**Explanation:** Stop the thread and destroy the node with everything created on it.

Does nothing if already stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.node.destroy_node`, `self.thread.join`, `self.executor.shutdown`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:190 (ClientHeartbeatPublisher.stop)`, `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:282 (HeartbeatPresence.stop)`

### Class `ClientHeartbeatPublisher`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L91-L190`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L91-L190) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 9 test

Announces that a client is still there, so that Giskard can stop a motion whose
client died instead of running it to its end.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | *(required)* | Node of the client that announces itself. |
| `client` | `Sender` | *(required)* | Identity of that client, the same one its goals name. |
| `giskard_node_name` | `str` | *(required)* | Node name of the Giskard the heartbeat is meant for. |
| `period` | `timedelta` | `timedelta(seconds=1)` | Time between two heartbeats. |
| `heartbeat_node` | `HeartbeatNode` | `field(init=False)` | Sends the heartbeats, so that one is not held back while `node` is busy. |
| `publisher` | `Publisher` | `field(init=False)` | Publisher the heartbeats go out on. |
| `timer` | `Timer` | `field(init=False)` | Timer that sends the heartbeats. |
| `message` | `std_msgs.msg.String` | `field(init=False)` | The heartbeat that is sent, built once because the identity never changes. |
| `_stopped` | `bool` | `field(init=False, default=False, repr=False)` | Whether `stop` already ran, so a second call does nothing. |
| `_lock` | `Lock` | `field(init=False, default_factory=Lock, repr=False)` | Keeps `publish` and `stop` apart: the timer fires on the thread of `heartbeat_node` while the client stops on its own, and a heartbeat sent on a destroyed publisher raises on that thread. |

#### `ClientHeartbeatPublisher.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L149-L159`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L149-L159) (11 LOC)

```python
def __post_init__(self)
```

**Explanation:** Pre-serializes `self.client` into a reusable `std_msgs.msg.String` JSON message, spawns a `HeartbeatNode` owned by `self.node`, creates a QoS-10 publisher on `<giskard_node_name>/client_heartbeat`, and starts a periodic `rclpy` timer firing `self.publish` every `self.period`.

**Implementation Details:**
- Mutates state: `self.heartbeat_node`, `self.message`, `self.publisher`, `self.timer`
- Key calls: `self.heartbeat_node.node.create_timer`, `self.period.total_seconds`, `self.heartbeat_node.node.create_publisher`, `self.topic_name`, `HeartbeatNode`, `std_msgs.msg.String`, `json.dumps`, `to_json`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClientHeartbeatPublisher.topic_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L162-L166`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L162-L166) (5 LOC)

```python
@staticmethod
def topic_name(*, giskard_node_name: str) -> str
```

**Explanation:** The topic the clients of the given Giskard announce themselves on.

**Parameters:**
- `giskard_node_name`: `str`

**Returns:** `str` — Returns `f'{giskard_node_name}/client_heartbeat'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:154 (ClientHeartbeatPublisher.__post_init__)`, `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:269 (HeartbeatPresence.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:372 (TestHeartbeatWhileNodeIsBusy.test_giskard_receives_heartbeats_while_its_node_is_busy)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:438 (TestHeartbeatWithoutItsNodeBeingSpun.test_giskard_receives_heartbeats_while_nothing_spins_its_node)`

#### `ClientHeartbeatPublisher.publish`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L168-L177`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L168-L177) (10 LOC)

```python
def publish(self) -> None
```

**Explanation:** Announce that this client is still there.

Does nothing once stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.publisher.publish`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:158 (ClientHeartbeatPublisher.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:157 (TestClientHeartbeat.test_giskard_receives_the_heartbeat_of_a_client)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:196 (TestClientHeartbeat.test_a_heartbeat_due_after_stop_is_dropped)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:382 (TestHeartbeatWhileNodeIsBusy.test_giskard_receives_heartbeats_while_its_node_is_busy)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:446 (TestHeartbeatWithoutItsNodeBeingSpun.test_giskard_receives_heartbeats_while_nothing_spins_its_node)`

#### `ClientHeartbeatPublisher.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L179-L190`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L179-L190) (12 LOC)

```python
def stop(self) -> None
```

**Explanation:** Stop announcing this client.

Does nothing if already stopped.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._stopped`
- Key calls: `self.heartbeat_node.stop`, `self.timer.cancel`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 7)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:364 (GiskardClientExecutor.close)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:160 (TestClientHeartbeat.test_giskard_receives_the_heartbeat_of_a_client)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:178 (TestClientHeartbeat.test_stop_does_nothing_the_second_time)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:179 (TestClientHeartbeat.test_stop_does_nothing_the_second_time)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:194 (TestClientHeartbeat.test_a_heartbeat_due_after_stop_is_dropped)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:415 (TestHeartbeatWhileNodeIsBusy.test_a_client_keeps_announcing_itself_while_its_node_is_busy)` (+2 more)

### Class `HeartbeatPresence`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L197-L313`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L197-L313) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 28 test

Reads the heartbeats of the clients and considers one gone once its heartbeats stop
arriving.

This is the fast check: it notices a client that was killed within `timeout`, and a
client that is still running but no longer gets around to announcing itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `Node` | *(required)* | Node of Giskard, which the heartbeat topic is named after. |
| `timeout` | `timedelta` | `timedelta(seconds=3)` | Time without a heartbeat after which a client counts as gone.  Heartbeats are received on a thread of their own while the control loop runs on its own, so this has to stay well above the heartbeat period: a value close to it would turn a busy process into a stopped robot. |
| `clock` | `Callable[[], float]` | `field(default=time.monotonic, kw_only=True, repr=False)` | Reads the time the heartbeats are dated with.  Tests substitute a controllable clock here to advance simulated time deterministically instead of sleeping in real time. |
| `watched_client` | `Sender \| None` | `field(init=False, default=None)` | The client this check reports on, or `None` while no goal is running. |
| `last_heartbeat` | `dict[Sender, float]` | `field(init=False, default_factory=dict)` | When each client announced itself last. |
| `heartbeat_node` | `HeartbeatNode` | `field(init=False)` | Receives the heartbeats, so that one is not held back while `node` is busy. |
| `subscription` | `Subscription` | `field(init=False)` | Subscription the heartbeats arrive on. |

#### `HeartbeatPresence.client`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L249-L257`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L249-L257) (9 LOC)

```python
@property
def client(self) -> Sender
```

**Explanation:** The client that is being watched.

**Returns:** `Sender` — Returns `self.watched_client`.

**Implementation Details:**
- Key calls: `NoWatchedClientError`, `type`
- Raises: `NoWatchedClientError` (If nothing is being watched.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 8)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:313 (HeartbeatPresence.is_client_present)`, `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:347 (ClientWatchdog.client)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:507 (CycleWatchingLateClientDisconnector.apply)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1180 (TestTrajectoryPlot.test_an_aborted_goal_gets_its_trajectory_plot)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1743 (TestClientDisconnect.test_a_goal_whose_client_leaves_mid_motion_is_aborted)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1759 (TestClientDisconnect.test_a_goal_whose_client_leaves_mid_motion_is_aborted)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1786 (TestClientDisconnect.test_a_goal_whose_client_announces_itself_mid_motion_is_aborted_when_it_leaves)` (+3 more)

#### `HeartbeatPresence.stop_watching`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L259-L263`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L259-L263) (5 LOC)

```python
def stop_watching(self) -> None
```

**Explanation:** Stop reporting on the client of the goal that just ended.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.watched_client`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:369 (ClientWatchdog.stop_watching)`

#### `HeartbeatPresence.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L265-L274`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L265-L274) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Spawns a dedicated `HeartbeatNode` owned by `self.node` and subscribes to `<node_name>/client_heartbeat` with QoS 10, routing incoming `std_msgs.msg.String` heartbeats to `self.receive_heartbeat`.

**Implementation Details:**
- Mutates state: `self.heartbeat_node`, `self.subscription`
- Key calls: `self.heartbeat_node.node.create_subscription`, `ClientHeartbeatPublisher.topic_name`, `self.node.get_name`, `HeartbeatNode`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `HeartbeatPresence.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L276-L282`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L276-L282) (7 LOC)

```python
def stop(self) -> None
```

**Explanation:** Stop receiving heartbeats.

Does nothing if already stopped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.heartbeat_node.stop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:384 (Giskard.close_world_model_ros_interface)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:451 (TestHeartbeatWithoutItsNodeBeingSpun.test_giskard_receives_heartbeats_while_nothing_spins_its_node)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:473 (TestHeartbeatWithoutItsNodeBeingSpun.test_a_client_announces_itself_while_nothing_spins_its_node)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:481 (TestHeartbeatWithoutItsNodeBeingSpun.test_a_stopped_presence_check_leaves_no_thread_behind)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:501 (TestHeartbeatWithoutItsNodeBeingSpun.test_stopping_a_presence_check_does_nothing_the_second_time)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:502 (TestHeartbeatWithoutItsNodeBeingSpun.test_stopping_a_presence_check_does_nothing_the_second_time)`

#### `HeartbeatPresence.receive_heartbeat`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L285-L290`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L285-L290) (6 LOC)

```python
@called_positionally
def receive_heartbeat(self, message: std_msgs.msg.String) -> None
```

**Explanation:** Note that the client that sent this heartbeat is still there.

**Parameters:**
- `message`: `std_msgs.msg.String`

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.clock`, `from_json`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:272 (HeartbeatPresence.__post_init__)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:212 (TestHeartbeatPresence.test_a_client_that_just_announced_itself_is_present)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:220 (TestHeartbeatPresence.test_a_client_that_stopped_announcing_itself_is_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:232 (TestHeartbeatPresence.test_a_client_stays_present_while_it_keeps_announcing_itself)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:237 (TestHeartbeatPresence.test_a_client_stays_present_while_it_keeps_announcing_itself)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:252 (TestHeartbeatPresence.test_the_heartbeat_of_one_client_says_nothing_about_another)` (+6 more)

#### `HeartbeatPresence.has_recent_heartbeat`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L292-L299`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L292-L299) (8 LOC)

```python
def has_recent_heartbeat(self, *, client: Sender) -> bool
```

**Explanation:** Whether the given client announced itself within `timeout`.

**Parameters:**
- `client`: `Sender`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.clock`, `self.timeout.total_seconds`, `self.last_heartbeat.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:307 (HeartbeatPresence.start_watching)`, `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:313 (HeartbeatPresence.is_client_present)`

#### `HeartbeatPresence.start_watching`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L301-L310`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L301-L310) (10 LOC)

```python
def start_watching(self, *, client: Sender) -> bool
```

**Explanation:** Watch `client` from now on, provided it announced itself within `timeout`.

**Parameters:**
- `client`: `Sender`

**Returns:** `bool` — Whether `client` is watched now.

**Implementation Details:**
- Mutates state: `self.watched_client`
- Key calls: `self.has_recent_heartbeat`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:360 (ClientWatchdog.watch)`, `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:376 (ClientWatchdog.is_client_gone)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:163 (TestClientHeartbeat.test_giskard_receives_the_heartbeat_of_a_client)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:214 (TestHeartbeatPresence.test_a_client_that_just_announced_itself_is_present)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:221 (TestHeartbeatPresence.test_a_client_that_stopped_announcing_itself_is_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:233 (TestHeartbeatPresence.test_a_client_stays_present_while_it_keeps_announcing_itself)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:246 (TestHeartbeatPresence.test_a_client_that_never_announced_itself_is_not_watched)` (+1 more)

#### `HeartbeatPresence.is_client_present`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L312-L313`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L312-L313) (2 LOC)

```python
def is_client_present(self) -> bool
```

**Explanation:** Checks whether the currently watched client (`self.client`, which raises `NoWatchedClientError` if none is watched) has sent a heartbeat within `self.timeout` by delegating to `self.has_recent_heartbeat(client=self.client)`.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.has_recent_heartbeat`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/client_presence.py:379 (ClientWatchdog.is_client_gone)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:164 (TestClientHeartbeat.test_giskard_receives_the_heartbeat_of_a_client)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:215 (TestHeartbeatPresence.test_a_client_that_just_announced_itself_is_present)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:225 (TestHeartbeatPresence.test_a_client_that_stopped_announcing_itself_is_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:239 (TestHeartbeatPresence.test_a_client_stays_present_while_it_keeps_announcing_itself)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:260 (TestHeartbeatPresence.test_a_check_that_watches_nothing_cannot_be_asked)`

### Class `ClientWatchdog`

**Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L320-L379`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L320-L379) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 12 test

Watches the client of the running goal and reports when it is gone.

A goal outlives its client for as long as nobody notices, which leaves the robot
executing a plan that nobody is waiting for anymore.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `presence` | `HeartbeatPresence` | *(required)* | The check that reports on the client's continued presence. |
| `goal_client` | `Sender \| None` | `field(init=False, default=None)` | The client of the running goal, or `None` while no goal is running. |

#### `ClientWatchdog.client`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L339-L347`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L339-L347) (9 LOC)

```python
@property
def client(self) -> Sender
```

**Explanation:** The client of the running goal.

**Returns:** `Sender` — Returns `self.presence.client`.

**Implementation Details:**
- Key calls: `NoWatchedClientError`, `type`
- Raises: `NoWatchedClientError` (If no goal is being watched.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 11)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:143 (ControlLoop.raise_if_client_disconnected)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:301 (MotionServer.wait_for_required_world_updates)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:295 (TestClientWatchdog.test_a_client_that_left_is_reported_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:314 (TestClientWatchdog.test_a_client_recognized_after_its_goal_started_is_reported_gone_once_it_leaves)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:346 (TestClientWatchdog.test_the_client_of_no_goal_cannot_be_asked_for)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:507 (CycleWatchingLateClientDisconnector.apply)`, `test/giskardpy_test/test_ros2_stuff/test_motion_server.py:1180 (TestTrajectoryPlot.test_an_aborted_goal_gets_its_trajectory_plot)` (+6 more)

#### `ClientWatchdog.watch`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L349-L360`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L349-L360) (12 LOC)

```python
def watch(self, *, client: Sender) -> None
```

**Explanation:** Watch the client of a goal from the moment the presence check recognizes it.

A client's first heartbeat can arrive after its goal was accepted, so a client
that is not recognized yet is looked for again every time
`is_client_gone` is asked. A client the check never recognizes is never
watched, so an unknown client can never make Giskard stop a goal it is still
waiting for.

**Parameters:**
- `client`: `Sender`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.goal_client`
- Key calls: `self.presence.start_watching`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:251 (MotionServer.execute_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:281 (TestClientWatchdog.test_a_client_the_presence_check_does_not_recognize_is_never_reported_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:290 (TestClientWatchdog.test_a_client_that_left_is_reported_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:307 (TestClientWatchdog.test_a_client_recognized_after_its_goal_started_is_reported_gone_once_it_leaves)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:321 (TestClientWatchdog.test_a_finished_goal_releases_its_check)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:334 (TestClientWatchdog.test_a_finished_goal_is_not_watched_when_its_client_announces_itself_late)`

#### `ClientWatchdog.stop_watching`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L362-L369`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L362-L369) (8 LOC)

```python
def stop_watching(self) -> None
```

**Explanation:** Stop watching the client of the goal that just ended.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.goal_client`
- Key calls: `self.presence.stop_watching`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:366 (MotionServer.finish_goal)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:323 (TestClientWatchdog.test_a_finished_goal_releases_its_check)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:335 (TestClientWatchdog.test_a_finished_goal_is_not_watched_when_its_client_announces_itself_late)`

#### `ClientWatchdog.is_client_gone`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`giskardpy/src/giskardpy/middleware/ros2/client_presence.py:L371-L379`](../../../../../../../giskardpy/src/giskardpy/middleware/ros2/client_presence.py#L371-L379) (9 LOC)

```python
def is_client_gone(self) -> bool
```

**Explanation:** Whether the client of the running goal disconnected.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `self.presence.is_client_present`, `self.presence.start_watching`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within giskardpy (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `giskardpy/src/giskardpy/middleware/ros2/control_loop.py:140 (ControlLoop.raise_if_client_disconnected)`, `giskardpy/src/giskardpy/middleware/ros2/motion_server.py:300 (MotionServer.wait_for_required_world_updates)`
- Test references: `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:283 (TestClientWatchdog.test_a_client_the_presence_check_does_not_recognize_is_never_reported_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:294 (TestClientWatchdog.test_a_client_that_left_is_reported_gone)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:309 (TestClientWatchdog.test_a_client_recognized_after_its_goal_started_is_reported_gone_once_it_leaves)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:313 (TestClientWatchdog.test_a_client_recognized_after_its_goal_started_is_reported_gone_once_it_leaves)`, `test/giskardpy_test/test_ros2_stuff/test_client_presence.py:326 (TestClientWatchdog.test_a_finished_goal_releases_its_check)` (+1 more)
