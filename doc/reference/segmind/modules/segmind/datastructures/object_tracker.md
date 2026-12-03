[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.datastructures.object_tracker`

- **Source:** [`segmind/src/segmind/datastructures/object_tracker.py`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py) (426 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 2 classes, 0 top-level functions, 28 total functions/methods (15 active, 13 test-only, 0 unreferenced)

## Overview

Implements `ObjectEventTracker` and `ObjectTrackerFactory`, providing per-`Body` chronological event histories and temporal query helpers. `ObjectTrackerFactory` maintains a per-run registry mapping each `Body` to a single `ObjectEventTracker` populated automatically by `EventLogger.log_event`. `ObjectEventTracker` keeps `_event_history` sorted by timestamp and exposes NumPy-backed temporal lookups (latest/filtered events, first event before/after a timestamp, nearest event with optional `timedelta` tolerance, and interval slices), most of which are currently exercised by `test_object_tracker` tests.

## Contents

- **Classes:** [`ObjectEventTracker`](#class-objecteventtracker) (26 methods), [`ObjectTrackerFactory`](#class-objecttrackerfactory) (2 methods)

## Classes

### Class `ObjectEventTracker`

**Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L21-L385`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L21-L385) | **Decorators:** `@dataclass` | **Class references:** 7 prod, 2 test

Tracks and manages events and movement status of an object.

The ObjectTracker class offers functionality to monitor, sort, filter, and
retrieve events associated with an object. It provides a structured way of
storing and accessing historical events while maintaining thread safety. The
class also integrates the ability to analyze the movement state of objects
through its context and body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `context` | `SegmindContext \| None` | *(required)* | Context that provides relevant configuration and state information. |
| `body` | `Body \| None` | *(required)* | The body associated with this tracker. |
| `_event_history` | `list[DetectionEvent] \| None` | *(required)* | List of events associated with the object. |

#### `ObjectEventTracker.get_all_events_of_type`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L48-L57`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L48-L57) (10 LOC)

```python
def get_all_events_of_type(self, type_: type[DetectionEvent], latest_first: bool=True)
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `type_`: `type[DetectionEvent]` — Type of event to retrieve.
- `latest_first`: `bool` = `True` — If True, returns events in chronological order (latest first). Otherwise, returns events in reverse chronological order (oldest first).

**Returns:** List of events of the specified type in chronological order.

**Implementation Details:**
- Key calls: `list`, `reversed`, `self.get_event_where`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:211 (test_get_all_events_of_type_latest_first)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:224 (test_get_all_events_of_type_oldest_first)`

#### `ObjectEventTracker.add_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L59-L69`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L59-L69) (11 LOC)

```python
def add_event(self, event: DetectionEvent)
```

**Explanation:** Adds an event to the event history.

The event is appended to the event history, and the history is
then sorted based on the timestamp of each event.

**Parameters:**
- `event`: `DetectionEvent` — The event to be added to the history.

**Implementation Details:**
- Key calls: `self._event_history.sort`, `self._event_history.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 56)
- Intra-package callers: `segmind/src/segmind/datastructures/events.py:97 (EventWithTrackedObjects.update_object_trackers_with_event)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:43 (test_add_event)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:50 (test_clear_event_history)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:62 (test_get_latest_event_of_type)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:63 (test_get_latest_event_of_type)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:74 (test_get_events_between_timestamps)` (+51 more)

#### `ObjectEventTracker.get_event_history`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L72-L80`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L72-L80) (9 LOC)

```python
def get_event_history(self) -> list[DetectionEvent]
```

**Explanation:** Retrieves the history of events for this instance.

This method returns a list of events that have been recorded.

**Returns:** `list[DetectionEvent]` — A list of events recorded in the event history.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:44 (test_add_event)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:52 (test_clear_event_history)`

#### `ObjectEventTracker.clear_event_history`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L83-L87`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L83-L87) (5 LOC)

