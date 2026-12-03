[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.detectors.spatial_relation_detector_nodes`

- **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py) (330 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Implements spatial-relation detector nodes: `SupportDetector` (emitting `SupportEvent` / `LossOfSupportEvent` via `SupportedBy`, ignoring newly brushed surfaces while an object is grasped), `ContainmentDetector` (requiring `SupportDetector`, computing `InsideOf.compute_containment_ratio() > containment_threshold` lazily when bodies come to rest on a new support and re-verifying active containers thereafter), and `InsertionDetector` (an `EventCombiningDetector` requiring `ContactDetector` and `ContainmentDetector` that correlates hole contacts with subsequent containment events within `shift_threshold` to emit `InsertionEvent`).

## Contents

- **Classes:** [`SupportDetector`](#class-supportdetector) (1 methods), [`ContainmentDetector`](#class-containmentdetector) (6 methods), [`InsertionDetector`](#class-insertiondetector) (2 methods)

## Classes

### Class `SupportDetector`

**Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L30-L80`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L30-L80) | **Bases:** `AbstractDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 6 prod, 33 test

Detects supports being established and being lost.

A support is one body resting on another. The detector reports a
`SupportEvent` when a body starts resting on something and a
`LossOfSupportEvent` when it stops resting on something it rested on.

#### `SupportDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L39-L80`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L39-L80) (42 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, objects_to_check: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Evaluates `SupportedBy` via `get_relation` against `bodies_outside_end_effectors(world)` so end effectors are never treated as supporting surfaces. To prevent a carried object brushing a table from registering a spurious support, it filters `supports_now` into `not_held` (excluding bodies present in `segmind_context.latest_grasps`) before calling `remember_new_relations`, while passing unfiltered `supports_now` to `forget_lost_relations` so grasping a body still resting on a table does not falsely emit `LossOfSupportEvent` until it actually lifts off. Returns `SupportEvent` instances followed by `LossOfSupportEvent` instances.

**Contract (Docstring):** Detects newly established and newly lost support relationships.

A held object is carried rather than resting, so what it brushes on the way does
not become something it rests on. What already holds it up is left alone, so
taking hold of something that still stands on a surface does not take that
surface away from it.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `objects_to_check`: `list[Body]` — Bodies that should be evaluated for supports.

**Returns:** `list[DetectionEvent]` — The supports established, then the supports lost.

**Implementation Details:**
- Key calls: `SupportEvent`, `new_supports.items`, `LossOfSupportEvent`, `lost_supports.items`, `self.forget_lost_relations`, `self.remember_new_relations`, `supports_now.items`, `segmind_context.latest_grasps.get`, `self.get_relation`, `self.bodies_outside_end_effectors`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`

### Class `ContainmentDetector`

**Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L84-L241`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L84-L241) | **Bases:** `AbstractDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 17 test

Detects containments between bodies being established and being lost.

The detector reports a `ContainmentEvent` when a body ends up inside
something and a `LossOfContainmentEvent` when it leaves something it was
inside. Containment is only looked for once a body comes to rest on something new,
as read from a `SupportDetector`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `containment_threshold` | `float` | `0.9` | The threshold for the containment ratio between two bodies to be considered containment. |
| `_supports_seen` | `IndexedBodyPairs` | `field(default_factory=dict, init=False, repr=False)` | What each tracked body rested on at the previous tick. |

#### `ContainmentDetector.get_required_detector_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L108-L109`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L108-L109) (2 LOC)

```python
@classmethod
def get_required_detector_types(cls) -> tuple[type[AbstractDetector], ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[type[AbstractDetector], ...]` — The kinds of detector whose events this one is read from. A run using this detector uses them too.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.get_required_detector_types`
- Polymorphic/dynamic production references: `segmind/src/segmind/detector_selection.py:83 (DetectorSelection._choose)`

#### `ContainmentDetector.bodies_come_to_rest`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L111-L127`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L111-L127) (17 LOC)

```python
def bodies_come_to_rest(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[Body]
```

**Explanation:** The tracked objects resting on something they did not rest on when their
supports were last remembered (see `remember_supports`).

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext holding what each body rests on.
- `tracked_objects`: `list[Body]` — Bodies that should be checked.

**Returns:** `list[Body]` — Returns `[tracked_object for tracked_object in tracked_objects if segmind_context.latest_support.get(tracked_object, set()) - self._supports_seen.get(tracked_object, set())]`.

**Implementation Details:**
- Key calls: `segmind_context.latest_support.get`, `set`, `self._supports_seen.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:214 (ContainmentDetector.update_context_and_events)`
- Test references: `test/segmind_test/test_detectors/test_segmind_detectors.py:263 (test_asking_which_bodies_came_to_rest_twice_gives_the_same_answer)`, `test/segmind_test/test_detectors/test_segmind_detectors.py:264 (test_asking_which_bodies_came_to_rest_twice_gives_the_same_answer)`

#### `ContainmentDetector.remember_supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L129-L143`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L129-L143) (15 LOC)

```python
def remember_supports(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> None
```

**Explanation:** Remember what each tracked object rests on now, for `bodies_come_to_rest`
to compare against at the next tick.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext holding what each body rests on.
- `tracked_objects`: `list[Body]` — Bodies whose supports are remembered.

**Returns:** `None`

**Implementation Details:**
- Key calls: `set`, `segmind_context.latest_support.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:215 (ContainmentDetector.update_context_and_events)`

#### `ContainmentDetector.containers_still_holding`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L145-L160`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L145-L160) (16 LOC)

