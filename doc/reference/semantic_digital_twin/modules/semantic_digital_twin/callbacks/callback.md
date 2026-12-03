[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.callbacks.callback`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py) (181 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Callback` hierarchy (`Callback`, `StateChangeCallback`, `ModelChangeCallback`) for subscribing to `World` state and structural-model mutations. Provides pause/resume/stop lifecycle control, previous-state tracking, and world-scoped callback discovery via `all_callbacks_of_this_type_from_world`.

## Contents

- **Classes:** [`Callback`](#class-callback) (7 methods), [`StateChangeCallback`](#class-statechangecallback) (6 methods), [`ModelChangeCallback`](#class-modelchangecallback) (5 methods)

## Classes

### Class `Callback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L22-L102`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L22-L102) | **Bases:** `WorldEntityWithClassBasedID`, `SubclassJSONSerializer`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 3 test

Callback is an abstract base class (ABC) reacting to changes in the associated
`_world`. It provides a flexible mechanism for subclasses to implement custom
behaviors to be triggered whenever a change occurs.

The primary purpose of this class is to encapsulate logic that needs to be executed
as a response to certain events or changes within the `_world` object.

#### `Callback._all_callbacks_from_world`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L39-L52`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L39-L52) (14 LOC)

```python
@classmethod
@abstractmethod
def _all_callbacks_from_world(cls, world: World) -> list[Callback]
```

**Explanation:** The list a world notifies when the change this kind of callback reacts to
happens.

A world keeps one such list per kind of change. A callback puts itself on the
list of its own kind when it is created and takes itself off again when it is
stopped, so the list is also what decides whether a callback is still live.

**Parameters:**
- `world`: `World` — The world whose list is asked for.

**Returns:** `list[Callback]` — the callbacks on that list, of whatever class, in the order they were created.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.callbacks.callback.StateChangeCallback._all_callbacks_from_world`, `semantic_digital_twin.callbacks.callback.ModelChangeCallback._all_callbacks_from_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:70 (Callback.all_callbacks_of_this_type_from_world)`

#### `Callback.all_callbacks_of_this_type_from_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L55-L72`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L55-L72) (18 LOC)

```python
@classmethod
def all_callbacks_of_this_type_from_world(cls, world: World) -> list[Self]
```

**Explanation:** Classmethod that queries `cls._all_callbacks_from_world(world)` and filters for active instances matching `isinstance(callback, cls)`, preserving registration order. Used across packages so decoupled components sharing a `World` can discover existing callbacks without holding direct references.

**Contract (Docstring):** The callbacks of this class that the given world still notifies.

Two parts that share a world can find each other this way instead of one being
handed a reference to the other, which is what lets them be created in either
order and by unrelated code. A callback that has been stopped is no longer among
them, and neither is one attached to a different world.

**Parameters:**
- `world`: `World` — The world to search.

**Returns:** `list[Self]` — every callback of this class the world notifies, in the order they were created.

**Implementation Details:**
- Key calls: `cls._all_callbacks_from_world`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 4, dynamic: 0, tests: 9)
- Cross-package callers: `robokudo/src/robokudo/io/camera_interface.py:538 (ROSCameraInterface.adds_missing_camera)`, `robokudo/src/robokudo/io/storage_reader_interface.py:271 (StorageReaderInterface.set_data)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:219 (VizMarkerPublisher._tf_publisher_of_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:100 (FetchWorldServer.get_payload_as_json)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:196 (ModelReloadSynchronizer.apply_reload)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:256 (WorldSynchronizer.of_world)`
- Test references: `test/robokudo_test/test_process.py:276 (TestPerceptionWorld.test_world_of_its_own_is_not_shared)`, `test/robokudo_test/test_process.py:293 (TestJoiningSharedWorld.test_starts_from_the_shared_world)`, `test/robokudo_test/test_process.py:485 (TestJoiningSharedWorld.test_closed_robokudo_no_longer_shares_its_world)`, `test/robokudo_test/test_process.py:929 (TestPublishingItsOwnWorld.test_closed_robokudo_no_longer_publishes_its_world)`, `test/robokudo_test/test_process.py:932 (TestPublishingItsOwnWorld.test_closed_robokudo_no_longer_publishes_its_world)` (+4 more)

#### `Callback.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L74-L81`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L74-L81) (8 LOC)

```python
def stop(self)
```

**Explanation:** Stop the callback.

Should be overridden by the Subclasses. Subclasses should call super().stop()
after their own cleanup.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.stop`, `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.stop`, `semantic_digital_twin.adapters.rerun.RerunAdapter.stop`, `semantic_digital_twin.adapters.ros.tf_publisher.TfPublisherModelCallback.stop`, `semantic_digital_twin.adapters.ros.tf_publisher.TFPublisher.stop`, `semantic_digital_twin.adapters.ros.visualization.viz_marker.VizMarkerPublisher.stop`, `semantic_digital_twin.callbacks.callback.StateChangeCallback.stop`, `semantic_digital_twin.callbacks.callback.ModelChangeCallback.stop`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:141 (StateChangeCallback.stop)`, `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:181 (ModelChangeCallback.stop)`

#### `Callback.pause`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L83-L87`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L83-L87) (5 LOC)

```python
def pause(self)
```

**Explanation:** Pause the callback such that notify does not trigger anymore.

**Implementation Details:**
- Mutates state: `self._is_paused`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4640 (MujocoSynchronizer.restore_world_state)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4729 (MujocoSynchronizer._sim_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:238 (join_shared_world)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:565 (test_callback_pausing)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:624 (test_modify_world_preserves_a_deliberate_pause)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1721 (test_world_synchronizer_missed_messages_applied_in_order)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1818 (test_apply_missed_messages_interleaved_model_and_state)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1911 (test_apply_missed_messages_inside_modify_world_raises)` (+1 more)

#### `Callback.resume`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L89-L93`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L89-L93) (5 LOC)

```python
def resume(self)
```

**Explanation:** Resume the callback such that notify does trigger again.

**Implementation Details:**
- Mutates state: `self._is_paused`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.resume`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4647 (MujocoSynchronizer.restore_world_state)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4738 (MujocoSynchronizer._sim_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:582 (WorldSynchronizer.resume)`

#### `Callback.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L95-L96`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L95-L96) (2 LOC)

```python
def to_json(self, **kwargs) -> dict[str, Any]
```

**Explanation:** Serializes this instance into a JSON-compatible dictionary representation.

**Parameters:**
- `**kwargs` — Keyword arguments to hand on to the `to_json` calls for the values this object holds.

**Returns:** `dict[str, Any]` — The JSON dict

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().to_json`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.to_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer.to_json`
- Overridden by: `semantic_digital_twin.collision_checking.collision_manager.CollisionManager.to_json`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:380 (CollisionManager.to_json)`

#### `Callback._from_json`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L99-L102`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L99-L102) (4 LOC)

```python
@classmethod
def _from_json(cls, *, data: dict[str, Any], **kwargs) -> Self
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`):** .. warn::

    This will not work if any of the classes' fields have a type UUID or some container of UUID.
    Whenever this happens, the UUIDs are resolved to WorldEntityWithID objects, which leads to undefined
    behavior.

Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]`
- `**kwargs`

**Returns:** `Self` — Returns `instance`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `data.get`, `super()._from_json`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json, krrood.adapters.json_serializer.SubclassJSONSerializer._from_json) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntityWithID._from_json`, `krrood.adapters.json_serializer.SubclassJSONSerializer._from_json`
- Overridden by: `semantic_digital_twin.collision_checking.collision_manager.CollisionManager._from_json`

