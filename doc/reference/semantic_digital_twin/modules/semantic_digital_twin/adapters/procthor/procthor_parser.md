[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.adapters.procthor.procthor_parser`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py) (842 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 5 classes, 2 top-level functions, 27 total functions/methods (26 active, 1 test-only, 0 unreferenced)

## Overview

Implements `ProcTHORParser` and structural builders (`ProcthorRoom`, `ProcthorWall`, `ProcthorDoor`, `ProcthorObject`), plus Unity-to-SDT coordinate conversion and ORM asset lookup (`get_world_by_asset_id`), to import ProcTHOR houses into `World`s.

> **Module docstring:** Reading ProcTHOR houses into worlds.

## Contents

- **Top-Level Functions:** [`unity_to_semantic_digital_twin_transform`](#unity_to_semantic_digital_twin_transform), [`get_world_by_asset_id`](#get_world_by_asset_id)
- **Classes:** [`ProcthorDoor`](#class-procthordoor) (6 methods), [`ProcthorWall`](#class-procthorwall) (4 methods), [`ProcthorRoom`](#class-procthorroom) (3 methods), [`ProcthorObject`](#class-procthorobject) (2 methods), [`ProcTHORParser`](#class-procthorparser) (8 methods)

## Top-Level Functions

### `unity_to_semantic_digital_twin_transform`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L603-L635`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L603-L635) (33 LOC)

```python
def unity_to_semantic_digital_twin_transform(unity_transform_matrix: HomogeneousTransformationMatrix) -> HomogeneousTransformationMatrix
```

**Explanation:** Converts a 4x4 homogeneous transform from Unity's left-handed Y-up/Z-forward coordinate system to Semantic Digital Twin's right-handed Z-up/X-forward convention via similarity conjugation `C @ M @ C.T`, where `C` combines axis permutation `(z, x, y)` with a Y-axis reflection.

**Contract (Docstring):** Convert a left-handed Y-up, Z-forward Unity transform to the right-handed Z-up, X-forward convention used in the
semantic digital twin.

**Parameters:**
- `unity_transform_matrix`: `HomogeneousTransformationMatrix` — The transformation matrix in Unity coordinates.

**Returns:** `HomogeneousTransformationMatrix` — TransformationMatrix in semantic digital twin coordinates.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `np.asarray(unity_transform_matrix, float).reshape`, `np.asarray`, `np.eye`, `np.diag`, `np.array`, `unity_transform_matrix.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:415 (ProcthorWall.world_T_wall)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:567 (ProcthorObject.world_T_obj)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:60 (ProcTHORTestCase.test_unity_to_semantic_digital_twin_transform_identity_matrix)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:71 (ProcTHORTestCase.test_unity_to_semantic_digital_twin_transform_translation_along_x)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:83 (ProcTHORTestCase.test_unity_to_semantic_digital_twin_transform_translation_along_z)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:102 (ProcTHORTestCase.test_unity_to_semantic_digital_twin_transform_rotation_y_90_degrees)`

### `get_world_by_asset_id`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L818-L842`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L818-L842) (25 LOC)

```python
def get_world_by_asset_id(session: Session, asset_id: str) -> World | None
```

**Explanation:** Queries `WorldMappingDAO` in SQLAlchemy `session` by lowercased `asset_id` (falling back to stripping the trailing `_<index>` suffix if no unique match is found) and reconstructs the stored `World` via `from_dao()`, returning `None` with a warning when absent or ambiguous.

**Contract (Docstring):** Queries the database for a WorldMapping with the given asset_id provided by the procthor file.

**Parameters:**
- `session`: `Session`
- `asset_id`: `str`

**Returns:** `World | None`

