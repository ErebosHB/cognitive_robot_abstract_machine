[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.detectors.coarse_event_detector_nodes`

- **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py) (261 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 3 classes, 0 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Implements high-level manipulation interaction detectors built on `EventCombiningDetector`: `AbstractInteractionDetector`, `PlacingDetector`, and `PickUpDetector`. These nodes correlate pairs of logged primary and secondary events for the same tracked object within a configurable `shift_threshold` (default 15 seconds) while preventing double-counting via `SegmindContext.placing_pairs` and `spent_interaction_events`. Notably, `PlacingDetector` and `PickUpDetector` inspect `runs_beside(GraspDetector)` on their owning statechart to adaptively pair `SupportEvent`/`LossOfSupportEvent` with agent grasp events (`LossOfGraspEvent`/`GraspEvent`) when an agent is monitored, or with motion events (`StopTranslationEvent`/`TranslationEvent`) in agent-free episodes.

## Contents

- **Classes:** [`AbstractInteractionDetector`](#class-abstractinteractiondetector) (7 methods), [`PlacingDetector`](#class-placingdetector) (5 methods), [`PickUpDetector`](#class-pickupdetector) (5 methods)

## Classes

### Class `AbstractInteractionDetector`

**Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L35-L163`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L35-L163) | **Bases:** `EventCombiningDetector` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Abstract base class for interaction-based detectors.

Provides shared functionality for monitoring interactions of bodies and generating
events when detected.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shift_threshold` | `timedelta` | `timedelta(seconds=15)` | The threshold for the time difference between two events to be considered an interaction. |

#### `AbstractInteractionDetector.runs_beside`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L49-L62`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L49-L62) (14 LOC)

```python
def runs_beside(self, detector_type: type[AbstractDetector]) -> bool
```

**Explanation:** Whether a detector of `detector_type` runs in the same statechart as this one.

What a run watches for is what it can conclude from: where nothing detects an
agent taking hold of things, an interaction has to be read from the object's
own motion instead.

**Parameters:**
- `detector_type`: `type[AbstractDetector]` — The kind of detector looked for.

**Returns:** `bool` — True when one of that kind runs beside this detector.

**Implementation Details:**
- Key calls: `self.belongs_to_statechart`, `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:201 (PlacingDetector.primary_event_type)`, `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:252 (PickUpDetector.primary_event_type)`

#### `AbstractInteractionDetector.interaction_key`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L65-L71`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L65-L71) (7 LOC)

```python
@abstractmethod
def interaction_key(self, primary: EventWithTrackedObjects, secondary: EventWithTrackedObjects) -> Hashable
```

**Explanation:** What an interaction concluded from `primary` and `secondary` shares with any
other conclusion of the same interaction, so that it is concluded only once.

**Parameters:**
- `primary`: `EventWithTrackedObjects`
- `secondary`: `EventWithTrackedObjects`

**Returns:** `Hashable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.coarse_event_detector_nodes.PlacingDetector.interaction_key`, `segmind.detectors.coarse_event_detector_nodes.PickUpDetector.interaction_key`
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:154 (AbstractInteractionDetector._find_interaction_events)`

#### `AbstractInteractionDetector.primary_event_type`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L75-L79`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L75-L79) (5 LOC)

```python
@property
@abstractmethod
def primary_event_type(self) -> type[EventWithTrackedObjects]
```

**Explanation:** The kind of event the interaction is concluded from, which happens to the
tracked object.

**Returns:** `type[EventWithTrackedObjects]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.coarse_event_detector_nodes.PlacingDetector.primary_event_type`, `segmind.detectors.coarse_event_detector_nodes.PickUpDetector.primary_event_type`
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:133 (AbstractInteractionDetector._find_interaction_events)`

#### `AbstractInteractionDetector.secondary_event_type`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L83-L87`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L83-L87) (5 LOC)

```python
@property
@abstractmethod
def secondary_event_type(self) -> type[EventWithTrackedObjects]
```

**Explanation:** The kind of event that has to happen close in time to the primary one for the
interaction to be concluded.

**Returns:** `type[EventWithTrackedObjects]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.coarse_event_detector_nodes.PlacingDetector.secondary_event_type`, `segmind.detectors.coarse_event_detector_nodes.PickUpDetector.secondary_event_type`
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:138 (AbstractInteractionDetector._find_interaction_events)`

#### `AbstractInteractionDetector.make_event`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L90-L95`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L90-L95) (6 LOC)

```python
@abstractmethod
def make_event(self, primary: EventWithTrackedObjects, secondary: EventWithTrackedObjects) -> DetectionEvent
```

