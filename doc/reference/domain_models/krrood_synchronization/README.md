[Master Index](../../README.md) / [Domain Models](../README.md)

# `krrood_synchronization` — Multi-Process Model & Stream Synchronization

## 1. Overview & Role in CRAM

`krrood_synchronization` provides CRAM's generic, model-agnostic stream synchronization protocol for keeping copies of mutable domain models (such as `semantic_digital_twin.World` instances and `cramph.Statechart` execution states) consistent across separate processes.

A core architectural invariant of this package is **strict transport separation**:
- **Core package (`messages.py`, `stream_participants.py`, `exceptions.py`)** depends solely on `krrood-core` and `krrood-serialization`—with **zero ROS dependency**. This allows ROS-isolated packages like `cramph` to sequence and deduplicate statechart node-state reports without pulling in `rclpy`.
- **Optional ROS 2 transport (`krrood_synchronization.ros`)** layers `TopicSynchronizer` and `SynchronizerNotConnectedError` on top of `rclpy` and `std_msgs.msg.String` (supplied by a ROS 2 installation rather than PyPI), powering live multi-process world delta synchronization in `semantic_digital_twin` and causal execution barriers in `giskardpy`.

## 2. Architecture & Subsystems

The package is structured into three tightly scoped layers:

1. **Stream Identity, Ordering & Lazy Envelopes (`messages.py`)**:
   - `Sender(node_name, process_id)` identifies a process-scoped node.
   - `MessageOrigin(sender, model_id)` identifies one publisher's stream for a model copy, memoizing its `to_json()` representation (`@memoize`) because every message in a stream carries the same origin, and offering `publishes_same_model_copy_as(other=...)` (matching `process_id` and `model_id`) for sibling publishers sharing one local model copy.
   - `StreamPosition(origin, sequence_number=0)` defines a comparable point within one publisher's stream (sequence numbers count up from 1; 0 denotes the start before the first message).
   - `Message` (abstract base) carries `position: StreamPosition`.
   - `ReceivedMessage.from_json(content=...)` parses **only** `content["position"]` via `MessageField.POSITION` while keeping the rest of the payload as raw `JSONData`. Deferring deserialization is critical when messages refer to world entities that may only exist after earlier buffered messages have been applied.