**Implementation Details:**
- Key calls: `world_mapping.from_dao`, `session.scalars(expr).one`, `session.scalars`, `logging.info`, `session.scalars(expr2).one`, `logging.warning`, `select(WorldMappingDAO).where`, `select`, `'_'.join`, `asset_id.split` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:577 (ProcthorObject.get_world)`

## Classes

### Class `ProcthorDoor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L61-L285`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L61-L285) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 5 test

Processes a door dictionary from Procthor, extracting the door's hole polygon and computing its scale and
transformation matrix relative to the parent wall's horizontal center.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `door_dict` | `dict` | *(required)* | Dictionary representing a door from Procthors' JSON format |
| `parent_wall_width` | `float` | *(required)* | Width of the parent wall, since we define the door relative to the wall's horizontal center. |
| `world_T_parent_wall` | `HomogeneousTransformationMatrix` | *(required)* | Transformation matrix from world root to the parent wall's origin. |
| `thickness` | `float` | `0.02` | Thickness of the door, since the door dictionary only provides a 2d polygon. |
| `name` | `str` | `field(init=False)` | Name of the door, constructed from the assetId and room numbers. |
| `min_x` | `float` | `field(init=False)` | Minimum x-coordinate of the door's hole polygon. |
| `min_y` | `float` | `field(init=False)` | Minimum y-coordinate of the door's hole polygon. |
| `max_x` | `float` | `field(init=False)` | Maximum x-coordinate of the door's hole polygon. |
| `max_y` | `float` | `field(init=False)` | Maximum y-coordinate of the door's hole polygon. |

#### `ProcthorDoor.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L112-L127`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L112-L127) (16 LOC)

```python
def __post_init__(self)
```

**Explanation:** Extracts the hole polygon, and preprocesses the name and min/max coordinates of the door's hole polygon.

**Implementation Details:**
- Mutates state: `self.name`
- Key calls: `float`, `self.door_dict['id'].split`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProcthorDoor.scale`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L130-L139`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L130-L139) (10 LOC)

```python
@cached_property
def scale(self) -> Scale
```

**Explanation:** Computes the door scale from the door's hole polygon. Converts the scale from Unity's left-handed Y-up, Z-forward
convention to the semantic digital twin's right-handed Z-up, X-forward convention.

**Returns:** `Scale` — Scale representing the door's geometry.

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:164 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:228 (ProcthorDoor._add_single_door_to_world)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:178 (ProcTHORTestCase.test_door_scale)`

#### `ProcthorDoor.wall_T_door`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L142-L158`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L142-L158) (17 LOC)

```python
@cached_property
def wall_T_door(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes the door position from the wall's horizontal center. Converts the Unity's left-handed Y-up, Z-forward
convention to the semantic digital twin's right-handed Z-up, X-forward convention.

**Returns:** `HomogeneousTransformationMatrix` — TransformationMatrix representing the door's transform from the wall's perspective.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:239 (ProcthorDoor._add_single_door_to_world)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:200 (ProcTHORTestCase.test_wall_T_door)`

#### `ProcthorDoor._add_double_door_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L160-L214`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L160-L214) (55 LOC)

```python
def _add_double_door_to_world(self, world: World) -> DoubleDoor
```

**Explanation:** Constructs a ProcTHOR `DoubleDoor` by halving `self.scale.y` and creating two opposing single `Door` leaves (`_add_single_door_to_world`) positioned at `+/- y_direction` along the parent wall with opposing left/right `SemanticPositionDescription` handle placements. It then registers the composite `DoubleDoor` semantic annotation in `world`.

**Contract (Docstring):** Parses the parameters according to the double door assumptions, and returns a double door factory.

**Parameters:**
- `world`: `World`

**Returns:** `DoubleDoor`

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_semantic_annotation`, `DoubleDoor`, `PrefixedName`, `enumerate`, `np.allclose`, `Vector3.Y`, `SemanticPositionDescription`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `self._add_single_door_to_world` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:274 (ProcthorDoor.add_to_world)`

#### `ProcthorDoor._add_single_door_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L216-L265`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L216-L265) (50 LOC)

```python
def _add_single_door_to_world(self, semantic_handle_position: SemanticPositionDescription, world: World, name: str | None=None, scale: Scale | None=None, world_T_door: HomogeneousTransformationMatrix | None=None) -> Door
```

