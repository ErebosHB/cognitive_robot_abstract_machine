[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.predefined_maps.building_floor`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py) (194 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (1 active, 1 test-only, 0 unreferenced)

## Overview

Defines `SingleDoorRoom` and `BuildingFloor` procedural map generators. `SingleDoorRoom.spawn` creates a floor, four walls, and a hinged `Door` with `Handle` and `EntryWay` cut into the final wall; `BuildingFloor.spawn` arranges four rooms in the corners of a shared floor slab.

> **Module docstring:** A predefined floor of a building: rooms, each with a single door.

## Contents

- **Classes:** [`SingleDoorRoom`](#class-singledoorroom) (1 methods), [`BuildingFloor`](#class-buildingfloor) (1 methods)

## Classes

### Class `SingleDoorRoom`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:L33-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py#L33-L137) | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

World-independent description of a room: a floor with four walls, one of which
carries a hinged door with a handle, whose entry way cuts a doorway into that wall.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `scale` | `Scale` | `field(default_factory=lambda: Scale(2, 2, 2))` | Floor extents and wall height. |
| `wall_thickness` | `float` | `0.05` | Thickness of each wall. |
| `door_scale` | `Scale` | `field(default_factory=lambda: Scale(0.05, 1, 1.8))` | Extents of the door mounted into the room's last wall. |
| `door_color` | `Color` | `field(default_factory=lambda: Color.RED())` | Color of the door to to visually distinguish it from the wall. |

#### `SingleDoorRoom.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:L59-L137`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py#L59-L137) (79 LOC)

```python
def spawn(self, world: World, name: str, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> Floor
```

**Explanation:** Materializes a rectangular single-door room in `world` anchored at `parent` and `parent_T_self`, returning its `Floor` annotation. It spawns a `Floor` slab, four perimeter `Wall` panels spaced at 90-degree yaw intervals around the floor, and a hinged `Door` (with a Z-axis revolute `ScrewAxisConnectionSpecification` and a `Handle` part specification) mounted onto the final wall, then registers `door.entry_way` as a part of that wall to cut the doorway.

**Contract (Docstring):** Materialize this room in `world`: a floor, four walls, and a hinged door with
a handle mounted into the last wall, cutting a doorway into it.

**Parameters:**
- `world`: `World` — The world the room is added to.
- `name`: `str` — Prefix for the names of every entity this room creates.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity the room's floor attaches to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Placement of the room's floor in `parent`'s frame. Identity if None.

**Returns:** `Floor` — The room's floor annotation.

**Implementation Details:**
- Key calls: `world.modify_world`, `wall.add`, `Door.get_annotation_specification(f'{name}_door', Door.get_default_root_kinematic_structure_entity_specification(scale=s`, `Door.get_annotation_specification`, `Door.get_default_root_kinematic_structure_entity_specification`, `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_revolute_screw_axis`, `Vector3.Z`, `Handle.get_annotation_specification`, `HomogeneousTransformationMatrix.from_xyz_rpy` (+11 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:190 (BuildingFloor.spawn)`

### Class `BuildingFloor`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:L141-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py#L141-L194) | **Decorators:** `@dataclass` | **Class references:** 0 prod, 5 test

World-independent description of a building floor: a floor slab carrying a room in
each of its four corners.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `floor_scale` | `Scale` | `field(default_factory=lambda: Scale(8, 8, 0))` | Extents of the floor slab. |
| `room` | `SingleDoorRoom` | `field(default_factory=SingleDoorRoom)` | The room spawned into each of the floor's four corners. |

#### `BuildingFloor.spawn`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:L157-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py#L157-L194) (38 LOC)

```python
def spawn(self, world: World, name: str, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> Floor
```

**Explanation:** Materializes a four-room building floor in `world` by spawning a base `Floor` slab of `self.floor_scale` and placing four `SingleDoorRoom` instances in its corners at `(-1, ±2.5)` and `(1, ±2.5)` (with the negative-Y rooms rotated by `pi` yaw). Each room is attached under `floor.root`, and the base `Floor` annotation is returned.

**Contract (Docstring):** Materialize this building floor in `world`: a floor slab with a room in each
corner.

**Parameters:**
- `world`: `World` — The world the building floor is added to.
- `name`: `str` — Prefix for the names of every entity this building floor creates.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity the floor slab attaches to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Placement of the floor slab in `parent`'s frame. Identity if None.

**Returns:** `Floor` — The floor slab's annotation.

**Implementation Details:**
- Key calls: `enumerate`, `self.room.spawn`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Floor.get_annotation_specification(f'{name}_floor', Floor.get_default_root_kinematic_structure_entity_specification(scal`, `Floor.get_annotation_specification`, `Floor.get_default_root_kinematic_structure_entity_specification`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/conftest.py:941 (building_floor)`, `test/conftest.py:949 (multi_story_building)`, `test/conftest.py:950 (multi_story_building)`
