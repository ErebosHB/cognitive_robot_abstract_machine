[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.ros.world_fetcher`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py) (252 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 4 top-level functions, 9 total functions/methods (8 active, 1 test-only, 0 unreferenced)

## Overview

Implements `FetchWorldServer` and client helpers (`find_world_fetcher_service`, `fetch_world_snapshot_json`, `fetch_world_from_service`, `join_shared_world`) to serve and atomically join shared `World` instances over ROS 2 `Trigger` services.

> **Module docstring:** Serving a world to other processes, and finding, fetching or joining a world another
process serves.

## Contents

- **Top-Level Functions:** [`find_world_fetcher_service`](#find_world_fetcher_service), [`fetch_world_snapshot_json`](#fetch_world_snapshot_json), [`fetch_world_from_service`](#fetch_world_from_service), [`join_shared_world`](#join_shared_world)
- **Classes:** [`FetchWorldServer`](#class-fetchworldserver) (5 methods), [`NoServiceFoundError`](#class-noservicefounderror) (0 methods)

## Top-Level Functions

### `find_world_fetcher_service`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L123-L149`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L123-L149) (27 LOC)

```python
def find_world_fetcher_service(node: Node, service_suffix: str='fetch_world', timeout_seconds: float=10.0) -> str | None
```

**Explanation:** Polls `node.get_service_names_and_types()` every `0.1s` up to `timeout_seconds` looking for a `std_srvs/srv/Trigger` service whose name ends with `service_suffix` (default `'fetch_world'`), returning the first matching service name or `None` on timeout.

**Contract (Docstring):** Find a WorldFetcher service in the ROS2 network.

**Parameters:**
- `node`: `Node` — The ROS2 node to use for discovery.
- `service_suffix`: `str` = `'fetch_world'` — The suffix (last part behind '/') of the WorldFetcher services to look for.
- `timeout_seconds`: `float` = `10.0` — How long to wait for a service to be discovered.

**Returns:** `str | None` — The name of the first WorldFetcher service discovered, or None if none was discovered within `timeout_seconds`.

**Implementation Details:**
- Key calls: `node.get_service_names_and_types`, `name.endswith`, `time`, `sleep`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `robokudo/src/robokudo/process.py:155 (RoboKudo.__post_init__)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:167 (fetch_world_snapshot_json)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:351 (test_finds_the_service_of_a_process_serving_a_world)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:364 (test_finds_no_service_when_no_process_serves_a_world)`

### `fetch_world_snapshot_json`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L152-L185`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L152-L185) (34 LOC)

```python
def fetch_world_snapshot_json(node: Node, service_suffix: str='fetch_world', timeout_seconds: float=10.0) -> dict[str, Any]
```

**Explanation:** Discovers a `WorldFetcher` service via `find_world_fetcher_service` (raising `NoServiceFoundError` if none is found), waits for service availability and calls `Trigger.Request()` within the remaining deadline (raising `TimeoutError` on failure), and returns `json.loads(response.message)` as a serialized `WorldModelSnapshot` dict.

**Contract (Docstring):** Fetch the snapshot of the world the first WorldFetcher service found serves.

**Parameters:**
- `node`: `Node` — The ROS2 node to use for communication.
- `service_suffix`: `str` = `'fetch_world'` — The suffix (last part behind '/') of the WorldFetcher services to look for.
- `timeout_seconds`: `float` = `10.0` — Maximum time to wait for service availability and response.

**Returns:** `dict[str, Any]` — The serialized `WorldModelSnapshot`.

**Implementation Details:**
- Key calls: `json.loads`, `TimeoutError`, `client.call`, `Trigger.Request`, `client.wait_for_service`, `node.create_client`, `time`, `NoServiceFoundError`, `find_world_fetcher_service`
- Raises: `NoServiceFoundError`; `TimeoutError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:208 (fetch_world_from_service)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:237 (join_shared_world)`

### `fetch_world_from_service`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L188-L211`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L188-L211) (24 LOC)

```python
def fetch_world_from_service(node: Node, service_suffix: str='fetch_world', timeout_seconds: float=10.0) -> World
```