**Explanation:** The interaction concluded from `primary` and `secondary`.

**Parameters:**
- `primary`: `EventWithTrackedObjects`
- `secondary`: `EventWithTrackedObjects`

**Returns:** `DetectionEvent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.coarse_event_detector_nodes.PlacingDetector.make_event`, `segmind.detectors.coarse_event_detector_nodes.PickUpDetector.make_event`
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:160 (AbstractInteractionDetector._find_interaction_events)`

#### `AbstractInteractionDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L97-L110`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L97-L110) (14 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Concludes the interactions that the events logged so far amount to.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext containing the information required to track events.
- `tracked_objects`: `list[Body]` — The bodies checked this tick.

**Returns:** `list[DetectionEvent]` — The interactions not concluded before.

**Implementation Details:**
- Key calls: `self._find_interaction_events`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`
- Test references: `test/segmind_test/test_detectors/test_pick_ups.py:62 (_pick_ups_concluded_from)`, `test/segmind_test/test_detectors/test_pick_ups.py:143 (_pick_ups_concluded_beside_a_grasp_detector)`, `test/segmind_test/test_detectors/test_pick_ups.py:226 (test_an_interaction_is_concluded_from_the_events_a_detector_states)`

#### `AbstractInteractionDetector._find_interaction_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L112-L163`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L112-L163) (52 LOC)

```python
def _find_interaction_events(self, segmind_context: SegmindContext) -> list[DetectionEvent]
```

**Explanation:** Correlates logged `primary_event_type` and `secondary_event_type` events from `segmind_context.logger.get_events()` to infer composite manipulation events (`PickUpEvent`, `PlacingEvent`). Indexes primary events by `tracked_object`, then iterates over each unspent secondary event looking for a primary event on the same object whose timestamp differs by strictly less than `self.shift_threshold` (default 15 s). For the first matching pair whose `interaction_key(primary, secondary)` is not yet in `segmind_context.placing_pairs`, it records the key, marks `(type(self), secondary)` in `spent_interaction_events` so the secondary event is never reused, appends `self.make_event(primary, secondary)`, and breaks.

**Contract (Docstring):** Scans logged events for correlated pairs of primary and secondary events and
emits a detection event for each new, unseen pairing.

For each secondary event, this method searches for a primary event on the same
tracked object whose timestamp is within `shift_threshold`. A secondary
event is evidence of one interaction only, so a later primary cannot conclude a
second interaction from the same one. If such a pair is found and has not been
recorded in `segmind.detectors.base.SegmindContext.placing_pairs` before, the pair is registered and
a detection event is produced via `make_event`.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared context holding the event logger and previously seen interaction pairs.

**Returns:** `list[DetectionEvent]` — List of newly detected interaction events.

**Implementation Details:**
- Key calls: `type`, `by_object.get`, `abs`, `self.interaction_key`, `segmind_context.placing_pairs.add`, `spent.add`, `events.append`, `self.make_event`, `by_object[primary_event.tracked_object].append`, `defaultdict` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/coarse_event_detector_nodes.py:110 (AbstractInteractionDetector.update_context_and_events)`

### Class `PlacingDetector`

**Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L167-L214`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L167-L214) | **Bases:** `AbstractInteractionDetector` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 9 test

Reports an object being put down.

Where an agent letting go of things is watched for, a placing is where it let this
one go; otherwise it is the object coming to rest on a surface, which is all a run
with no agent in it has to go on.

This class is typically used to analyze specific event types, such as stop motion
and support events, and identify correlations that form the basis of new placing
events. By ensuring that placing events are uniquely paired, the class helps
maintain consistency and prevent duplication of events.

#### `PlacingDetector.get_required_detector_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L182-L183`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L182-L183) (2 LOC)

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

#### `PlacingDetector.interaction_key`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L185-L191`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L185-L191) (7 LOC)

```python
def interaction_key(self, primary: EventWithTrackedObjects, secondary: EventWithTrackedObjects) -> Hashable
```

**Explanation:** A placing is the object coming to rest on a surface, concluded once per surface.

**Parameters:**
- `primary`: `EventWithTrackedObjects`
- `secondary`: `EventWithTrackedObjects`

**Returns:** `Hashable` — Returns `(PlacingEvent, secondary.tracked_object, secondary.with_object)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.interaction_key) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.interaction_key`

#### `PlacingDetector.primary_event_type`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L194-L203`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L194-L203) (10 LOC)

```python
@property
def primary_event_type(self) -> type[EventWithTrackedObjects]
```

**Explanation:** The agent letting go of the object where an agent is watched for, otherwise the
object coming to a stop.