**Explanation:** Creates a single articulated ProcTHOR `Door` and its `Handle` in `world`. It samples a 2D handle offset on the door's `yz` face from `semantic_handle_position`, spawns both bodies inside `world.modify_world()`, attaches the handle as a part of the door, and mounts the door on a Z-axis revolute `ScrewAxisConnection`.

**Contract (Docstring):** Parses the parameters according to the single door assumptions, and returns a single door factory.

**Parameters:**
- `semantic_handle_position`: `SemanticPositionDescription`
- `world`: `World`
- `name`: `str | None` = `None`
- `scale`: `Scale | None` = `None`
- `world_T_door`: `HomogeneousTransformationMatrix | None` = `None`

**Returns:** `Door`

**Implementation Details:**
- Key calls: `door.mount_on_movable_joint`, `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_revolute_screw_axis`, `Vector3.Z`, `world.modify_world`, `Handle.create_with_new_body_in_world`, `Door.create_with_new_body_in_world`, `door.add`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `semantic_handle_position.sample_point_from_event` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:197 (ProcthorDoor._add_double_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:283 (ProcthorDoor.add_to_world)`

#### `ProcthorDoor.add_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L267-L285`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L267-L285) (19 LOC)

```python
def add_to_world(self, *, world: World) -> Door | DoubleDoor
```

**Explanation:** Returns a Factory for the door, either a DoorFactory or a DoubleDoorFactory,
depending on its name. If the door's name contains "double", it is treated as a double door.

**Parameters:**
- `world`: `World`

**Returns:** `Door | DoubleDoor`

**Implementation Details:**
- Key calls: `self.name.lower`, `self._add_double_door_to_world`, `SemanticPositionDescription`, `self._add_single_door_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:435 (ProcthorWall.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:697 (ProcTHORParser.import_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:731 (ProcTHORParser.import_walls_and_doors)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:215 (ProcTHORTestCase.test_door_add_to_world)`

### Class `ProcthorWall`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L289-L445`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L289-L445) | **Decorators:** `@dataclass` | **Class references:** 5 prod, 5 test

Processes a wall dictionary from Procthor, extracting the wall's polygon and computing its scale and
transformation matrix. Its center will be at the horizontal center of its polygon, at height 0.
 It also processes any doors associated with the wall, creating ProcthorDoor instances for each door.
The wall is defined by two polygons, one for each side of the physical wall, and the door is defined as a hole in
the wall polygon.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wall_dicts` | `list[dict]` | `field(default_factory=list)` | List of dictionaries, where each dictionary represents one wall polygon in procthor |
| `door_dicts` | `list[dict]` | `field(default_factory=list)` | List of dictionaries, where each dictionary represents one door hole in the wall polygon |
| `wall_thickness` | `float` | `0.02` | Thickness of the wall, since the wall dictionary only provides a 2d polygon. |
| `name` | `str` | `field(init=False)` | Name of the wall, constructed from the corners of the wall polygon and the room numbers associated with the wall. |
| `x_coords` | `list[float]` | `field(init=False)` | List of unique X-coordinates of the wall polygon, extracted in order from the wall dictionary. |
| `y_coords` | `list[float]` | `field(init=False)` | List of unique Y-coordinates of the wall polygon, extracted in order from the wall dictionary. |
| `z_coords` | `list[float]` | `field(init=False)` | List of unique Z-coordinates of the wall polygon, extracted in order from the wall dictionary. |
| `delta_x` | `float` | `field(init=False)` | Difference between the first and last X-coordinates of the wall polygon. |
| `delta_z` | `float` | `field(init=False)` | Difference between the first and last Z-coordinates of the wall polygon. |

#### `ProcthorWall.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L343-L379`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L343-L379) (37 LOC)

```python
def __post_init__(self)
```

**Explanation:** Extracts ordered unique `(x, y, z)` corner coordinates and horizontal extents (`delta_x`, `delta_z`) from the reference ProcTHOR wall polygon (selecting the polygon matching the first door's `wall0` when doors exist so door cutouts align correctly) and formats a unique wall `name` encoding corner coordinates and room numbers.

**Contract (Docstring):** Processes the wall polygons and doors, extracting the min/max coordinates and computing the name of the wall.
If no doors are present, it uses the first wall polygon as the reference for min/max coordinates.
If doors are present, it uses the wall polygon that corresponds to the first door's 'wall0' reference.
 This is because the door hole is defined relative to that wall polygon and using the other wall would result
 in the hole being on the wrong side of the wall.

**Implementation Details:**
- Mutates state: `self.name`, `self.x_coords`, `self.y_coords`, `self.z_coords`
- Key calls: `used_wall['id'].split`, `w['id'].split`, `unique_in_order`, `float`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `ProcthorWall.__post_init__.<locals>.unique_in_order`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L362-L363`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L362-L363) (2 LOC)

```python
def unique_in_order(seq)
```

**Explanation:** Small closure inside `ProcthorWall.__post_init__` that deduplicates a coordinate iterable while preserving first-seen order via `list(dict.fromkeys(seq))`.

**Parameters:**
- `seq`

**Implementation Details:**
- Key calls: `list`, `dict.fromkeys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `__post_init__` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProcthorWall.scale`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L382-L394`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L382-L394) (13 LOC)

```python
@cached_property
def scale(self) -> Scale
```

**Explanation:** Computes the wall scale from the first wall polygon. Converts the scale from Unity's left-handed Y-up, Z-forward
convention to the semantic digital twin's right-handed Z-up, X-forward convention.

**Returns:** `Scale` — Scale representing the wall's geometry.

**Implementation Details:**
- Key calls: `Scale`, `min`, `max`, `math.hypot`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:424 (ProcthorWall.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:432 (ProcthorWall.add_to_world)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:272 (ProcTHORTestCase.test_wall_scale)`

#### `ProcthorWall.world_T_wall`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L397-L415`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L397-L415) (19 LOC)

```python
@cached_property
def world_T_wall(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes the wall's world position matrix from the wall's x and z coordinates.
Calculates the yaw angle using the atan2 function based on the wall's width and depth.
The wall is artificially set to height=0, because
1. as of now, procthor house floors have the same floor value at 0
2. Since doors origins are in 3d center, positioning the door correctly at the floor given potentially varying
   wall heights is unnecessarily complex given the assumption stated in 1.

**Returns:** `HomogeneousTransformationMatrix` — Returns `unity_to_semantic_digital_twin_transform(world_T_wall)`.

**Implementation Details:**
- Key calls: `unity_to_semantic_digital_twin_transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `math.atan2`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:426 (ProcthorWall.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:433 (ProcthorWall.add_to_world)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:291 (ProcTHORTestCase.test_world_T_wall)`

#### `ProcthorWall.add_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L417-L445`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L417-L445) (29 LOC)

```python
def add_to_world(self, *, world: World) -> Wall
```

**Explanation:** Creates a `Wall` body in `world` at `self.world_T_wall` with `self.scale`, then instantiates each door in `self.door_dicts` via `ProcthorDoor.add_to_world` and registers each resulting `Door` or `DoubleDoor` leaf's `entry_way` as a part of the wall.

**Contract (Docstring):** Returns a World instance with this wall at its root.

**Parameters:**
- `world`: `World`

**Returns:** `Wall`

**Implementation Details:**
- Key calls: `ProcthorDoor`, `procthor_door.add_to_world`, `world.modify_world`, `isinstance`, `wall.add`, `assert_never`, `Wall.create_with_new_body_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:697 (ProcTHORParser.import_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:731 (ProcTHORParser.import_walls_and_doors)`

### Class `ProcthorRoom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L449-L529`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L449-L529) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 4 test

Processes a room dictionary from Procthor, extracting the room's floor polygon and computing its center.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `room_dict` | `dict` | *(required)* | Dictionary representing a room from Procthor's JSON format. |
| `name` | `str` | `field(init=False)` | Name of the room, constructed from the room type and room ID. |
| `centered_polytope` | `list[Point3]` | `field(init=False)` | Polytope representing the room's floor polygon, centered around its local 0, 0, 0 coordinate |

#### `ProcthorRoom.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L469-L492`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L469-L492) (24 LOC)

```python
def __post_init__(self)
```

**Explanation:** Extracts the room's floor polygon, computes its center, and constructs the centered polytope.

**Implementation Details:**
- Mutates state: `self.centered_polytope`, `self.name`, `self.x_center`, `self.y_center`, `self.z_center`
- Key calls: `self.room_dict['id'].split`, `Point3`, `sum`, `zip`, `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProcthorRoom.world_T_room`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L495-L502`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L495-L502) (8 LOC)

```python
@cached_property
def world_T_room(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes the room's world transform

**Returns:** `HomogeneousTransformationMatrix` — Returns `HomogeneousTransformationMatrix.from_point_rotation_matrix(world_P_room)`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix.from_point_rotation_matrix`, `Point3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:514 (ProcthorRoom.add_to_world)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:122 (ProcTHORTestCase.test_world_T_room)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:125 (ProcTHORTestCase.test_world_T_room)`

#### `ProcthorRoom.add_to_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L504-L529`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L504-L529) (26 LOC)

```python
def add_to_world(self, *, world: World)
```

**Explanation:** Creates a `Floor` body from `self.centered_polytope` at `self.world_T_room` inside `world.modify_world()`, infers the semantic room class (`Bedroom`, `LivingRoom`, `Kitchen`, or `Bathroom`) from `self.name`, and adds the room semantic annotation to `world`.

**Contract (Docstring):** Returns a World instance with this room as a Region at its root.

**Parameters:**
- `world`: `World`

**Implementation Details:**
- Key calls: `world.modify_world`, `world.add_semantic_annotation`, `Bedroom`, `LivingRoom`, `Kitchen`, `Bathroom`, `assert_never`, `PrefixedName`, `Floor.create_with_new_body_from_polytope_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:435 (ProcthorWall.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:697 (ProcTHORParser.import_rooms)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:731 (ProcTHORParser.import_walls_and_doors)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:132 (ProcTHORTestCase.test_room_get_world)`

### Class `ProcthorObject`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L533-L600`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L533-L600) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 4 test

Processes an object dictionary from Procthor, extracting the object's position and rotation,
and computing its world transformation matrix. It also handles the import of child objects recursively.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_dict` | `dict` | *(required)* | Dictionary representing an object from Procthor's JSON format. |
| `session` | `Session` | *(required)* | SQLAlchemy session to interact with the database to import objects. |

#### `ProcthorObject.world_T_obj`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L550-L568`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L550-L568) (19 LOC)

```python
@cached_property
def world_T_obj(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Computes the object's world transformation matrix from its position and rotation. Converts Unity's
left-handed Y-up, Z-forward convention to the right-handed Z-up, X-forward convention.

**Returns:** `HomogeneousTransformationMatrix` — Returns `HomogeneousTransformationMatrix(unity_to_semantic_digital_twin_transform(world_T_obj))`.

**Implementation Details:**
- Key calls: `HomogeneousTransformationMatrix`, `unity_to_semantic_digital_twin_transform`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `math.radians`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:592 (ProcthorObject.get_world)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:321 (ProcTHORTestCase.test_world_T_obj)`

#### `ProcthorObject.get_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L570-L600`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L570-L600) (31 LOC)

```python
def get_world(self) -> World | None
```

**Explanation:** Loads a ProcTHOR object's `World` from the ORM database via `get_world_by_asset_id(self.session, asset_id)`, returning `None` if missing. For every child in `self.object_dict['children']`, it recursively loads the child world, computes `obj_T_child = self.world_T_obj.inverse() @ world_T_child`, and merges it with a `FixedConnection`.

**Contract (Docstring):** Returns a World instance with this object at its root, importing it from the database using its assetId.
If the object has children, they are imported recursively and connected to the parent object.
If the object cannot be found in the database, it's children are skipped as well.

**Returns:** `World | None`

**Implementation Details:**
- Key calls: `body_world.modify_world`, `self.object_dict.get`, `ProcthorObject`, `child_object.get_world`, `self.world_T_obj.inverse`, `FixedConnection`, `body_world.merge_world`, `logging.error`, `get_world_by_asset_id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:708 (ProcTHORParser.import_objects)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:339 (ProcTHORTestCase.test_object_get_world)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:356 (ProcTHORTestCase.test_duplicate_object)`

### Class `ProcTHORParser`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L639-L815`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L639-L815) | **Bases:** `WorldSource` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 6 test

Parses a Procthor JSON file into a semantic digital twin World.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the world that is extracted from the house. |
| `house` | `dict[str, Any]` | *(required)* | The house as JSON. |
| `session` | `Session \| None` | `field(default=None)` | SQLAlchemy session to interact with the database to import objects. |

#### `ProcTHORParser.from_file`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L659-L662`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L659-L662) (4 LOC)

```python
@classmethod
def from_file(cls, file_path: str, session: Session | None=None) -> Self
```

**Explanation:** Alternative constructor that loads a ProcTHOR house JSON file from `file_path` and initializes `ProcTHORParser` with the file stem as `name`, the parsed `house` dictionary, and optional ORM `session`.

**Parameters:**
- `file_path`: `str`
- `session`: `Session | None` = `None`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `cls`, `Path`, `json.load`, `open`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:222 (ProcTHORTestCase.test_wall_creation)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:367 (ProcTHORTestCase.test_parse_full_world)`

#### `ProcTHORParser.create_world`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L664-L685`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L664-L685) (22 LOC)

