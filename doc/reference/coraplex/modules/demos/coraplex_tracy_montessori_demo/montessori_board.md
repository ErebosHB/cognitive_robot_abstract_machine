[Master Index](../../../../README.md) / [Package Guide (`coraplex`)](../../../README.md)

# Module `coraplex.demos.coraplex_tracy_montessori_demo.montessori_board`

- **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py) (539 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 7 classes, 0 top-level functions, 20 total functions/methods (19 active, 0 test-only, 1 unreferenced)

## Overview

Geometry extraction and collision-box decomposition for the Montessori shape-sorting board (`BoardResource`, `HoleShape`, `HoleOutline`, `HoleShapeClassifier`, `BoardHole`, `BoardGeometry`, `ShapeSortingBoard`). Slices the board lid STL mesh at mid-thickness with `trimesh`, classifies every inner cutout loop by vertex count, fill ratio, and aspect ratio, and tiles the lid into collision `Box` cells around all holes so MuJoCo physics does not seal holes with a convex hull.

> **Module docstring:** The Montessori shape-sorting board: its mesh, the holes cut through its lid, and the
body that stands it in a world.

The holes are not written down as constants. They are read off the board's own mesh by
slicing through its lid, so the holes a piece is sorted into are the holes the board
actually has.

## Contents

- **Classes:** [`BoardResource`](#class-boardresource) (0 methods), [`HoleShape`](#class-holeshape) (0 methods), [`HoleOutline`](#class-holeoutline) (5 methods), [`HoleShapeClassifier`](#class-holeshapeclassifier) (1 methods), [`BoardHole`](#class-boardhole) (0 methods), [`BoardGeometry`](#class-boardgeometry) (8 methods), [`ShapeSortingBoard`](#class-shapesortingboard) (6 methods)

## Classes

### Class `BoardResource`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L36-L45`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L36-L45) | **Bases:** `Enum` | **Class references:** 2 prod, 0 test

The files the board is built from.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HoleShape`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L51-L63`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L51-L63) | **Bases:** `StrEnum` | **Class references:** 8 prod, 0 test

The outline of a hole cut through the board's lid, which says which piece fits it.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HoleOutline`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L67-L130`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L67-L130) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

The closed outline of a hole where the lid is sliced through, in the board's own
frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `points` | `np.ndarray` | *(required)* | The ordered boundary points, shape `(n, 2)`. |

#### `HoleOutline.bounds`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L79-L93`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L79-L93) (15 LOC)

```python
@property
def bounds(self) -> PlanarBoundingBox
```

**Explanation:** The outline's bounding box.

**Returns:** `PlanarBoundingBox` — Returns `PlanarBoundingBox(float(minimum_x), float(minimum_y), float(maximum_x), float(maximum_y), HomogeneousTransformationMatrix())`.

**Implementation Details:**
- Key calls: `PlanarBoundingBox`, `float`, `HomogeneousTransformationMatrix`, `self.points.min`, `self.points.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 17, tests: 1)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:123 (HoleOutline.fill_ratio)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:130 (HoleOutline.aspect_ratio)`
- Test references: `test/coraplex_test/test_bowl_grasping.py:52 (split_off_rim)`

#### `HoleOutline.signed_area`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L96-L102`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L96-L102) (7 LOC)

```python
@property
def signed_area(self) -> float
```

**Explanation:** The area the outline encloses, by the shoelace formula, positive when its points
run counter-clockwise.

**Returns:** `float` — Returns `float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum() / 2)`.

**Implementation Details:**
- Key calls: `float`, `(x * np.roll(y, -1) - np.roll(x, -1) * y).sum`, `np.roll`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:115 (HoleOutline.centroid)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:114 (HoleOutline.centroid)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:123 (HoleOutline.fill_ratio)`

#### `HoleOutline.centroid`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L105-L116`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L105-L116) (12 LOC)

```python
@property
def centroid(self) -> Point2
```

**Explanation:** The point the enclosed area balances about, which for a triangle is not the
middle of its bounding box.

**Returns:** `Point2` — Returns `Point2(float(((x + x_next) * cross).sum() / (6 * self.signed_area)), float(((y + y_next) * cross).sum() / (6 * self.signed_area)))`.