2. **Thread-Safe Stream Participants (`stream_participants.py`, `exceptions.py`)**:
   - `PublicationProgress` (interface) exposes `published_sequence_number` and `latest_published_position` so downstream coordinators (like `giskardpy`'s `OutgoingWorldUpdates`) can query causal watermarks without depending on concrete transport classes.
   - `StreamPublisher` guards monotonic numbering (`assign_next_sequence_number`) with a re-entrant `threading.RLock` (`_publication_lock`).
   - `StreamReceiver` guards three per-publisher maps under `_reception_lock`: `_received_sequence_numbers` (detecting sequence gaps via `record_received() -> LostMessages | None`), `_applied_sequence_numbers` (updated only once actually applied via `record_applied`, queried by `contains` and `has_applied`), and `_divergences` (recording the first `DivergedFromPublisherError` per publisher so `has_applied` immediately returns `False` until cleared by `forget_divergence_from` or `forget_divergences_from_same_model`).
3. **ROS 2 Topic Synchronizer (`ros/topic_synchronizer.py`, `ros/exceptions.py`)**:
   - `TopicSynchronizer` subclasses both `StreamPublisher` and `StreamReceiver` over a single ROS 2 `std_msgs.msg.String` topic (default QoS depth `1000`).
   - `__post_init__` creates the subscriber and publisher, then calls `wait_until_connected()` which polls `publisher.get_subscription_count()` every 20 ms until at least one subscriber is matched and the count stabilizes for 200 ms (`discovery_settle_time`), raising `SynchronizerNotConnectedError` after 5 s (`connection_timeout`) to prevent silent DDS startup drops.
   - `publish(message=...)` acquires `publishing_in_order()` (`_publication_lock`), stamps the next sequence number, serializes via `json.dumps(to_json(message))`, and publishes atomically in sequence order.
   - `subscription_callback` parses `ReceivedMessage.from_json`, drops self-echoes (`received.position.origin == self.origin`), logs throttled warnings on `LostMessages`, and delegates to `_handle_reporting_divergence` -> `_handle_received_message`, catching `DataclassException` to record and log `DivergedFromPublisherError`.

```mermaid
flowchart TB
    subgraph Core["Transport-Agnostic Core (Zero ROS Dependency)"]
        ID["Sender + MessageOrigin (@memoize JSON) + StreamPosition"]
        MSG["Message (ABC) & ReceivedMessage (lazy JSON payload)"]
        PROG["PublicationProgress (Interface)"]
        PUB["StreamPublisher (RLock, assign_next_sequence_number)"]
        RCV["StreamReceiver (RLock, record_received/applied, contains, has_applied, _divergences)"]
        DIV["DivergedFromPublisherError & LostMessages"]
        ID --> MSG
        PROG --> PUB
        RCV --> DIV
    end

    subgraph ROS["krrood_synchronization.ros (rclpy + std_msgs)"]
        TS["TopicSynchronizer (StreamPublisher + StreamReceiver)"]
        ERR["SynchronizerNotConnectedError"]
        PUB --> TS
        RCV --> TS
        TS --> ERR
    end

    subgraph Adopters["Live CRAM Adopters"]
        SDT_WS["semantic_digital_twin: WorldSynchronizer & ModelReloadSynchronizer"]
        SDT_WF["semantic_digital_twin: join_shared_world (world_fetcher.py)"]
        GISK["giskardpy: IncomingWorldUpdates, OutgoingWorldUpdates, ClientWorldUpdates, CatchingUpWithGiskard"]
        CRAMPH["cramph: NodeStatesPublisher & NodeStatesReceiver (ROS-free)"]
    end

    TS --> SDT_WS
    RCV --> SDT_WF
    PROG --> GISK
    RCV --> GISK
    TS --> GISK
    PUB --> CRAMPH
    RCV --> CRAMPH
    MSG --> CRAMPH
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **33 total callables** across 5 substantive modules:
- **13** `ACTIVE_CROSS_PACKAGE` (28 exact cross-package production call hits across 6 files, plus 12 importing production files across `semantic_digital_twin`, `giskardpy`, and `cramph`)
- **14** `ACTIVE_INTRA_PACKAGE`
- **4** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **1** `TEST_ONLY` (`StreamReceiver.forget_divergence_from`)
- **1** `UNREFERENCED` (`TopicSynchronizer.contained_positions`)

### Top Cross-Package APIs

| Callable | Exact X-Pkg Hits | Test Hits | Production Call Sites |
|---|---:|---:|---|
| `TopicSynchronizer.origin` | 8 | 11 | `giskardpy` (`Giskard.create_motion_server`, `GiskardClientExecutor.client`), `semantic_digital_twin` (`ModelReloadSynchronizer`, `WorldSynchronizer`) |
| `StreamReceiver.record_applied` | 4 | 12 | `cramph` (`NodeStatesReceiver.take_over`), `semantic_digital_twin` (`join_shared_world`, `ModelReloadSynchronizer.apply_reload`) |
| `TopicSynchronizer.publish` | 3 | 9 | `semantic_digital_twin` (`WorldSynchronizer._publish_or_defer`, `ModelReloadSynchronizer.publish_reload_model`) |
| `StreamReceiver.has_applied` | 3 | 27 | `giskardpy` (`IncomingWorldUpdates.has_applied`, `CatchingUpWithGiskard.has_applied_the_changes_reported_in`) |
| `TopicSynchronizer.__post_init__` | 2 | 0 | `semantic_digital_twin` (`WorldSynchronizer.__post_init__`, `ModelReloadSynchronizer.__post_init__`) |
| `TopicSynchronizer.close` | 2 | 6 | `giskardpy` (`Giskard.close_world_model_ros_interface`), `semantic_digital_twin` (`WorldSynchronizer.close`) |
| `TopicSynchronizer._handle_reporting_divergence` | 1 | 0 | `semantic_digital_twin` (`WorldSynchronizer._apply_leading_messages`) |
| `PublicationProgress.latest_published_position` | 1 | 12 | `giskardpy` (`OutgoingWorldUpdates.published_position_of_goal`) |
| `StreamPublisher.latest_published_position` | 1 | 18 | `giskardpy` (`ClientWorldUpdates.required_position`) |
| `StreamPublisher.assign_next_sequence_number` | 1 | 1 | `cramph` (`NodeStatesPublisher.report`) |
| `StreamReceiver.contains` | 1 | 0 | `cramph` (`NodeStatesReceiver.take_over`) |
| `StreamReceiver.divergence_from` | 1 | 12 | `giskardpy` (`IncomingWorldUpdates.divergence_from`) |

### Live Production Workflows

1. **Multi-Process World Delta & Reload Synchronization (`semantic_digital_twin`)**:
   - `WorldSynchronizer` subclasses `TopicSynchronizer` together with `ModelChangeCallback` / `StateChangeCallback`. On structural world edits (`on_model_change`) or DOF state updates (`on_state_change`), it builds a `WorldUpdate` stamped with `StreamPosition(origin=self.origin)` and calls `self.publish(message=update)` (deferring until the world modification lock is released). Incoming updates can be deferred while a controller ticks and drained later via `_apply_leading_messages` -> `_handle_reporting_divergence`.
   - `ModelReloadSynchronizer` subclasses `TopicSynchronizer` on `/semantic_digital_twin/reload_model`, persisting a full world DAO and publishing a `LoadModel` primary key; receivers apply the reload, record applied positions (`record_applied`), and clear sibling divergences (`forget_divergences_from_same_model`).
   - `join_shared_world` (`world_fetcher.py`) fetches an initial world snapshot and calls `record_applied` for every position already included in the snapshot so older buffered deltas are skipped.
2. **Bidirectional Causal Consistency Barriers Around Motion Goals (`giskardpy`)**:
   - Before sending a motion goal, `ClientWorldUpdates.required_position()` reads `world_synchronizer.latest_published_position` and embeds it in the ROS 2 goal payload so the Giskard motion server waits until `IncomingWorldUpdates.has_applied(position=...)` returns `True` (or surfaces `IncomingWorldUpdates.divergence_from(publisher=...)` immediately on sync failure).
   - While executing a goal, `OutgoingWorldUpdates` tracks whether `world_synchronizer.published_sequence_number` advanced since `start_goal()` and attaches `published_position_of_goal()` to feedback/results; the client blocks in `CatchingUpWithGiskard.has_applied_the_changes_reported_in` until `world_synchronizer.has_applied(...)` catches up.
3. **ROS-Free Statechart Node-State Reporting (`cramph`)**:
   - `NodeStatesPublisher` (`reported_statechart.py`) subclasses `StreamPublisher` and stamps each `ReportedNodeStates` snapshot via `assign_next_sequence_number(message=report)`.
   - `NodeStatesReceiver` subclasses `StreamReceiver`, guarding `take_over` with a lock and checking `self.contains(position=report.position)` before calling `report.apply_to(...)` and `self.record_applied(position=report.position)`—preventing late action feedback from overwriting newer action results without any ROS imports.

### Test-Only & Unreferenced Callables

- **Test-Only (1)**: `StreamReceiver.forget_divergence_from` — clears divergence for a single publisher; production reload code uses `forget_divergences_from_same_model` instead so all publishers sharing a remote model copy are cleared together.
- **Unreferenced (1)**: `TopicSynchronizer.contained_positions` — aggregates `applied_positions` plus `latest_published_position` (if `> 0`) into a snapshot summary list; not currently called in production or tests.

## 4. Key Classes & Abstractions

| Class | Module | Responsibility |
|---|---|---|
| `Sender` | `messages.py` | Frozen `(node_name, process_id)` identifier for a publishing node. |
| `MessageOrigin` | `messages.py` | Frozen `(sender, model_id)` stream identifier with `@memoize` `to_json()` and `publishes_same_model_copy_as()`. |
| `StreamPosition` | `messages.py` | Frozen `(origin, sequence_number)` watermark; `0` means before first publication. |
| `Message` / `ReceivedMessage` | `messages.py` | Abstract stream message base (`position`) and lazy-deserialized incoming JSON envelope (`content`, `position`). |
| `PublicationProgress` | `stream_participants.py` | Minimal read-only interface (`published_sequence_number`, `latest_published_position`) for causal barrier producers. |
| `StreamPublisher` | `stream_participants.py` | Thread-safe monotonic sequence assigner (`_publication_lock`, `assign_next_sequence_number`). |
| `StreamReceiver` / `LostMessages` | `stream_participants.py` | Thread-safe per-publisher tracker for received gaps (`record_received` -> `LostMessages`), applied watermarks (`record_applied`, `contains`, `has_applied`), and failures (`record_divergence`, `divergence_from`, `forget_divergences_from_same_model`). |
| `DivergedFromPublisherError` | `exceptions.py` | `DataclassException` carrying the failing `StreamPosition` and warning about partial application. |
| `TopicSynchronizer` | `ros/topic_synchronizer.py` | Abstract ROS 2 JSON-over-`String` synchronizer combining `StreamPublisher` + `StreamReceiver` with DDS discovery settling, self-echo filtering, and throttled error/loss logging. |
| `SynchronizerNotConnectedError` | `ros/exceptions.py` | Raised by `wait_until_connected` when DDS fails to match even the synchronizer's own subscriber before `connection_timeout`. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **8 Python files** and **33 functions/methods** (31 active, 1 test-only, 1 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood_synchronization` *(exports/metadata only)* | [`__init__.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/__init__.py) | 0 | 0 | 0 | 0 | 0 | Keeping copies of a model in different processes in step: the streams of messages they |
| `krrood_synchronization._version` *(exports/metadata only)* | [`_version.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood_synchronization.exceptions`](modules/krrood_synchronization/exceptions.md) | [`exceptions.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/exceptions.py) | 1 | 2 | 2 | 0 | 0 | Defines `DivergedFromPublisherError` (`DataclassException`), raised and recorded when an incoming synchronization stream messag... |
| [`krrood_synchronization.messages`](modules/krrood_synchronization/messages.md) | [`messages.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/messages.py) | 6 | 4 | 4 | 0 | 0 | Defines the transport-agnostic identity, ordering, and message envelope types for multi-process model synchronization: frozen `... |
| `krrood_synchronization.ros` *(exports/metadata only)* | [`__init__.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/__init__.py) | 0 | 0 | 0 | 0 | 0 | Streams of messages carried over a ROS 2 topic. |
| [`krrood_synchronization.ros.exceptions`](modules/krrood_synchronization/ros/exceptions.md) | [`exceptions.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/exceptions.py) | 1 | 2 | 2 | 0 | 0 | Defines `SynchronizerNotConnectedError` (`DataclassException`) for the optional ROS 2 synchronization transport layer. Raised b... |
| [`krrood_synchronization.ros.topic_synchronizer`](modules/krrood_synchronization/ros/topic_synchronizer.md) | [`topic_synchronizer.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/ros/topic_synchronizer.py) | 1 | 12 | 11 | 0 | 1 | Implements the abstract `TopicSynchronizer` combining `StreamPublisher` and `StreamReceiver` over a single ROS 2 `std_msgs.msg.... |
| [`krrood_synchronization.stream_participants`](modules/krrood_synchronization/stream_participants.md) | [`stream_participants.py`](../../../../domain_models/krrood_synchronization/src/krrood_synchronization/stream_participants.py) | 4 | 13 | 12 | 1 | 0 | Implements thread-safe publication sequencing and per-publisher reception tracking independent of ROS: `PublicationProgress` in... |
<!-- END_MODULE_INDEX -->
