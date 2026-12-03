[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.detectors.agent_event_detector_nodes`

- **Source:** [`segmind/src/segmind/detectors/agent_event_detector_nodes.py`](../../../../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py) (116 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements `GraspDetector`, an `AbstractDetector` node that infers agent grasping (`GraspEvent`) and releasing (`LossOfGraspEvent`) without performing its own geometric collision queries. Instead, it requires `ContactDetector` and reads `segmind_context.latest_contact_bodies`, checking every `EndEffector` semantic annotation in the world (requiring both `thumb` and `finger` contact for `HasTwoFingers` grippers, or any body contact for other end effectors) and updating `segmind_context.latest_grasps` keyed by the end effector's `tool_frame`.

> **Module docstring:** Detecting what an agent does to an object rather than what happens to it: taking hold of
one, and letting go of it again.

What is read here is a relation between a body and the hand of an agent, which is what
sets it apart from the relations any two bodies stand in, and from the events read off
other events.

## Contents

- **Classes:** [`GraspDetector`](#class-graspdetector) (4 methods)

## Classes

### Class `GraspDetector`

**Source:** [`segmind/src/segmind/detectors/agent_event_detector_nodes.py:L28-L116`](../../../../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py#L28-L116) | **Bases:** `AbstractDetector` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 5 prod, 17 test

Reports an object being taken hold of by an agent, and being let go of again.

A grasp is read from what the hands were found touching, so the detector checks no
geometry of its own.

#### `GraspDetector.get_required_detector_types`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/agent_event_detector_nodes.py:L37-L38`](../../../../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py#L37-L38) (2 LOC)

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

#### `GraspDetector.has_hold_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/agent_event_detector_nodes.py:L41-L59`](../../../../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py#L41-L59) (19 LOC)

```python
@staticmethod
def has_hold_of(end_effector: EndEffector, bodies_touching: set[Body]) -> bool
```

**Explanation:** Whether `end_effector` holds a body that touches `bodies_touching`.

A hand holds what lies between its fingers, so each of them has to touch it.
Brushing one of them, as a gripper does passing whatever stands beside what it
reaches for, is not taking hold of anything. A hand that is not made of two
fingers is read as one part, since nothing here knows what holding means for it.

**Parameters:**
- `end_effector`: `EndEffector` — The hand asked about.
- `bodies_touching`: `set[Body]` — The bodies the body in question touches.

**Returns:** `bool` — True when every side of the hand touches the body.

**Implementation Details:**
- Key calls: `all`, `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/agent_event_detector_nodes.py:85 (GraspDetector.tool_frames_holding)`

#### `GraspDetector.tool_frames_holding`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/agent_event_detector_nodes.py:L61-L89`](../../../../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py#L61-L89) (29 LOC)

```python
def tool_frames_holding(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> IndexedBodyPairs
```

**Explanation:** Determines which robot `EndEffector.tool_frame` bodies currently hold each body in `tracked_objects` by iterating over every `EndEffector` semantic annotation in `self.context.world`. For each `(end_effector, tracked_object)` pair, it looks up `segmind_context.latest_contact_bodies.get(tracked_object, set())` (populated earlier in the tick by `ContactDetector`) and delegates to `has_hold_of`—requiring both thumb and finger contact for `HasTwoFingers` grippers—before adding `end_effector.tool_frame` to the returned `IndexedBodyPairs` map.

**Contract (Docstring):** Which tool frames have hold of each body.

A tool frame is a place rather than a thing and has no geometry to touch, so
what is asked is whether the hand around it holds the body.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext holding what each body touches.
- `tracked_objects`: `list[Body]` — The bodies to check.

**Returns:** `IndexedBodyPairs` — The tool frames holding each body, per body.

**Implementation Details:**
- Key calls: `self.context.world.get_semantic_annotations_by_type`, `segmind_context.latest_contact_bodies.get`, `set`, `self.has_hold_of`, `holding.setdefault(tracked_object, set()).add`, `holding.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/agent_event_detector_nodes.py:104 (GraspDetector.update_context_and_events)`

#### `GraspDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/agent_event_detector_nodes.py:L91-L116`](../../../../../../segmind/src/segmind/detectors/agent_event_detector_nodes.py#L91-L116) (26 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Computes currently held `(body, tool_frame)` pairs via `tool_frames_holding`, diffs them against `segmind_context.latest_grasps` using `remember_new_relations` and `forget_lost_relations`, and returns newly formed `GraspEvent` instances followed by `LossOfGraspEvent` instances with `with_object=tool_frame`. Because `SegmindContext.latest_grasps` is updated in place, downstream `SupportDetector` and coarse interaction detectors running later in the same tick immediately observe grasp changes.

**Contract (Docstring):** Detects bodies newly taken hold of and bodies that are no longer held.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext holding what is already known.
- `tracked_objects`: `list[Body]` — The bodies to check.

**Returns:** `list[DetectionEvent]` — One event per body newly held and one per body let go of, per tool frame.

**Implementation Details:**
- Key calls: `GraspEvent`, `taken_hold_of.items`, `LossOfGraspEvent`, `let_go_of.items`, `self.forget_lost_relations`, `self.remember_new_relations`, `self.tool_frames_holding`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`
- Test references: `test/segmind_test/test_detectors/test_pick_ups.py:226 (test_an_interaction_is_concluded_from_the_events_a_detector_states)`