```python
def clear_event_history(self)
```

**Explanation:** Clears the event history of the object.

**Implementation Details:**
- Key calls: `self._event_history.clear`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:51 (test_clear_event_history)`

#### `ObjectEventTracker.get_latest_event`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L89-L98`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L89-L98) (10 LOC)

```python
def get_latest_event(self) -> DetectionEvent | None
```

**Explanation:** Retrieves the most recent event from the event history.

**Returns:** `DetectionEvent | None` — The latest event from the event history, or None if the history is empty.

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:45 (test_add_event)`

#### `ObjectEventTracker.get_latest_event_of_type`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L101-L114`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L101-L114) (14 LOC)

```python
def get_latest_event_of_type(self, event_type: type[DetectionEvent]) -> DetectionEvent | None
```

**Explanation:** Retrieves the latest event of the specified type from the event history.

This method searches through the event history in reverse order to find the
most recent event that matches the given event type.

**Parameters:**
- `event_type`: `type[DetectionEvent]` — The type of the event to search for.

**Returns:** `DetectionEvent | None` — The most recent event of the specified type if found, otherwise None.

**Implementation Details:**
- Key calls: `next`, `reversed`, `isinstance`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:65 (test_get_latest_event_of_type)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:66 (test_get_latest_event_of_type)`

#### `ObjectEventTracker.get_first_event_before`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L117-L129`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L117-L129) (13 LOC)

```python
def get_first_event_before(self, timestamp: float) -> DetectionEvent | None
```

**Explanation:** Retrieves the first event that occurred before the specified timestamp.

This method checks for the first event in the event history that took place
prior to the given timestamp. If such an event is found, it is returned;
otherwise, None is returned.

**Parameters:**
- `timestamp`: `float` — The reference timestamp to compare against.

**Returns:** `DetectionEvent | None` — The first event occurring before the given timestamp, or None if no such event exists.

**Implementation Details:**
- Key calls: `self.get_index_of_first_event_before`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:131 (test_get_first_event_before_after)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:133 (test_get_first_event_before_after)`

#### `ObjectEventTracker.get_first_event_after`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L131-L142`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L131-L142) (12 LOC)

```python
def get_first_event_after(self, timestamp: float) -> DetectionEvent | None
```

**Explanation:** Gets the first event that occurs after the given timestamp.

Uses the provided timestamp to locate the first event in the event
history that occurs after the specified time.

**Parameters:**
- `timestamp`: `float` — The reference timestamp, in seconds, after which the event is searched for.

**Returns:** `DetectionEvent | None` — The first event occurring after the given timestamp, or None if no such event exists.

**Implementation Details:**
- Key calls: `self.get_index_of_first_event_after`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:132 (test_get_first_event_before_after)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:134 (test_get_first_event_before_after)`

#### `ObjectEventTracker.get_nearest_event_of_type_to_event`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L144-L155`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L144-L155) (12 LOC)

```python
def get_nearest_event_of_type_to_event(self, event: DetectionEvent, event_type: type[DetectionEvent], tolerance: timedelta | None=None) -> DetectionEvent | None
```

**Explanation:** Returns the nearest event of a specified type to a given event.

**Parameters:**
- `event`: `DetectionEvent` — The reference event.
- `event_type`: `type[DetectionEvent]` — The type of event to search for.
- `tolerance`: `timedelta | None` = `None` — Maximum allowed time difference.

**Returns:** `DetectionEvent | None` — The nearest matching event or None.

