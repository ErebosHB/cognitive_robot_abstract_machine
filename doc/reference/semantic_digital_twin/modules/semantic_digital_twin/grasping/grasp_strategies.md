[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.grasping.grasp_strategies`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py) (333 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 10 classes, 0 top-level functions, 10 total functions/methods (10 active, 0 test-only, 0 unreferenced)

## Overview

Defines shape-based grasp generation strategies (including `PinchAWall` and other geometric families) that compute object-relative grasp geometry and wall-thickness/depth units from an annotation's mesh surface.

> **Module docstring:** Where an object of a kind of shape may be grasped, reusable by every annotation of that
shape.

## Contents

- **Classes:** [`GraspStrategy`](#class-graspstrategy) (2 methods), [`SurfaceGraspStrategy`](#class-surfacegraspstrategy) (3 methods), [`GraspBetweenHeights`](#class-graspbetweenheights) (1 methods), [`GraspFromAnySide`](#class-graspfromanyside) (1 methods), [`AxialGraspStrategy`](#class-axialgraspstrategy) (1 methods), [`GraspABar`](#class-graspabar) (0 methods), [`GraspAcrossTheLength`](#class-graspacrossthelength) (0 methods), [`PinchAWall`](#class-pinchawall) (1 methods), [`PinchARim`](#class-pincharim) (0 methods), [`PinchTheTopOfAWall`](#class-pinchthetopofawall) (1 methods)

## Classes

### Class `GraspStrategy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L35-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L35-L66) | **Bases:** `Generic[GraspT]`, `SubClassSafeGeneric`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 12 prod, 2 test

Where an object may be grasped, as conditions on one kind of
`semantic_digital_twin.grasping.object_relative_grasp.ObjectRelativeGrasp`.

#### `GraspStrategy.statement`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L41-L55`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L41-L55) (15 LOC)

```python
def statement(self, graspable: IsGraspable, result_pattern: Callable[[], Match[GraspResult]] | None=None) -> Match[GraspT]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object grasped.
- `result_pattern`: `Callable[[], Match[GraspResult]] | None` = `None` — Builds the pattern of the result the grasps are to have had, such as `GraspResult.lifting_pattern`; any result when `None`.

**Returns:** `Match[GraspT]` — The statement of where this strategy allows the object to be grasped.

**Implementation Details:**
- Key calls: `grasp.where`, `self.conditions`, `grasp_type.any_pattern`, `result_pattern`, `self.get_type_of_generic_parameter`
- Raises: `NoGraspGeometry` (If the object has no shape to measure.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 17)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:479 (IsGraspable.drawn_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:318 (test_bowl_grasps_approach_from_above)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:329 (test_bowl_grasp_fingers_close_across_the_rim_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:344 (test_bowl_grasps_close_on_the_middle_of_the_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:363 (test_a_wall_is_pinched_as_deep_as_asked)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:378 (test_a_wall_is_pinched_as_tilted_and_turned_as_asked)` (+12 more)

#### `GraspStrategy.conditions`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L58-L66`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L58-L66) (9 LOC)

