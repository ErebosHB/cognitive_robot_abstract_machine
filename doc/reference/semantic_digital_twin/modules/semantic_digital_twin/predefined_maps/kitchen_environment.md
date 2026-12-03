[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.predefined_maps.kitchen_environment`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py) (2630 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 13 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Defines `KitchenEnvironment` and its parametric sub-models (`WallStrip`, `WindowRecess`, `KitchenWindowWall`, `KitchenSofa`, etc.) to procedurally generate a richly annotated multi-room apartment (`kitchen`, `living_room`, `bed_room`, `office`) complete with articulated cabinets, fridge, doors, drawers, window recesses, sofa, dining/coffee tables, and polygonal `Floor`/`Room` annotations.

> **Module docstring:** A predefined kitchen environment and the parts it is built from, such as its window walls and sofa.

## Contents

- **Classes:** [`MaximumSpeed`](#class-maximumspeed) (0 methods), [`WindowWallPart`](#class-windowwallpart) (0 methods), [`WindowWallResource`](#class-windowwallresource) (0 methods), [`WallProfile`](#class-wallprofile) (1 methods), [`WallStrip`](#class-wallstrip) (1 methods), [`WindowRecess`](#class-windowrecess) (1 methods), [`KitchenWindowWall`](#class-kitchenwindowwall) (1 methods), [`SofaProfilePoint`](#class-sofaprofilepoint) (0 methods), [`SofaProfile`](#class-sofaprofile) (1 methods), [`SofaResource`](#class-sofaresource) (0 methods), [`KitchenSofa`](#class-kitchensofa) (1 methods), [`KitchenMeasurements`](#class-kitchenmeasurements) (0 methods), [`KitchenEnvironment`](#class-kitchenenvironment) (7 methods)

## Classes

### Class `MaximumSpeed`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L75-L94`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L75-L94) | **Bases:** `FloatEnum` | **Class references:** 2 prod, 0 test

The speed limits of the kitchen's movable parts.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WindowWallPart`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L98-L126`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L98-L126) | **Bases:** `StrEnum` | **Class references:** 8 prod, 0 test

Named bodies and window bays in the predefined kitchen wall.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WindowWallResource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L129-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L129-L137) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Cache categories for generated wall geometry.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WallProfile`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L142-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L142-L166) | **Decorators:** `@dataclass` | **Class references:** 9 prod, 0 test

A face coordinate varying linearly along the wall in root coordinates.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `coordinate_at_reference` | `float` | *(required)* | Face coordinate at the reference position in metres. |
| `along_wall_slope` | `float` | `0.0` | Coordinate change per metre along root Y. |
| `reference_y` | `float` | `-1.0` | Along-wall reference position in metres. |

#### `WallProfile.coordinate_at`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L160-L166`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L160-L166) (7 LOC)

```python
def coordinate_at(self, along_wall_y: float) -> float
```

**Explanation:** Return the face coordinate at an along-wall position.

**Parameters:**
- `along_wall_y`: `float`

