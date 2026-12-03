[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.part_whole.furniture_parts`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py) (263 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 11 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines part-whole mixins for structural furniture and container components (`HasApertures` with geometry-removing aperture mounting, `HasDrawers`, `HasShelfLayers`, `HasDoors`, `HasHandle`, `HasLegs`, `HasRim`, etc.) together with specialized grasp strategies where applicable.

> **Module docstring:** Mixins for each kind of structural part of furniture and containers, such as doors, legs
or a rim.

## Contents

- **Classes:** [`HasApertures`](#class-hasapertures) (0 methods), [`HasDrawers`](#class-hasdrawers) (0 methods), [`HasShelfLayers`](#class-hasshelflayers) (0 methods), [`HasDoors`](#class-hasdoors) (0 methods), [`HasHandle`](#class-hashandle) (1 methods), [`HasRim`](#class-hasrim) (2 methods), [`HasHandles`](#class-hashandles) (0 methods), [`HasLegs`](#class-haslegs) (0 methods), [`HasSink`](#class-hassink) (0 methods), [`HasCabinets`](#class-hascabinets) (0 methods), [`HasCounterTop`](#class-hascountertop) (0 methods)

## Classes

### Class `HasApertures`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L50-L68`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L50-L68) | **Bases:** `HasRootBody`, `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 2 test

A mixin class for semantic annotations that have apertures.

An aperture is an opening through this annotation's material, so mounting one
removes its volume from the annotation's collision and visual geometry.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `apertures` | `list[Aperture]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship(removes_part_geometry_from_whole=True).as_dict())` | The apertures of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasDrawers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L72-L85`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L72-L85) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 7 prod, 0 test

A mixin class for semantic annotations that have drawers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `drawers` | `list[Drawer]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The drawers of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasShelfLayers`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L89-L102`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L89-L102) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have shelf layers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shelf_layers` | `list[ShelfLayer]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The shelf layers of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasDoors`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L106-L119`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L106-L119) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 11 prod, 0 test

A mixin class for semantic annotations that have doors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `doors` | `list[Door]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The doors of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasHandle`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L123-L144`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L123-L144) | **Bases:** `IsGraspable`, `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 9 prod, 0 test

A mixin class for semantic annotations that have a handle, and are grasped at it
when they have one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `handle` | `Handle \| None` | `field(default=None, metadata=IsPartWholeRelationship().as_dict())` | The handle of the semantic annotation. |

#### `HasHandle.grasped_part`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L137-L144`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L137-L144) (8 LOC)

```python
def grasped_part(self) -> IsGraspable
```

**Explanation:** Implementation defined in source.

**Returns:** `IsGraspable` — The handle; without a handle, the part the annotation is grasped at otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().grasped_part`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasped_part) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasped_part`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:562 (test_the_grasped_part_of_an_object_with_a_handle_is_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:573 (test_an_object_without_its_handle_is_grasped_as_it_offers_otherwise)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1038 (test_a_bowl_is_grasped_at_its_rim)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1045 (test_a_bowl_without_a_rim_is_grasped_as_a_whole)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:155 (test_bolt_grasp_candidates_delegate_to_bolt_head)`

### Class `HasRim`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L148-L176`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L148-L176) | **Bases:** `HasDrawnGraspsByDefault`, `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 4 prod, 0 test

A mixin class for open containers that have a rim, and are grasped at it when they
have one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rim` | `Rim \| None` | `field(default=None, metadata=IsPartWholeRelationship().as_dict())` | The rim of the container. |

#### `HasRim.grasped_part`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L162-L169`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L162-L169) (8 LOC)

```python
def grasped_part(self) -> IsGraspable
```

**Explanation:** Implementation defined in source.

**Returns:** `IsGraspable` — The rim; without a rim, the part the annotation is grasped at otherwise.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().grasped_part`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasped_part) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 5)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasped_part`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:562 (test_the_grasped_part_of_an_object_with_a_handle_is_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:573 (test_an_object_without_its_handle_is_grasped_as_it_offers_otherwise)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1038 (test_a_bowl_is_grasped_at_its_rim)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1045 (test_a_bowl_without_a_rim_is_grasped_as_a_whole)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:155 (test_bolt_grasp_candidates_delegate_to_bolt_head)`

#### `HasRim.grasp_strategy`

- **Kind:** `classproperty` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L172-L176`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L172-L176) (5 LOC)

```python
@classproperty
def grasp_strategy(cls) -> GraspStrategy
```

**Explanation:** Class-level property returning `PinchTheTopOfAWall()`.

**Returns:** `GraspStrategy` — Pinching the top of the container's own wall, as its rim would be.

**Implementation Details:**
- Key calls: `PinchTheTopOfAWall`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.grasp_strategy`

### Class `HasHandles`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L180-L193`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L180-L193) | **Bases:** `HasRootBody`, `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that may have more than one handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `handles` | `list[Handle]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The handles of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasLegs`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L197-L210`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L197-L210) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 3 prod, 0 test

A mixin class for semantic annotations that have legs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `legs` | `list[Leg]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The legs of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasSink`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L214-L225`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L214-L225) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that have a sink.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `sink` | `Sink \| None` | `field(default=None, metadata=IsPartWholeRelationship().as_dict())` | The sink of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCabinets`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L229-L242`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L229-L242) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations built from cabinets.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cabinets` | `list[Cabinet]` | `field(default_factory=list, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The cabinets the semantic annotation is built from. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasCounterTop`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:L246-L263`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py#L246-L263) | **Bases:** `HasParts`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 2 prod, 0 test

A mixin class for semantic annotations that carry a counter top.

Distinct from `HasSupportingSurface`, which is the bare region something can
be put on: this is the worktop as a thing in its own right, which is what a scan
sees and what in turn carries the sink.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `counter_top` | `CounterTop` | `field(default=None, hash=False, kw_only=True, metadata=IsPartWholeRelationship().as_dict())` | The counter top of the semantic annotation. |

*No methods defined directly on this class (pure data/enum/marker class).*
