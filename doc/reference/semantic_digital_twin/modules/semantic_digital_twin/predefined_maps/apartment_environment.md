[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.predefined_maps.apartment_environment`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py) (245 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ApartmentEnvironment`, a programmatic builder for the `iai_apartment` scene using visual `.dae` meshes resolved via `CompositePathResolver`. It constructs annotated furniture (`Shelf` with `ShelfLayer`s, `Wardrobe` with hinged `Door`s and `Handle`s, kitchen units, etc.) and exposes `mesh_path` for cross-package demos.

> **Module docstring:** The apartment described by the `iai_apartment` package, built from its visual meshes.

## Contents

- **Classes:** [`ApartmentEnvironment`](#class-apartmentenvironment) (8 methods)

## Classes

### Class `ApartmentEnvironment`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L42-L245`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L42-L245) | **Bases:** `WorldSource` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 5 test

The furniture of the apartment: a shelf, a wall, a bedside table, a sofa, the
apartment's wall meshes and a two-leaf wardrobe.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wardrobe_door_velocity_limit` | `float` | `np.pi / 2` | Angular velocity limit of a wardrobe door in rad/s.  Taken from the `wardrobe_door_*_joint` limits of the apartment's own URDF, which describes the same wardrobe this map spawns from meshes. |

#### `ApartmentEnvironment.create_world`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L56-L64`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L56-L64) (9 LOC)

```python
def create_world(self) -> World
```

**Explanation (Inherited from `semantic_digital_twin.world_source.WorldSource.create_world`):** Create the world this source describes.

Every call creates a new world, so no two results share a world entity
identifier.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Returns:** `World` — The created world.

**Implementation Details:**
- Key calls: `self._build_wardrobe`, `self._build_wall_meshes`, `self._build_sofa`, `self._build_bedside_table`, `self._build_wall_next_to_shelf`, `self._build_shelf`, `World.create_with_root_body`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.world_source.WorldSource.create_world) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.world_source.WorldSource.create_world`
- Test references: `test/conftest.py:647 (daisy_world)`, `test/conftest.py:1013 (apartment_environment_world)`

#### `ApartmentEnvironment.mesh_path`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L67-L73`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L67-L73) (7 LOC)

```python
@staticmethod
def mesh_path(mesh_file_name: str) -> str
```

**Explanation:** Static helper that resolves a visual mesh filename from the `iai_apartment` ROS package (`package://iai_apartment/meshes/visual/{mesh_file_name}`) into a local filesystem path via `CompositePathResolver().resolve`. Used both internally across `ApartmentEnvironment` builders and cross-package by `experiments.real_stretch_apartment_demo`.

**Contract (Docstring):** Resolve one of the apartment's visual meshes to a local file path.

**Parameters:**
- `mesh_file_name`: `str`

**Returns:** `str`

**Implementation Details:**
- Key calls: `CompositePathResolver().resolve`, `CompositePathResolver`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 6, dynamic: 0, tests: 1)
- Cross-package callers: `experiments/src/experiments/real_stretch_apartment_demo/demo.py:141 (StretchApartmentDemonstration.populate_scene)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:144 (ApartmentEnvironment._build_bedside_table)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:160 (ApartmentEnvironment._build_sofa)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:179 (ApartmentEnvironment._build_wall_meshes)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:221 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:201 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:239 (ApartmentEnvironment._build_wardrobe)`
- Test references: `test/conftest.py:1001 (apartment_meshes)`

#### `ApartmentEnvironment._build_shelf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L77-L116`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L77-L116) (40 LOC)

```python
def _build_shelf(self, world: World) -> None
```

**Explanation:** Spawns the apartment's 4-tier `Shelf` inside a `world.modify_world()` block using `Shelf.get_annotation_specification` with a 0.305 x 0.85 x 1.9 m hollow case body (`wall_thickness=0.035`). It then creates four `ShelfLayer` annotations at heights 0.283, 0.63, 1.265, and 1.613 m via `ShelfLayer.create_with_new_body_in_world` and registers each as a part of `shelf` via `shelf.add(part=...)`.