```python
def create_world(self) -> World
```

**Explanation (Inherited from `semantic_digital_twin.world_source.WorldSource.create_world`):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `World` — A world holding the house's rooms, walls and doors, and its objects if `session` is given to import them from.

**Implementation Details:**
- Key calls: `self.import_walls_and_doors`, `self.import_objects`, `logging.warning`, `self.import_rooms`, `world.modify_world`, `Body`, `PrefixedName`, `world.add_kinematic_structure_entity`, `World`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Polymorphic/dynamic production references: `semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py:59 (parse_procthor_worlds_and_calculate_containment_ratio)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:358 (ProcTHORTestCase.test_duplicate_object)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:367 (ProcTHORTestCase.test_parse_full_world)`

#### `ProcTHORParser.import_rooms`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L688-L697`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L688-L697) (10 LOC)

```python
@staticmethod
def import_rooms(world: World, rooms: list[dict])
```

**Explanation:** Imports rooms from the Procthor JSON file into ProcthorRoom instances.

**Parameters:**
- `world`: `World` — The World instance to which the rooms will be added.
- `rooms`: `list[dict]` — List of room dictionaries from the Procthor JSON file.

**Implementation Details:**
- Key calls: `ProcthorRoom`, `procthor_room.add_to_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:676 (ProcTHORParser.create_world)`