**Implementation Details:**
- Key calls: `self.get_nearest_event_of_type_to_timestamp`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:252 (test_get_nearest_event_of_type_to_event)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:253 (test_get_nearest_event_of_type_to_event)`

#### `ObjectEventTracker.get_nearest_event_of_type_to_timestamp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L157-L175`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L157-L175) (19 LOC)

```python
def get_nearest_event_of_type_to_timestamp(self, timestamp: float, event_type: type[DetectionEvent], tolerance: timedelta | None=None) -> DetectionEvent | None
```

**Explanation:** Finds the nearest event of a specified type to a timestamp.

**Parameters:**
- `timestamp`: `float` — Reference timestamp.
- `event_type`: `type[DetectionEvent]` — Event type to search for.
- `tolerance`: `timedelta | None` = `None` — Maximum allowed time difference.

**Returns:** `DetectionEvent | None` — Closest event or None.

**Implementation Details:**
- Key calls: `len`, `self._get_nearest_index`, `np.where`, `np.array`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:155 (ObjectEventTracker.get_nearest_event_of_type_to_event)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:237 (test_get_nearest_event_of_type_to_timestamp)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:238 (test_get_nearest_event_of_type_to_timestamp)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:239 (test_get_nearest_event_of_type_to_timestamp)`

#### `ObjectEventTracker.get_nearest_event_to`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L177-L189`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L177-L189) (13 LOC)

```python
def get_nearest_event_to(self, timestamp: float, tolerance: timedelta | None=None) -> DetectionEvent | None
```

**Explanation:** Finds the nearest event to a timestamp.

**Parameters:**
- `timestamp`: `float` — Target timestamp.
- `tolerance`: `timedelta | None` = `None` — Optional tolerance.

**Returns:** `DetectionEvent | None` — Nearest event or None.

**Implementation Details:**
- Key calls: `self._get_nearest_index`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (5 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:92 (test_get_nearest_event_to)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:93 (test_get_nearest_event_to)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:94 (test_get_nearest_event_to)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:141 (test_get_nearest_event_with_tolerance)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:142 (test_get_nearest_event_with_tolerance)`

#### `ObjectEventTracker._get_nearest_index`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L192-L206`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L192-L206) (15 LOC)

```python
def _get_nearest_index(self, time_stamps: list[float], timestamp: float, tolerance: timedelta | None=None) -> int | None
```

**Explanation:** Finds the nearest index to a timestamp.

**Parameters:**
- `time_stamps`: `list[float]` — Array of timestamps.
- `timestamp`: `float` — Target timestamp.
- `tolerance`: `timedelta | None` = `None` — Optional tolerance.

**Returns:** `int | None` — Index or None.

**Implementation Details:**
- Key calls: `abs`, `tolerance.total_seconds`, `np.argmin`, `np.abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:173 (ObjectEventTracker.get_nearest_event_of_type_to_timestamp)`, `segmind/src/segmind/datastructures/object_tracker.py:187 (ObjectEventTracker.get_nearest_event_to)`

#### `ObjectEventTracker.get_nearest_event_to_event_with_conditions`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L208-L219`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L208-L219) (12 LOC)

```python
def get_nearest_event_to_event_with_conditions(self, event: DetectionEvent, conditions: Callable[[DetectionEvent], bool]) -> DetectionEvent | None
```

**Explanation:** Finds nearest event to another event matching conditions.

**Parameters:**
- `event`: `DetectionEvent` — Reference event.
- `conditions`: `Callable[[DetectionEvent], bool]` — Filtering function.

**Returns:** `DetectionEvent | None` — Matching event or None.