**Contract (Docstring):** Spawn the shelf with its four layers.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `Shelf.get_annotation_specification('shelf', Shelf.get_default_root_kinematic_structure_entity_specification(scale=Scale(`, `Shelf.get_annotation_specification`, `Shelf.get_default_root_kinematic_structure_entity_specification`, `Scale`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `shelf.add`, `ShelfLayer.create_with_new_body_in_world`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:58 (ApartmentEnvironment.create_world)`

#### `ApartmentEnvironment._build_wall_next_to_shelf`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L120-L132`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L120-L132) (13 LOC)

```python
def _build_wall_next_to_shelf(self, world: World) -> None
```

**Explanation:** Spawn the box-shaped wall segment the shelf stands next to.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `Wall.create_with_new_body_in_world`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:59 (ApartmentEnvironment.create_world)`

#### `ApartmentEnvironment._build_bedside_table`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L136-L149`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L136-L149) (14 LOC)

```python
def _build_bedside_table(self, world: World) -> None
```

**Explanation:** Spawn the bedside table.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `SideTable.get_annotation_specification('bedside_table.dae', BodySpecification.mesh('bedside_table.dae', self.mesh_path('`, `SideTable.get_annotation_specification`, `BodySpecification.mesh`, `self.mesh_path`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:60 (ApartmentEnvironment.create_world)`

#### `ApartmentEnvironment._build_sofa`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L153-L167`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L153-L167) (15 LOC)

```python
def _build_sofa(self, world: World) -> None
```

**Explanation:** Spawn the sofa bed.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `Sofa.get_annotation_specification('sofa_bed.obj', sofa_body).spawn`, `Sofa.get_annotation_specification`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `BodySpecification.mesh`, `self.mesh_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:61 (ApartmentEnvironment.create_world)`

#### `ApartmentEnvironment._build_wall_meshes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L171-L184`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L171-L184) (14 LOC)

```python
def _build_wall_meshes(self, world: World) -> None
```

**Explanation:** Spawn the apartment's walls as one mesh.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `Wall.get_annotation_specification('walls.dae', BodySpecification.mesh('walls.dae', self.mesh_path('walls.dae'), parent_T`, `Wall.get_annotation_specification`, `BodySpecification.mesh`, `self.mesh_path`, `HomogeneousTransformationMatrix.from_xyz_rpy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:62 (ApartmentEnvironment.create_world)`

#### `ApartmentEnvironment._build_wardrobe`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:L188-L245`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py#L188-L245) (58 LOC)

```python
def _build_wardrobe(self, world: World) -> None
```

**Explanation:** Spawns the apartment's `Wardrobe` mesh (`wardrobe.dae`) together with its left and right hinged `Door` parts and attached `Handle` meshes. Each door uses a `ScrewAxisConnectionSpecification` with a Z-axis revolute screw axis, opposite opening angles (`-pi/2` and `+pi/2`), and `self.wardrobe_door_velocity_limit`, attached as `part_specifications` on the parent `Wardrobe` annotation specification.

**Contract (Docstring):** Spawn the wardrobe with its two hinged doors and their handles.

**Parameters:**
- `world`: `World`

**Returns:** `None`

**Implementation Details:**
- Key calls: `Wardrobe.get_annotation_specification('wardrobe.dae', BodySpecification.mesh('wardrobe.dae', self.mesh_path('wardrobe.da`, `Wardrobe.get_annotation_specification`, `BodySpecification.mesh`, `self.mesh_path`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Door.get_annotation_specification`, `ScrewAxisConnectionSpecification`, `ScrewAxisConnection.create_revolute_screw_axis`, `Vector3.Z`, `DegreeOfFreedomLimits.from_position_range_and_speed` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:63 (ApartmentEnvironment.create_world)`
