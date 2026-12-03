[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.kinematic_structure_entities`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py) (519 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 3 classes, 0 top-level functions, 12 total functions/methods (11 active, 1 test-only, 0 unreferenced)

## Overview

Defines `KinematicStructureEntitySpecification` with primitive/mesh factory classmethods (`box`, `mesh`, etc.) and recursive attachment/spawning (`spawn`, `attach_and_spawn_children`) for constructing kinematic trees.

> **Module docstring:** Specifications of kinematic structure entities, such as bodies and regions.

## Contents

- **Classes:** [`KinematicStructureEntitySpecification`](#class-kinematicstructureentityspecification) (11 methods), [`BodySpecification`](#class-bodyspecification) (1 methods), [`RegionSpecification`](#class-regionspecification) (0 methods)

## Classes

### Class `KinematicStructureEntitySpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L53-L461`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L53-L461) | **Bases:** `SpawnSpecification[TKinematicStructureEntity]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 9 prod, 0 test

World-independent, reusable description of a kinematic structure entity.

A specification is reusable: every materialization copies the prototype shapes and
the pose, so the specification never becomes bound to an entity or world.

The concrete domain-object type (e.g. `Body`/`Region`) is bound as the generic
parameter by each subclass and resolved at runtime in `to_domain_object`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shapes` | `ShapeCollection` | `field(default_factory=ShapeCollection)` | Prototype shapes with origins expressed in the entity frame. |
| `child_specifications` | `list[KinematicStructureEntitySpecification]` | `field(default_factory=list)` | The child specifications of this specification.  If set, the spawned entity will be a parent of the children. |
| `parent_T_self` | `HomogeneousTransformationMatrix` | `field(default_factory=HomogeneousTransformationMatrix)` | Default placement of the entity in its parent frame, used by `spawn` when the caller does not override it.  It is where the entity sits while its connection is at its zero position, also when the connection carries a `connection_T_child` offset. Identity by default. |
| `connection_specification` | `ConnectionSpecification \| None` | `None` | How the spawned entity attaches to its parent.  `None` means `spawn` uses a fixed connection. |

#### `KinematicStructureEntitySpecification.scale`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L100-L109`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L100-L109) (10 LOC)

```python
@property
def scale(self) -> Scale
```

**Explanation:** The extents of this specification's geometry.

This is the world-independent counterpart of
`semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.scale`,
so a specification can be measured before anything is spawned.

**Returns:** `Scale` — Returns `Scale(*bounds[1] - bounds[0])`.

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 3, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:165 (ApartmentEnvironment._build_sofa)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:489 (Door.get_annotation_specification)`

#### `KinematicStructureEntitySpecification.to_domain_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L111-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L111-L127) (17 LOC)

```python
def to_domain_object(self, name: str | None=None) -> TKinematicStructureEntity
```

**Explanation:** Materialize a new, world-independent kinematic structure entity from this spec.

The concrete domain-object type is resolved from this spec's bound generic
parameter.

**Parameters:**
- `name`: `str | None` = `None` — Optional name override. If None, the spec's own name is used.

**Returns:** `TKinematicStructureEntity` — The created kinematic structure entity.

**Implementation Details:**
- Key calls: `domain_object_type.from_shape_collection`, `self._resolved_name`, `self.shapes.copy_without_reference_frame`, `get_generic_type_parameters`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 21)
- Overridden by: `semantic_digital_twin.specifications.kinematic_structure_entities.BodySpecification.to_domain_object`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:185 (KinematicStructureEntitySpecification._spawn_attached)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:153 (SemanticAnnotationWithRootSpecification.spawn)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:491 (test_body_specification_from_3d_points_matches_direct_construction)`, `test/semantic_digital_twin_test/test_specifications.py:509 (test_unset_visual_shapes_are_shared_with_the_collision_shapes)`, `test/semantic_digital_twin_test/test_specifications.py:521 (test_empty_visual_shapes_leave_the_body_without_visual_geometry)`, `test/semantic_digital_twin_test/test_specifications.py:583 (test_to_domain_object_is_reusable)`, `test/semantic_digital_twin_test/test_specifications.py:584 (test_to_domain_object_is_reusable)` (+16 more)

#### `KinematicStructureEntitySpecification.attach_and_spawn_children`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L129-L162`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L129-L162) (34 LOC)