**Returns:** `float` — Returns `self.coordinate_at_reference + self.along_wall_slope * (along_wall_y - self.reference_y)`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:206 (WallStrip.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:205 (WallStrip.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:201 (WallStrip.create_in_world)`

### Class `WallStrip`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L170-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L170-L220) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

A solid wall-mounted strip bounded by fitted front, top and bottom faces.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `front` | `WallProfile` | *(required)* | Root X coordinate of the exposed face. |
| `top` | `WallProfile` | *(required)* | Root Z coordinate of the top face. |
| `bottom` | `WallProfile` | *(required)* | Root Z coordinate of the bottom face. |

#### `WallStrip.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L188-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L188-L220) (33 LOC)

```python
def create_in_world(self, world: World, name: WindowWallPart, wall: KitchenWindowWall) -> WallPanel
```

**Explanation:** Constructs a closed `WallPanel` solid spanning from `wall.start_y` to `wall.end_y` between `self.front` and `wall.interior_x` in X and `self.bottom` to `self.top` in Z. It computes the eight corner vertices, builds their `trimesh` convex hull saved under `wall.geometry_directory`, wraps it in a `SemanticAnnotationWithRootSpecification` for `WallPanel`, and spawns it into `world`.

**Contract (Docstring):** Add a closed collision and visual solid backed by the wall plane.

**Parameters:**
- `world`: `World`
- `name`: `WindowWallPart`
- `wall`: `KitchenWindowWall`

**Returns:** `WallPanel`

**Implementation Details:**
- Key calls: `specification.spawn`, `SemanticAnnotationWithRootSpecification`, `BodySpecification`, `ShapeCollection`, `Mesh.from_trimesh`, `trimesh.points.PointCloud`, `self.front.coordinate_at`, `self.bottom.coordinate_at`, `self.top.coordinate_at`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:387 (KitchenWindowWall.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:393 (KitchenWindowWall.create_in_world)`

### Class `WindowRecess`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L225-L292`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L225-L292) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

An observed window bay with a sill and a closed recessed panel.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `WindowWallPart` | *(required)* | Stable name of the window bay. |
| `start_y` | `float` | *(required)* | First opening edge along root Y in metres. |
| `end_y` | `float` | *(required)* | Last opening edge along root Y in metres. |
| `sill_top` | `float` | *(required)* | Sill top above the registered floor in metres. |
| `opening_top` | `float` | `2.96` | Upper recess boundary above the floor in metres. |

#### `WindowRecess.add_to_wall`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L251-L292`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L251-L292) (42 LOC)

```python
def add_to_wall(self, world: World, wall: Wall, model: KitchenWindowWall) -> None
```

**Explanation:** Cuts a window opening into `wall` and populates it with translucent glass and sill geometry in `world`. It creates an `Aperture` region spanning the recess height and width and attaches it to `wall` via `wall.add(part=aperture)`, then spawns two `WallPanel` bodies for the semi-transparent blue glass pane (`Color(0.55, 0.75, 0.9, 0.3)`) and the protruding window sill.

**Contract (Docstring):** Cut the window recess and add its sill and closed collision panel.

**Parameters:**
- `world`: `World`
- `wall`: `Wall`
- `model`: `KitchenWindowWall`

**Returns:** `None`

**Implementation Details:**
- Key calls: `WallPanel.create_with_new_body_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale`, `Color`, `wall.add`, `Aperture.create_with_new_region_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:386 (KitchenWindowWall.create_in_world)`

### Class `KitchenWindowWall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L297-L394`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L297-L394) | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

The lab's window wall with recessed bays and projecting lower features.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interior_x` | `float` | `4.986` | Observed main room-facing wall plane in metres. |
| `start_y` | `float` | `-2.51` | Existing wall endpoint beside the kitchen run in metres. |
| `end_y` | `float` | `5.58` | Wall endpoint overlapping the existing curved corner in metres. |
| `height` | `float` | `3.0` | Retained nominal wall height in metres. |
| `panel_front_x` | `float` | `5.129` | Observed window-assembly depth used for closed collision panels in metres. |
| `backing_thickness` | `float` | `0.05` | Nominal wall material behind the window-assembly plane in metres. |
| `panel_thickness` | `float` | `0.01` | Nominal closed window-panel thickness in metres. |
| `sill_front_x` | `float` | `4.945` | Observed roomward sill edge in metres. |
| `sill_thickness` | `float` | `0.02` | Approximate sill slab thickness in metres. |
| `windows` | `tuple[WindowRecess, ...]` | `field(default_factory=lambda: (WindowRecess(WindowWallPart.FIRST_WINDOW, -2.37, -0.205, 0.619), WindowRecess(WindowWallPart.SECOND_WINDOW, 0.374, 2.542, 0.615), WindowRecess(WindowWallPart.THIRD_WINDOW, 3.124, 5.3, 0.611)))` | Observed window-bay boundaries and sill levels. |
| `cable_channel` | `WallStrip` | `field(default_factory=lambda: WallStrip(front=WallProfile(4.9200427, -0.004738043), top=WallProfile(0.2490889, -0.00202302), bottom=WallProfile(0.08430169, -0.00269785)))` | Fitted channel faces extended along the wall. |
| `lower_strip_front` | `WallProfile` | `field(default_factory=lambda: WallProfile(4.94318739, -0.00433279))` | Observed face of the exposed strip below the channel. |
| `geometry_directory` | `Path` | `field(default_factory=lambda: create_cache_dir(WindowWallResource.GEOMETRY))` | Persistent directory for generated collision and visual meshes. |

#### `KitchenWindowWall.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L371-L394`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L371-L394) (24 LOC)

```python
def create_in_world(self, world: World) -> Wall
```

**Explanation:** Add the windowed wall and its fixed surface-mounted features.

**Parameters:**
- `world`: `World`

**Returns:** `Wall` — Returns `wall`.

**Implementation Details:**
- Key calls: `lower_strip.create_in_world`, `WallStrip`, `WallProfile`, `self.cable_channel.create_in_world`, `window.add_to_wall`, `Wall.create_with_new_body_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:965 (KitchenEnvironment._build_environment_walls)`

### Class `SofaProfilePoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L399-L411`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L399-L411) | **Decorators:** `@dataclass` | **Class references:** 50 prod, 0 test

A depth and floor-relative height on an upholstered side profile.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth` | `float` | *(required)* | Coordinate along the sofa's local depth axis. |
| `height` | `float` | *(required)* | Height above the room floor. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SofaProfile`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L415-L436`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L415-L436) | **Decorators:** `@dataclass` | **Class references:** 8 prod, 0 test

A convex upholstery profile extruded across a specified width interval.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `points` | `list[SofaProfilePoint]` | *(required)* | Observed profile corners in depth and floor-relative height. |

#### `SofaProfile.create_mesh`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L425-L436`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L425-L436) (12 LOC)