**Implementation Details:**
- Key calls: `self.get_event_where`, `self.get_events_sorted_by_nearest_to_event`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:171 (test_get_nearest_event_to_event_with_conditions)`

#### `ObjectEventTracker.get_events_sorted_by_nearest_to_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L221-L229`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L221-L229) (9 LOC)

```python
def get_events_sorted_by_nearest_to_event(self, event: DetectionEvent) -> list[tuple[DetectionEvent, float]]
```

**Explanation:** Sorts events by proximity to an event.

**Parameters:**
- `event`: `DetectionEvent` — Reference event.

**Returns:** `list[tuple[DetectionEvent, float]]` — Sorted events.

**Implementation Details:**
- Key calls: `self.get_events_sorted_by_nearest_to_timestamp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:217 (ObjectEventTracker.get_nearest_event_to_event_with_conditions)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:354 (test_get_events_sorted_by_nearest_to_event)`

#### `ObjectEventTracker.get_events_sorted_by_nearest_to_timestamp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L231-L243`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L231-L243) (13 LOC)

```python
def get_events_sorted_by_nearest_to_timestamp(self, timestamp: float) -> list[tuple[DetectionEvent, float]]
```

**Explanation:** Sorts events by proximity to a timestamp.

**Parameters:**
- `timestamp`: `float` — Reference timestamp.

**Returns:** `list[tuple[DetectionEvent, float]]` — List of (event, time difference).

**Implementation Details:**
- Key calls: `events_with_time_diff.sort`, `zip`, `np.abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:229 (ObjectEventTracker.get_events_sorted_by_nearest_to_event)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:184 (test_get_events_sorted_by_nearest)`

#### `ObjectEventTracker.get_first_event_of_type_after_event`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L245-L254`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L245-L254) (10 LOC)

```python
def get_first_event_of_type_after_event(self, event_type: type[DetectionEvent], event: DetectionEvent) -> DetectionEvent | None
```

**Explanation:** Gets the first event of a type after an event.

**Parameters:**
- `event_type`: `type[DetectionEvent]` — Event type.
- `event`: `DetectionEvent` — Reference event.

**Returns:** `DetectionEvent | None` — Matching event or None.

**Implementation Details:**
- Key calls: `self.get_first_event_of_type_after_timestamp`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:283 (test_get_first_event_of_type_after_event)`

#### `ObjectEventTracker.get_first_event_of_type_after_timestamp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L256-L269`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L256-L269) (14 LOC)

```python
def get_first_event_of_type_after_timestamp(self, event_type: type[DetectionEvent], timestamp: float) -> DetectionEvent | None
```

**Explanation:** Gets first event of a type after a timestamp.

**Parameters:**
- `event_type`: `type[DetectionEvent]` — Event type.
- `timestamp`: `float` — Reference timestamp.

**Returns:** `DetectionEvent | None` — Matching event or None.

**Implementation Details:**
- Key calls: `isinstance`, `self.get_index_of_first_event_after`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:254 (ObjectEventTracker.get_first_event_of_type_after_event)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:268 (test_get_first_event_of_type_after_timestamp)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:269 (test_get_first_event_of_type_after_timestamp)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:270 (test_get_first_event_of_type_after_timestamp)`

#### `ObjectEventTracker.get_first_event_of_type_before_event`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L271-L280`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L271-L280) (10 LOC)

```python
def get_first_event_of_type_before_event(self, event_type: type[DetectionEvent], event: DetectionEvent) -> DetectionEvent | None
```

**Explanation:** Gets first event of a type before an event.

**Parameters:**
- `event_type`: `type[DetectionEvent]` — Event type.
- `event`: `DetectionEvent` — Reference event.

**Returns:** `DetectionEvent | None` — Matching event or None.

**Implementation Details:**
- Key calls: `self.get_first_event_of_type_before_timestamp`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:313 (test_get_first_event_of_type_before_event)`

#### `ObjectEventTracker.get_first_event_of_type_before_timestamp`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L282-L295`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L282-L295) (14 LOC)

```python
def get_first_event_of_type_before_timestamp(self, event_type: type[DetectionEvent], timestamp: float) -> DetectionEvent | None
```

**Explanation:** Gets first event of a type before a timestamp.

**Parameters:**
- `event_type`: `type[DetectionEvent]` — Event type.
- `timestamp`: `float` — Reference timestamp.

**Returns:** `DetectionEvent | None` — Matching event or None.