```python
def attach_and_spawn_children(self, world: World, entity: KinematicStructureEntity, connection_specification: ConnectionSpecification, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> None
```

**Explanation:** Shared spawn tail that opens `world.modify_world()`, attaches an already materialized `entity` to `parent` via `connection_specification.connect` using `parent_T_connection_for_child_at(parent_T_self or self.parent_T_self)`, and recursively calls `child.spawn(world, parent=entity)` for all `child_specifications`.

**Contract (Docstring):** Attach an already materialized `entity` to `parent` via
`connection_specification` and spawn this specification's children below it.

This is the shared tail of every spawn: entity specifications call it on
themselves, and annotation specifications call it on their root specification, so
the attach-and-descend sequence exists only once.

**Parameters:**
- `world`: `World` — The world the connection and the children are added to.
- `entity`: `KinematicStructureEntity` — The materialized entity to attach.
- `connection_specification`: `ConnectionSpecification` — How the entity attaches to its parent.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity to attach to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Overrides the specification's stored default pose. If None, the stored default is used.

**Returns:** `None`

**Implementation Details:**
- Key calls: `world.modify_world`, `connection_specification.connect`, `connection_specification.parent_T_connection_for_child_at`, `child.spawn`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:186 (KinematicStructureEntitySpecification._spawn_attached)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:165 (SemanticAnnotationWithRootSpecification.spawn)`

#### `KinematicStructureEntitySpecification._spawn_attached`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L164-L189`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L164-L189) (26 LOC)

```python
def _spawn_attached(self, world: World, connection_specification: ConnectionSpecification, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> TKinematicStructureEntity
```

**Explanation:** Materializes the domain entity via `self.to_domain_object(name)` and delegates attachment and recursive child spawning to `self.attach_and_spawn_children`.

**Contract (Docstring):** Materialize this entity, attach it to `parent` via
`connection_specification`, and spawn its geometry children.

**Parameters:**
- `world`: `World` — The world the entity and its parent connection are added to.
- `connection_specification`: `ConnectionSpecification` — How the entity attaches to its parent.
- `name`: `str | None` = `None` — Overrides the specification's own name. If None, the spec's name is used.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity to attach to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Overrides the specification's stored default pose. If None, the stored default is used.

**Returns:** `TKinematicStructureEntity` — The materialized kinematic structure entity.

**Implementation Details:**
- Key calls: `self.attach_and_spawn_children`, `self.to_domain_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:214 (KinematicStructureEntitySpecification.spawn)`

#### `KinematicStructureEntitySpecification.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L191-L216`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L191-L216) (26 LOC)

```python
def spawn(self, world: World, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> TKinematicStructureEntity
```

**Explanation:** Materializes the kinematic structure entity and attaches it to `parent` using `self.connection_specification` (defaulting to `FixedConnectionSpecification()`) by delegating to `self._spawn_attached`.

**Contract (Docstring):** Materialize the entity and attach it to `parent` via
`connection_specification`, defaulting to a fixed connection when none is
set.

**Parameters:**
- `world`: `World` — The world the entity and its parent connection are added to.
- `name`: `str | None` = `None` — Overrides the specification's own name. If None, the spec's name is used.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity to attach to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Overrides the specification's stored default pose. If None, the stored default is used.

**Returns:** `TKinematicStructureEntity` — The materialized kinematic structure entity.