```python
def create_mesh(self, minimum_width: float, maximum_width: float, origin_height: float) -> trimesh.Trimesh
```

**Explanation:** Create a closed solid expressed relative to the sofa body origin.

**Parameters:**
- `minimum_width`: `float`
- `maximum_width`: `float`
- `origin_height`: `float`

**Returns:** `trimesh.Trimesh` — Returns `trimesh.points.PointCloud(vertices).convex_hull`.

**Implementation Details:**
- Key calls: `trimesh.points.PointCloud`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:630 (KitchenSofa.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:635 (KitchenSofa.create_in_world)`

### Class `SofaResource`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L439-L444`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L439-L444) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

Persistent geometry resource category for the kitchen sofa.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KitchenSofa`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L448-L671`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L448-L671) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

A sofa with two seat cushions, two back cushions and solid armrests.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `origin_height` | `float` | `0.34` | Retained sofa body origin height above the floor. |
| `width` | `float` | `1.68` | Retained outer width across the armrests. |
| `depth` | `float` | `0.94` | Retained base depth, excluding the observed front cushion overhang. |
| `base_height` | `float` | `0.29` | Top of the conservative solid lower frame. |
| `back_support_front` | `float` | `0.2` | Front of the conservative backing beneath the back cushions. |
| `back_support_height` | `float` | `0.4` | Top of the conservative backing beneath the back cushions. |
| `arm_width` | `float` | `0.14` | Width of each armrest. |
| `cushion_gap` | `float` | `0.012` | Separation between the two seat and back cushions. |
| `seat_surface_depth` | `float` | `0.4` | Depth of the semantic seating support patch. |
| `seat_surface_width_margin` | `float` | `0.05` | Inset of the seating support patch from each inner arm face. |
| `seat_surface_center_depth` | `float` | `-0.12` | Centre of the seating support patch along the sofa depth axis. |
| `seat_surface_height` | `float` | `0.435` | Floor-relative height of the seating support patch centre. |
| `seat_surface_slope` | `float` | `0.075` | Seating support height decrease per metre toward the back. |
| `seat_surface_thickness` | `float` | `0.005` | Thickness of the virtual seating support region. |
| `geometry_directory` | `Path` | `field(default_factory=lambda: create_cache_dir(SofaResource.GEOMETRY))` | Persistent directory for the sofa's generated visual and collision mesh. |
| `seat` | `SofaProfile` | `field(default_factory=lambda: SofaProfile([SofaProfilePoint(-0.5, 0.28), SofaProfilePoint(-0.5, 0.35), SofaProfilePoint(-0.48, 0.41), SofaProfilePoint(-0.44, 0.44), SofaProfilePoint(-0.36, 0.453), SofaProfilePoint(-0.25, 0.444), SofaProfilePoint(-0.15, 0.435), SofaProfilePoint(-0.05, 0.428), SofaProfilePoint(0.05, 0.421), SofaProfilePoint(0.18, 0.406), SofaProfilePoint(0.2, 0.28)]))` | Rounded front and gently sloping upper surface of each seat cushion. |
| `arm` | `SofaProfile` | `field(default_factory=lambda: SofaProfile([SofaProfilePoint(-0.47, 0.1), SofaProfilePoint(-0.47, 0.59), SofaProfilePoint(-0.455, 0.64), SofaProfilePoint(-0.42, 0.665), SofaProfilePoint(-0.3, 0.67), SofaProfilePoint(0.2, 0.675), SofaProfilePoint(0.4, 0.66), SofaProfilePoint(0.47, 0.62), SofaProfilePoint(0.47, 0.06), SofaProfilePoint(-0.43, 0.06)]))` | Armrest silhouette below the adjacent island worktop. |
| `left_back` | `SofaProfile` | `field(default_factory=lambda: SofaProfile([SofaProfilePoint(0.12, 0.4), SofaProfilePoint(0.092, 0.5), SofaProfilePoint(0.093, 0.55), SofaProfilePoint(0.108, 0.6), SofaProfilePoint(0.13, 0.65), SofaProfilePoint(0.149, 0.7), SofaProfilePoint(0.168, 0.75), SofaProfilePoint(0.197, 0.8), SofaProfilePoint(0.23, 0.83), SofaProfilePoint(0.27, 0.842), SofaProfilePoint(0.3, 0.838), SofaProfilePoint(0.335, 0.82), SofaProfilePoint(0.35, 0.78), SofaProfilePoint(0.385, 0.65), SofaProfilePoint(0.425, 0.28)]))` | Higher back cushion over the negative-width seating half. |
| `right_back` | `SofaProfile` | `field(default_factory=lambda: SofaProfile([SofaProfilePoint(0.077, 0.4), SofaProfilePoint(0.08, 0.5), SofaProfilePoint(0.09, 0.55), SofaProfilePoint(0.111, 0.6), SofaProfilePoint(0.136, 0.65), SofaProfilePoint(0.168, 0.7), SofaProfilePoint(0.22, 0.75), SofaProfilePoint(0.28, 0.79), SofaProfilePoint(0.32, 0.806), SofaProfilePoint(0.345, 0.8), SofaProfilePoint(0.37, 0.76), SofaProfilePoint(0.4, 0.65), SofaProfilePoint(0.425, 0.28)]))` | Lower, more reclined back cushion over the positive-width seating half. |

