[Master Index](../../../../README.md) / [Package Guide (`segmind`)](../../../README.md)

# Module `segmind.detectors.mechanism_detector_nodes`

- **Source:** [`segmind/src/segmind/detectors/mechanism_detector_nodes.py`](../../../../../../segmind/src/segmind/detectors/mechanism_detector_nodes.py) (92 lines)
- **Package / Subpackage:** `segmind`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `OpeningDetector`, an `AbstractDetector` that tracks articulated furniture or scene mechanisms annotated with `semantic_digital_twin`'s `HasMovableJoint` mixin (such as drawers and doors). Rather than computing body-to-body spatial relations, it reads each mechanism's normalized `opening_ratio` against hysteresis thresholds (`open_ratio=0.9`, `closed_ratio=0.05`) and emits `OpenedEvent` or `ClosedEvent` on transitions after the initial state has been observed.

> **Module docstring:** Detecting a moving part of the scene, such as a drawer or a door, being opened and being
closed.

What is read here is how far a part stands along the joint it moves on, rather than a
relation between two bodies.

## Contents

- **Classes:** [`OpeningDetector`](#class-openingdetector) (2 methods)

## Classes

### Class `OpeningDetector`

**Source:** [`segmind/src/segmind/detectors/mechanism_detector_nodes.py:L25-L92`](../../../../../../segmind/src/segmind/detectors/mechanism_detector_nodes.py#L25-L92) | **Bases:** `AbstractDetector` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 0 prod, 5 test

Reports a moving part, such as a door or a drawer, coming to stand open or closed.

How far a part stands open is the
`semantic_digital_twin.semantic_annotations.mixins.HasMovableJoint.opening_ratio`
of the annotation the part is the root of. The state a part is first seen in is
where the run starts, and is not reported.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `open_ratio` | `float` | `field(default=0.9, kw_only=True)` | The opening ratio from which on a part counts as open. |
| `closed_ratio` | `float` | `field(default=0.05, kw_only=True)` | The opening ratio up to which a part counts as closed. |
| `last_states` | `dict[Body, type[OpeningEvent] \| None]` | `field(default_factory=dict, init=False, repr=False)` | Whether each part was last seen open, closed, or, as `None`, in between. |

#### `OpeningDetector.update_context_and_events`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`segmind/src/segmind/detectors/mechanism_detector_nodes.py:L52-L80`](../../../../../../segmind/src/segmind/detectors/mechanism_detector_nodes.py#L52-L80) (29 LOC)

```python
def update_context_and_events(self, segmind_context: SegmindContext, tracked_objects: list[Body]) -> list[DetectionEvent]
```

**Explanation:** Scans every `HasMovableJoint` semantic annotation in `self.context.world` whose `root` body is in `tracked_objects` and whose `movable_joint` is present. Evaluates `self.state_at(opening_ratio=moving_part.opening_ratio)` (mapping `>= open_ratio` to `OpenedEvent`, `<= closed_ratio` to `ClosedEvent`, and intermediate positions to `None`), updates `self.last_states[body]`, and emits an `OpenedEvent` or `ClosedEvent` only when the body was already observed on an earlier tick (`seen_before`) and transitioned into a non-`None` state.

**Contract (Docstring):** Detects parts that came to stand open or closed since they were last seen.

**Parameters:**
- `segmind_context`: `SegmindContext` — The shared SegmindContext; nothing in it is needed.
- `tracked_objects`: `list[Body]` — The bodies to check; those that are not the root of a part moving on its joint are left out.

**Returns:** `list[DetectionEvent]` — One event per part that came to stand open or closed.

**Implementation Details:**
- Key calls: `self.context.world.get_semantic_annotations_by_type`, `self.state_at`, `self.last_states.get`, `events.append`, `state`, `set`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (segmind.detectors.base.AbstractDetector.update_context_and_events) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `segmind.detectors.base.AbstractDetector.update_context_and_events`

#### `OpeningDetector.state_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`segmind/src/segmind/detectors/mechanism_detector_nodes.py:L82-L92`](../../../../../../segmind/src/segmind/detectors/mechanism_detector_nodes.py#L82-L92) (11 LOC)

```python
def state_at(self, *, opening_ratio: float) -> type[OpeningEvent] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `opening_ratio`: `float` — How far a part stands open.

**Returns:** `type[OpeningEvent] | None` — The event a part standing at `opening_ratio` is reported with, or `None` when it stands between closed and open.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within segmind (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `segmind/src/segmind/detectors/mechanism_detector_nodes.py:74 (OpeningDetector.update_context_and_events)`
