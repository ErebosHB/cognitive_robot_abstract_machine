[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.detectors.atomic_event_detectors_nodes`

- **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py) (289 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 4 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements SegMind's low-level geometric and kinematic event detector nodes: `ContactDetector`, abstract `MotionDetector`, `TranslationDetector`, and `RotationDetector`. `ContactDetector` evaluates `semantic_digital_twin`'s `InContactWith` predicate while deliberately preserving robot end-effector contacts in `SegmindContext.latest_contact_bodies` for `GraspDetector` yet suppressing them from emitted contact events when `exclude_robot=True`. `MotionDetector` maintains a per-detector sliding pose window (`window_size=4`) and delegates to `TranslationDetector` (Euclidean distance > `distance_threshold`) and `RotationDetector` (rotational distance > `rotation_threshold`) to emit start/stop motion events.

## Contents

- **Classes:** [`ContactDetector`](#class-contactdetector) (2 methods), [`MotionDetector`](#class-motiondetector) (4 methods), [`TranslationDetector`](#class-translationdetector) (1 methods), [`RotationDetector`](#class-rotationdetector) (1 methods)

## Classes

### Class `ContactDetector`

**Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L26-L81`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L26-L81) | **Bases:** `AbstractDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 30 test

Detects contacts between bodies being established and being lost.

The detector reports a `ContactEvent` when a body touches something new and a
`LossOfContactEvent` when it stops touching something it touched.

With the robot left out, what its end effectors touch is still found and kept with
every other contact, since that is what a grasp is read from, but it is not
reported: the robot's touches are read as grasps and nothing else.

#### `ContactDetector.bodies_left_out`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L38-L43`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L38-L43) (6 LOC)

```python
def bodies_left_out(self, world: World) -> set[Body]
```

**Explanation:** Every body of every robot apart from its end effectors, unless
`exclude_robot` says otherwise.

**Parameters:**
- `world`: `World`

**Returns:** `set[Body]` — Returns `super().bodies_left_out(world) - self.end_effector_bodies(world)`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().bodies_left_out`, `super`, `self.end_effector_bodies`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.bodies_left_out) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.bodies_left_out`

#### `ContactDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L45-L81`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L45-L81) (37 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Evaluates active body-to-body contacts for `tracked_objects` using `self.get_relation(tracked_objects, InContactWith)`, where `bodies_left_out` leaves robot end-effector bodies included even when `exclude_robot=True` so `GraspDetector` can read them. Updates `segmind_context.latest_contact_bodies` via `remember_new_relations` and `forget_lost_relations`, then filters out any pairs whose `other` body is in `end_effector_bodies` (when `exclude_robot=True`) before emitting `ContactEvent` and `LossOfContactEvent` objects.

**Contract (Docstring):** Detects newly formed and newly lost contacts and updates the stored contact
state.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_objects`: `list[Body]` — List of bodies to check for contacts.

**Returns:** `list[DetectionEvent]` — The contacts formed, then the contacts lost, apart from those of the robot's end effectors while the robot is left out.

**Implementation Details:**
- Key calls: `ContactEvent`, `new_contacts.items`, `LossOfContactEvent`, `lost_contacts.items`, `self.end_effector_bodies`, `set`, `self.forget_lost_relations`, `self.remember_new_relations`, `self.get_relation`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`

### Class `MotionDetector`

**Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L85-L192`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L85-L192) | **Bases:** `AbstractDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 2 test

Base class for motion-based detectors.

Provides shared functionality for monitoring poses of bodies and generating events
when movement is detected.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `window_size` | `int` | `4` | The window size indicates how many poses to consider for movement. |
| `distance_threshold` | `float` | `0.005` | Threshold for the distance between two poses to be considered movement. |
| `rotation_threshold` | `float` | `0.1` | Threshold for the rotation error between two poses to be considered rotation. |
| `_pose_history` | `dict[Body, list[Pose]]` | `field(default_factory=dict, init=False, repr=False)` | Pose window per tracked body.  Owned by this detector rather than shared through the context, so that the window always spans `window_size` ticks regardless of how many other motion detectors are registered in the statechart. |

#### `MotionDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L119-L146`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L119-L146) (28 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Appends each tracked body's current `global_pose` to this detector's private sliding window `self._pose_history[tracked_object]`. Once a body's history reaches `self.window_size` (default 4 ticks), it delegates to subclass method `_check_and_trigger_event(segmind_context, tracked_object, poses)`, collects any non-`None` event, and pops the oldest pose (`poses.pop(0)`) to slide the window forward by one tick.

**Contract (Docstring):** Updates the pose history for each tracked object and checks for motion events.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_objects`: `list[Body]` — List of bodies to update and check.

**Returns:** `list[DetectionEvent]` — A list of events triggered during this update.

**Implementation Details:**
- Key calls: `self._pose_history.setdefault`, `poses.append`, `len`, `self._check_and_trigger_event`, `events.append`, `poses.pop`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`

#### `MotionDetector._check_and_trigger_event`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L149-L164`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L149-L164) (16 LOC)

```python
@abstractmethod
def _check_and_trigger_event(self, segmind_context: SegmindContext, tracked_object: Body, poses: list[Pose]) -> DetectionEvent | None
```

**Explanation:** Subclass-specific logic to trigger a Motion or StopMotion event.