#### `KitchenSofa.create_in_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L601-L671`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L601-L671) (71 LOC)

```python
def create_in_world(self, world: World, root_T_sofa: HomogeneousTransformationMatrix) -> Sofa
```

**Explanation:** Builds a watertight procedural `Sofa` annotation at `root_T_sofa` in `world`. It combines box primitives for the base and backrest with extruded meshes from `self.arm`, `self.seat`, `self.left_back`, and `self.right_back` via `trimesh.boolean.union(..., engine='manifold')`, attaches a tilted `sofa_seat_surface` `RegionSpecification` child, spawns the `Sofa` body, and registers the seat region via `sofa.add_supporting_surface`.

**Contract (Docstring):** Add a semantic sofa with a watertight upholstery envelope and seat support.

**Parameters:**
- `world`: `World`
- `root_T_sofa`: `HomogeneousTransformationMatrix`

**Returns:** `Sofa`

**Implementation Details:**
- Key calls: `sofa.add_supporting_surface`, `cast`, `world.get_kinematic_structure_entity_by_name`, `specification.spawn`, `SemanticAnnotationWithRootSpecification`, `BodySpecification`, `ShapeCollection`, `RegionSpecification.box`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2168 (KitchenEnvironment._build_environment_furniture)`

### Class `KitchenMeasurements`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L676-L756`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L676-L756) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Kitchen dimensions and placements in the registered model root frame.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wall_interior_y` | `float` | `-2.48` | Observed interior plane behind the kitchen run in metres. |
| `refrigerator_wall_interior_x` | `float` | `0.0315` | Observed interior plane beside the refrigerator in metres. |
| `refrigerator_return_interior_y` | `float` | `-1.4812` | Observed kitchen-facing plane of the short wall return in metres. |
| `refrigerator_wall_thickness` | `float` | `0.05` | Nominal thickness of the refrigerator-side wall and return in metres. |
| `refrigerator_return_left_x` | `float` | `-0.29` | Nominal return endpoint toward the adjacent wall along root X in metres. |
| `refrigerator_depth` | `float` | `0.581` | Refrigerator corpus depth under the flush-back constraint in metres. |
| `counter_cabinet_depth` | `float` | `0.586` | Counter corpus depth under the flush-back constraint in metres. |
| `counter_worktop_depth` | `float` | `0.59` | Worktop depth between the wall and observed front edge in metres. |
| `oven_tower_depth` | `float` | `0.599` | Oven tower depth under the flush-back constraint in metres. |
| `oven_left_drawer_outward_offset` | `float` | `0.01` | Left oven-side drawer mounting correction toward the room in metres. |
| `oven_right_drawer_outward_offset` | `float` | `0.012` | Right oven-side drawer mounting correction toward the room in metres. |
| `island_center_x` | `float` | `3.52835439` | Measured island corpus centre along root X in metres. |
| `island_center_y` | `float` | `0.46312429` | Measured island corpus centre along root Y in metres. |
| `island_yaw` | `float` | `np.pi / 2 + np.radians(0.3315143615)` | Measured island orientation about the root vertical axis in radians. |
| `sofa_center_x` | `float` | `3.70718969` | Fitted sofa centre along root X in metres. |
| `sofa_center_y` | `float` | `1.23349163` | Fitted sofa centre along root Y under the island-clearance constraint in metres. |
| `sofa_yaw` | `float` | `4.719151098618833` | Fitted sofa orientation about the root vertical axis in radians. |
| `window_wall` | `KitchenWindowWall` | `field(default_factory=KitchenWindowWall)` | Observed oven-side wall recesses and surface-mounted features. |
| `sofa_shape` | `KitchenSofa` | `field(default_factory=KitchenSofa)` | Observed seat, backrest and armrest surfaces of the sofa. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `KitchenEnvironment`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L761-L2630`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L761-L2630) | **Bases:** `WorldSource` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 19 test