**Implementation Details:**
- Key calls: `self._spawn_attached`, `FixedConnectionSpecification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 22)
- Overrides: `semantic_digital_twin.specifications.base.SpawnSpecification.spawn`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:162 (KinematicStructureEntitySpecification.attach_and_spawn_children)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:259 (SemanticAnnotationWithRootSpecification._mount_part_specifications)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:142 (test_body_specification_spawns_fixed)`, `test/semantic_digital_twin_test/test_specifications.py:150 (test_region_specification_spawns)`, `test/semantic_digital_twin_test/test_specifications.py:171 (test_region_specification_uses_connection_specification)`, `test/semantic_digital_twin_test/test_specifications.py:178 (test_body_and_connection_pose_and_name_override)`, `test/semantic_digital_twin_test/test_specifications.py:187 (test_body_and_connection_spawn_arg_overrides_stored_pose)` (+17 more)

#### `KinematicStructureEntitySpecification.box`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L219-L254`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L219-L254) (36 LOC)

```python
@classmethod
def box(cls, name: str, scale: Scale, color: Color | None=None, origin: HomogeneousTransformationMatrix | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, child_specifications: list[KinematicStructureEntitySpecification] | None=None, connection_specification: ConnectionSpecification | None=None) -> Self
```

**Explanation:** Classmethod factory returning a `KinematicStructureEntitySpecification` whose geometry is a single `Box(scale, origin, color)` wrapped in a `ShapeCollection`, with optional `parent_T_self`, `child_specifications`, and `connection_specification`. Widely used cross-package in scene setup and tests.

**Contract (Docstring):** Specification for a kinematic structure entity with a single box shape.

**Parameters:**
- `name`: `str` — The name of the body.
- `scale`: `Scale` — The extents of the box.
- `color`: `Color | None` = `None` — The color of the box.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — The origin of the box in the body frame. Defaults to identity.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The default placement of the entity in its parent frame. Defaults to identity.
- `child_specifications`: `list[KinematicStructureEntitySpecification] | None` = `None` — Specifications spawned as kinematic children of the entity. Defaults to none.
- `connection_specification`: `ConnectionSpecification | None` = `None` — How the entity attaches to its parent. Defaults to a fixed connection.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `Box(scale=scale, origin=origin or HomogeneousTransformationMatrix(), color=color or Color()).as_shape_collection`, `Box`, `HomogeneousTransformationMatrix`, `Color`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 2, dynamic: 5, tests: 113)
- Cross-package callers: `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:94 (MilkTransportDemonstration)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:105 (MilkTransportDemonstration)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:116 (MilkTransportDemonstration)`, `coraplex/demos/coraplex_unitree_g1_warehouse_demo/demo.py:106 (build_world)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:643 (KitchenSofa.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:399 (EntryWay.get_default_root_kinematic_structure_entity_specification)`
- Test references: `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:170 (_cache_off_center_mesh)`, `test/robokudo_test/test_foundation_pose.py:282 (box_mesh_file)`, `test/robokudo_test/test_foundation_pose.py:393 (test_mesh_file_declaring_its_unit_is_rewritten_in_meters)`, `test/robokudo_test/test_foundation_pose.py:418 (test_multi_part_mesh_is_rewritten_as_one_mesh)`, `test/robokudo_test/test_foundation_pose.py:417 (test_multi_part_mesh_is_rewritten_as_one_mesh)` (+108 more)

#### `KinematicStructureEntitySpecification.sphere`

- **Kind:** `classmethod` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L257-L293`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L257-L293) (37 LOC)

```python
@classmethod
def sphere(cls, name: str, radius: float, color: Color | None=None, origin: HomogeneousTransformationMatrix | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, child_specifications: list[KinematicStructureEntitySpecification] | None=None, connection_specification: ConnectionSpecification | None=None) -> Self
```

**Explanation:** Test-only classmethod factory creating a `KinematicStructureEntitySpecification` with a single `Sphere(radius, origin, color)` shape collection and optional parent placement, child specifications, and connection specification.

**Contract (Docstring):** Specification for a kinematic structure entity with a single sphere shape.

**Parameters:**
- `name`: `str` — The name of the kinematic structure entity.
- `radius`: `float` — The radius of the sphere.
- `color`: `Color | None` = `None` — The color of the sphere.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — The origin of the sphere in the kinematic structure entity frame. Defaults to identity.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The default placement of the entity in its parent frame. Defaults to identity.
- `child_specifications`: `list[KinematicStructureEntitySpecification] | None` = `None` — Specifications spawned as kinematic children of the entity. Defaults to none.
- `connection_specification`: `ConnectionSpecification | None` = `None` — How the entity attaches to its parent. Defaults to a fixed connection.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `Sphere(radius=radius, origin=origin or HomogeneousTransformationMatrix(), color=color or Color()).as_shape_collection`, `Sphere`, `HomogeneousTransformationMatrix`, `Color`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_specifications.py:426 (test_shape_constructors_spawn)`, `test/semantic_digital_twin_test/test_specifications.py:454 (test_shape_constructors_apply_parent_T_self)`