Called once per tick per tracked object, with the full pose window, so each
detector evaluates only the condition it is responsible for.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_object`: `Body` — The body to check.
- `poses`: `list[Pose]` — The pose window of `tracked_object`, oldest first.

**Returns:** `DetectionEvent | None` — A MotionEvent, StopMotionEvent or None.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.atomic_event_detectors_nodes.TranslationDetector._check_and_trigger_event`, `segmind.detectors.atomic_event_detectors_nodes.RotationDetector._check_and_trigger_event`
- Intra-package callers: `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:139 (MotionDetector.update_context_and_events)`

#### `MotionDetector._is_moving`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L166-L177`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L166-L177) (12 LOC)

```python
def _is_moving(self, poses: list[Pose]) -> bool
```

**Explanation:** Determines whether an object is moving by evaluating the distance between the
first and the last recorded position of the window.

**Parameters:**
- `poses`: `list[Pose]` — The pose window of the body, oldest first.

**Returns:** `bool` — True if the object is moving, False otherwise.

**Implementation Details:**
- Key calls: `poses[0].position.euclidean_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:220 (TranslationDetector._check_and_trigger_event)`

#### `MotionDetector._is_rotating`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L179-L192`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L179-L192) (14 LOC)

```python
def _is_rotating(self, poses: list[Pose]) -> bool
```

**Explanation:** Determines whether an object is rotating by evaluating the rotation error
between the first and the last recorded pose of the window.

**Parameters:**
- `poses`: `list[Pose]` — The pose window of the body, oldest first.

**Returns:** `bool` — True if the object is rotating, False otherwise.

**Implementation Details:**
- Key calls: `float`, `poses[0].rotation_matrix.rotational_distance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:270 (RotationDetector._check_and_trigger_event)`

### Class `TranslationDetector`

**Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L196-L239`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L196-L239) | **Bases:** `MotionDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 17 test

Detector for translations.

Reports a `TranslationEvent` when an object starts moving and a
`StopTranslationEvent` when an object that was moving stops.

#### `TranslationDetector._check_and_trigger_event`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L204-L239`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L204-L239) (36 LOC)

```python
def _check_and_trigger_event(self, segmind_context: SegmindContext, tracked_object: Body, poses: list[Pose]) -> DetectionEvent | None
```

**Explanation:** Evaluates translation state transitions over the pose window `poses` using `_is_moving(poses)` (checking whether Euclidean distance between `poses[0]` and `poses[-1]` exceeds `distance_threshold`, default `0.005` m) against the active entry in `segmind_context.latest_motion_events`. Emits `TranslationEvent` and stores it in `latest_motion_events` when a stationary body begins moving, emits `StopTranslationEvent` (preserving the original `world_T_start_pose`) and pops the entry when a moving body stops, and returns `None` while the body remains steadily moving or stationary.

**Contract (Docstring):** Reports the object starting to move or, when it was moving, coming to a stop.

No event is reported while the object stays as it was: stationary, or moving
while a motion event for it is already active.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_object`: `Body` — The object being monitored for movement.
- `poses`: `list[Pose]` — The pose window of `tracked_object`, oldest first.

**Returns:** `DetectionEvent | None` — A TranslationEvent, a StopTranslationEvent or None.

**Implementation Details:**
- Key calls: `TranslationEvent`, `self._is_moving`, `segmind_context.latest_motion_events.pop`, `StopTranslationEvent`, `segmind_context.latest_motion_events.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.atomic_event_detectors_nodes.MotionDetector._check_and_trigger_event) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.atomic_event_detectors_nodes.MotionDetector._check_and_trigger_event`

### Class `RotationDetector`

**Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L243-L289`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L243-L289) | **Bases:** `MotionDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 0 prod, 6 test

Detector for rotations.

Reports a `RotationEvent` when an object starts rotating and a
`StopRotationEvent` when an object that was rotating stops.

#### `RotationDetector._check_and_trigger_event`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:L251-L289`](../../../../../../segmind/src/segmind/detectors/atomic_event_detectors_nodes.py#L251-L289) (39 LOC)

```python
def _check_and_trigger_event(self, segmind_context: SegmindContext, tracked_object: Body, poses: list[Pose]) -> DetectionEvent | None
```

**Explanation:** Evaluates orientation transitions over the pose window `poses` using `_is_rotating(poses)` (checking whether `rotational_distance` between `poses[0]` and `poses[-1]` exceeds `rotation_threshold`, default `0.1` rad) against `segmind_context.latest_rotation_events`. Emits `RotationEvent` when rotation starts (caching it in `latest_rotation_events`), emits `StopRotationEvent` with the cached `world_T_start_pose` when rotation ceases, and returns `None` if the rotational state has not changed.

**Contract (Docstring):** Reports the object starting to rotate or, when it was rotating, coming to a
stop.

No event is reported while the object stays as it was: not rotating, or
rotating while a rotation event for it is already active.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_object`: `Body` — The object to check.
- `poses`: `list[Pose]` — The pose window of `tracked_object`, oldest first.

**Returns:** `DetectionEvent | None` — A RotationEvent, a StopRotationEvent or None.

**Implementation Details:**
- Key calls: `RotationEvent`, `self._is_rotating`, `segmind_context.latest_rotation_events.pop`, `StopRotationEvent`, `segmind_context.latest_rotation_events.get`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.atomic_event_detectors_nodes.MotionDetector._check_and_trigger_event) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.atomic_event_detectors_nodes.MotionDetector._check_and_trigger_event`