**Implementation Details:**
- Key calls: `reversed`, `min`, `len`, `isinstance`, `self.get_index_of_first_event_before`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:280 (ObjectEventTracker.get_first_event_of_type_before_event)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:298 (test_get_first_event_of_type_before_timestamp)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:299 (test_get_first_event_of_type_before_timestamp)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:300 (test_get_first_event_of_type_before_timestamp)`

#### `ObjectEventTracker.get_index_of_first_event_after`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L297-L309`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L297-L309) (13 LOC)

```python
def get_index_of_first_event_after(self, timestamp: float) -> int | None
```

**Explanation:** Gets index of first event after timestamp.

**Parameters:**
- `timestamp`: `float` — Reference timestamp.

**Returns:** `int | None` — Index or None.

**Implementation Details:**
- Key calls: `np.where`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:141 (ObjectEventTracker.get_first_event_after)`, `segmind/src/segmind/datastructures/object_tracker.py:265 (ObjectEventTracker.get_first_event_of_type_after_timestamp)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:325 (test_get_index_of_first_event_after)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:326 (test_get_index_of_first_event_after)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:327 (test_get_index_of_first_event_after)`

#### `ObjectEventTracker.get_index_of_first_event_before`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L311-L323`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L311-L323) (13 LOC)

```python
def get_index_of_first_event_before(self, timestamp: float) -> int | None
```

**Explanation:** Gets index of first event before timestamp.

**Parameters:**
- `timestamp`: `float` — Reference timestamp.

**Returns:** `int | None` — Index or None.

**Implementation Details:**
- Key calls: `np.where`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:128 (ObjectEventTracker.get_first_event_before)`, `segmind/src/segmind/datastructures/object_tracker.py:291 (ObjectEventTracker.get_first_event_of_type_before_timestamp)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:339 (test_get_index_of_first_event_before)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:340 (test_get_index_of_first_event_before)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:341 (test_get_index_of_first_event_before)`

#### `ObjectEventTracker.get_events_between_two_events`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L325-L335`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L325-L335) (11 LOC)

```python
def get_events_between_two_events(self, event1: DetectionEvent, event2: DetectionEvent) -> list[DetectionEvent]
```

**Explanation:** Gets events between two events.

**Parameters:**
- `event1`: `DetectionEvent` — Start event.
- `event2`: `DetectionEvent` — End event.

**Returns:** `list[DetectionEvent]` — Events between them.

**Implementation Details:**
- Key calls: `self.get_events_between_timestamps`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:158 (test_get_events_between_two_events)`

#### `ObjectEventTracker.get_events_between_timestamps`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L337-L355`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L337-L355) (19 LOC)

```python
def get_events_between_timestamps(self, timestamp1: float, timestamp2: float) -> list[DetectionEvent]
```

**Explanation:** Gets events between timestamps.

**Parameters:**
- `timestamp1`: `float` — First timestamp.
- `timestamp2`: `float` — Second timestamp.

**Returns:** `list[DetectionEvent]` — List of events.

**Implementation Details:**
- Key calls: `np.where`, `np.logical_and`, `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:334 (ObjectEventTracker.get_events_between_two_events)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:78 (test_get_events_between_timestamps)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:81 (test_get_events_between_timestamps)`

#### `ObjectEventTracker.get_event_where`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L357-L367`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L357-L367) (11 LOC)

```python
def get_event_where(self, conditions: Callable[[DetectionEvent], bool], events: list[DetectionEvent] | None=None) -> list[DetectionEvent]
```

**Explanation:** Filters events by condition.

**Parameters:**
- `conditions`: `Callable[[DetectionEvent], bool]` — Condition function.
- `events`: `list[DetectionEvent] | None` = `None` — Optional event list.

**Returns:** `list[DetectionEvent]` — Matching events.

**Implementation Details:**
- Key calls: `conditions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:54 (ObjectEventTracker.get_all_events_of_type)`, `segmind/src/segmind/datastructures/object_tracker.py:218 (ObjectEventTracker.get_nearest_event_to_event_with_conditions)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:104 (test_get_event_where)`