The kitchen together with its neighbouring rooms: their walls, the furniture and the
rooms' floor areas.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `measurements` | `KitchenMeasurements` | `field(default_factory=KitchenMeasurements)` | Observed kitchen geometry with the existing flush-back construction constraint. |

#### `KitchenEnvironment.create_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L772-L779`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L772-L779) (8 LOC)

```python
def create_world(self) -> World
```

**Explanation (Inherited from `semantic_digital_twin.world_source.WorldSource.create_world`):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `World` — The created world.

**Implementation Details:**
- Key calls: `self._build_environment_rooms`, `self._build_environment_furniture`, `self._build_environment_walls`, `World.create_with_root_body`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_source.WorldSource.create_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 13)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Test references: `test/semantic_digital_twin_test/test_orm/test_storage_space_persistence.py:43 (test_storage_spaces_keep_objects_of_other_annotation_classes)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:380 (test_minimal_robot_annotation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_semantic_annotations.py:660 (kitchen_environment_world)`, `test/semantic_digital_twin_test/test_specifications.py:347 (test_world_specification_builds_on_a_map_written_in_code)`, `test/semantic_digital_twin_test/test_worlds/test_kitchen_environment.py:39 (test_module_1_has_fixed_face_plate_above_door)` (+8 more)

#### `KitchenEnvironment._door_hinge_specification`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L782-L805`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L782-L805) (24 LOC)

```python
@staticmethod
def _door_hinge_specification(*, axis: Vector3, hinge_T_door: HomogeneousTransformationMatrix, lower_angle: float=0.0, upper_angle: float=np.pi / 2) -> ScrewAxisConnectionSpecification
```

**Explanation:** Specify a hinge that swings a door about the axis between the two angles.

**Parameters:**
- `axis`: `Vector3` — The axis the door swings about, in the hinge frame.
- `hinge_T_door`: `HomogeneousTransformationMatrix` — The pose of the door's centre relative to its hinge.
- `lower_angle`: `float` = `0.0` — The angle the door can close to, in rad.
- `upper_angle`: `float` = `np.pi / 2` — The angle the door can open to, in rad.

**Returns:** `ScrewAxisConnectionSpecification` — Returns `ScrewAxisConnectionSpecification(screw_axis=ScrewAxisConnection.create_revolute_screw_axis(axis=axis), dof_limits=DegreeOfFreedomLimits.from_position_range_and_speed(lower_position`.

**Implementation Details:**
- Key calls: `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_revolute_screw_axis`, `DegreeOfFreedomLimits.from_position_range_and_speed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2229 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1883 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1756 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1440 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1363 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1096 (KitchenEnvironment._build_environment_furniture)`

#### `KitchenEnvironment._drawer_slide_specification`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L808-L825`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L808-L825) (18 LOC)

```python
@staticmethod
def _drawer_slide_specification(*, travel: float) -> ScrewAxisConnectionSpecification
```

**Explanation:** Specify a slide that pulls a drawer out of the front of its cabinet.

**Parameters:**
- `travel`: `float` — How far the drawer can be pulled out, in m.

**Returns:** `ScrewAxisConnectionSpecification` — Returns `ScrewAxisConnectionSpecification(screw_axis=ScrewAxisConnection.create_prismatic_screw_axis(axis=Vector3.NEGATIVE_X()), dof_limits=DegreeOfFreedomLimits.from_position_range_and_spe`.

