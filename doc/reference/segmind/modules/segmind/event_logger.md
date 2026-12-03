[Master Index](../../../README.md) / [Package Guide (`segmind`)](../../README.md)

# Module `segmind.event_logger`

- **Source:** [`segmind/src/segmind/event_logger.py`](../../../../../segmind/src/segmind/event_logger.py) (233 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 3 classes, 0 top-level functions, 16 total functions/methods (11 active, 1 test-only, 4 unreferenced)

## Overview

Implements thread-safe episodic event recording and dispatch via `EventLogger`, `EventCallbacks`, and `EventAnnotationThread`. `EventLogger` maintains a lock-guarded deduplicated `timeline`, pushes events into a `queue.Queue`, updates per-object `ObjectEventTracker` instances, dispatches conditional callbacks registered in `EventCallbacks` (which automatically propagates registrations down event class hierarchies), optionally queues events for `EventAnnotationThread`, and supports text printing and Plotly visualization via `EventPlotter`.

## Contents

- **Classes:** [`EventCallbacks`](#class-eventcallbacks) (1 methods), [`EventLogger`](#class-eventlogger) (13 methods), [`EventAnnotationThread`](#class-eventannotationthread) (2 methods)

## Classes

### Class `EventCallbacks`

**Source:** [`segmind/src/segmind/event_logger.py:L25-L41`](../../../../../segmind/src/segmind/event_logger.py#L25-L41) | **Bases:** `UserDict` | **Class references:** 1 prod, 0 test

A dictionary that maps event types to a list of tuples each has a condition and a callback, the callback will be called when the event occurs and the condition is met.
This modifies the setitem such that if a class or its subclass is added, the callback is also added to the subclass.

#### `EventCallbacks.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/event_logger.py:L31-L41`](../../../../../segmind/src/segmind/event_logger.py#L31-L41) (11 LOC)

```python
def __setitem__(self, key: type[DetectionEvent], value: list[tuple[ConditionFunction, CallbackFunction]])
```

**Explanation:** Overrides `UserDict.__setitem__` so registering a list of `(condition, callback)` tuples for an event class `key` appends to any existing list for `key` (rather than overwriting it) and recursively propagates the same callback entries to every direct and transitive subclass in `key.__subclasses__()`. Note that subclass lists share the same list reference when newly inserted via `super().__setitem__`, and propagation only covers subclasses already defined at registration time.

**Parameters:**
- `key`: `type[DetectionEvent]`
- `value`: `list[tuple[ConditionFunction, CallbackFunction]]`

**Implementation Details:**
- Recursive implementation.
- Delegates partially to `super()`.
- Key calls: `key.__subclasses__`, `self.__setitem__`, `super().__setitem__`, `super`, `self[key].extend`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `EventLogger`

**Source:** [`segmind/src/segmind/event_logger.py:L45-L222`](../../../../../segmind/src/segmind/event_logger.py#L45-L222) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

A class that logs events that are happening in the simulation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `annotate_events` | `bool` | `field(default=False)` | A boolean indicating whether events should be annotated. |
| `events_to_annotate` | `list[type[DetectionEvent]]` | `field(default=None)` | A list of event types that should be annotated if annotation is enabled. |
| `event_callbacks` | `EventCallbacks` | `field(default_factory=EventCallbacks)` | A dictionary that maps event types to a list of callbacks that should be called when the event occurs. |
| `timeline` | `list[DetectionEvent]` | `field(default_factory=list, init=False)` | A list of all events. |
| `event_queue` | `queue.Queue` | `field(default_factory=queue.Queue, init=False)` | A queue of events that should be processed. |
| `timeline_lock` | `RLock` | `field(default_factory=RLock, init=False)` | A lock for the timeline. |
| `event_callbacks_lock` | `RLock` | `field(default_factory=RLock, init=False)` | A lock for the event callbacks. |
| `annotation_queue` | `queue.Queue \| None` | `field(default=None, init=False)` | A queue for annotation events. |
| `annotation_thread` | `EventAnnotationThread \| None` | `field(default=None, init=False)` | A thread for annotating events. |

#### `EventLogger.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/event_logger.py:L87-L94`](../../../../../segmind/src/segmind/event_logger.py#L87-L94) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initialize the EventLogger.

**Implementation Details:**
- Mutates state: `self.annotation_queue`, `self.annotation_thread`
- Key calls: `queue.Queue`, `EventAnnotationThread`, `self.annotation_thread.start`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventLogger.reset`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/event_logger.py:L96-L100`](../../../../../segmind/src/segmind/event_logger.py#L96-L100) (5 LOC)

```python
def reset(self)
```

**Explanation:** Resets `self.timeline` to an empty list, replaces `self.event_queue` with a fresh `queue.Queue`, and attempts to iterate `ObjectTrackerFactory.get_all_trackers()` calling `.reset()` on each tracker. Currently unreferenced in both production and test code (`UNREFERENCED`), and calling it would raise `TypeError`/`AttributeError` because `ObjectTrackerFactory.get_all_trackers` is an instance method and `ObjectEventTracker` defines `clear_event_history()` rather than `reset()`.

**Implementation Details:**
- Mutates state: `self.event_queue`, `self.timeline`
- Key calls: `ObjectTrackerFactory.get_all_trackers`, `obj_tracker.reset`, `queue.Queue`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventLogger.add_callback`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/event_logger.py:L102-L117`](../../../../../segmind/src/segmind/event_logger.py#L102-L117) (16 LOC)

```python
def add_callback(self, event_type: type[DetectionEvent], callback: CallbackFunction, condition: ConditionFunction | None=None) -> None
```

**Explanation:** Add a callback for an event type.

**Parameters:**
- `event_type`: `type[DetectionEvent]` — The type of the event.
- `callback`: `CallbackFunction` — The callback to add.
- `condition`: `ConditionFunction | None` = `None`

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/segmind_test/test_event_segmentation.py:147 (test_what_happens_while_a_run_is_watched_is_detected)`, `test/segmind_test/test_event_segmentation.py:249 (test_a_body_moved_while_watched_is_seen_translating)`, `test/segmind_test/test_event_segmentation.py:406 (test_a_body_that_stopped_as_watching_ends_is_seen_at_rest)`

#### `EventLogger.log_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L119-L133`](../../../../../segmind/src/segmind/event_logger.py#L119-L133) (15 LOC)

```python
def log_event(self, event: DetectionEvent, factory: ObjectTrackerFactory)
```

**Explanation:** Log an event, ignoring it if it is already in the timeline.

**Parameters:**
- `event`: `DetectionEvent` — The event to log.
- `factory`: `ObjectTrackerFactory` — The object tracker factory.

**Implementation Details:**
- Key calls: `self.call_event_callbacks`, `self.annotate_scene_with_event`, `self.event_queue.put`, `self.update_object_trackers_with_event`, `self.timeline.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `segmind/src/segmind/detectors/base.py:174 (AbstractDetector.on_tick)`
- Test references: `test/segmind_test/test_detectors/test_pick_ups.py:45 (_logged)`

#### `EventLogger.call_event_callbacks`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L135-L145`](../../../../../segmind/src/segmind/event_logger.py#L135-L145) (11 LOC)

```python
def call_event_callbacks(self, event: DetectionEvent) -> None
```

**Explanation:** Call the callbacks that are registered for the event type.

**Parameters:**
- `event`: `DetectionEvent` — The event to call the callbacks for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `type`, `condition`, `callback`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_logger.py:133 (EventLogger.log_event)`

#### `EventLogger.annotate_scene_with_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L147-L159`](../../../../../segmind/src/segmind/event_logger.py#L147-L159) (13 LOC)

```python
def annotate_scene_with_event(self, event: DetectionEvent) -> None
```

**Explanation:** Annotate the scene with the event.

**Parameters:**
- `event`: `DetectionEvent` — The event to annotate the scene with.

**Returns:** `None`

**Implementation Details:**
- Key calls: `type`, `logger.debug`, `self.annotation_queue.put`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_logger.py:132 (EventLogger.log_event)`

#### `EventLogger.update_object_trackers_with_event`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L162-L172`](../../../../../segmind/src/segmind/event_logger.py#L162-L172) (11 LOC)

```python
@staticmethod
def update_object_trackers_with_event(event: DetectionEvent, factory: ObjectTrackerFactory) -> None
```

**Explanation:** Update the event object trackers with the event.

**Parameters:**
- `event`: `DetectionEvent` — The event to update the object trackers with.
- `factory`: `ObjectTrackerFactory` — The object tracker factory.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `event.update_object_trackers_with_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_logger.py:130 (EventLogger.log_event)`

#### `EventLogger.plot_events`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/event_logger.py:L174-L179`](../../../../../segmind/src/segmind/event_logger.py#L174-L179) (6 LOC)

```python
def plot_events(self, show: bool=True, save_path: str | None=None)
```

**Explanation:** Plot all events that have been logged in a timeline.

**Parameters:**
- `show`: `bool` = `True`
- `save_path`: `str | None` = `None`

**Implementation Details:**
- Key calls: `plotter.plot`, `self.get_events`, `EventPlotter`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventLogger.print_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L181-L186`](../../../../../segmind/src/segmind/event_logger.py#L181-L186) (6 LOC)

```python
def print_events(self)
```

**Explanation:** Print all events that have been logged.

**Implementation Details:**
- Key calls: `logger.debug`, `self.__str__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_segmentation.py:262 (Segmind.report_detected_events)`

#### `EventLogger.get_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L188-L194`](../../../../../segmind/src/segmind/event_logger.py#L188-L194) (7 LOC)

```python
def get_events(self) -> list[DetectionEvent]
```

**Explanation:** Get all events that have been logged.

**Returns:** `list[DetectionEvent]` — Returns `events`.

**Implementation Details:**
- Key calls: `self.timeline.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 18)
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:132 (AbstractInteractionDetector._find_interaction_events)`, `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:137 (AbstractInteractionDetector._find_interaction_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:287 (InsertionDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:297 (InsertionDetector.update_context_and_events)`, `segmind/src/segmind/event_logger.py:179 (EventLogger.plot_events)`, `segmind/src/segmind/event_logger.py:222 (EventLogger.__str__)`
- Test references: `test/segmind_test/test_detectors/test_detectors_reporting_both_ends.py:67 (_events_of)`, `test/segmind_test/test_detectors/test_grasps.py:152 (_events_of)`, `test/segmind_test/test_detectors/test_openings.py:76 (DrawerOnRails.events)`, `test/segmind_test/test_detectors/test_openings.py:237 (test_a_body_that_is_no_moving_part_is_never_reported)`, `test/segmind_test/test_detectors/test_robot_bodies.py:126 (_supporters_detected_for)` (+13 more)

#### `EventLogger.get_next_event`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/event_logger.py:L196-L205`](../../../../../segmind/src/segmind/event_logger.py#L196-L205) (10 LOC)

```python
def get_next_event(self)
```

**Explanation:** Get the next event from the event queue.

**Implementation Details:**
- Key calls: `self.event_queue.get`, `self.event_queue.task_done`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventLogger.join`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/event_logger.py:L207-L219`](../../../../../segmind/src/segmind/event_logger.py#L207-L219) (13 LOC)

```python
def join(self)
```

**Explanation:** Wait for all events to be processed and all annotations to be added.

**Implementation Details:**
- Key calls: `self.event_queue.join`, `self.annotation_thread.stop`, `self.annotation_thread.join`, `self.annotation_queue.get_nowait`, `logger.debug`, `self.annotation_queue.task_done`, `self.annotation_queue.join`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventLogger.__str__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L221-L222`](../../../../../segmind/src/segmind/event_logger.py#L221-L222) (2 LOC)

```python
def __str__(self)
```

**Explanation:** Formats the entire recorded event timeline into a newline-separated string by calling `str(event)` on every event returned by `self.get_events()`. Invoked by `EventLogger.print_events` (and indirectly by `Segmind.report_detected_events`) to dump the episode's segmented event log.

**Implementation Details:**
- Key calls: `'\n'.join`, `str`, `self.get_events`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_logger.py:186 (EventLogger.print_events)`

### Class `EventAnnotationThread`

**Source:** [`segmind/src/segmind/event_logger.py:L225-L233`](../../../../../segmind/src/segmind/event_logger.py#L225-L233) | **Bases:** `threading.Thread` | **Class references:** 2 prod, 0 test

#### `EventAnnotationThread.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/event_logger.py:L226-L230`](../../../../../segmind/src/segmind/event_logger.py#L226-L230) (5 LOC)

```python
def __init__(self, logger: EventLogger)
```

**Explanation:** Initializes the background scene-annotation thread by calling `threading.Thread.__init__`, saving a reference to the owning `EventLogger`, and creating a `threading.Event` `kill_event`. Note that `EventAnnotationThread` currently does not override `run()`, so starting it exits immediately unless extended.

**Parameters:**
- `logger`: `EventLogger`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.kill_event`, `self.logger`
- Key calls: `threading.Event`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventAnnotationThread.stop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/event_logger.py:L232-L233`](../../../../../segmind/src/segmind/event_logger.py#L232-L233) (2 LOC)

```python
def stop(self)
```

**Explanation:** Signals the annotation thread to terminate by setting `self.kill_event.set()`. Called by `EventLogger.join()` before joining the thread and draining any remaining entries from `annotation_queue`.

**Implementation Details:**
- Key calls: `self.kill_event.set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/event_logger.py:212 (EventLogger.join)`