**Implementation Details:**
- Key calls: `Point2`, `float`, `((x + x_next) * cross).sum`, `((y + y_next) * cross).sum`, `np.roll`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:286 (BoardGeometry.holes_through)`

#### `HoleOutline.fill_ratio`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L119-L123`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L119-L123) (5 LOC)

```python
@property
def fill_ratio(self) -> float
```

**Explanation:** How much of its bounding box the outline fills.

**Returns:** `float` — Returns `abs(self.signed_area) / self.bounds.area`.

**Implementation Details:**
- Key calls: `abs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:170 (HoleShapeClassifier.shape_of)`

#### `HoleOutline.aspect_ratio`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L126-L130`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L126-L130) (5 LOC)

```python
@property
def aspect_ratio(self) -> float
```

**Explanation:** How many times longer the outline's bounding box is than wide.

**Returns:** `float` — Returns `max(self.bounds.dimensions) / min(self.bounds.dimensions)`.

**Implementation Details:**
- Key calls: `max`, `min`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:172 (HoleShapeClassifier.shape_of)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:174 (HoleShapeClassifier.shape_of)`

### Class `HoleShapeClassifier`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L134-L176`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L134-L176) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 2 prod, 0 test

Tells a hole's shape from how its outline was tessellated, how much of its bounding
box it fills, and how elongated that box is.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circle_point_count` | `int` | `20` | An outline with more points than this is a circle: a circle is tessellated into far more boundary points than a straight-edged hole (65 against 9 to 13 in the mesh). |
| `triangle_fill_ratio` | `float` | `0.7` | An outline filling less of its bounding box than this is a triangle: a triangle fills at most half of it, a box-shaped hole all of it. |
| `slot_aspect_ratio` | `float` | `5.0` | An outline more elongated than this is the slot, which is about ten times as long as it is wide; every other hole is far squarer. |
| `rectangle_aspect_ratio` | `float` | `1.3` | A box-shaped outline more elongated than this is a rectangle rather than a square. |

#### `HoleShapeClassifier.shape_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L163-L176`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L163-L176) (14 LOC)

```python
def shape_of(self, *, outline: HoleOutline) -> HoleShape
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `outline`: `HoleOutline` — The outline of a hole.

**Returns:** `HoleShape` — What the hole is shaped like.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:285 (BoardGeometry.holes_through)`

### Class `BoardHole`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L180-L199`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L180-L199) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 4 prod, 0 test

One hole cut through the board's lid, in the board's own frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shape` | `HoleShape` | *(required)* | What the hole is shaped like. |
| `center` | `Point2` | *(required)* | Where the hole's area balances, which for the triangle is not the middle of its bounding box. |
| `bounds` | `PlanarBoundingBox` | *(required)* | The hole's bounding box. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `BoardGeometry`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L206-L348`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L206-L348) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

Everything the board's mesh says about the board.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lid_top` | `float` | *(required)* | Height of the lid's top surface above the board's own origin. |
| `bottom` | `float` | *(required)* | Height of the board's underside above its own origin, which is negative. |
| `holes` | `list[BoardHole]` | *(required)* | Every hole cut through the lid, from -y to +y. |
| `solid_parts` | `list[trimesh.Trimesh]` | *(required)* | Every part of the mesh other than the lid: the base, the walls and the compartment dividers, each of them a box. |
| `lid` | `trimesh.Trimesh` | *(required)* | The lid, the one part with holes through it. |

#### `BoardGeometry.from_mesh`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L238-L259`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L238-L259) (22 LOC)

```python
@classmethod
def from_mesh(cls, *, path: Path=BoardResource.MESH.value, classifier: HoleShapeClassifier=HoleShapeClassifier()) -> BoardGeometry
```

**Explanation:** Read the board off its mesh.

**Parameters:**
- `path`: `Path` = `BoardResource.MESH.value` — The mesh file.
- `classifier`: `HoleShapeClassifier` = `HoleShapeClassifier()` — What tells the holes' shapes apart.

**Returns:** `BoardGeometry` — The board's geometry.

**Implementation Details:**
- Key calls: `cls`, `float`, `min`, `cls.holes_through`, `trimesh.load(path).split`, `trimesh.load`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:365 (ShapeSortingBoard)`

#### `BoardGeometry.holes_through`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L262-L292`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L262-L292) (31 LOC)

```python
@staticmethod
def holes_through(*, lid: trimesh.Trimesh, classifier: HoleShapeClassifier) -> list[BoardHole]
```

