[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.detectors.base`

- **Source:** [`segmind/src/segmind/detectors/base.py`](../../../../../../segmind/src/segmind/detectors/base.py) (364 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 3 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Provides the foundational statechart integration for all SegMind detectors: `SegmindContext` (a `cramph.context.ContextExtension` sharing live relation caches `latest_contact_bodies`, `latest_support`, `latest_grasps`, `latest_containments`, active motion events, deduplication sets, `holes`, `EventLogger`, and `ObjectTrackerFactory`), `AbstractDetector` (an `EndedByOwner` `cramph.node.StatechartNode` with `ticking_framework=Framework.SEGMIND`), and `EventCombiningDetector` (singleton-per-run base for coarse/composite detectors). `AbstractDetector` supplies `on_tick`, relation diffing helpers (`remember_new_relations`, `forget_lost_relations`), robot/end-effector filtering, and `get_relation` over `krrood` `Triple` predicates.

> **Module docstring:** The base classes of segmind's event detectors and the context extension they share.

## Contents

- **Classes:** [`SegmindContext`](#class-segmindcontext) (0 methods), [`AbstractDetector`](#class-abstractdetector) (11 methods), [`EventCombiningDetector`](#class-eventcombiningdetector) (1 methods)

## Classes

### Class `SegmindContext`

**Source:** [`segmind/src/segmind/detectors/base.py:L39-L107`](../../../../../../segmind/src/segmind/detectors/base.py#L39-L107) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 30 prod, 38 test

Context object shared across the statechart detectors.

Stores the latest detected contact and support relationships
between bodies in the simulation as well as the event logger.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `latest_contact_bodies` | `IndexedBodyPairs` | `field(default_factory=dict)` | Dictionary mapping each body to the set of bodies it is currently in contact with. |
| `latest_support` | `IndexedBodyPairs` | `field(default_factory=dict)` | Dictionary mapping each body to the set of bodies that currently support it. |
| `latest_grasps` | `IndexedBodyPairs` | `field(default_factory=dict)` | Dictionary mapping each body to the tool frames that currently have hold of it. |
| `latest_containments` | `IndexedBodyPairs` | `field(default_factory=dict)` | Dictionary mapping each body to the set of bodies that currently contain it. |
| `latest_motion_events` | `dict[Body, MotionEvent]` | `field(default_factory=dict)` | Dictionary mapping each body to its currently active motion event, if any. |
| `latest_rotation_events` | `dict[Body, RotationEvent]` | `field(default_factory=dict)` | Dictionary mapping each body to its currently active rotation event, if any. |
| `logger` | `EventLogger` | `field(default_factory=EventLogger)` | The event logger used to record detected events. |
| `spent_interaction_events` | `set[Any]` | `field(default_factory=set)` | The events already taken as evidence of an interaction, per detector, so that none of them is counted twice: a hand that loses its grip and takes hold again has not picked the object up a second time. |
| `placing_pairs` | `set[Any]` | `field(default_factory=set)` | Set of placing pairs, to avoid duplicate events |
| `holes` | `list[Aperture]` | `field(default_factory=list)` | List of bodies that can be considered holes |
| `insertion_pairs` | `set[Any]` | `field(default_factory=set)` | List of insertion pairs, to avoid duplicate events |
| `tracker_registry` | `ObjectTrackerFactory` | `field(default_factory=ObjectTrackerFactory)` | The object tracker registry. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AbstractDetector`

**Source:** [`segmind/src/segmind/detectors/base.py:L111-L345`](../../../../../../segmind/src/segmind/detectors/base.py#L111-L345) | **Bases:** `EndedByOwner`, `StatechartNode`, `ABC` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 32 prod, 12 test

Abstract base class for all detectors.

> **Warning:**
    A subclass lists this class before every other base that derives from
    `cramph.node.StatechartNode`, since a dataclass takes a field's default
    from the first such base.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ticking_framework` | `Framework \| None` | `Framework.SEGMIND` | segmind, which ticks every detector, see `cramph.node.StatechartNode.ticking_framework`. |
| `tracked_object` | `Body \| None` | `None` | Optional body that should be monitored. If None, all trackable objects in the world are checked. |
| `exclude_robot` | `bool` | `True` | Whether every body of every robot is left out of what a tracked object is checked against.  A run reads what happens in the scene, and a robot carrying an object touches it throughout; what the robot does with it is read from the grasp instead. |

#### `AbstractDetector.required_context_extensions`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/base.py:L143-L144`](../../../../../../segmind/src/segmind/detectors/base.py#L143-L144) (2 LOC)

```python
@classproperty
def required_context_extensions(cls) -> tuple[type[ContextExtension], ...]
```

**Explanation:** Class-level property returning `super().required_context_extensions + (SegmindContext,)`.

**Returns:** `tuple[type[ContextExtension], ...]` — The types of the context extensions a node of this class reads once it is in a statechart; a statechart compiles such a node only in a context that holds them all.

**Implementation Details:**
- Key calls: `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.required_context_extensions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.required_context_extensions`

#### `AbstractDetector.on_tick`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/base.py:L146-L177`](../../../../../../segmind/src/segmind/detectors/base.py#L146-L177) (32 LOC)

```python
def on_tick(self) -> ObservationStateValue | None
```

**Explanation:** Implements the `cramph.node.StatechartNode` tick lifecycle hook executed on every statechart cycle by `StatechartExecutor`. Retrieves `SegmindContext` via `self.context.require_extension`, resolves `objects_to_check` to `[self.tracked_object]` if set or else every `Body` attached by a `Connection6DoF`, calls `self.update_context_and_events`, logs every returned `DetectionEvent` into `segmind_context.logger` (updating `tracker_registry`), and returns `ObservationStateValue.TRUE` if any events were emitted or `ObservationStateValue.FALSE` otherwise.

**Contract (Docstring):** Executes one update cycle of the detector.

Determines the objects that should be checked for contacts,
computes new contact relationships, and triggers events if
contact changes are detected.

otherwise ObservationStateValue.FALSE.

**Returns:** `ObservationStateValue | None` — ObservationStateValue.TRUE if events were triggered,

**Implementation Details:**
- Key calls: `segmind_context_extension.logger.log_event`, `self.update_context_and_events`, `type`, `self.context.require_extension`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (cramph.node.StatechartNode.on_tick) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `cramph.node.StatechartNode.on_tick`

#### `AbstractDetector.get_required_detector_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L180-L185`](../../../../../../segmind/src/segmind/detectors/base.py#L180-L185) (6 LOC)

```python
@classmethod
def get_required_detector_types(cls) -> tuple[type[AbstractDetector], ...]
```

**Explanation:** Implementation defined in source.

**Returns:** `tuple[type[AbstractDetector], ...]` — The kinds of detector whose events this one is read from. A run using this detector uses them too.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `segmind.detectors.agent_event_detector_nodes.GraspDetector.get_required_detector_types`, `segmind.detectors.coarse_event_detector_nodes.PlacingDetector.get_required_detector_types`, `segmind.detectors.coarse_event_detector_nodes.PickUpDetector.get_required_detector_types`, `segmind.detectors.spatial_relation_detector_nodes.ContainmentDetector.get_required_detector_types`, `segmind.detectors.spatial_relation_detector_nodes.InsertionDetector.get_required_detector_types`
- Polymorphic/dynamic production references: `segmind/src/segmind/detector_selection.py:83 (DetectorSelection._choose)`

#### `AbstractDetector.create_for_run`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L188-L199`](../../../../../../segmind/src/segmind/detectors/base.py#L188-L199) (12 LOC)

```python
@classmethod
def create_for_run(cls, watched_bodies: Sequence[Body], detector_types: Sequence[type[AbstractDetector]]) -> list[AbstractDetector]
```

**Explanation:** The detectors of this kind a run ticks: one for each body it watches.

**Parameters:**
- `watched_bodies`: `Sequence[Body]` — The bodies the run watches.
- `detector_types`: `Sequence[type[AbstractDetector]]` — Every kind of detector the run ticks.

**Returns:** `list[AbstractDetector]` — Returns `[cls(tracked_object=body) for body in watched_bodies]`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `segmind.detectors.base.EventCombiningDetector.create_for_run`
- Polymorphic/dynamic production references: `segmind/src/segmind/event_segmentation.py:122 (Segmind.create_for_bodies)`
- Test references: `test/segmind_test/test_detectors/test_detector_selection.py:178 (test_a_detector_read_from_another_kind_still_watches_a_body_of_its_own)`

#### `AbstractDetector.remember_new_relations`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L202-L220`](../../../../../../segmind/src/segmind/detectors/base.py#L202-L220) (19 LOC)

```python
@staticmethod
def remember_new_relations(remembered: IndexedBodyPairs, holding: IndexedBodyPairs) -> IndexedBodyPairs
```

**Explanation:** Remember the relations that hold now and were not remembered before.

**Parameters:**
- `remembered`: `IndexedBodyPairs` — The relations detected so far, per body; the new ones are added to it.
- `holding`: `IndexedBodyPairs` — The relations that hold now, per body.

**Returns:** `IndexedBodyPairs` — The relations that are new, per body.

**Implementation Details:**
- Key calls: `holding.items`, `remembered.get`, `set`, `remembered.setdefault(body, set()).update`, `remembered.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/agent_event_detector_nodes.py:106 (GraspDetector.update_context_and_events)`, `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:62 (ContactDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:68 (SupportDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:227 (ContainmentDetector.update_context_and_events)`

#### `AbstractDetector.forget_lost_relations`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L223-L250`](../../../../../../segmind/src/segmind/detectors/base.py#L223-L250) (28 LOC)

```python
@staticmethod
def forget_lost_relations(remembered: IndexedBodyPairs, holding: IndexedBodyPairs, bodies: list[Body]) -> IndexedBodyPairs
```

**Explanation:** Computes which previously remembered relations in `remembered` no longer exist in `holding`, restricting the check strictly to the supplied `bodies` list so unchecked bodies never lose state prematurely. Mutates `remembered` in place by subtracting missing partner bodies (and popping a body's key once its set becomes empty) and returns a mapping of `body -> gone_partners`. Reused across `ContactDetector`, `GraspDetector`, `SupportDetector`, and `ContainmentDetector`.

**Contract (Docstring):** Forget the relations of `bodies` that no longer hold.

Only the relations of `bodies` are judged, so a detector never declares lost a
relation of a body it did not check.

**Parameters:**
- `remembered`: `IndexedBodyPairs` — The relations detected so far, per body; the lost ones are removed from it.
- `holding`: `IndexedBodyPairs` — The relations that hold now, per body.
- `bodies`: `list[Body]` — The bodies whose relations were checked.

**Returns:** `IndexedBodyPairs` — The relations that were lost, per body.

**Implementation Details:**
- Key calls: `remembered.get`, `holding.get`, `set`, `remembered.pop`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/agent_event_detector_nodes.py:107 (GraspDetector.update_context_and_events)`, `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:63 (ContactDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:69 (SupportDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:230 (ContainmentDetector.update_context_and_events)`

#### `AbstractDetector.end_effector_bodies`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L253-L261`](../../../../../../segmind/src/segmind/detectors/base.py#L253-L261) (9 LOC)

```python
@staticmethod
def end_effector_bodies(world: World) -> set[Body]
```

**Explanation:** The bodies of every end effector in `world`.

**Parameters:**
- `world`: `World`

**Returns:** `set[Body]` — Returns `{body for end_effector in world.get_semantic_annotations_by_type(EndEffector) for body in end_effector.bodies}`.

**Implementation Details:**
- Key calls: `world.get_semantic_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:43 (ContactDetector.bodies_left_out)`, `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:67 (ContactDetector.update_context_and_events)`, `segmind/src/segmind/detectors/base.py:271 (AbstractDetector.bodies_outside_end_effectors)`

#### `AbstractDetector.bodies_outside_end_effectors`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L264-L276`](../../../../../../segmind/src/segmind/detectors/base.py#L264-L276) (13 LOC)

```python
@classmethod
def bodies_outside_end_effectors(cls, world: World) -> list[Body]
```

**Explanation:** The collidable bodies of `world` that are part of no end effector.

An end effector holds what it grasps; it is not what objects rest on or are
contained in.

**Parameters:**
- `world`: `World`

**Returns:** `list[Body]` — Returns `[body for body in world.bodies_with_collision if body not in end_effector_bodies]`.

**Implementation Details:**
- Key calls: `cls.end_effector_bodies`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:60 (SupportDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:180 (ContainmentDetector.get_containment_pairs)`

#### `AbstractDetector.bodies_left_out`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L278-L283`](../../../../../../segmind/src/segmind/detectors/base.py#L278-L283) (6 LOC)

```python
def bodies_left_out(self, world: World) -> set[Body]
```

**Explanation:** The bodies of `world` a tracked object is never checked against: every body of
every robot, unless `exclude_robot` says otherwise.

**Parameters:**
- `world`: `World`

**Returns:** `set[Body]` — Returns `set(world.robot_bodies_with_collision) if self.exclude_robot else set()`.

**Implementation Details:**
- Key calls: `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.atomic_event_detectors_nodes.ContactDetector.bodies_left_out`
- Intra-package callers: `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:43 (ContactDetector.bodies_left_out)`, `segmind/src/segmind/detectors/base.py:307 (AbstractDetector.get_relation)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:177 (ContainmentDetector.get_containment_pairs)`

#### `AbstractDetector.get_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L285-L317`](../../../../../../segmind/src/segmind/detectors/base.py#L285-L317) (33 LOC)

```python
def get_relation(self, tracked_objects: list[Body], relation: type[BodyRelation], candidates: list[Body] | None=None) -> dict[Body, set[Body]]
```

**Explanation:** Evaluates a binary `krrood` `Triple[Body, Body]` spatial predicate `relation` (such as `InContactWith` or `SupportedBy`) between each collidable body in `tracked_objects` and every eligible body in `candidates` (defaulting to `world.bodies_with_collision` minus `self.bodies_left_out(world)`). Skips bodies without collision geometry (`not tracked_object.has_collision()`) and self-pairs (`body is tracked_object`), instantiating and calling `relation.from_subject_object(subject=tracked_object, object_=body)()` to assemble the `dict[Body, set[Body]]` result.

**Contract (Docstring):** Get the relation between tracked objects.

**Parameters:**
- `tracked_objects`: `list[Body]` — List of bodies to check for contact changes.
- `relation`: `type[BodyRelation]` — The relation between two bodies, with each tracked body as its subject and each other body as its object.
- `candidates`: `list[Body] | None` = `None` — The bodies a tracked object may be related to; every collidable body of the world when not given. The bodies `bodies_left_out` names are left out of them.

**Returns:** `dict[Body, set[Body]]` — Dictionary mapping bodies to sets of related bodies; a tracked body without collision geometry is related to none.

**Implementation Details:**
- Key calls: `tracked_object.has_collision`, `relation.from_subject_object(subject=tracked_object, object_=body)`, `relation.from_subject_object`, `related_bodies.setdefault(tracked_object, set()).add`, `related_bodies.setdefault`, `set`, `self.bodies_left_out`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `segmind/src/segmind/detectors/atomic_event_detectors_nodes.py:60 (ContactDetector.update_context_and_events)`, `segmind/src/segmind/detectors/spatial_relation_detector_nodes.py:57 (SupportDetector.update_context_and_events)`
- Test references: `test/segmind_test/test_detectors/test_segmind_detectors.py:761 (test_a_relation_relates_only_the_bodies_it_holds_between)`

#### `AbstractDetector.update_context_and_events`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L320-L345`](../../../../../../segmind/src/segmind/detectors/base.py#L320-L345) (26 LOC)

```python
@abstractmethod
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Abstract core detection hook invoked once per tick by `AbstractDetector.on_tick` with the shared `SegmindContext` and resolved `tracked_objects`. Subclasses inspect world geometry, joint state, or previously logged events, mutate shared caches on `segmind_context` as needed, and return newly detected `DetectionEvent` instances (or an empty list when nothing changed).

**Contract (Docstring):** Core detection logic that updates the internal state and identifies new events.

This method is called during every tick of the detector. Implementations should
examine the current state of the world (via the context) for the given
`tracked_objects`, update the relevant fields in `context` (e.g.,
`latest_contact_bodies`, `latest_support`), and return a list of any
`DetectionEvent`s that occurred since the last update.

Specific implementations may detect:
* State changes: e.g., a new contact (ContactEvent) or loss of contact.
* Continuous processes: e.g., ongoing motion or containment.
* Complex interactions: e.g., insertion or picking up objects.

**Parameters:**
- `segmind_context`: `SegmindContext` — The SegmindContext extension containing additional states.
- `tracked_objects`: `list[Body]` — A list of bodies that this detector should focus on during this update cycle.

**Returns:** `list[DetectionEvent]` — A list of DetectionEvent objects representing the events detected in this cycle. Returns an empty list if no events were found.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `segmind.detectors.agent_event_detector_nodes.GraspDetector.update_context_and_events`, `segmind.detectors.atomic_event_detectors_nodes.ContactDetector.update_context_and_events`, `segmind.detectors.atomic_event_detectors_nodes.MotionDetector.update_context_and_events`, `segmind.detectors.coarse_event_detector_nodes.AbstractInteractionDetector.update_context_and_events`, `segmind.detectors.mechanism_detector_nodes.OpeningDetector.update_context_and_events`, `segmind.detectors.spatial_relation_detector_nodes.SupportDetector.update_context_and_events`, `segmind.detectors.spatial_relation_detector_nodes.ContainmentDetector.update_context_and_events`, `segmind.detectors.spatial_relation_detector_nodes.InsertionDetector.update_context_and_events`
- Intra-package callers: `segmind/src/segmind/detectors/base.py:170 (AbstractDetector.on_tick)`

### Class `EventCombiningDetector`

**Source:** [`segmind/src/segmind/detectors/base.py:L349-L364`](../../../../../../segmind/src/segmind/detectors/base.py#L349-L364) | **Bases:** `AbstractDetector`, `ABC` | **Decorators:** `@dataclass(repr=False, eq=False, kw_only=True)` | **Class references:** 4 prod, 3 test

A detector concluding from the events other detectors detected, over every body
those watch.

#### `EventCombiningDetector.create_for_run`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/base.py:L356-L364`](../../../../../../segmind/src/segmind/detectors/base.py#L356-L364) (9 LOC)

```python
@classmethod
def create_for_run(cls, watched_bodies: Sequence[Body], detector_types: Sequence[type[AbstractDetector]]) -> list[AbstractDetector]
```

**Explanation:** The detectors of this kind a run ticks: one, for all the bodies it watches.

**Parameters:**
- `watched_bodies`: `Sequence[Body]` — The bodies the run watches.
- `detector_types`: `Sequence[type[AbstractDetector]]` — Every kind of detector the run ticks.

**Returns:** `list[AbstractDetector]` — Returns `[cls()]`.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `segmind.detectors.base.AbstractDetector.create_for_run`
- Polymorphic/dynamic production references: `segmind/src/segmind/event_segmentation.py:122 (Segmind.create_for_bodies)`
- Test references: `test/segmind_test/test_detectors/test_detector_selection.py:178 (test_a_detector_read_from_another_kind_still_watches_a_body_of_its_own)`, `test/segmind_test/test_detectors/test_detector_selection.py:190 (test_a_detector_combining_events_is_one_for_all_watched_bodies)`