#### `ProcTHORParser.import_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L699-L716`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L699-L716) (18 LOC)

```python
def import_objects(self, world: World, objects: list[dict])
```

**Explanation:** Imports objects from the Procthor JSON file into ProcthorObject instances.

**Parameters:**
- `world`: `World` — The World instance to which the objects will be added.
- `objects`: `list[dict]` — List of object dictionaries from the Procthor JSON file.

**Implementation Details:**
- Key calls: `enumerate`, `ProcthorObject`, `procthor_object.get_world`, `FixedConnection`, `world.merge_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:679 (ProcTHORParser.create_world)`

#### `ProcTHORParser.import_walls_and_doors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L718-L731`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L718-L731) (14 LOC)

```python
def import_walls_and_doors(self, world: World, walls: list[dict], doors: list[dict])
```

**Explanation:** Imports walls from the Procthor JSON file into ProcthorWall instances.

**Parameters:**
- `world`: `World` — The World instance to which the walls will be added.
- `walls`: `list[dict]` — List of wall dictionaries from the Procthor JSON file.
- `doors`: `list[dict]` — List of door dictionaries from the Procthor JSON file.

**Implementation Details:**
- Key calls: `procthor_wall.add_to_world`, `self._build_procthor_walls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:683 (ProcTHORParser.create_world)`