**Returns:** `type[EventWithTrackedObjects]` — Returns `LossOfGraspEvent if self.runs_beside(GraspDetector) else StopTranslationEvent`.

**Implementation Details:**
- Key calls: `self.runs_beside`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.primary_event_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.primary_event_type`

#### `PlacingDetector.secondary_event_type`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L206-L207`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L206-L207) (2 LOC)

```python
@property
def secondary_event_type(self) -> type[EventWithTrackedObjects]
```

**Explanation (Inherited from `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.secondary_event_type`):** The kind of event that has to happen close in time to the primary one for the
interaction to be concluded.

Read-only property returning `SupportEvent`.

**Returns:** `type[EventWithTrackedObjects]` — Returns `SupportEvent`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.secondary_event_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.secondary_event_type`

#### `PlacingDetector.make_event`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L209-L214`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L209-L214) (6 LOC)

```python
def make_event(self, primary: EventWithTrackedObjects, secondary: EventWithTrackedObjects) -> DetectionEvent
```

**Explanation (Inherited from `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.make_event`):** The interaction concluded from `primary` and `secondary`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `primary`: `EventWithTrackedObjects`
- `secondary`: `EventWithTrackedObjects`

**Returns:** `DetectionEvent` — Returns `PlacingEvent(tracked_object=primary.tracked_object, with_object=secondary.with_object)`.

**Implementation Details:**
- Key calls: `PlacingEvent`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.make_event) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.make_event`

### Class `PickUpDetector`

**Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L218-L261`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L218-L261) | **Bases:** `AbstractInteractionDetector` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 28 test

Reports an object being picked up.

Where an agent taking hold of things is watched for, a pick-up is that agent lifting
this one off what held it up, one per grasp; otherwise it is the object moving after
losing its support, which is all a run with no agent in it has to go on.

The PickUpDetector class determines if a "pickup" event has occurred by analyzing
contextual events such as TranslationEvent and LossOfSupportEvent. It ensures that
such events are detected and processed by checking their timestamps and associating
them with corresponding objects. The resulting detected events are then returned.
This class interfaces with a logger to gather the needed event data and uses a
context to manage event pairs and thresholds.

#### `PickUpDetector.get_required_detector_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L235-L236`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L235-L236) (2 LOC)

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

#### `PickUpDetector.interaction_key`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L238-L244`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L238-L244) (7 LOC)

```python
def interaction_key(self, primary: EventWithTrackedObjects, secondary: EventWithTrackedObjects) -> Hashable
```

**Explanation:** A pick-up is one lift of the object, however many supports it loses at once.

**Parameters:**
- `primary`: `EventWithTrackedObjects`
- `secondary`: `EventWithTrackedObjects`

**Returns:** `Hashable` — Returns `(PickUpEvent, primary)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.interaction_key) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.interaction_key`

#### `PickUpDetector.primary_event_type`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L247-L252`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L247-L252) (6 LOC)

```python
@property
def primary_event_type(self) -> type[EventWithTrackedObjects]
```

**Explanation:** The agent taking hold of the object where an agent is watched for, otherwise the
object moving.

**Returns:** `type[EventWithTrackedObjects]` — Returns `GraspEvent if self.runs_beside(GraspDetector) else TranslationEvent`.

**Implementation Details:**
- Key calls: `self.runs_beside`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.primary_event_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.primary_event_type`

#### `PickUpDetector.secondary_event_type`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L255-L256`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L255-L256) (2 LOC)

```python
@property
def secondary_event_type(self) -> type[EventWithTrackedObjects]
```

**Explanation (Inherited from `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.secondary_event_type`):** The kind of event that has to happen close in time to the primary one for the
interaction to be concluded.

Read-only property returning `LossOfSupportEvent`.

**Returns:** `type[EventWithTrackedObjects]` — Returns `LossOfSupportEvent`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.secondary_event_type) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.secondary_event_type`

#### `PickUpDetector.make_event`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/coarse_event_detector_nodes.py:L258-L261`](../../../../../../segmind/src/segmind/detectors/coarse_event_detector_nodes.py#L258-L261) (4 LOC)

```python
def make_event(self, primary: EventWithTrackedObjects, secondary: EventWithTrackedObjects) -> DetectionEvent
```

**Explanation (Inherited from `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.make_event`):** The interaction concluded from `primary` and `secondary`.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `primary`: `EventWithTrackedObjects`
- `secondary`: `EventWithTrackedObjects`

**Returns:** `DetectionEvent` — Returns `PickUpEvent(tracked_object=primary.tracked_object)`.

**Implementation Details:**
- Key calls: `PickUpEvent`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.make_event) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.make_event`