**Explanation:** Fetches a one-shot detached copy of a served `World` by creating an empty `World`, downloading the JSON snapshot via `fetch_world_snapshot_json`, and applying it with `WorldModelSnapshot.apply_to_json_snapshot_to_world` using `WorldEntityWithIDKwargsTracker`.

**Contract (Docstring):** Fetch a world from any WorldFetcher Service.

The fetched world is not kept in step with the served one; `join_shared_world`
does that.

**Parameters:**
- `node`: `Node` — The ROS2 node to use for communication.
- `service_suffix`: `str` = `'fetch_world'` — The suffix (last part behind '/') of the WorldFetcher services to look for.
- `timeout_seconds`: `float` = `10.0` — Maximum time to wait for service availability and response.

**Returns:** `World` — The fetched world.

**Implementation Details:**
- Key calls: `WorldModelSnapshot.apply_to_json_snapshot_to_world`, `fetch_world_snapshot_json`, `WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`, `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 7)
- Cross-package callers: `coraplex/src/coraplex/demonstrations.py:123 (RobotDemonstrationRosSession.fetch_world)`
- Intra-package callers: `semantic_digital_twin/scripts/fetch_and_safe_to_db.py:39 (save_fetched_world)`
- Test references: `test/giskardpy_test/test_motion_statechart/test_ros.py:62 (test_execute_collision_goal_in_fetched_world)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:166 (test_world_fetching)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:204 (test_semantic_annotation_modifications)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:221 (test_fetched_world_accepts_new_specification_spawns)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:271 (test_pr2_semantic_annotation)` (+2 more)

### `join_shared_world`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L214-L252`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L214-L252) (39 LOC)

```python
def join_shared_world(node: Node, service_suffix: str='fetch_world', timeout_seconds: float=10.0) -> World
```

**Explanation:** Fetches a served `World` and keeps it continuously synchronized via a `WorldSynchronizer` without dropping or duplicating concurrent updates. It attaches a `WorldSynchronizer` with `defer_incoming_updates=True` first, fetches and applies the snapshot while paused, records the snapshot's stream positions (`record_applied`), drains deferred updates (`stop_deferring_incoming_updates`), and closes the synchronizer on error via `ExitStack`. Actively used across `coraplex`, `giskardpy`, and `robokudo`.

**Contract (Docstring):** Fetch the world a WorldFetcher service serves and keep it in step with the served
world through a `WorldSynchronizer`, see `WorldSynchronizer.of_world`.
No update published while the world is fetched is lost or applied twice, and taking
in the fetched world is not published.

**Parameters:**
- `node`: `Node` — The ROS2 node to use for communication.
- `service_suffix`: `str` = `'fetch_world'` — The suffix (last part behind '/') of the WorldFetcher services to look for.
- `timeout_seconds`: `float` = `10.0` — Maximum time to wait for service availability and response.

**Returns:** `World` — The joined world.

**Implementation Details:**
- Key calls: `ExitStack`, `closing_on_failure.callback`, `fetch_world_snapshot_json`, `synchronizer.pause`, `WorldModelSnapshot.apply_to_json_snapshot_to_world`, `WorldEntityWithIDKwargsTracker.from_world(world).create_kwargs`, `WorldEntityWithIDKwargsTracker.from_world`, `synchronizer.update_previous_world_state`, `synchronizer.resume`, `WorldModelSnapshot.stream_positions_from_json` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 0, dynamic: 0, tests: 5)
- Cross-package callers: `coraplex/demos/coraplex_real_tracy/demo.py:80 (<module>)`, `coraplex/demos/coraplex_tracy_montessori_demo/real_demo.py:147 (RealRunner.running_robot)`, `coraplex/src/coraplex/demonstrations.py:342 (RobotDemonstration.fetch_real_world)`, `giskardpy/src/giskardpy/middleware/ros2/giskard_client_executor.py:123 (GiskardClientExecutor.__post_init__)`, `robokudo/src/robokudo/process.py:164 (RoboKudo.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_joining.py:197 (TestJoiningAServedWorld.test_joined_world_is_the_served_world)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:212 (TestJoiningAServedWorld.test_joining_publishes_nothing)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:223 (TestJoiningAServedWorld.test_change_after_joining_reaches_the_joined_world)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:250 (TestUpdatesPublishedWhileFetching.test_update_the_snapshot_contains_is_not_applied_again)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:266 (TestUpdatesPublishedWhileFetching.test_update_published_after_the_snapshot_reaches_the_joined_world)`