### Class `StateChangeCallback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L106-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L106-L147) | **Bases:** `Callback`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 18 prod, 6 test

Callback for handling state changes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `previous_world_state_data` | `np.ndarray` | `field(init=False)` | The previous world state data used to check if something changed. |

#### `StateChangeCallback.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L116-L118`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L116-L118) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that registers the callback on `self._world.state.state_change_callbacks` and snapshots the initial world state via `self.update_previous_world_state()`.

**Implementation Details:**
- Key calls: `self.update_previous_world_state`, `self._world.state.state_change_callbacks.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Overridden by: `semantic_digital_twin.adapters.rerun.RerunAdapter.__post_init__`, `semantic_digital_twin.adapters.ros.tf_publisher.TFPublisher.__post_init__`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_publisher.SpatialTypePublisher.__post_init__`, `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.__post_init__`, `semantic_digital_twin.collision_checking.collision_detector.CollisionDetectorStateUpdater.__post_init__`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:226 (RerunAdapter.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:291 (TFPublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/spatial_type_publisher.py:287 (SpatialTypePublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:188 (CollisionDetectorStateUpdater.__post_init__)`

#### `StateChangeCallback._all_callbacks_from_world`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L121-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L121-L126) (6 LOC)

```python
@classmethod
def _all_callbacks_from_world(cls, world: World) -> list[Callback]
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback._all_callbacks_from_world`):** The list a world notifies when the change this kind of callback reacts to
happens.

A world keeps one such list per kind of change. A callback puts itself on the
list of its own kind when it is created and takes itself off again when it is
stopped, so the list is also what decides whether a callback is still live.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world whose state change callbacks are asked for.

**Returns:** `list[Callback]` — everything the world notifies whenever its state changes.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.Callback._all_callbacks_from_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback._all_callbacks_from_world`

#### `StateChangeCallback.notify_state_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L128-L130`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L128-L130) (3 LOC)

```python
def notify_state_change(self, **kwargs)
```

**Explanation:** Dispatches a state-change notification to `self.on_state_change(**kwargs)` unless the callback is currently paused (`self._is_paused`). Invoked by `WorldState` whenever degree-of-freedom values are updated.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.on_state_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 99)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/rviz_demo.py:50 (RvizRunner.run)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_state.py:134 (WorldState._notify_state_change)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:461 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:496 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:506 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:559 (test_grasping)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:590 (test_pick_up_multi)` (+94 more)

#### `StateChangeCallback.on_state_change`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L133-L134`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L133-L134) (2 LOC)

```python
@abstractmethod
def on_state_change(self, **kwargs)
```

**Explanation:** Abstract hook implemented by concrete `StateChangeCallback` subclasses to react when `WorldState` values change; raises `NotImplementedError` if not overridden.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.mujoco_video_recording._FrameCaptureCallback.on_state_change`, `semantic_digital_twin.adapters.multi_sim._MultiSimStateCallback.on_state_change`, `semantic_digital_twin.adapters.rerun.RerunAdapter.on_state_change`, `semantic_digital_twin.adapters.ros.tf_publisher.TFPublisher.on_state_change`, `semantic_digital_twin.adapters.ros.visualization.spatial_type_publisher.SpatialTypePublisher.on_state_change`, `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.on_state_change`, `semantic_digital_twin.collision_checking.collision_detector.CollisionDetectorStateUpdater.on_state_change`, `semantic_digital_twin.testing.StateChangeCounter.on_state_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:130 (StateChangeCallback.notify_state_change)`

#### `StateChangeCallback.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L136-L141`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L136-L141) (6 LOC)

```python
def stop(self)
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback.stop`):** Stop the callback.

Should be overridden by the Subclasses. Subclasses should call super().stop()
after their own cleanup.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().stop`, `super`, `self._world.state.state_change_callbacks.remove`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback.stop`
- Overridden by: `semantic_digital_twin.adapters.rerun.RerunAdapter.stop`, `semantic_digital_twin.adapters.ros.tf_publisher.TFPublisher.stop`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/mujoco_video_recording.py:253 (MujocoVideoRecorder.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4184 (MultiSimSynchronizer.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:266 (RerunAdapter.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:334 (TFPublisher.stop)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_spatial_type_publisher.py:334 (test_stop_deregisters_from_state_callbacks)`

#### `StateChangeCallback.update_previous_world_state`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L143-L147`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L143-L147) (5 LOC)

```python
def update_previous_world_state(self)
```

**Explanation:** Update the previous world state to reflect the current world positions.

**Implementation Details:**
- Mutates state: `self.previous_world_state_data`
- Key calls: `np.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4645 (MujocoSynchronizer.restore_world_state)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4733 (MujocoSynchronizer._sim_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4843 (MujocoSynchronizer._on_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4839 (MujocoSynchronizer._on_state_change)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_fetcher.py:244 (join_shared_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:312 (WorldSynchronizer.on_model_change)` (+3 more)

### Class `ModelChangeCallback`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L151-L181`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L151-L181) | **Bases:** `Callback`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 19 prod, 5 test

Callback for handling model changes.

#### `ModelChangeCallback.__post_init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L156-L158`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L156-L158) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook that calls `super().__post_init__()` and registers the callback on `self._world.get_world_model_manager().model_change_callbacks` so it is notified on structural topology changes.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self._world.get_world_model_manager().model_change_callbacks.append`, `self._world.get_world_model_manager`, `super().__post_init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.WorldEntity.__post_init__`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.__post_init__`, `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.__post_init__`, `semantic_digital_twin.adapters.ros.tf_publisher.TfPublisherModelCallback.__post_init__`, `semantic_digital_twin.adapters.ros.visualization.viz_marker.VizMarkerPublisher.__post_init__`, `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.__post_init__`, `semantic_digital_twin.collision_checking.collision_detector.CollisionDetectorModelUpdater.__post_init__`, `semantic_digital_twin.collision_checking.collision_manager.CollisionManager.__post_init__`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4152 (MultiSimSynchronizer.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:131 (TfPublisherModelCallback.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:198 (VizMarkerPublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:273 (WorldSynchronizer.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_detector.py:137 (CollisionDetectorModelUpdater.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/collision_checking/collision_manager.py:161 (CollisionManager.__post_init__)`

#### `ModelChangeCallback._all_callbacks_from_world`

- **Kind:** `classmethod` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L161-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L161-L166) (6 LOC)