#### `KinematicStructureEntitySpecification.cylinder`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L296-L335`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L296-L335) (40 LOC)

```python
@classmethod
def cylinder(cls, name: str, width: float, height: float, color: Color | None=None, origin: HomogeneousTransformationMatrix | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, child_specifications: list[KinematicStructureEntitySpecification] | None=None, connection_specification: ConnectionSpecification | None=None) -> Self
```

**Explanation:** Classmethod factory creating a `KinematicStructureEntitySpecification` with a single `Cylinder(width, height, origin, color)` shape collection and optional placement, children, and connection specification.

**Contract (Docstring):** Specification for a kinematic structure entity with a single cylinder shape.

**Parameters:**
- `name`: `str` — The name of the kinematic structure entity.
- `width`: `float` — The diameter of the cylinder.
- `height`: `float` — The height of the cylinder.
- `color`: `Color | None` = `None` — The color of the cylinder.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — The origin of the cylinder in the kinematic structure entity frame. Defaults to identity.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The default placement of the entity in its parent frame. Defaults to identity.
- `child_specifications`: `list[KinematicStructureEntitySpecification] | None` = `None` — Specifications spawned as kinematic children of the entity. Defaults to none.
- `connection_specification`: `ConnectionSpecification | None` = `None` — How the entity attaches to its parent. Defaults to a fixed connection.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `Cylinder(width=width, height=height, origin=origin or HomogeneousTransformationMatrix(), color=color or Color()).as_shap`, `Cylinder`, `HomogeneousTransformationMatrix`, `Color`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:1388 (Cylinder.mesh)`
- Test references: `test/semantic_digital_twin_test/test_gltf_loader.py:172 (TestGLTFLoader.test_fusion_meshes_multiple)`, `test/semantic_digital_twin_test/test_specifications.py:427 (test_shape_constructors_spawn)`, `test/semantic_digital_twin_test/test_specifications.py:455 (test_shape_constructors_apply_parent_T_self)`

#### `KinematicStructureEntitySpecification.mesh`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L338-L378`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L338-L378) (41 LOC)

```python
@classmethod
def mesh(cls, name: str, filename: str, scale: Scale | None=None, color: Color | None=None, origin: HomogeneousTransformationMatrix | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None, child_specifications: list[KinematicStructureEntitySpecification] | None=None, connection_specification: ConnectionSpecification | None=None) -> Self
```

**Explanation:** Classmethod factory creating a `KinematicStructureEntitySpecification` whose geometry is a single `Mesh(filename, origin, scale, color)` loaded from disk. Heavily used cross-package by `coraplex` and `experiments` scene builders.

**Contract (Docstring):** Specification for a kinematic structure entity with a single mesh shape loaded
from a file.

