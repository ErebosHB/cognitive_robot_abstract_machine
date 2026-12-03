[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.position_descriptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py) (174 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements qualitative relative position descriptions (`IntervalConstants`, `HorizontalSemanticDirection`, `VerticalSemanticDirection`, and `SemanticPositionDescription`) that iteratively zoom `SimpleInterval` bounds along Y and Z axes and sample 2D `(y, z)` points via `uniform_measure_of_simple_event`.

> **Module docstring:** Descriptions of positions relative to an object, such as left of or above it, as
intervals.

## Contents

- **Classes:** [`IntervalConstants`](#class-intervalconstants) (0 methods), [`SemanticDirection`](#class-semanticdirection) (0 methods), [`HorizontalSemanticDirection`](#class-horizontalsemanticdirection) (0 methods), [`VerticalSemanticDirection`](#class-verticalsemanticdirection) (0 methods), [`SemanticPositionDescription`](#class-semanticpositiondescription) (4 methods)

## Classes

### Class `IntervalConstants`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L24-L46`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L24-L46) | **Class references:** 12 prod, 0 test

Predefined intervals for semantic directions.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SemanticDirection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L49-L49`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L49-L49) | **Bases:** `Enum` | **Class references:** 4 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HorizontalSemanticDirection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L52-L62`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L52-L62) | **Bases:** `SemanticDirection` | **Class references:** 10 prod, 0 test

Semantic directions for horizontal positioning.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VerticalSemanticDirection`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L65-L75`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L65-L75) | **Bases:** `SemanticDirection` | **Class references:** 6 prod, 0 test

Semantic directions for vertical positioning.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SemanticPositionDescription`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L79-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L79-L174) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

Describes a position by mapping semantic concepts (RIGHT, CENTER, LEFT, TOP, BOTTOM)
to instances of random_events.intervals.SimpleInterval, which are then used to
"zoom" into specific regions of an event.

Each DirectionInterval divides the original event into three parts, either
vertically or horizontally, and zooms into one of them depending on which specific
direction was chosen. The sequence of zooms is defined by the order of directions in
the horizontal_direction_chain and vertical_direction_chain lists. Finally, we can
sample aa 2d pose from the resulting event

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `horizontal_direction_chain` | `list[HorizontalSemanticDirection]` | *(required)* | Describes the sequence of zooms in the horizontal direction (Y axis). |
| `vertical_direction_chain` | `list[VerticalSemanticDirection]` | *(required)* | Describes the sequence of zooms in the vertical direction (Z axis). |

#### `SemanticPositionDescription._zoom_interval`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L103-L117`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L103-L117) (15 LOC)

```python
@staticmethod
def _zoom_interval(base: SimpleInterval, target: SimpleInterval) -> SimpleInterval
```

**Explanation:** Zoom 'base' interval by the percentage interval 'target' (0..1), preserving the
base's boundary styles.

**Parameters:**
- `base`: `SimpleInterval` — The base interval to be zoomed in.
- `target`: `SimpleInterval` — The target interval defining the zoom percentage (0..1).

**Returns:** `SimpleInterval` — A new SimpleInterval representing the zoomed-in interval.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:160 (SemanticPositionDescription._apply_zoom_in_one_direction)`

#### `SemanticPositionDescription._apply_zoom`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L119-L138`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L119-L138) (20 LOC)

```python
def _apply_zoom(self, simple_event: SimpleEvent) -> SimpleEvent
```

**Explanation:** Apply zooms in order and return the resulting intervals.

**Parameters:**
- `simple_event`: `SimpleEvent` — The event to zoom in.

**Returns:** `SimpleEvent` — A SimpleEvent containing the resulting intervals after applying all zooms.

**Implementation Details:**
- Key calls: `reduce`, `SimpleEvent`, `self._apply_zoom_in_one_direction`, `simple_event.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:172 (SemanticPositionDescription.sample_point_from_event)`

#### `SemanticPositionDescription._apply_zoom_in_one_direction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L140-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L140-L162) (23 LOC)

```python
def _apply_zoom_in_one_direction(self, axis: Continuous, current_interval: SimpleInterval) -> SimpleEvent
```

**Explanation:** Apply zooms in one direction (Y, horizontal or Z, vertical) in order and return
the resulting interval.

**Parameters:**
- `axis`: `Continuous` — The axis to zoom in (SpatialVariables.y or SpatialVariables.z).
- `current_interval`: `SimpleInterval` — The current interval to zoom in.

**Returns:** `SimpleEvent` — A SimpleEvent containing the resulting interval after applying all zooms in the specified direction.

**Implementation Details:**
- Key calls: `SimpleEvent.from_data`, `self._zoom_interval`
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:128 (SemanticPositionDescription._apply_zoom)`

#### `SemanticPositionDescription.sample_point_from_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py:L164-L174`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/position_descriptions.py#L164-L174) (11 LOC)

```python
def sample_point_from_event(self, event: Event) -> tuple[float, float]
```

**Explanation:** Sample a 2D point from the given event by applying the zooms defined in the
semantic position description.

**Parameters:**
- `event`: `Event` — The event to sample from.

**Returns:** `tuple[float, float]` — A sampled 2D point as a tuple (y, z).

**Implementation Details:**
- Key calls: `event_circuit.sample`, `uniform_measure_of_simple_event`, `self._apply_zoom`, `event.bounding_box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:230 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:82 (door_from_body_in_world)`