```python
def containers_still_holding(self, tracked_object: Body, containers: set[Body]) -> set[Body]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `tracked_object`: `Body` — The body found inside `containers`.
- `containers`: `set[Body]` — What `tracked_object` was found inside.

**Returns:** `set[Body]` — Those of `containers` it is still inside.

**Implementation Details:**
- Key calls: `InsideOf(body=tracked_object, other=container).compute_containment_ratio`, `InsideOf`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:223 (ContainmentDetector.update_context_and_events)`

#### `ContainmentDetector.get_containment_pairs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L162-L197`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L162-L197) (36 LOC)

```python
def get_containment_pairs(self, tracked_objects: list[Body]) -> dict[Body, set[Body]]
```

**Explanation:** Computes which non-end-effector, non-excluded candidate bodies currently contain each body in `tracked_objects` by testing `InsideOf(body=tracked_object, other=body).compute_containment_ratio() > self.containment_threshold` (default `0.9`). Short-circuits with an empty dict when `tracked_objects` is empty, avoiding unnecessary bounding-box/mesh containment evaluations. Called by `ContainmentDetector.update_context_and_events` only for bodies that newly came to rest on a support.

**Contract (Docstring):** Computes containment relationships.

A tracked object is never checked against the bodies `bodies_left_out`
names.

**Parameters:**
- `tracked_objects`: `list[Body]` — Bodies that should be checked.

**Returns:** `dict[Body, set[Body]]` — Mapping of body → containing bodies.

**Implementation Details:**
- Key calls: `InsideOf(body=tracked_object, other=body).compute_containment_ratio`, `InsideOf`, `self.bodies_outside_end_effectors`, `self.bodies_left_out`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:216 (ContainmentDetector.update_context_and_events)`

#### `ContainmentDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L199-L241`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L199-L241) (43 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, objects_to_check: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Incrementally tracks containment by partitioning `objects_to_check` into two groups: bodies that gained a new support since the previous tick (`bodies_come_to_rest`), which undergo a full candidate scan via `get_containment_pairs`, and already-contained bodies (`inside_something`), which only re-verify their existing containers via `containers_still_holding`. Updates `_supports_seen` via `remember_supports`, diffs `containments_now` against `segmind_context.latest_containments` with `remember_new_relations` and `forget_lost_relations` over `checked = come_to_rest + inside_something`, and emits `ContainmentEvent` and `LossOfContainmentEvent` records.

**Contract (Docstring):** Detects newly established and newly lost containments and updates the stored
containment state.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `objects_to_check`: `list[Body]` — List of Body objects to check for containment changes.

**Returns:** `list[DetectionEvent]` — The containments established, then the containments lost.

**Implementation Details:**
- Key calls: `ContainmentEvent`, `new_containments.items`, `LossOfContainmentEvent`, `lost_containments.items`, `self.forget_lost_relations`, `self.remember_new_relations`, `self.containers_still_holding`, `latest_containments.get`, `self.get_containment_pairs`, `self.remember_supports` (+1 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`

### Class `InsertionDetector`

**Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L245-L330`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L245-L330) | **Bases:** `EventCombiningDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 2 prod, 7 test

Detects insertion events based on object interaction context.

The InsertionDetector class is used to analyze the interaction between tracked
objects and identify insertion events. It tracks specific events such as contacts
and containment, and generates an InsertionEvent when specific conditions are met.
The class leverages a context that holds relevant event logs and tracked objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shift_threshold` | `timedelta` | `timedelta(seconds=15.0)` | The threshold for the time difference between two events to be considered an insertion. |

#### `InsertionDetector.get_required_detector_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L256-L257`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L256-L257) (2 LOC)

```python
@classmethod
def get_required_detector_types(cls) -> tuple[type[AbstractDetector], ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[type[AbstractDetector], ...]` — The kinds of detector whose events this one is read from. A run using this detector uses them too.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.get_required_detector_types`
- Polymorphic/dynamic production references: `segmind/src/segmind/detector_selection.py:83 (DetectorSelection._choose)`

#### `InsertionDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:L265-L330`](../../../../../../segmind/src/segmind/detectors/spatial_relation_detector_nodes.py#L265-L330) (66 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Scans `segmind_context.logger.get_events()` for `ContactEvent` instances whose `with_object` is listed in `segmind_context.holes` and pairs them with `ContainmentEvent` instances on the same `tracked_object`. Whenever a hole contact and containment event occur within `self.shift_threshold` (default 15 s) and `(tracked_object.id, with_object.id)` has not yet been recorded in `segmind_context.insertion_pairs`, it registers the pair and emits an `InsertionEvent` referencing the hole as `with_object` and `[containment_event.with_object]` as `inserted_into_objects`.

**Contract (Docstring):** Updates context and processes tracked objects to generate a list of events.

This method analyzes contact and containment events within the tracked objects,
compares their timestamps with a threshold, and generates insertion events if
specific conditions are met. It modifies the context state to track insertion
pairs that have already been processed and ensures exclusivity during event
generation.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_objects`: `list[Body]` — List of Body objects to analyze for insertion events. :return List of InsertionEvent objects representing detected insertions.

**Returns:** `list[DetectionEvent]` — A list of DetectionEvent objects representing the events detected in this cycle. Returns an empty list if no events were found.

**Implementation Details:**
- Key calls: `contacts_by_object.get`, `abs`, `segmind_context.insertion_pairs.add`, `events.append`, `InsertionEvent`, `contacts_by_object[contact_event.tracked_object].append`, `defaultdict`, `segmind_context.logger.get_events`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`