**Implementation Details:**
- Key calls: `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_prismatic_screw_axis`, `Vector3.NEGATIVE_X`, `DegreeOfFreedomLimits.from_position_range_and_speed`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2377 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2127 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1812 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1698 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1521 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1125 (KitchenEnvironment._build_environment_furniture)`

#### `KitchenEnvironment._build_environment_walls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L827-L967`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L827-L967) (141 LOC)

```python
def _build_environment_walls(self, world: World) -> None
```

**Explanation:** Populates `world` with the structural walls of the predefined kitchen apartment. Inside `world.modify_world()`, it spawns box `Wall` annotations for the south, middle, and west walls using `self.measurements`, delegates window-wall construction to `self.measurements.window_wall.create_in_world(world)`, and attaches a cylindrical pillar body (`north_west_wall_body`) via a `FixedConnection` to `world.root`.

**Contract (Docstring):** Builds and configures the environment walls for a given world.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `Wall.create_with_new_body_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale`, `self.measurements.window_wall.create_in_world`, `world.add_connection`, `FixedConnection`, `Body`, `PrefixedName`, `ShapeCollection` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:775 (KitchenEnvironment.create_world)`

#### `KitchenEnvironment._build_environment_furniture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L969-L2447`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L969-L2447) (1479 LOC)

```python
def _build_environment_furniture(self, world: World) -> None
```

**Explanation:** Constructs and spawns the full suite of kitchen and living-area furniture in `world` within a single `world.modify_world()` transaction. Using `self.measurements` and annotation specifications, it builds the `TrashCan`, `Fridge` (with doors, drawers, and panels), cabinets, appliances, countertop, and `Table` with four `Leg` parts attached via `dining_table.add(part=leg)`.

**Contract (Docstring):** Adds furniture items and room layouts to the scene graph.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `TrashCan.get_annotation_specification('trash_can', TrashCan.get_default_root_kinematic_structure_entity_specification(sc`, `TrashCan.get_annotation_specification`, `TrashCan.get_default_root_kinematic_structure_entity_specification`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Color.GRAY`, `Fridge.get_annotation_specification('refrigerator', Fridge.get_default_root_kinematic_structure_entity_specification(sca`, `Fridge.get_annotation_specification`, `Fridge.get_default_root_kinematic_structure_entity_specification` (+15 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:776 (KitchenEnvironment.create_world)`

#### `KitchenEnvironment._build_coffee_table`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L2449-L2547`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L2449-L2547) (99 LOC)

```python
def _build_coffee_table(self, world: World) -> None
```

**Explanation:** Spawns a multi-component white coffee table in `world` centered at `(4.22, 2.621, 0.44)` with `yaw=pi`. It creates a `Table` top, attaches two `ShelfLayer` annotations (`coffee_table_shelf` and `coffee_table_floor`) via `table.add_object`, and connects surrounding side and front-closing `Box` wall bodies to `table.root` with `FixedConnection` transforms.

**Contract (Docstring):** Builds a refined coffee table with a middle shelf and a closed front.

This design uses a white, front-closed structure with a floor plate to match the
physical appearance of the coffee table in the target environment. It is
constructed from multiple boxes to allow for detailed semantic labeling of its
components (shelf, floor, walls).

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `Body`, `PrefixedName`, `Box`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `ShapeCollection`, `world.add_connection`, `FixedConnection`, `enumerate`, `table.add_object` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2179 (KitchenEnvironment._build_environment_furniture)`

#### `KitchenEnvironment._build_environment_rooms`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:L2549-L2630`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py#L2549-L2630) (82 LOC)

```python
def _build_environment_rooms(self, world: World) -> None
```

**Explanation:** Creates polygonal `Floor` annotations and corresponding `Room` semantic annotations for the four apartment zones: `kitchen`, `living_room`, `bed_room`, and `office`. Each floor is spawned via `Floor.create_with_new_body_from_polytope_in_world` from its 4-vertex `Point3` footprint and world-root pose, wrapped in a `Room`, and batch-registered via `world.add_semantic_annotations`.

**Contract (Docstring):** Annotates the floor area of every room.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `Point3`, `Floor.create_with_new_body_from_polytope_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Room`, `PrefixedName`, `room_annotations.append`, `world.add_semantic_annotations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:777 (KitchenEnvironment.create_world)`