**Parameters:**
- `name`: `str` — The name of the kinematic structure entity.
- `filename`: `str` — The path of the mesh file.
- `scale`: `Scale | None` = `None` — The scale applied to the mesh.
- `color`: `Color | None` = `None` — The color of the mesh.
- `origin`: `HomogeneousTransformationMatrix | None` = `None` — The origin of the mesh in the kinematic structure entity frame. Defaults to identity.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The default placement of the entity in its parent frame. Defaults to identity.
- `child_specifications`: `list[KinematicStructureEntitySpecification] | None` = `None` — Specifications spawned as kinematic children of the entity. Defaults to none.
- `connection_specification`: `ConnectionSpecification | None` = `None` — How the entity attaches to its parent. Defaults to a fixed connection.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `Mesh(filename=filename, origin=origin or HomogeneousTransformationMatrix(), scale=scale or Scale(), color=color or Color`, `Mesh`, `HomogeneousTransformationMatrix`, `Scale`, `Color`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 6, dynamic: 1, tests: 3)
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:177 (PlaceSettingObject.spawn)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:417 (FailureHandlingDemonstration.populate_scene)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:323 (GarmiCleanUpDemonstration.populate_scene)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:178 (MilkTransportDemonstration.populate_scene)`, `experiments/src/experiments/real_stretch_apartment_demo/demo.py:139 (StretchApartmentDemonstration.populate_scene)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:142 (ApartmentEnvironment._build_bedside_table)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:159 (ApartmentEnvironment._build_sofa)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:177 (ApartmentEnvironment._build_wall_meshes)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:219 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:199 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:237 (ApartmentEnvironment._build_wardrobe)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_multi_sim.py:1471 (_compiled_mesh_extents)`, `test/semantic_digital_twin_test/test_specifications.py:428 (test_shape_constructors_spawn)`, `test/semantic_digital_twin_test/test_specifications.py:456 (test_shape_constructors_apply_parent_T_self)`

#### `KinematicStructureEntitySpecification.from_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L381-L418`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L381-L418) (38 LOC)

```python
@classmethod
def from_event(cls, name: str, event: Event, parent_T_self: HomogeneousTransformationMatrix | None=None, child_specifications: list[KinematicStructureEntitySpecification] | None=None, connection_specification: ConnectionSpecification | None=None) -> Self
```

**Explanation:** Classmethod factory that converts a `random_events` spatial `Event` into a `BoundingBoxCollection` anchored to a temporary body, converts it to shapes, strips the temporary reference frame via `copy_without_reference_frame()`, and wraps it in a `KinematicStructureEntitySpecification` for composite geometries like hollow containers or walls with apertures.

**Contract (Docstring):** Specification whose shapes are the bounding boxes of a random event.

This is the construction used by semantic annotations with composite geometry
(hollow handles, container cases, walls minus apertures, ...).

**Parameters:**
- `name`: `str` — The name of the entity.
- `event`: `Event` — The event describing the geometry, in the entity frame.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The default placement of the entity in its parent frame. Defaults to identity.
- `child_specifications`: `list[KinematicStructureEntitySpecification] | None` = `None` — Specifications spawned as kinematic children of the entity. Defaults to none.
- `connection_specification`: `ConnectionSpecification | None` = `None` — How the entity attaches to its parent. Defaults to a fixed connection.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `BoundingBoxCollection.from_event(VolumetricBoundingBox, anchor, event).as_shapes().copy_without_reference_frame`, `BoundingBoxCollection.from_event(VolumetricBoundingBox, anchor, event).as_shapes`, `BoundingBoxCollection.from_event`, `HomogeneousTransformationMatrix`, `Body`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:396 (HasRootBody.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:610 (HasRootRegion.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1259 (HasCaseAsRootBody.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:212 (Handle.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:363 (Aperture.get_default_root_kinematic_structure_entity_specification)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:974 (Wall.get_default_root_kinematic_structure_entity_specification)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:445 (test_from_event_constructor_spawns)`, `test/semantic_digital_twin_test/test_specifications.py:459 (test_shape_constructors_apply_parent_T_self)`

#### `KinematicStructureEntitySpecification.from_3d_points`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L421-L461`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L421-L461) (41 LOC)

```python
@classmethod
def from_3d_points(cls, name: str, points_3d: list[Point3], minimum_thickness: float=0.005, singular_value_ratio_tolerance: float=1e-07, parent_T_self: HomogeneousTransformationMatrix | None=None, child_specifications: list[KinematicStructureEntitySpecification] | None=None, connection_specification: ConnectionSpecification | None=None) -> Self
```