```python
@abstractmethod
def conditions(self, grasp: Match[GraspT], graspable: IsGraspable) -> list[ConditionType]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `grasp`: `Match[GraspT]` — The grasp of a statement.
- `graspable`: `IsGraspable` — The object grasped.

**Returns:** `list[ConditionType]` — The conditions every grasp of this strategy must satisfy.

**Implementation Details:**
- Raises: `NoGraspGeometry` (If the object has no shape to measure.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.conditions`, `semantic_digital_twin.grasping.grasp_strategies.AxialGraspStrategy.conditions`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:55 (GraspStrategy.statement)`

### Class `SurfaceGraspStrategy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L73-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L73-L137) | **Bases:** `GraspStrategy[SurfaceGrasp]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Where on its surface an object may be grasped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=0.5))` | The depths to close the fingers at, as fractions of `depth_unit`, the upper one excluded. |
| `yaw` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=2 * math.pi))` | The yaws to approach from, in radians, the upper one excluded. |
| `pitch` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=1.2))` | How far the approach may tilt off vertical, in radians, the upper bound excluded. |
| `roll` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=-math.pi / 4, upper=math.pi / 4))` | The rolls to close the fingers at, in radians, the upper one excluded. |

#### `SurfaceGraspStrategy.conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L103-L120`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L103-L120) (18 LOC)

```python
def conditions(self, grasp: Match[SurfaceGrasp], graspable: IsGraspable) -> list[ConditionType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `grasp`: `Match[SurfaceGrasp]` — The grasp of a statement.
- `graspable`: `IsGraspable` — The object grasped.

**Returns:** `list[ConditionType]` — The conditions every grasp of this strategy must satisfy.

**Implementation Details:**
- Key calls: `self.depth_unit`, `self.grasped_heights`, `graspable.grasp_surface`
- Raises: `NoGraspGeometry` (If the object has no shape to measure.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.grasping.grasp_strategies.GraspStrategy.conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.grasping.grasp_strategies.GraspStrategy.conditions`

#### `SurfaceGraspStrategy.grasped_heights`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L123-L128`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L123-L128) (6 LOC)

```python
@abstractmethod
def grasped_heights(self, surface: trimesh.Trimesh) -> Bounds[float]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `surface`: `trimesh.Trimesh` — The object's grasp surface, in its root body's frame.

**Returns:** `Bounds[float]` — The heights the object may be grasped at, as fractions of the grasp surface's bounding box from its bottom to its top, the upper one excluded.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.grasping.grasp_strategies.GraspBetweenHeights.grasped_heights`, `semantic_digital_twin.grasping.grasp_strategies.PinchTheTopOfAWall.grasped_heights`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:107 (SurfaceGraspStrategy.conditions)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:271 (PinchAWall.depth_unit)`

#### `SurfaceGraspStrategy.depth_unit`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L131-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L131-L137) (7 LOC)

```python
@abstractmethod
def depth_unit(self, *, graspable: IsGraspable, surface: trimesh.Trimesh) -> float
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `graspable`: `IsGraspable` — The object grasped.
- `surface`: `trimesh.Trimesh` — The object's grasp surface, in its root body's frame.

**Returns:** `float` — The length the depths are fractions of, in meters.

**Implementation Details:**
- Raises: `NoGraspGeometry` (If the object has no shape to measure it on.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.grasping.grasp_strategies.GraspFromAnySide.depth_unit`, `semantic_digital_twin.grasping.grasp_strategies.PinchAWall.depth_unit`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:108 (SurfaceGraspStrategy.conditions)`

### Class `GraspBetweenHeights`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L141-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L141-L155) | **Bases:** `SurfaceGraspStrategy`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

A strategy that grasps an object between two fixed heights.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `height` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.05, upper=0.95))` | The heights to grasp at, as fractions of the grasp surface's bounding box from its bottom to its top, the upper one excluded. |

#### `GraspBetweenHeights.grasped_heights`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L154-L155`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L154-L155) (2 LOC)

```python
def grasped_heights(self, surface: trimesh.Trimesh) -> Bounds[float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `surface`: `trimesh.Trimesh` — The object's grasp surface, in its root body's frame.

**Returns:** `Bounds[float]` — The heights the object may be grasped at, as fractions of the grasp surface's bounding box from its bottom to its top, the upper one excluded.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.grasped_heights) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.grasped_heights`

### Class `GraspFromAnySide`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L159-L169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L159-L169) | **Bases:** `GraspBetweenHeights` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Grasp a solid object from any side, closing on it up to half its narrower horizontal
extent deep.

#### `GraspFromAnySide.depth_unit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L165-L169`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L165-L169) (5 LOC)

```python
def depth_unit(self, *, graspable: IsGraspable, surface: trimesh.Trimesh) -> float
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `graspable`: `IsGraspable` — The object grasped.
- `surface`: `trimesh.Trimesh` — The object's grasp surface, in its root body's frame.

**Returns:** `float` — The narrower horizontal extent of the grasp surface.

**Implementation Details:**
- Key calls: `float`, `min`
- Raises: `NoGraspGeometry` (If the object has no shape to measure it on.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.depth_unit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.depth_unit`

### Class `AxialGraspStrategy`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L176-L206`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L176-L206) | **Bases:** `GraspStrategy[AxialGrasp]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Where along its axis, and from which side around it, an elongated object may be
grasped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=1.0))` | Where along the axis to close the gripper, as fractions of the axis from its lower end to its upper end, both included. |
| `angle` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=2 * math.pi))` | How far the approach may be turned about the axis, in radians, both included; equal bounds fix the side the object is approached from. |

#### `AxialGraspStrategy.conditions`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L198-L206`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L198-L206) (9 LOC)