## Classes

### Class `FetchWorldServer`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L28-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L28-L115) | **Bases:** `HasROS2Node` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 26 test

A ros service that allows other processes to fetch the entire world modification
list from this world.

The modification list is sent via a JSON string message.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world` | `World` | *(required)* | The world to fetch modifications from. |
| `service_name` | `str` | `'/semantic_digital_twin/fetch_world'` | The name of the service. |
| `service` | `Service \| None` | `field(default=None, init=False)` | The ROS service object. |

#### `FetchWorldServer.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L51-L57`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L51-L57) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initialize the ROS service.

**Implementation Details:**
- Mutates state: `self.service`
- Key calls: `self.node.create_service`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FetchWorldServer.service_callback`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L59-L71`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L59-L71) (13 LOC)

```python
def service_callback(self, request: Trigger.Request, response: Trigger.Response)
```

**Explanation:** Handle service requests to fetch the world modification list.

**Parameters:**
- `request`: `Trigger.Request` — The service request (empty for Trigger service).
- `response`: `Trigger.Response` — The service response containing success status and message.

**Returns:** The populated response.

**Implementation Details:**
- Key calls: `self.get_payload_as_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:56 (FetchWorldServer.__post_init__)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:89 (test_service_callback_success)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:139 (test_service_callback_with_multiple_modifications)`

#### `FetchWorldServer.get_modifications_as_json`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L73-L83`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L73-L83) (11 LOC)

```python
def get_modifications_as_json(self) -> str
```

**Explanation:** Serialize all world modification blocks to JSON.

**Returns:** `str` — JSON string containing all modification blocks.

**Implementation Details:**
- Key calls: `json.dumps`, `block.to_json`, `self.world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:70 (test_get_modifications_as_json_empty_world)`

#### `FetchWorldServer.get_payload_as_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L85-L107`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L85-L107) (23 LOC)

```python
def get_payload_as_json(self) -> str
```

**Explanation:** Serialize the served world as a `WorldModelSnapshot`, naming the stream
positions the world contains.

**Returns:** `str` — Returns `json.dumps(snapshot.to_json())`.

**Implementation Details:**
- Key calls: `json.dumps`, `snapshot.to_json`, `model_manager.publishing_in_order`, `WorldModelSnapshot`, `list`, `self.world.state.keys`, `WorldSynchronizer.all_callbacks_of_this_type_from_world`, `self.world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:68 (FetchWorldServer.service_callback)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:258 (test_get_payload_as_json)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:98 (ServerModifyingBeforeTheSnapshot.get_payload_as_json)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:112 (ServerModifyingAfterTheSnapshot.get_payload_as_json)`, `test/semantic_digital_twin_test/test_ros/test_world_joining.py:305 (TestSnapshotStreamPositions.test_served_snapshot_names_what_the_server_published)`

#### `FetchWorldServer.close`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L109-L115`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L109-L115) (7 LOC)

```python
def close(self)
```

**Explanation:** Destroys the ROS 2 `Trigger` service registered by this `FetchWorldServer` on `self.node` and resets `self.service = None` so subsequent calls are idempotent.

**Contract (Docstring):** Clean up the service.

**Implementation Details:**
- Mutates state: `self.service`
- Key calls: `self.node.destroy_service`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `giskardpy/src/giskardpy/middleware/ros2/giskard.py:382 (Giskard.close_world_model_ros_interface)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:74 (test_get_modifications_as_json_empty_world)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:107 (test_service_callback_success)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:154 (test_service_callback_with_multiple_modifications)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:356 (test_finds_the_service_of_a_process_serving_a_world)`

### Class `NoServiceFoundError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:L119-L120`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py#L119-L120) | **Bases:** `Exception` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `service_suffix` | `str` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*