#### `ProcTHORParser._build_procthor_wall_from_polygon`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L734-L761`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L734-L761) (28 LOC)

```python
@staticmethod
def _build_procthor_wall_from_polygon(walls: list[dict]) -> list[ProcthorWall]
```

**Explanation:** Pairs doorless ProcTHOR wall dictionaries that share identical 3D corner polygons into `ProcthorWall` instances, raising `UnpairedProcthorWalls` if the input wall count is odd.

**Contract (Docstring):** Groups walls by their polygon and creates ProcthorWall instances for each group.

**Parameters:**
- `walls`: `list[dict]` — List of walls without doors

**Returns:** `list[ProcthorWall]` — List of ProcthorWall instances, each representing a pair of walls with the same polygon.

**Implementation Details:**
- Key calls: `ProcthorWall`, `groups.values`, `_polygon_key`, `wall.get`, `groups.setdefault(key, []).append`, `groups.setdefault`, `len`, `UnpairedProcthorWalls`
- Raises: `UnpairedProcthorWalls` (If the number of walls is not even.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:811 (ProcTHORParser._build_procthor_walls)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:234 (ProcTHORTestCase.test_wall_creation)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:392 (test_odd_number_of_walls_without_door_is_rejected)`

##### `ProcTHORParser._build_procthor_wall_from_polygon.<locals>._polygon_key`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L749-L750`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L749-L750) (2 LOC)