```python
def conditions(self, grasp: Match[AxialGrasp], graspable: IsGraspable) -> list[ConditionType]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `grasp`: `Match[AxialGrasp]` — The grasp of a statement.
- `graspable`: `IsGraspable` — The object grasped.

**Returns:** `list[ConditionType]` — The conditions every grasp of this strategy must satisfy.

**Implementation Details:**
- Raises: `NoGraspGeometry` (If the object has no shape to measure.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.grasping.grasp_strategies.GraspStrategy.conditions) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.grasping.grasp_strategies.GraspStrategy.conditions`

### Class `GraspABar`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L210-L218`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L210-L218) | **Bases:** `AxialGraspStrategy` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Grasp a thin, elongated part, such as a handle, around its bar, from any side and
away from the ends of the bar.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.1, upper=0.9))` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GraspAcrossTheLength`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L222-L232`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L222-L232) | **Bases:** `AxialGraspStrategy` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Grasp a flat, elongated object lying on its side, such as cutlery, from above,
closing across its length.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `position` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.2, upper=0.8))` |  |
| `angle` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=0.0))` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PinchAWall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L239-L291`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L239-L291) | **Bases:** `SurfaceGraspStrategy`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Pinch the thin upright wall of an object, such as an open container, from above,
closing across the wall.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.25, upper=0.75))` |  |
| `pitch` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.0, upper=0.5))` |  |
| `roll` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=-math.pi / 8, upper=math.pi / 8))` |  |
| `number_of_directions` | `int` | `12` | In how many directions around the object the wall's thickness is measured. |

#### `PinchAWall.depth_unit`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L258-L291`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L258-L291) (34 LOC)

```python
def depth_unit(self, *, graspable: IsGraspable, surface: trimesh.Trimesh) -> float
```

**Explanation:** Estimates a container wall's thickness by casting `self.number_of_directions` horizontal rays outward from the horizontal center of `surface.bounds` at the midpoint of `self.grasped_heights(surface)` using `trimesh.ray.ray_triangle.RayMeshIntersector` (exact ray-triangle intersection, since Embree misses the outer wall). Takes `distances[1] - distances[0]` for every ray hitting both inner and outer walls and returns the median thickness, raising `NoGraspGeometry` if no ray hits two surfaces.

**Contract (Docstring):** Cast rays outward from the middle of the grasp surface, halfway between the
grasped heights, and take the distance between the first two surfaces each ray
passes, the inside and the outside of the wall.

**Parameters:**
- `graspable`: `IsGraspable` — The object grasped.
- `surface`: `trimesh.Trimesh` — The object's grasp surface, in its root body's frame.

**Returns:** `float` — The median thickness of the wall over the directions that hit it.

**Implementation Details:**
- Key calls: `float`, `np.median`, `NoGraspGeometry`, `range`, `len`, `np.sort`, `np.linalg.norm`, `thicknesses.append`, `intersector.intersects_location`, `np.tile` (+7 more)
- Raises: `NoGraspGeometry` (If no direction hits a wall.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.depth_unit) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.depth_unit`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:347 (test_bowl_grasps_close_on_the_middle_of_the_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:364 (test_a_wall_is_pinched_as_deep_as_asked)`

### Class `PinchARim`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L295-L303`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L295-L303) | **Bases:** `PinchAWall`, `GraspBetweenHeights` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Pinch a rim, the upper edge of an open container's wall, between two heights of the
rim itself.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `height` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.25, upper=0.75))` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PinchTheTopOfAWall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L307-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L307-L333) | **Bases:** `PinchAWall` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Pinch the top of an open container's wall, as a rim would be pinched, when the rim
is not a part of its own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rim_depth` | `float` | `0.02` | How far below the container's highest point its rim reaches, in meters. |
| `rim_fraction` | `Bounds[float]` | `field(default_factory=lambda: Bounds(lower=0.25, upper=0.75))` | How far below the highest point to pinch, as fractions of `rim_depth`. |

#### `PinchTheTopOfAWall.grasped_heights`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:L325-L333`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py#L325-L333) (9 LOC)

```python
def grasped_heights(self, surface: trimesh.Trimesh) -> Bounds[float]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `surface`: `trimesh.Trimesh` — The object's grasp surface, in its root body's frame.

**Returns:** `Bounds[float]` — The heights between the two fractions of the top `rim_depth`.

**Implementation Details:**
- Key calls: `Bounds`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.grasped_heights) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.grasping.grasp_strategies.SurfaceGraspStrategy.grasped_heights`