#### `ObjectEventTracker.time_stamps_array`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L370-L376`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L370-L376) (7 LOC)

```python
@property
def time_stamps_array(self) -> np.ndarray
```

**Explanation:** Gets the time stamps as a NumPy array.

**Returns:** `np.ndarray` — NumPy array of time stamps.

**Implementation Details:**
- Key calls: `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:168 (ObjectEventTracker.get_nearest_event_of_type_to_timestamp)`, `segmind/src/segmind/datastructures/object_tracker.py:186 (ObjectEventTracker.get_nearest_event_to)`, `segmind/src/segmind/datastructures/object_tracker.py:239 (ObjectEventTracker.get_events_sorted_by_nearest_to_timestamp)`, `segmind/src/segmind/datastructures/object_tracker.py:305 (ObjectEventTracker.get_index_of_first_event_after)`, `segmind/src/segmind/datastructures/object_tracker.py:319 (ObjectEventTracker.get_index_of_first_event_before)`, `segmind/src/segmind/datastructures/object_tracker.py:346 (ObjectEventTracker.get_events_between_timestamps)`

#### `ObjectEventTracker.time_stamps`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L379-L385`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L379-L385) (7 LOC)

```python
@property
def time_stamps(self) -> list[float]
```

**Explanation:** Gets the time stamps of the events.

**Returns:** `list[float]` — List of time stamps.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/datastructures/object_tracker.py:376 (ObjectEventTracker.time_stamps_array)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:196 (test_time_stamps)`

### Class `ObjectTrackerFactory`

**Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L389-L424`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L389-L424) | **Decorators:** `@dataclass` | **Class references:** 10 prod, 2 test

Factory class to manage creation and access of ObjectTracker instances.

This class is used to manage a collection of ObjectTracker instances associated
with Body objects. It enforces synchronization to ensure thread safety and
ensures a single ObjectTracker instance per Body object. The factory allows
retrieving all registered ObjectTracker instances or creating/retrieving a
specific tracker for a given Body.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_trackers` | `dict[Body, ObjectEventTracker]` | `field(default_factory=dict)` | The dictionary mapping Body objects to their associated ObjectTracker instances. |

#### `ObjectTrackerFactory.get_tracker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L405-L415`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L405-L415) (11 LOC)

```python
def get_tracker(self, obj: Body) -> ObjectEventTracker
```

**Explanation:** Gets the ObjectTracker instance for a given Body object.

**Parameters:**
- `obj`: `Body` — The Body object for which to retrieve the ObjectTracker.

**Returns:** `ObjectEventTracker` — The ObjectTracker instance associated with the Body.

**Implementation Details:**
- Key calls: `ObjectEventTracker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `segmind/src/segmind/datastructures/events.py:77 (EventWithTrackedObjects.object_tracker)`, `segmind/src/segmind/datastructures/events.py:85 (EventWithTrackedObjects.with_object_tracker)`, `segmind/src/segmind/datastructures/events.py:97 (EventWithTrackedObjects.update_object_trackers_with_event)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:113 (test_object_tracker_factory)`, `test/segmind_test/test_object_tracker/test_object_tracker.py:114 (test_object_tracker_factory)`

#### `ObjectTrackerFactory.get_all_trackers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/object_tracker.py:L417-L424`](../../../../../../segmind/src/segmind/datastructures/object_tracker.py#L417-L424) (8 LOC)

```python
def get_all_trackers(self) -> list[ObjectEventTracker]
```

**Explanation:** Retrieves all registered ObjectTracker instances.

**Returns:** `list[ObjectEventTracker]` — A list of all registered ObjectTracker instances.

**Implementation Details:**
- Key calls: `list`, `self._trackers.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/event_logger.py:99 (EventLogger.reset)`
- Test references: `test/segmind_test/test_object_tracker/test_object_tracker.py:119 (test_object_tracker_factory)`