**Explanation:** Extracts every hole cut through `lid` by taking a horizontal `trimesh` cross-section midway through its Z bounds (`(min_z + max_z) / 2`), converting each discrete 2D loop into a `HoleOutline`, discarding the outer perimeter (`rim` with maximum bounding-box area), classifying every remaining loop via `classifier.shape_of`, and returning `BoardHole` instances sorted from `-y` to `+y`.

**Contract (Docstring):** Slice the lid half way through its thickness and read every inner loop as a hole.

**Parameters:**
- `lid`: `trimesh.Trimesh` — The lid.
- `classifier`: `HoleShapeClassifier` — What tells the holes' shapes apart.

**Returns:** `list[BoardHole]` — The holes, from -y to +y.

**Implementation Details:**
- Key calls: `sorted`, `float`, `BoardHole`, `classifier.shape_of`, `max`, `HoleOutline`, `np.asarray`, `lid.section`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:256 (BoardGeometry.from_mesh)`

#### `BoardGeometry.height`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L295-L299`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L295-L299) (5 LOC)

```python
@property
def height(self) -> float
```

**Explanation:** How tall the board stands, from its underside to the top of its lid.

**Returns:** `float` — Returns `self.lid_top - self.bottom`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `BoardGeometry.lid_bottom`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L302-L306`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L302-L306) (5 LOC)

```python
@property
def lid_bottom(self) -> float
```

**Explanation:** Height of the lid's underside above the board's own origin.

**Returns:** `float` — Returns `float(self.lid.bounds[0][2])`.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:503 (ShapeSortingBoard.drawer_fronts)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:498 (ShapeSortingBoard.drawer_fronts)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:525 (ShapeSortingBoard.handles)`

#### `BoardGeometry.front`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L309-L313`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L309-L313) (5 LOC)

```python
@property
def front(self) -> float
```

**Explanation:** Where the lid ends on the robot's side, along the board's x.

**Returns:** `float` — Returns `float(self.lid.bounds[0][0])`.

**Implementation Details:**
- Key calls: `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:501 (ShapeSortingBoard.drawer_fronts)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:523 (ShapeSortingBoard.handles)`

#### `BoardGeometry.base`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L316-L320`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L316-L320) (5 LOC)

```python
@property
def base(self) -> trimesh.Trimesh
```

**Explanation:** The part the board stands on: the solid part with the largest footprint.

**Returns:** `trimesh.Trimesh` — Returns `max(self.solid_parts, key=lambda part: part.extents[0] * part.extents[1])`.

**Implementation Details:**
- Key calls: `max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:492 (ShapeSortingBoard.drawer_fronts)`

#### `BoardGeometry.hole_of_shape`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L322-L328`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L322-L328) (7 LOC)

```python
def hole_of_shape(self, *, shape: HoleShape) -> BoardHole
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `shape`: `HoleShape` — The shape asked for.

**Returns:** `BoardHole` — The first hole of `shape`, in the order the holes are read off the mesh.

**Implementation Details:**
- Key calls: `next`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:482 (ShapeSortingPlan.release_pose_over)`

#### `BoardGeometry.compartments`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L330-L348`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L330-L348) (19 LOC)

```python
def compartments(self) -> list[SimpleInterval]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[SimpleInterval]` — The stretch along y each compartment under the lid spans, between two walls or dividers, from -y to +y.

**Implementation Details:**
- Key calls: `SimpleInterval.from_data`, `zip`, `sorted`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:507 (ShapeSortingBoard.drawer_fronts)`, `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:529 (ShapeSortingBoard.handles)`

### Class `ShapeSortingBoard`

**Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L355-L539`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L355-L539) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

The board as a body: its mesh to look at, and boxes to collide with.