```python
def _polygon_key(poly)
```

**Explanation:** Nested helper that hashes a ProcTHOR wall polygon dictionary list into an order-independent `frozenset` of `(x, y, z)` corner tuples for pairing opposing room wall faces.

**Parameters:**
- `poly`

**Implementation Details:**
- Key calls: `frozenset`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `_build_procthor_wall_from_polygon` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ProcTHORParser._build_procthor_wall_from_door`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L764-L793`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L764-L793) (30 LOC)

```python
@staticmethod
def _build_procthor_wall_from_door(walls: list[dict], doors: list[dict]) -> tuple[list[ProcthorWall], set[str]]
```

**Explanation:** Matches each ProcTHOR door dictionary to its two referenced walls (`wall0` and `wall1`), raising `ProcthorDoorWallNotFound` if either wall ID is absent, and returns the created `ProcthorWall` list together with the set of consumed wall IDs.

**Contract (Docstring):** Builds ProcthorWall instances from the provided walls and doors, associating each door with its corresponding walls.

**Parameters:**
- `walls`: `list[dict]` — List of wall dictionaries
- `doors`: `list[dict]` — List of door dictionaries

**Returns:** `tuple[list[ProcthorWall], set[str]]` — Tuple containing a list of ProcthorWall instances and a set of used wall IDs.

**Implementation Details:**
- Key calls: `door.get`, `ProcthorDoorWallNotFound`, `found_walls.append`, `used_wall_ids.add`, `procthor_walls.append`, `ProcthorWall`, `set`
- Raises: `ProcthorDoorWallNotFound` (If a door refers to a wall that is not given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:807 (ProcTHORParser._build_procthor_walls)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:228 (ProcTHORTestCase.test_wall_creation)`, `test/semantic_digital_twin_test/test_procthor/test_procthor.py:399 (test_door_referring_to_missing_wall_is_rejected)`

#### `ProcTHORParser._build_procthor_walls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:L795-L815`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py#L795-L815) (21 LOC)

```python
def _build_procthor_walls(self, walls: list[dict], doors: list[dict]) -> list[ProcthorWall]
```

**Explanation:** Builds ProcthorWall instances from the provided walls and doors.

**Parameters:**
- `walls`: `list[dict]` — List of wall dictionaries
- `doors`: `list[dict]` — List of door dictionaries

**Returns:** `list[ProcthorWall]` — List of ProcthorWall

**Implementation Details:**
- Key calls: `procthor_walls.extend`, `self._build_procthor_wall_from_polygon`, `self._build_procthor_wall_from_door`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:728 (ProcTHORParser.import_walls_and_doors)`
