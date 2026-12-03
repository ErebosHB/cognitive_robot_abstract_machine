[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.datastructures.events`

- **Source:** [`segmind/src/segmind/datastructures/events.py`](../../../../../../segmind/src/segmind/datastructures/events.py) (359 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 22 classes, 0 top-level functions, 14 total functions/methods (11 active, 0 test-only, 3 unreferenced)

## Overview

Defines SegMind's complete 22-class taxonomy of episode events rooted at `DetectionEvent` and `EventWithTrackedObjects`, all referencing `semantic_digital_twin` `Body` instances and `krrood_spatial_math` `Pose` values. Covers atomic contact events (`AbstractContactEvent`, `ContactEvent`, `LossOfContactEvent` with snapshotted `VolumetricBoundingBox` and world poses), atomic motion events (`MotionEvent`, `TranslationEvent`, `RotationEvent`, `StopTranslationEvent`, `StopRotationEvent`), spatial relation events (`SupportEvent`, `LossOfSupportEvent`, `ContainmentEvent`, `LossOfContainmentEvent`, `InsertionEvent`), agent manipulation events (`GraspEvent`, `LossOfGraspEvent`), articulated mechanism events (`OpeningEvent`, `OpenedEvent`, `ClosedEvent` carrying `opening_ratio`), and coarse interaction events (`PickUpEvent`, `PlacingEvent`).

> **Module docstring:** The events SegMind detects in an episode.

## Contents

- **Classes:** [`DetectionEvent`](#class-detectionevent) (4 methods), [`EventWithTrackedObjects`](#class-eventwithtrackedobjects) (7 methods), [`SupportEvent`](#class-supportevent) (0 methods), [`LossOfSupportEvent`](#class-lossofsupportevent) (0 methods), [`MotionEvent`](#class-motionevent) (0 methods), [`TranslationEvent`](#class-translationevent) (0 methods), [`RotationEvent`](#class-rotationevent) (0 methods), [`StopTranslationEvent`](#class-stoptranslationevent) (0 methods), [`StopRotationEvent`](#class-stoprotationevent) (0 methods), [`AbstractContactEvent`](#class-abstractcontactevent) (1 methods), [`ContactEvent`](#class-contactevent) (0 methods), [`LossOfContactEvent`](#class-lossofcontactevent) (0 methods), [`GraspEvent`](#class-graspevent) (0 methods), [`LossOfGraspEvent`](#class-lossofgraspevent) (0 methods), [`PickUpEvent`](#class-pickupevent) (0 methods), [`PlacingEvent`](#class-placingevent) (0 methods), [`InsertionEvent`](#class-insertionevent) (2 methods), [`ContainmentEvent`](#class-containmentevent) (0 methods), [`LossOfContainmentEvent`](#class-lossofcontainmentevent) (0 methods), [`OpeningEvent`](#class-openingevent) (0 methods), [`OpenedEvent`](#class-openedevent) (0 methods), [`ClosedEvent`](#class-closedevent) (0 methods)

## Classes

### Class `DetectionEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L24-L43`](../../../../../../segmind/src/segmind/datastructures/events.py#L24-L43) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 15 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `timestamp` | `datetime` | `field(default_factory=datetime.now)` | The time at which the event occurred, defaults to current time. |

#### `DetectionEvent.__eq__`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/datastructures/events.py:L31-L32`](../../../../../../segmind/src/segmind/datastructures/events.py#L31-L32) (2 LOC)

```python
@abstractmethod
def __eq__(self, other)
```

**Explanation:** Abstract equality contract on the base `DetectionEvent` dataclass requiring every concrete event subclass to define value equality. Used by `EventLogger.log_event` (`if event in self.timeline:`) to deduplicate identical events and by `EventWithTrackedObjects` to compare event class, tracked objects, and timestamps.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `segmind.datastructures.events.EventWithTrackedObjects.__eq__`

#### `DetectionEvent.__hash__`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/datastructures/events.py:L35-L36`](../../../../../../segmind/src/segmind/datastructures/events.py#L35-L36) (2 LOC)

```python
@abstractmethod
def __hash__(self)
```

**Explanation:** Abstract hashing contract on `DetectionEvent` ensuring all concrete events can be stored in sets and dictionary keys (such as `SegmindContext.spent_interaction_events` and `placing_pairs` interaction keys). Implemented concretely by `EventWithTrackedObjects.__hash__`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `segmind.datastructures.events.EventWithTrackedObjects.__hash__`

#### `DetectionEvent.__str__`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/events.py:L39-L40`](../../../../../../segmind/src/segmind/datastructures/events.py#L39-L40) (2 LOC)

```python
@abstractmethod
def __str__(self)
```

**Explanation:** Abstract string-formatting contract on `DetectionEvent` providing human-readable event descriptions for logging, console reporting (`EventLogger.__str__` and `Segmind.report_detected_events`), and debugging. Overridden by `EventWithTrackedObjects.__str__` and specialized by `InsertionEvent.__str__`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.datastructures.events.EventWithTrackedObjects.__str__`, `segmind.datastructures.events.InsertionEvent.__str__`
- Intra-package callers: `segmind/src/segmind/datastructures/events.py:43 (DetectionEvent.__repr__)`

#### `DetectionEvent.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/datastructures/events.py:L42-L43`](../../../../../../segmind/src/segmind/datastructures/events.py#L42-L43) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Delegates `repr(event)` directly to `self.__str__()` so events render concisely in tracebacks, debugger views, and pytest assertion diffs rather than dumping bulky `Body` and mesh dataclass fields.

**Implementation Details:**
- Key calls: `self.__str__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `EventWithTrackedObjects`

**Source:** [`segmind/src/segmind/datastructures/events.py:L47-L111`](../../../../../../segmind/src/segmind/datastructures/events.py#L47-L111) | **Bases:** `DetectionEvent`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 29 prod, 0 test

An abstract event involving one or more tracked objects.

Provides the primary `tracked_object` and an optional `with_object`,
along with ORM frozen copies and per-object tracker access.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tracked_object` | `Body` | *(required)* | The primary object involved in this event. |
| `with_object` | `Body \| None` | `None` | The secondary object involved in this event, if any. |

#### `EventWithTrackedObjects.tracked_objects`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/events.py:L62-L70`](../../../../../../segmind/src/segmind/datastructures/events.py#L62-L70) (9 LOC)

```python
@property
def tracked_objects(self) -> list[Body]
```

**Explanation:** Read-only property returning `[self.tracked_object] if self.with_object is None else [self.tracked_object, self.with_object]`.

**Returns:** `list[Body]` — the primary object, plus the secondary object when present.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 0)
- Intra-package callers: `segmind/src/segmind/datastructures/events.py:96 (EventWithTrackedObjects.update_object_trackers_with_event)`, `segmind/src/segmind/datastructures/events.py:100 (EventWithTrackedObjects.__str__)`, `segmind/src/segmind/datastructures/events.py:106 (EventWithTrackedObjects.__eq__)`, `segmind/src/segmind/datastructures/events.py:111 (EventWithTrackedObjects.__hash__)`

#### `EventWithTrackedObjects.object_tracker`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/datastructures/events.py:L73-L77`](../../../../../../segmind/src/segmind/datastructures/events.py#L73-L77) (5 LOC)

```python
@cached_property
def object_tracker(self) -> ObjectEventTracker
```

**Explanation:** Cached property returning `ObjectTrackerFactory.get_tracker(self.tracked_object)`.

**Returns:** `ObjectEventTracker` — the event tracker for `tracked_object`.

**Implementation Details:**
- Key calls: `ObjectTrackerFactory.get_tracker`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventWithTrackedObjects.with_object_tracker`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/datastructures/events.py:L80-L88`](../../../../../../segmind/src/segmind/datastructures/events.py#L80-L88) (9 LOC)

```python
@cached_property
def with_object_tracker(self) -> ObjectEventTracker | None
```

**Explanation:** Cached property returning `ObjectTrackerFactory.get_tracker(self.with_object) if self.with_object is not None else None`.

**Returns:** `ObjectEventTracker | None` — the event tracker for `with_object`, or `None` if absent.

**Implementation Details:**
- Key calls: `ObjectTrackerFactory.get_tracker`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `EventWithTrackedObjects.update_object_trackers_with_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/datastructures/events.py:L90-L97`](../../../../../../segmind/src/segmind/datastructures/events.py#L90-L97) (8 LOC)

```python
def update_object_trackers_with_event(self, factory: ObjectTrackerFactory) -> None
```

**Explanation:** Register this event with the tracker of every involved object.

**Parameters:**
- `factory`: `ObjectTrackerFactory` — factory used to look up per-object trackers.

**Returns:** `None`

**Implementation Details:**
- Key calls: `factory.get_tracker(obj).add_event`, `factory.get_tracker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `segmind/src/segmind/event_logger.py:172 (EventLogger.update_object_trackers_with_event)`

#### `EventWithTrackedObjects.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/datastructures/events.py:L99-L101`](../../../../../../segmind/src/segmind/datastructures/events.py#L99-L101) (3 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Formats the event as `<ClassName>: <obj1_name> [ - <obj2_name>] - <timestamp>` by joining the names of all bodies returned by `self.tracked_objects` with `" - "`. Inherited by nearly all concrete SegMind event classes except `InsertionEvent`, which overrides it to display `inserted_into_objects`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `' - '.join`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.datastructures.events.DetectionEvent.__str__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.datastructures.events.DetectionEvent.__str__`
- Overridden by: `segmind.datastructures.events.InsertionEvent.__str__`

#### `EventWithTrackedObjects.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/datastructures/events.py:L103-L108`](../../../../../../segmind/src/segmind/datastructures/events.py#L103-L108) (6 LOC)

```python
def __eq__(self, other) -> bool
```

**Explanation:** Compares two events for exact semantic equality by verifying they share the exact same concrete class (`other.__class__ == self.__class__`), equal `tracked_objects` lists (`[tracked_object]` or `[tracked_object, with_object]`), and identical `timestamp`. Used during `EventLogger.log_event` deduplication and set membership checks in coarse detectors.

**Parameters:**
- `other`

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.datastructures.events.DetectionEvent.__eq__`

#### `EventWithTrackedObjects.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/datastructures/events.py:L110-L111`](../../../../../../segmind/src/segmind/datastructures/events.py#L110-L111) (2 LOC)

```python
def __hash__(self) -> int
```

**Explanation:** Computes a hash from the tuple `(self.__class__, tuple(self.tracked_objects), self.timestamp)`, matching the fields compared in `__eq__`. Allows event instances (such as `GraspEvent`, `TranslationEvent`, `SupportEvent`, and `LossOfSupportEvent`) to serve directly as keys in `SegmindContext.spent_interaction_events` and `PickUpDetector.interaction_key`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `hash`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.datastructures.events.DetectionEvent.__hash__`

### Class `SupportEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L115-L118`](../../../../../../segmind/src/segmind/datastructures/events.py#L115-L118) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 4 prod, 22 test

The SupportEvent class is used to represent an event that involves an object that is supported by another object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LossOfSupportEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L122-L126`](../../../../../../segmind/src/segmind/datastructures/events.py#L122-L126) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 4 prod, 22 test

The LossOfSupportEvent class is used to represent an event that involves an object that was supported by another
object and then lost support.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MotionEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L130-L144`](../../../../../../segmind/src/segmind/datastructures/events.py#L130-L144) | **Bases:** `EventWithTrackedObjects`, `ABC` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 6 prod, 0 test

Used to represent an event that involves an object that was stationary and then moved or
vice versa.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `world_T_start_pose` | `Pose` | `field(kw_only=True)` | The pose of the object at the start of the event, in the world frame. |
| `world_T_current_pose` | `Pose` | `field(kw_only=True)` | The pose of the object at the end of the event, in the world frame. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `TranslationEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L148-L153`](../../../../../../segmind/src/segmind/datastructures/events.py#L148-L153) | **Bases:** `MotionEvent` | **Decorators:** `@dataclass(init=False, unsafe_hash=True)` | **Class references:** 4 prod, 20 test

Represents an event where an object moves from one location to another.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RotationEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L157-L162`](../../../../../../segmind/src/segmind/datastructures/events.py#L157-L162) | **Bases:** `MotionEvent` | **Decorators:** `@dataclass(init=False, unsafe_hash=True)` | **Class references:** 4 prod, 9 test

Represents an event where an object rotates around a center point.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StopTranslationEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L166-L171`](../../../../../../segmind/src/segmind/datastructures/events.py#L166-L171) | **Bases:** `MotionEvent` | **Decorators:** `@dataclass(init=False, unsafe_hash=True)` | **Class references:** 4 prod, 9 test

Represents an event where an object stops moving.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StopRotationEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L175-L180`](../../../../../../segmind/src/segmind/datastructures/events.py#L175-L180) | **Bases:** `MotionEvent` | **Decorators:** `@dataclass(init=False, unsafe_hash=True)` | **Class references:** 2 prod, 6 test

Represents an event where an object stops rotating.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AbstractContactEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L184-L233`](../../../../../../segmind/src/segmind/datastructures/events.py#L184-L233) | **Bases:** `EventWithTrackedObjects`, `ABC` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 2 prod, 0 test

Represents an event where two objects are in contact with each other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `contact_bodies` | `list[Body]` | `field(init=False, default_factory=list)` | The bodies that are in contact with each other. |
| `latest_contact_bodies` | `list[Body]` | `field(init=False, default_factory=list)` | The bodies that were in contact with each other in the previous time step. |
| `bounding_box` | `VolumetricBoundingBox` | `field(init=False)` | Bounding box of the object. |
| `world_T_tracked_object` | `Pose` | `field(init=False)` | Pose of the object, in the world frame. |
| `with_object_bounding_box` | `VolumetricBoundingBox \| None` | `field(init=False, default=None)` | Bounding box of the second object in contact. |
| `world_T_with_object` | `Pose \| None` | `field(init=False, default=None)` | Pose of the second object in contact, in the world frame. |

#### `AbstractContactEvent.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`segmind/src/segmind/datastructures/events.py:L221-L233`](../../../../../../segmind/src/segmind/datastructures/events.py#L221-L233) (13 LOC)

```python
def __post_init__(self)
```

**Explanation:** Snapshots the geometric and spatial state of the contacting bodies at the instant a `ContactEvent` or `LossOfContactEvent` is constructed. Computes `self.bounding_box` via `VolumetricBoundingBox.from_mesh(self.tracked_object.collision.combined_mesh, origin=self.tracked_object.global_pose.homogeneous_matrix)` and records `world_T_tracked_object`; when `self.with_object` is present, it likewise computes `with_object_bounding_box` and `world_T_with_object`.

**Implementation Details:**
- Mutates state: `self.bounding_box`, `self.with_object_bounding_box`, `self.world_T_tracked_object`, `self.world_T_with_object`
- Key calls: `VolumetricBoundingBox.from_mesh`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ContactEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L237-L242`](../../../../../../segmind/src/segmind/datastructures/events.py#L237-L242) | **Bases:** `AbstractContactEvent` | **Decorators:** `@dataclass(init=False, unsafe_hash=True)` | **Class references:** 5 prod, 43 test

Represents an event where two objects are in contact with each other.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LossOfContactEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L246-L251`](../../../../../../segmind/src/segmind/datastructures/events.py#L246-L251) | **Bases:** `AbstractContactEvent` | **Decorators:** `@dataclass(init=False, unsafe_hash=True)` | **Class references:** 2 prod, 10 test

Represents an event where two objects are no longer in contact with each other.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L255-L261`](../../../../../../segmind/src/segmind/datastructures/events.py#L255-L261) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 4 prod, 6 test

An agent has taken hold of an object.

> **Note:** `with_object` is the tool frame the object is held by, while what
    touches the object is the hand around that frame.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LossOfGraspEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L265-L268`](../../../../../../segmind/src/segmind/datastructures/events.py#L265-L268) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 4 prod, 2 test

An agent that had hold of an object has let go of it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PickUpEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L272-L277`](../../../../../../segmind/src/segmind/datastructures/events.py#L272-L277) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 3 prod, 23 test

Represents an event where an object is picked up by another object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PlacingEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L281-L286`](../../../../../../segmind/src/segmind/datastructures/events.py#L281-L286) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 3 prod, 10 test

Represents an event where an object is placed on another object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InsertionEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L290-L308`](../../../../../../segmind/src/segmind/datastructures/events.py#L290-L308) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 3 prod, 3 test

Represents an event where an object is inserted into another object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inserted_into_objects` | `list[Body]` | `field(default_factory=list)` | List of objects into which the object was inserted. |

#### `InsertionEvent.through_hole`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`segmind/src/segmind/datastructures/events.py:L301-L302`](../../../../../../segmind/src/segmind/datastructures/events.py#L301-L302) (2 LOC)

```python
@property
def through_hole(self) -> Aperture
```

**Explanation:** Read-only property returning the first `Aperture` semantic annotation attached to `self.with_object` via `get_semantic_annotations_by_type(type_=Aperture)[0]`. Raises `IndexError` if `with_object` lacks an `Aperture` annotation (note `EpisodeSegmentation.detect_holes` populates holes by matching `"hole"` in body names). Currently unreferenced in production and test code (`UNREFERENCED`).

**Returns:** `Aperture`

**Implementation Details:**
- Key calls: `self.with_object.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InsertionEvent.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/datastructures/events.py:L304-L308`](../../../../../../segmind/src/segmind/datastructures/events.py#L304-L308) (5 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Overrides `EventWithTrackedObjects.__str__` to include all target bodies in `self.inserted_into_objects` rather than `self.with_object`, formatting the string as `InsertionEvent: <tracked_object.name> - <obj1> - ... - <timestamp>`. Used when `EventLogger` prints or formats detected insertion events.

**Returns:** `str`

**Implementation Details:**
- Key calls: `' - '.join`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.datastructures.events.DetectionEvent.__str__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.datastructures.events.EventWithTrackedObjects.__str__`, `segmind.datastructures.events.DetectionEvent.__str__`

### Class `ContainmentEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L312-L317`](../../../../../../segmind/src/segmind/datastructures/events.py#L312-L317) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 4 prod, 12 test

Represents an event where an object is contained in another object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LossOfContainmentEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L321-L326`](../../../../../../segmind/src/segmind/datastructures/events.py#L321-L326) | **Bases:** `EventWithTrackedObjects` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 2 prod, 8 test

Represents an event where an object is no longer contained in another object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OpeningEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L330-L341`](../../../../../../segmind/src/segmind/datastructures/events.py#L330-L341) | **Bases:** `EventWithTrackedObjects`, `ABC` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 5 prod, 0 test

Represents an event where a moving part, such as a drawer or a door, came to stand
open or closed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `opening_ratio` | `float` | `field(kw_only=True)` | How far the part stood open when the event was detected, as `semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.opening_ratio` reads it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OpenedEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L345-L350`](../../../../../../segmind/src/segmind/datastructures/events.py#L345-L350) | **Bases:** `OpeningEvent` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 2 prod, 3 test

Represents an event where a moving part came to stand open.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ClosedEvent`

**Source:** [`segmind/src/segmind/datastructures/events.py:L354-L359`](../../../../../../segmind/src/segmind/datastructures/events.py#L354-L359) | **Bases:** `OpeningEvent` | **Decorators:** `@dataclass(unsafe_hash=True)` | **Class references:** 2 prod, 2 test

Represents an event where a moving part came to stand closed.

*No methods defined directly on this class (pure data/enum/marker class).*