MuJoCo collides with the convex hull of a mesh, which would close every hole, so the
collision geometry is built from boxes instead: every solid part of the mesh is a box
already, and the lid is tiled into boxes around its holes. The compartments are
closed towards the robot by a drawer front each, with a handle.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `geometry` | `BoardGeometry` | `field(default_factory=BoardGeometry.from_mesh)` | The board, as read off its mesh. |
| `color` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=1.0, green=0.32, blue=0.0))` | Colour the board is drawn in, the orange measured off the real board (hue 19). |
| `drawer_color` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=0.85, green=0.27, blue=0.0))` | Colour the drawer fronts are drawn in, a shade darker than the board so they read apart. |
| `handle_color` | `Color` | `field(default_factory=lambda: Color.from_rgba(red=0.5, green=0.5, blue=0.5))` | Colour the drawer handles are drawn in. |
| `drawer_front_thickness` | `float` | `0.006` | How thick a drawer's front is, filling the gap the mesh leaves in front of each compartment. |
| `handle_scale` | `Scale` | `field(default_factory=lambda: Scale(0.015, 0.03, 0.015))` | Size of a drawer's handle. |
| `minimum_cell_size` | `float` | `0.0001` | Narrowest cell the lid's collision grid keeps; anything narrower is a sliver where two hole edges almost coincide. |

#### `ShapeSortingBoard.body`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L409-L427`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L409-L427) (19 LOC)

```python
def body(self, *, name: PrefixedName) -> Body
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `PrefixedName` — What the body is called.

**Returns:** `Body` — The board's body.

**Implementation Details:**
- Key calls: `Body`, `ShapeCollection`, `Mesh.from_file`, `str`, `self.handles`, `self.box_around`, `self.lid_around_its_holes`, `self.copy_of`, `self.drawer_fronts`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `coraplex/demos/coraplex_tracy_montessori_demo/demo.py:359 (MontessoriScene._stand_the_board)`

#### `ShapeSortingBoard.box_around`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L429-L441`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L429-L441) (13 LOC)

```python
def box_around(self, *, part: trimesh.Trimesh) -> Box
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `part`: `trimesh.Trimesh` — A part of the mesh that is a box.

**Returns:** `Box` — That box.

**Implementation Details:**
- Key calls: `Box`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:423 (ShapeSortingBoard.body)`

#### `ShapeSortingBoard.lid_around_its_holes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L443-L486`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L443-L486) (44 LOC)

```python
def lid_around_its_holes(self) -> list[Box]
```

**Explanation:** Decomposes the board's perforated lid into non-overlapping collision `Box` primitives so MuJoCo does not convex-hull over the holes. Collects all sorted X and Y partition edges from the lid bounds and every hole's bounding box, forms grid cells above `minimum_cell_size`, filters out cells whose center lies inside any hole's `simple_event`, and emits a `Box` spanning `[bottom, top]` for each solid cell.

**Contract (Docstring):** Tile the lid into boxes, leaving the bounding box of every hole open.

The lid is cut into a grid at every edge of every hole's bounding box; a grid cell
either lies inside a hole and stays open, or outside all of them and becomes a box.

**Returns:** `list[Box]` — The lid's boxes.

**Implementation Details:**
- Key calls: `Box`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `any`, `hole.bounds.simple_event.contains`, `float`, `PlanarBoundingBox`, `HomogeneousTransformationMatrix`, `zip`, `sorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:424 (ShapeSortingBoard.body)`

#### `ShapeSortingBoard.drawer_fronts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L488-L508`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L488-L508) (21 LOC)

```python
def drawer_fronts(self) -> list[Box]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Box]` — A drawer front closing each compartment on the robot's side.

**Implementation Details:**
- Key calls: `Box`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `compartment.center`, `self.geometry.compartments`, `float`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:414 (ShapeSortingBoard.body)`

#### `ShapeSortingBoard.handles`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L510-L530`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L510-L530) (21 LOC)

```python
def handles(self) -> list[Box]
```

**Explanation:** A handle in the middle of each drawer front.

Handles are only drawn: an arm reaching past the board catches on them otherwise,
and nothing in the demo opens a drawer.

**Returns:** `list[Box]` — The handles.

**Implementation Details:**
- Key calls: `Box`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `compartment.center`, `self.geometry.compartments`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:420 (ShapeSortingBoard.body)`

#### `ShapeSortingBoard.copy_of`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:L533-L539`](../../../../../../coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py#L533-L539) (7 LOC)

```python
@staticmethod
def copy_of(*, box: Box) -> Box
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `box`: `Box` — A box of the board's visual geometry.

**Returns:** `Box` — A second box like `box`, so the visual and the collision geometry do not share a shape.

**Implementation Details:**
- Key calls: `Box`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within coraplex (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `coraplex/demos/coraplex_tracy_montessori_demo/montessori_board.py:425 (ShapeSortingBoard.body)`