**Explanation:** Classmethod factory that constructs a convex-hull `Mesh.from_3d_points` from `points_3d` (applying `minimum_thickness` for near-planar point clouds under `singular_value_ratio_tolerance`), strips any reference frame, and returns the resulting `KinematicStructureEntitySpecification`.

**Contract (Docstring):** Specification whose geometry is the convex hull of a point cloud.

**Parameters:**
- `name`: `str` — The name of the entity.
- `points_3d`: `list[Point3]` — The points whose convex hull defines the geometry.
- `minimum_thickness`: `float` = `0.005` — Thickness added when the points are near-planar.
- `singular_value_ratio_tolerance`: `float` = `1e-07` — Singular-value ratio tolerance for the planarity test.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The default placement of the entity in its parent frame. Defaults to identity.
- `child_specifications`: `list[KinematicStructureEntitySpecification] | None` = `None` — Specifications spawned as kinematic children of the entity. Defaults to none.
- `connection_specification`: `ConnectionSpecification | None` = `None` — How the entity attaches to its parent. Defaults to a fixed connection.

**Returns:** `Self` — The created specification.

**Implementation Details:**
- Key calls: `cls`, `ShapeCollection([Mesh.from_3d_points(points_3d, minimum_thickness=minimum_thickness, singular_value_ratio_tolerance=sing`, `ShapeCollection`, `Mesh.from_3d_points`, `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:814 (Floor.create_with_new_body_from_polytope_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:836 (Floor.get_default_root_kinematic_structure_entity_specification)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:464 (test_shape_constructors_apply_parent_T_self)`, `test/semantic_digital_twin_test/test_specifications.py:491 (test_body_specification_from_3d_points_matches_direct_construction)`

### Class `BodySpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L465-L508`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L465-L508) | **Bases:** `KinematicStructureEntitySpecification[Body]` | **Decorators:** `@dataclass` | **Class references:** 45 prod, 50 test

World-independent description of a
`semantic_digital_twin.world_description.world_entity.Body`.

Extends the kinematic-structure-entity specification with body-only properties: inertial
parameters and a separate visual shape collection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `inertial` | `Inertial \| None` | `None` | Inertia properties of created bodies.  None means the Body default. |
| `visual_shapes` | `ShapeCollection \| None` | `None` | Visual shapes when they differ from `shapes`.  None shares `shapes` for both collision and visual (one collection); an empty list means no visual geometry. |

#### `BodySpecification.to_domain_object`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L489-L508`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L489-L508) (20 LOC)

```python
def to_domain_object(self, name: str | None=None) -> Body
```

**Explanation:** Create a new, world-independent body from this specification.

**Parameters:**
- `name`: `str | None` = `None` — Optional name override, e.g. for spawning multiple bodies from the same specification.

**Returns:** `Body` — The created body.

**Implementation Details:**
- Key calls: `deepcopy`, `Body.from_shape_collection`, `self._resolved_name`, `self.shapes.copy_without_reference_frame`, `self.visual_shapes.copy_without_reference_frame`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.specifications.kinematic_structure_entities.KinematicStructureEntitySpecification.to_domain_object) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.specifications.kinematic_structure_entities.KinematicStructureEntitySpecification.to_domain_object`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:1591 (test_default_spec_matches_base_body)`, `test/semantic_digital_twin_test/test_specifications.py:1604 (test_default_spec_matches_case_body)`, `test/semantic_digital_twin_test/test_specifications.py:1620 (test_default_spec_matches_case_body_with_wall_thickness)`, `test/semantic_digital_twin_test/test_specifications.py:1635 (test_default_spec_matches_handle)`, `test/semantic_digital_twin_test/test_specifications.py:1646 (test_default_spec_matches_handle_without_explicit_scale)` (+4 more)

### Class `RegionSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:L512-L519`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py#L512-L519) | **Bases:** `KinematicStructureEntitySpecification[Region]` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 9 test

World-independent description of a
`semantic_digital_twin.world_description.world_entity.Region`.

Carries no fields beyond the base kinematic-structure-entity specification; it only
binds the materialized domain-object type to `Region`.

*No methods defined directly on this class (pure data/enum/marker class).*