```python
@classmethod
def _all_callbacks_from_world(cls, world: World) -> list[Callback]
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback._all_callbacks_from_world`):** The list a world notifies when the change this kind of callback reacts to
happens.

A world keeps one such list per kind of change. A callback puts itself on the
list of its own kind when it is created and takes itself off again when it is
stopped, so the list is also what decides whether a callback is still live.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `world`: `World` — The world whose model change callbacks are asked for.

**Returns:** `list[Callback]` — everything the world notifies whenever its model changes.

**Implementation Details:**
- Key calls: `world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.callbacks.callback.Callback._all_callbacks_from_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback._all_callbacks_from_world`

#### `ModelChangeCallback.notify_model_change`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L168-L170`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L168-L170) (3 LOC)

```python
def notify_model_change(self, **kwargs)
```

**Explanation:** Dispatches a structural model-change notification to `self.on_model_change(**kwargs)` unless `self._is_paused` is set. Invoked by the world model manager when a `modify_world()` block finishes.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Key calls: `self.on_model_change`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:225 (RerunAdapter.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:301 (TFPublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:206 (VizMarkerPublisher.__post_init__)`, `semantic_digital_twin/src/semantic_digital_twin/world.py:2609 (World.update_forward_kinematics)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_visualization_marker.py:601 (test_a_split_mesh_is_split_only_once)`

#### `ModelChangeCallback.on_model_change`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L173-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L173-L174) (2 LOC)

```python
@abstractmethod
def on_model_change(self, **kwargs)
```

**Explanation:** Abstract hook implemented by concrete `ModelChangeCallback` subclasses to react when the kinematic tree, bodies, or connections of a `World` change; raises `NotImplementedError` if not overridden.

**Parameters:**
- `**kwargs`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.on_model_change`, `semantic_digital_twin.adapters.rerun.RerunModelCallback.on_model_change`, `semantic_digital_twin.adapters.ros.tf_publisher.TfPublisherModelCallback.on_model_change`, `semantic_digital_twin.adapters.ros.visualization.viz_marker.VizMarkerPublisher.on_model_change`, `semantic_digital_twin.adapters.ros.world_synchronizer.WorldSynchronizer.on_model_change`, `semantic_digital_twin.collision_checking.collision_detector.CollisionDetectorModelUpdater.on_model_change`, `semantic_digital_twin.collision_checking.collision_manager.CollisionManager.on_model_change`, `semantic_digital_twin.spatial_computations.forward_kinematics.ForwardKinematicsManager.on_model_change`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:170 (ModelChangeCallback.notify_model_change)`

#### `ModelChangeCallback.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py:L176-L181`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/callbacks/callback.py#L176-L181) (6 LOC)

```python
def stop(self)
```

**Explanation (Inherited from `semantic_digital_twin.callbacks.callback.Callback.stop`):** Stop the callback.

Should be overridden by the Subclasses. Subclasses should call super().stop()
after their own cleanup.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().stop`, `super`, `self._world.get_world_model_manager().model_change_callbacks.remove`, `self._world.get_world_model_manager`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 5)
- Overrides: `semantic_digital_twin.callbacks.callback.Callback.stop`
- Overridden by: `semantic_digital_twin.adapters.multi_sim.MultiSimSynchronizer.stop`, `semantic_digital_twin.adapters.multi_sim.MujocoSynchronizer.stop`, `semantic_digital_twin.adapters.ros.tf_publisher.TfPublisherModelCallback.stop`, `semantic_digital_twin.adapters.ros.visualization.viz_marker.VizMarkerPublisher.stop`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:4186 (MultiSimSynchronizer.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/rerun.py:267 (RerunAdapter.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/tf_publisher.py:146 (TfPublisherModelCallback.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/visualization/viz_marker.py:240 (VizMarkerPublisher.stop)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:585 (WorldSynchronizer.close)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1747 (test_stop_is_idempotent)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1748 (test_stop_is_idempotent)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1760 (test_stop_without_close_leaves_ros_resources_alive)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1781 (test_stop_deregisters_from_model_change_callbacks)`, `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1799 (test_stop_deregisters_from_state_change_callbacks)`
