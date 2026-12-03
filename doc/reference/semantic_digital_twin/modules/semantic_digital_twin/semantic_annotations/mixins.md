[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.mixins`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py) (1263 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 10 classes, 0 top-level functions, 43 total functions/methods (39 active, 3 test-only, 1 unreferenced)

## Overview

Defines the foundational trait mixins for semantic annotations: `HasRootKinematicStructureEntity`, `HasRootBody`, `HasRootRegion`, `HasCaseAsRootBody`, `HasMovableJoint`, `IsGraspable`, `IsStorageSpace`, `HasSupportingSurface` (supporting-surface extraction, probabilistic surface sampling, planar free-space graphs), and `HasDrawnGraspsByDefault`.

> **Module docstring:** Mixins that give semantic annotations a shared trait, such as having a handle or moving
on a joint of their own.

## Contents

- **Classes:** [`IsPerceivable`](#class-isperceivable) (0 methods), [`HasRootKinematicStructureEntity`](#class-hasrootkinematicstructureentity) (11 methods), [`HasRootBody`](#class-hasrootbody) (2 methods), [`IsGraspable`](#class-isgraspable) (7 methods), [`HasDrawnGraspsByDefault`](#class-hasdrawngraspsbydefault) (1 methods), [`HasRootRegion`](#class-hasrootregion) (2 methods), [`HasMovableJoint`](#class-hasmovablejoint) (4 methods), [`IsStorageSpace`](#class-isstoragespace) (2 methods), [`HasSupportingSurface`](#class-hassupportingsurface) (10 methods), [`HasCaseAsRootBody`](#class-hascaseasrootbody) (4 methods)

## Classes

### Class `IsPerceivable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L114-L122`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L114-L122) | **Decorators:** `@dataclass(eq=False)` | **Class references:** 27 prod, 16 test

A mixin class for semantic annotations that can be perceived.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_label` | `str \| None` | `field(default=None, kw_only=True)` | The exact class label of the perceived object. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasRootKinematicStructureEntity`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L131-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L131-L326) | **Bases:** `SemanticAnnotation`, `Generic[TKinematicStructureEntity]`, `SubClassSafeGeneric`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 14 prod, 1 test

Base class for shared method for HasRootBody and HasRootRegion.

Building a specification takes two steps:
`get_default_root_kinematic_structure_entity_specification` describes the root entity's geometry,
and `get_annotation_specification` wraps that root into the spawnable
annotation specification.

.. code-block:: python

    Handle.get_annotation_specification(
        "handle",
        Handle.get_default_root_kinematic_structure_entity_specification(
            scale=Scale(0.1, 0.05, 0.05), thickness=0.01
        ),
    )

Every geometry parameter belongs to the first step, so a type's geometry is
described in exactly one place.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `TKinematicStructureEntity` | `field(kw_only=True)` | The root kinematic structure entity of the semantic annotation. |

#### `HasRootKinematicStructureEntity.combined_mesh`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L161-L175`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L161-L175) (15 LOC)

```python
@property
def combined_mesh(self) -> trimesh.Trimesh
```

**Explanation:** mesh expressed in the frame of `root`.

> **Note:** Rebuilt on every access, since the bodies move relative to each other
    with the world state.

**Returns:** `trimesh.Trimesh` — The collision geometry of every body of this annotation, merged into a single

**Implementation Details:**
- Key calls: `concatenate`, `shape.mesh_in_frame`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:180 (HasRootKinematicStructureEntity.scale)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:185 (HasRootKinematicStructureEntity.min_max_points)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:186 (HasRootKinematicStructureEntity.min_max_points)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:501 (IsGraspable.grasp_surface)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:760 (HasSupportingSurface.calculate_supporting_surface)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:909 (HasSupportingSurface.sample_points_from_surface)` (+1 more)

#### `HasRootKinematicStructureEntity.scale`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L178-L181`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L178-L181) (4 LOC)

```python
@property
def scale(self) -> Scale
```

**Explanation:** Property that computes the axis-aligned `Scale` `(dx, dy, dz)` of the annotation's root entity from `self.root.combined_mesh.bounds[1] - self.root.combined_mesh.bounds[0]`. Used cross-package by `coraplex`'s `ElevatorNavigation._pose_infront_of_elevator` to compute standoff distances.

**Returns:** `Scale`

**Implementation Details:**
- Key calls: `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:370 (ElevatorNavigation._pose_infront_of_elevator)`

#### `HasRootKinematicStructureEntity.min_max_points`

- **Kind:** `property` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L184-L187`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L184-L187) (4 LOC)

```python
@property
def min_max_points(self) -> tuple[Point3, Point3]
```

**Explanation:** Property returning the `(min_point, max_point)` `Point3` corners of `self.root.combined_mesh.bounds` in the root entity's local coordinate frame.

**Returns:** `tuple[Point3, Point3]`

**Implementation Details:**
- Key calls: `Point3.from_iterable`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:628 (TestFactories.test_supporting_surface_position_on_top_of_table)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:721 (TestFactories.test_sample_points_from_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:850 (TestFactories.test_sample_points_from_surface_with_object_and_category_of_interest)`

#### `HasRootKinematicStructureEntity.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L189-L190`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L189-L190) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Computes the hash of a root-entity-backed semantic annotation from the tuple `(self.__class__, self.root)`, ensuring two annotations of the same type bound to the same root entity hash identically in sets and dictionaries.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.SemanticAnnotation.__hash__`, `semantic_digital_twin.world_description.world_entity.WorldEntityWithID.__hash__`

#### `HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `abstract_classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L194-L220`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L194-L220) (27 LOC)

```python
@classmethod
@abstractmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> KinematicStructureEntitySpecification
```

**Explanation:** Abstract classmethod contract implemented by `HasRootBody` and `HasRootRegion` (and specialized by subclasses such as `Handle` or `HasCaseAsRootBody`) to construct a world-independent `KinematicStructureEntitySpecification` for the annotation's default root geometry.

**Contract (Docstring):** Build this type's default root entity specification, the geometry only.

Implemented once per root entity kind (`HasRootBody` yields a body
specification, `HasRootRegion` a region one) and overridden by types
whose geometry takes further parameters, such as a handle's `thickness` or a
case's `wall_thickness`. Those parameters live here and nowhere else, so a
type's geometry is described in a single place.

> **Warning:** The result carries no annotation. Spawning it directly puts a bare
    body or region into the world; pass it to
    `get_annotation_specification` to obtain the annotation.

**Parameters:**
- `name`: `str | None` = `None` — The name of entities created from the specification. `None` leaves naming to the spawning annotation, which overrides it with its own name.
- `scale`: `Scale | None` = `None` — The scale the geometry is generated from.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `KinematicStructureEntitySpecification` — The root entity specification.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootRegion.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Handle.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Aperture.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.EntryWay.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Door.get_default_root_kinematic_structure_entity_specification` (+2 more)

#### `HasRootKinematicStructureEntity.get_annotation_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L223-L263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L223-L263) (41 LOC)

```python
@classmethod
def get_annotation_specification(cls, name: str, root_specification: KinematicStructureEntitySpecification, *, parent_connection_specification: ConnectionSpecification | None=None, annotation_kwargs: dict | None=None, part_specifications: dict | None=None) -> SemanticAnnotationWithRootSpecification[Self]
```

**Explanation:** Classmethod factory that wraps a `root_specification` into a spawnable `SemanticAnnotationWithRootSpecification[Self]` carrying `name`, `cls`, `annotation_kwargs`, and part bindings converted via `cls._to_part_bindings(part_specifications)`. If `parent_connection_specification` is supplied, it overrides `root_specification.connection_specification`. Widely used both intra-package and cross-package (`coraplex`, `experiments`) to spawn structured semantic annotations.

**Contract (Docstring):** Wrap a root entity specification, typically from
`get_default_root_kinematic_structure_entity_specification`, into the spawnable annotation
specification.

The root geometry is always supplied by the caller. That builder owns every
geometry parameter (a scale, a handle's `thickness`, a case's
`wall_thickness`), so geometry is described in exactly one place.

**Parameters:**
- `name`: `str` — The name of the annotation and its root entity.
- `root_specification`: `KinematicStructureEntitySpecification` — The specification of the annotation's root entity.
- `parent_connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the root to its parent. When omitted, the root is fixed to its parent.
- `annotation_kwargs`: `dict | None` = `None` — Inert keyword arguments for the annotation constructor.
- `part_specifications`: `dict | None` = `None` — Nested annotation parts keyed by part-whole relationship field name.

**Returns:** `SemanticAnnotationWithRootSpecification[Self]` — The annotation specification.

**Implementation Details:**
- Key calls: `SemanticAnnotationWithRootSpecification`, `cls._to_part_bindings`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (4 sites) (cross-pkg: 4, intra-pkg: 35, dynamic: 0, tests: 48)
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.Door.get_annotation_specification`
- Cross-package callers: `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:321 (GarmiCleanUpDemonstration.populate_scene)`, `experiments/src/experiments/real_stretch_apartment_demo/demo.py:137 (StretchApartmentDemonstration.populate_scene)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:381 (RelationalCircuitExperimentShelfLayer.spawn)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:735 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:82 (ApartmentEnvironment._build_shelf)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:140 (ApartmentEnvironment._build_bedside_table)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:162 (ApartmentEnvironment._build_sofa)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:175 (ApartmentEnvironment._build_wall_meshes)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:217 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:235 (ApartmentEnvironment._build_wardrobe)` (+29 more)
- Test references: `test/conftest.py:765 (_elevator_world_setup)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:224 (test_fetched_world_accepts_new_specification_spawns)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:98 (TestFactories.test_handle_factory)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:902 (TestFactories.test_handle_with_thickness)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1085 (TestFactories.test_characterize_handle_geometry)` (+43 more)

#### `HasRootKinematicStructureEntity._to_part_bindings`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L266-L285`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L266-L285) (20 LOC)

```python
@staticmethod
def _to_part_bindings(part_specifications: dict | None) -> list[PartSpecificationBinding]
```

**Explanation:** Convert the keyword-friendly mapping of parts into the bindings the
specification stores.

**Parameters:**
- `part_specifications`: `dict | None` — Nested annotation parts keyed by part-whole relationship field name, each a single specification or a list of them.

**Returns:** `list[PartSpecificationBinding]` — One binding per named field.

**Implementation Details:**
- Key calls: `PartSpecificationBinding`, `isinstance`, `list`, `part_specifications.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:262 (HasRootKinematicStructureEntity.get_annotation_specification)`

#### `HasRootKinematicStructureEntity._mount_strategy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L287-L310`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L287-L310) (24 LOC)

```python
def _mount_strategy(self, *, main_has_root_body_annotation: HasRootBody, relationship: IsPartWholeRelationship) -> None
```

**Explanation:** Realize this part's relationship to the whole in the kinematic structure: it
becomes a kinematic child of the whole, or of the whole's parent when
`IsPartWholeRelationship.mounts_part_on_parent_of_whole` is set, keeping
its connection type and pose. Parts such as apertures that cut the whole override this.

**Parameters:**
- `main_has_root_body_annotation`: `HasRootBody` — The annotation (the whole) this one is being added to as a part.
- `relationship`: `IsPartWholeRelationship` — The metadata of the part-whole relationship field being mounted into, describing how the mount affects the whole.

**Returns:** `None`

**Implementation Details:**
- Key calls: `main_has_root_body_annotation._world.move_branch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.Aperture._mount_strategy`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Door._mount_strategy`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:64 (HasParts.add)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:316 (Aperture._mount_strategy)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:438 (Door._mount_strategy)`

#### `HasRootKinematicStructureEntity.global_transform`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L313-L314`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L313-L314) (2 LOC)

```python
@property
def global_transform(self) -> HomogeneousTransformationMatrix
```

**Explanation:** Property returning the root entity's current `HomogeneousTransformationMatrix` in the world frame by delegating directly to `self.root.global_transform`.

**Returns:** `HomogeneousTransformationMatrix`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (8 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 25, tests: 120)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/perception.py:116 (PerceptionQuery.from_world)`, `coraplex/src/coraplex/perception.py:190 (Detection.apply_to)`, `coraplex/src/coraplex/querying/grasp_closeness.py:105 (GraspsByCloseness.__call__)`, `robokudo/src/robokudo/io/camera_interface.py:621 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`, `robokudo/src/robokudo/io/camera_interface.py:620 (ROSCameraInterface.warn_if_world_disagrees_with_tf)`, `robokudo/src/robokudo/io/ray_tracing_camera_interface.py:125 (RayTracingCameraInterface._write_frame_to_cas)` (+19 more)
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:383 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:386 (test_navigate_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:474 (test_reach_action_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:511 (test_follow_tcp_path_multi)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:534 (test_follow_tcp_path_multi)` (+115 more)

#### `HasRootKinematicStructureEntity.connections`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L317-L318`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L317-L318) (2 LOC)

```python
@property
def connections(self) -> list[Connection]
```

**Explanation:** Property returning all `Connection` objects in the kinematic branch rooted at `self.root` by delegating to `self._world.get_connections_of_branch(self.root)`.

**Returns:** `list[Connection]`

**Implementation Details:**
- Key calls: `self._world.get_connections_of_branch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain.connections`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/robots/minimal_robot.py:66 (MinimalRobot._setup_hardware_interfaces)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:427 (AbstractRobotPart.active_connections)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1424 (AbstractRobot.controlled_connections)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1435 (AbstractRobot.degrees_of_freedom_with_hardware_interface)`, `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:1532 (AbstractRobot._one_dof_connections)`

#### `HasRootKinematicStructureEntity._kinematic_structure_entities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L320-L326`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L320-L326) (7 LOC)

```python
def _kinematic_structure_entities(self, visited: set[int]) -> list[KinematicStructureEntity]
```

**Explanation (Inherited from `semantic_digital_twin.world_description.world_entity.SemanticAnnotation._kinematic_structure_entities`):** Returns the kinematic structure entities that are part of this semantic
annotation. This is done by iterating over all fields of the semantic annotation
and checking if they are kinematic structure entities or lists of kinematic
structure entities. If a field is a semantic annotation, its kinematic structure
entities are also added to the result, via the potentially overridden
`kinematic_structure_entities` property.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `visited`: `set[int]` — A set of ids of semantic annotations that have already been visited in the current chain of calls.

**Returns:** `list[KinematicStructureEntity]` — A list of kinematic structure entities that are part of this semantic annotation.

**Implementation Details:**
- Key calls: `self._world.get_kinematic_structure_entities_of_branch`, `visited.add`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `semantic_digital_twin.world_description.world_entity.SemanticAnnotation._kinematic_structure_entities`
- Overridden by: `semantic_digital_twin.robots.robot_parts.RobotKinematicChain._kinematic_structure_entities`
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/robots/robot_parts.py:606 (RobotKinematicChain._kinematic_structure_entities)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/world_entity.py:827 (SemanticAnnotation._kinematic_structure_entities._resolve_item)`

### Class `HasRootBody`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L330-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L330-L400) | **Bases:** `HasRootKinematicStructureEntity[Body]`, `HasMaterialElasticity`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 29 test

Abstract base class for all objects which have a unambiguous root reference frame.

Each semantic annotation refers to a single Body. Each subclass automatically
derives a MatchRule from its own class name and the names of its ancestors.
 This makes specialized subclasses naturally more specific than their bases.

#### `HasRootBody.create_with_new_body_in_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L340-L364`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L340-L364) (25 LOC)

```python
@classmethod
def create_with_new_body_in_world(cls, name: str, world: World, world_root_T_self: HomogeneousTransformationMatrix | None=None, parent_connection_specification: ConnectionSpecification | None=None, scale: Scale | None=None) -> Self
```

**Explanation:** Convenience classmethod that builds a default root `BodySpecification` for `scale` via `get_default_root_kinematic_structure_entity_specification`, wraps it with `get_annotation_specification`, and immediately spawns the resulting body and semantic annotation into `world` at `world_root_T_self`.

**Contract (Docstring):** Create a new semantic annotation with a new body in the given world.

**Parameters:**
- `name`: `str` — The name of the semantic annotation.
- `world`: `World` — The world to add the annotation and body to.
- `world_root_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The initial pose of the body in the world root frame.
- `parent_connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the body to the world root. When omitted, the entity is fixed to the world root.
- `scale`: `Scale | None` = `None` — The scale used to generate the geometry of the body. When omitted, the type's default geometry scale applies.

**Returns:** `Self` — The created semantic annotation instance.

**Implementation Details:**
- Key calls: `cls.get_annotation_specification(name, cls.get_default_root_kinematic_structure_entity_specification(scale=scale), paren`, `cls.get_annotation_specification`, `cls.get_default_root_kinematic_structure_entity_specification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (67 sites) (cross-pkg: 0, intra-pkg: 67, dynamic: 0, tests: 234)
- Overridden by: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.create_with_new_body_in_world`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:250 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:244 (ProcthorDoor._add_single_door_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_parser.py:422 (ProcthorWall.add_to_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:56 (drawer_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:46 (drawer_from_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/procthor/procthor_pipelines.py:100 (door_from_body_in_world)` (+61 more)
- Test references: `test/conftest.py:723 (_apartment_world_setup)`, `test/conftest.py:783 (_elevator_world_setup)`, `test/conftest.py:1311 (kitchen_environment_fixture)`, `test/conftest.py:1300 (kitchen_environment_fixture)`, `test/conftest.py:1289 (kitchen_environment_fixture)` (+229 more)

#### `HasRootBody.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L367-L400`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L367-L400) (34 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> BodySpecification
```

**Explanation:** Classmethod producing a reusable `BodySpecification` for a `HasRootBody` annotation. When `scale` is `None`, it returns a geometry-less `BodySpecification`; otherwise it constructs a solid box via `BodySpecification.from_event` from `scale.to_simple_event().as_composite_set()`. Used cross-package by `experiments.shelf_generation_experiments`.

**Contract (Docstring):** Build the default body specification whose geometry matches what
`create_with_new_body_in_world` generates from `scale`.

This is the geometry-extraction counterpart of the factory: instead of
mutating a world, it returns a reusable, world-independent specification.

> **Warning:** The result carries no annotation. Spawning it directly puts a bare
    body into the world; pass it to `get_annotation_specification` to
    obtain the annotation.

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification. `None` leaves naming to the spawning annotation, which overrides it with its own name.
- `scale`: `Scale | None` = `None` — The scale used to generate the box geometry. `None` yields a geometry-less specification, matching a factory call without a scale.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `BodySpecification` — A body specification with a single solid box derived from `scale`.

**Implementation Details:**
- Key calls: `BodySpecification.from_event`, `scale.to_simple_event().as_composite_set`, `scale.to_simple_event`, `BodySpecification`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 9)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Overridden by: `semantic_digital_twin.robots.robot_parts.AbstractRobotPart.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasCaseAsRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Handle.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Door.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Floor.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Wall.get_default_root_kinematic_structure_entity_specification`
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:383 (RelationalCircuitExperimentShelfLayer.spawn)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:362 (HasRootBody.create_with_new_body_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:526 (Door.get_default_root_kinematic_structure_entity_specification)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:531 (test_has_root_body_default_specification_without_scale_is_geometryless)`, `test/semantic_digital_twin_test/test_specifications.py:1591 (test_default_spec_matches_base_body)`, `test/semantic_digital_twin_test/test_specifications.py:1733 (test_annotation_spec_base_body)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`, `test/semantic_digital_twin_test/test_specifications.py:2013 (test_inert_annotation_kwargs_reach_constructor)` (+4 more)

### Class `IsGraspable`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L404-L532`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L404-L532) | **Bases:** `HasRootBody`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 50 prod, 14 test

A mixin class for semantic annotations that state where they may be grasped, by
their `grasp_strategy`, and offer grasp candidates.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `grasp_candidate_count` | `int` | `field(default=12, kw_only=True)` | How many grasp candidates the annotation offers. |

#### `IsGraspable.grasp_strategy`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L416-L420`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L416-L420) (5 LOC)

```python
@classproperty
def grasp_strategy(cls) -> GraspStrategy
```

**Explanation:** Class-level property returning `GraspFromAnySide()`.

**Returns:** `GraspStrategy` — Where the annotation may be grasped.

**Implementation Details:**
- Key calls: `GraspFromAnySide`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 3)
- Overridden by: `semantic_digital_twin.semantic_annotations.part_whole.furniture_parts.HasRim.grasp_strategy`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Handle.grasp_strategy`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Rim.grasp_strategy`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Cutlery.grasp_strategy`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:115 (GraspTrials.drawn_grasps)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:479 (IsGraspable.drawn_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:318 (test_bowl_grasps_approach_from_above)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:329 (test_bowl_grasp_fingers_close_across_the_rim_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:344 (test_bowl_grasps_close_on_the_middle_of_the_wall)`

#### `IsGraspable.grasp_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L422-L444`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L422-L444) (23 LOC)

```python
def grasp_candidates(self, model_registry: ModelRegistry | None=None, result_pattern: Callable[[], Match[GraspResult]] | None=None) -> list[GraspCandidate]
```

**Explanation:** Returns a list of `GraspCandidate` objects for this annotation. If `self.grasped_part()` resolves to a distinct part (for example a handle on a door), it delegates recursively to `part.grasp_candidates(...)`; otherwise it returns `self.default_grasp_candidates()` when `model_registry is None` or draws learned candidates via `self.drawn_grasp_candidates(model_registry, result_pattern)`. Heavily used cross-package by `coraplex` (`GraspsByCloseness`) and `experiments.sage_10k` demos.

**Contract (Docstring):** The grasps this annotation offers, in no particular order: those of its
`grasped_part` when it is grasped at one of its parts; otherwise
`drawn_grasp_candidates`, or the `default_grasp_candidates` while no
model is given.

**Parameters:**
- `model_registry`: `ModelRegistry | None` = `None` — Answers the statement of where the object may be grasped.
- `result_pattern`: `Callable[[], Match[GraspResult]] | None` = `None` — Builds the pattern of the result the grasps asked of `model_registry` are to have had, such as `semantic_digital_twin.grasping.object_relative_grasp.GraspResult.lifting_pattern`; any result when `None`.

**Returns:** `list[GraspCandidate]`

**Implementation Details:**
- Key calls: `self.drawn_grasp_candidates`, `self.default_grasp_candidates`, `part.grasp_candidates`, `self.grasped_part`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (9 sites) (cross-pkg: 9, intra-pkg: 0, dynamic: 6, tests: 100)
- Cross-package callers: `coraplex/src/coraplex/querying/grasp_closeness.py:107 (GraspsByCloseness.__call__)`, `experiments/src/experiments/sage_10k/demos.py:326 (Sage10kTVStudioDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:402 (Sage10kCraftsmanLobbyDemo.plan)`, `experiments/src/experiments/sage_10k/demos.py:481 (Sage10kTropicalWarehouse.plan)`, `experiments/src/experiments/sage_10k/demos.py:549 (Sage10kVaporwave.plan)`, `experiments/src/experiments/sage_10k/demos.py:638 (Sage10kEclecticResidence.plan)` (+3 more)
- Test references: `test/coraplex_test/test_actions/test_action_as_statechart_node.py:691 (test_a_pick_up_and_its_grasp_and_reach_let_the_gripper_touch)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:713 (test_a_place_lets_the_gripper_holding_its_object_touch)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:736 (test_opening_lets_the_gripper_on_the_handle_touch)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:809 (test_a_pick_up_grasps_reattaches_and_lifts_as_its_own_steps)`, `test/coraplex_test/test_actions/test_action_as_statechart_node.py:830 (test_a_place_reattaches_and_retracts_as_its_own_steps)` (+95 more)

#### `IsGraspable.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L446-L463`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L446-L463) (18 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GraspCandidate]` — The grasps offered while no model is given: the object at its own origin, approached from evenly spaced yaws about its z-axis, which needs no knowledge of its shape.

**Implementation Details:**
- Key calls: `GraspCandidate`, `Pose`, `RotationMatrix.from_rpy`, `np.linspace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.semantic_annotations.mixins.HasDrawnGraspsByDefault.default_grasp_candidates`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Handle.default_grasp_candidates`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Cutlery.default_grasp_candidates`, `semantic_digital_twin.semantic_annotations.semantic_annotations.ShapeSortingPiece.default_grasp_candidates`, `semantic_digital_twin.semantic_annotations.semantic_annotations.BoltHead.default_grasp_candidates`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Bolt.default_grasp_candidates`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Screwdriver.default_grasp_candidates`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:443 (IsGraspable.grasp_candidates)`

#### `IsGraspable.drawn_grasp_candidates`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L465-L487`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L465-L487) (23 LOC)

```python
def drawn_grasp_candidates(self, model_registry: ModelRegistry | None=None, result_pattern: Callable[[], Match[GraspResult]] | None=None) -> list[GraspCandidate]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `model_registry`: `ModelRegistry | None` = `None` — Answers the statement of `grasp_strategy`; `None` draws uniformly from what it allows.
- `result_pattern`: `Callable[[], Match[GraspResult]] | None` = `None` — Builds the pattern of the result the grasps are to have had; any result when `None`.

**Returns:** `list[GraspCandidate]` — Grasps drawn from the statement of `grasp_strategy` that reach the surface of the object, at most `grasp_candidate_count` of them.

**Implementation Details:**
- Key calls: `grasp.grasp_candidate`, `grasp.reaches_surface_of`, `draw_grasps`, `self.grasp_strategy.statement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:444 (IsGraspable.grasp_candidates)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:547 (HasDrawnGraspsByDefault.default_grasp_candidates)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:268 (test_an_annotation_can_state_where_it_may_be_grasped)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:466 (test_drawn_cutlery_grasps_come_from_above_across_its_length)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:823 (test_drawn_handle_grasps_hold_the_bar_on_its_axis_and_close_across_it)`

#### `IsGraspable.grasp_surface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L489-L509`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L489-L509) (21 LOC)

```python
def grasp_surface(self) -> trimesh.Trimesh
```

**Explanation:** Implementation defined in source.

**Returns:** `trimesh.Trimesh` — The surface that grasps are placed on, in the root body's frame: that of every body the annotation references, its parts included, each as what it looks like, or else what it collides as.

**Implementation Details:**
- Key calls: `trimesh.util.concatenate`, `NoGraspGeometry`, `self._distinct_bodies`, `surface.apply_transform`, `self._world.compute_forward_kinematics_np`, `surfaces.append`
- Raises: `NoGraspGeometry` (If none of the bodies has either.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 10)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_strategies.py:106 (SurfaceGraspStrategy.conditions)`, `semantic_digital_twin/src/semantic_digital_twin/grasping/surface_grasp.py:113 (SurfaceGrasp._surface_point)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:518 (IsGraspable.grasp_axis)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:308 (test_bowl_grasps_sit_in_the_middle_of_the_rims_height)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:348 (test_bowl_grasps_close_on_the_middle_of_the_wall)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:365 (test_a_wall_is_pinched_as_deep_as_asked)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:403 (test_a_container_without_a_rim_is_pinched_as_far_into_its_rim_depth_as_asked)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:619 (test_the_surface_of_an_object_includes_its_split_off_parts)` (+5 more)

#### `IsGraspable.grasp_axis`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L511-L525`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L511-L525) (15 LOC)

```python
def grasp_axis(self) -> LineSegment3
```

**Explanation:** Implementation defined in source.

**Returns:** `LineSegment3` — The axis an elongated object is grasped around, in the root body's frame: through the centre of the bounding box of `grasp_surface`, along its longest extent, from its lower to its upper end.

**Implementation Details:**
- Key calls: `LineSegment3`, `Point3.from_iterable`, `int`, `np.argmax`, `self.grasp_surface`
- Raises: `NoGraspGeometry` (If the object has no grasp surface.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/axial_grasp.py:61 (AxialGrasp.grasp_candidate)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:890 (test_the_grasp_axis_of_a_bar_runs_through_its_centre_along_its_length)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:922 (test_an_axial_grasp_follows_the_axis_its_object_states)`

#### `IsGraspable.grasped_part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L527-L532`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L527-L532) (6 LOC)

```python
def grasped_part(self) -> IsGraspable
```

**Explanation:** Implementation defined in source.

**Returns:** `IsGraspable` — The annotation whose surface the object is grasped at; the object itself unless one of its parts is grasped instead.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 5)
- Overridden by: `semantic_digital_twin.semantic_annotations.part_whole.furniture_parts.HasHandle.grasped_part`, `semantic_digital_twin.semantic_annotations.part_whole.furniture_parts.HasRim.grasped_part`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Bolt.grasped_part`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/grasping/grasp_trials.py:107 (GraspTrials.grasped_part)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:439 (IsGraspable.grasp_candidates)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:143 (HasHandle.grasped_part)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/furniture_parts.py:168 (HasRim.grasped_part)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:2544 (Bolt.grasped_part)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:562 (test_the_grasped_part_of_an_object_with_a_handle_is_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:573 (test_an_object_without_its_handle_is_grasped_as_it_offers_otherwise)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1038 (test_a_bowl_is_grasped_at_its_rim)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_grasp_candidates.py:1045 (test_a_bowl_without_a_rim_is_grasped_as_a_whole)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:155 (test_bolt_grasp_candidates_delegate_to_bolt_head)`

### Class `HasDrawnGraspsByDefault`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L536-L547`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L536-L547) | **Bases:** `IsGraspable`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 4 prod, 2 test

A mixin class for semantic annotations whose shape is known well enough that, while
no model is given, their grasps are drawn uniformly from where their
`grasp_strategy` allows instead of taken at their origin.

#### `HasDrawnGraspsByDefault.default_grasp_candidates`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L543-L547`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L543-L547) (5 LOC)

```python
def default_grasp_candidates(self) -> list[GraspCandidate]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[GraspCandidate]` — Grasps drawn uniformly from where `grasp_strategy` allows.

**Implementation Details:**
- Key calls: `self.drawn_grasp_candidates`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.IsGraspable.default_grasp_candidates`

### Class `HasRootRegion`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L551-L614`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L551-L614) | **Bases:** `HasRootKinematicStructureEntity[Region]`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 6 prod, 3 test

A mixin class for semantic annotations that have a region.

#### `HasRootRegion.create_with_new_region_in_world`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L557-L581`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L557-L581) (25 LOC)

```python
@classmethod
def create_with_new_region_in_world(cls, name: str, world: World, world_root_T_self: HomogeneousTransformationMatrix | None=None, parent_connection_specification: ConnectionSpecification | None=None, scale: Scale | None=None) -> Self
```

**Explanation:** Convenience classmethod that creates a default `RegionSpecification` from `scale`, wraps it via `get_annotation_specification`, and spawns the region and semantic annotation into `world` at `world_root_T_self`.

**Contract (Docstring):** Create a new semantic annotation with a new region in the given world.

**Parameters:**
- `name`: `str` — The name of the semantic annotation.
- `world`: `World` — The world to add the annotation and region to.
- `world_root_T_self`: `HomogeneousTransformationMatrix | None` = `None` — The initial pose of the region in the world root frame.
- `parent_connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the region to the world root. When omitted, the entity is fixed to the world root.
- `scale`: `Scale | None` = `None` — The scale used to generate the region area geometry.

**Returns:** `Self` — The created semantic annotation instance.

**Implementation Details:**
- Key calls: `cls.get_annotation_specification(name, cls.get_default_root_kinematic_structure_entity_specification(scale=scale), paren`, `cls.get_annotation_specification`, `cls.get_default_root_kinematic_structure_entity_specification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 9)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:259 (WindowRecess.add_to_wall)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:297 (Aperture.create_with_new_region_in_world_from_body)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1219 (test_elevator_navigation_needs_doors_that_can_open)`, `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1248 (test_elevator_navigation_needs_a_cabin_that_can_move)`, `test/coraplex_test/test_plan/test_node_json_round_trips.py:275 (_elevator_navigation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:379 (TestFactories.test_aperture_factory)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:918 (TestFactories.test_add_aperture_geometry)` (+4 more)

#### `HasRootRegion.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L584-L614`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L584-L614) (31 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None) -> RegionSpecification
```

**Explanation:** Classmethod producing a reusable `RegionSpecification` for a `HasRootRegion` annotation. Returns an empty `RegionSpecification` when `scale is None`, or builds a box-area region via `RegionSpecification.from_event` from `scale.to_simple_event().as_composite_set()`.

**Contract (Docstring):** Build the default region specification whose geometry matches what
`create_with_new_region_in_world` generates.

> **Warning:** The result carries no annotation. Spawning it directly puts a bare
    region into the world; pass it to `get_annotation_specification` to
    obtain the annotation.

**Parameters:**
- `name`: `str | None` = `None` — The name of regions created from the specification. `None` leaves naming to the spawning annotation, which overrides it with its own name.
- `scale`: `Scale | None` = `None` — The scale used to generate the region area geometry. `None` yields a geometry-less specification, matching the bare region of the base factory.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.

**Returns:** `RegionSpecification` — A region specification.

**Implementation Details:**
- Key calls: `RegionSpecification.from_event`, `scale.to_simple_event().as_composite_set`, `scale.to_simple_event`, `RegionSpecification`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.Aperture.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.semantic_annotations.EntryWay.get_default_root_kinematic_structure_entity_specification`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:579 (HasRootRegion.create_with_new_region_in_world)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:547 (test_has_root_region_default_specification_without_scale_is_geometryless)`, `test/semantic_digital_twin_test/test_specifications.py:1807 (_spawn_with_parts)`

### Class `HasMovableJoint`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L618-L683`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L618-L683) | **Bases:** `HasRootBody`, `Mixin`, `ABC` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 7 prod, 0 test

A mixin class for semantic annotations whose root moves relative to its parent, such
as a door on its hinge or a drawer on its rails.

#### `HasMovableJoint.movable_joint`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L625-L638`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L625-L638) (14 LOC)

```python
@property
def movable_joint(self) -> ActiveConnection1DOF | None
```

**Explanation:** Property that inspects `self.root.parent_connection` and returns it if it is an `ActiveConnection1DOF`, or `None` when the annotation's root is fixed or unmounted. Used cross-package by `coraplex`'s `ElevatorNavigation._elevator_open_at_floor` to check and command actuated doors.

**Contract (Docstring):** The connection the root hangs from, which moves the annotation relative to its
parent.

`None` while the root cannot move, such as a door fixed to its parent before
it is mounted on a hinge.

**Returns:** `ActiveConnection1DOF | None`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 5, dynamic: 8, tests: 49)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:390 (ElevatorNavigation._elevator_open_at_floor)`, `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:394 (ElevatorNavigation._elevator_open_at_floor)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:646 (HasMovableJoint.opening_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:648 (HasMovableJoint.opening_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:649 (HasMovableJoint.opening_ratio)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:688 (Elevator.drive_to_floor)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:690 (Elevator.drive_to_floor)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1266 (test_elevator_navigation)`, `test/experiments_test/test_sage10k.py:110 (test_door_opening)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1158 (TestArticulateGraspedMechanism.test_open)`, `test/giskardpy_test/test_motion_statechart/test_other_tasks.py:1339 (TestArticulateGraspedMechanism.test_unscrew_and_tighten_bottle_cap)`, `test/semantic_digital_twin_test/test_orm/test_orm.py:391 (test_door_swings_about_its_hinge_after_orm_round_trip)` (+44 more)

#### `HasMovableJoint.opening_ratio`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L641-L651`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L641-L651) (11 LOC)

```python
@property
def opening_ratio(self) -> float
```

**Explanation:** Property computing the normalized `[0.0, 1.0]` opening progress of `self.movable_joint` as `(position - lower) / (upper - lower)` using `self.movable_joint.dof.limits`. Raises `MissingMovableJointError(self)` if `self.movable_joint is None`.

**Contract (Docstring):** How far the root stands along the travel of `movable_joint`: `0` at its
lower limit, where a door or drawer stands closed, and `1` at its upper limit.

**Returns:** `float`

**Implementation Details:**
- Key calls: `MissingMovableJointError`
- Raises: `MissingMovableJointError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 9)
- Polymorphic/dynamic production references: `coraplex/src/coraplex/robot_plans/plan_transformations.py:190 (DrawerOpening._closed_drawers_containing)`, `segmind/src/segmind/detectors/mechanism_detector_nodes.py:73 (OpeningDetector.update_context_and_events)`
- Test references: `test/coraplex_test/test_plan/test_plan_transformations.py:837 (test_a_drawer_reports_how_far_it_stands_open)`, `test/coraplex_test/test_plan/test_plan_transformations.py:841 (test_a_drawer_reports_how_far_it_stands_open)`, `test/segmind_test/test_detectors/test_openings.py:209 (test_an_event_carries_the_opening_ratio_of_the_drawer)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1666 (test_drawer_without_a_movable_joint_has_no_opening_ratio)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1692 (test_a_door_on_its_hinge_reports_how_far_it_stands_open)` (+4 more)

#### `HasMovableJoint.calculate_self_T_movable_joint`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L654-L662`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L654-L662) (9 LOC)

```python
@abstractmethod
def calculate_self_T_movable_joint(self, axis: Vector3) -> HomogeneousTransformationMatrix
```

**Explanation:** Calculate where the joint that moves this annotation sits, relative to its root.

**Parameters:**
- `axis`: `Vector3` — The axis the joint moves along or about, in the root frame.

**Returns:** `HomogeneousTransformationMatrix` — The pose of the joint frame in the root frame.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 11)
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.Door.calculate_self_T_movable_joint`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Drawer.calculate_self_T_movable_joint`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Elevator.calculate_self_T_movable_joint`, `semantic_digital_twin.semantic_annotations.semantic_annotations.BottleCap.calculate_self_T_movable_joint`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:679 (HasMovableJoint.mount_on_movable_joint)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:441 (TestFactories.test_door_movable_joint_needs_a_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:456 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:472 (TestFactories.test_door_movable_joint_is_on_the_vertical_edge_opposite_the_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:490 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:489 (TestFactories.test_door_movable_joint_is_on_the_same_edge_for_an_axis_of_either_sign)` (+6 more)

#### `HasMovableJoint.mount_on_movable_joint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L664-L683`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L664-L683) (20 LOC)

```python
def mount_on_movable_joint(self, connection_specification: ScrewAxisConnectionSpecification) -> ScrewAxisConnection
```

**Explanation:** Replace the connection the root hangs from with one built from
`connection_specification`, placed where
`calculate_self_T_movable_joint` puts the joint, keeping the annotation
where it is.

**Parameters:**
- `connection_specification`: `ScrewAxisConnectionSpecification` — The joint to mount on. Its own `connection_T_child` is ignored, and the specification is left unchanged.

**Returns:** `ScrewAxisConnection` — The connection the root now hangs from.

**Implementation Details:**
- Key calls: `placed_specification.reconnect`, `dataclasses.replace`, `self.calculate_self_T_movable_joint(connection_specification.screw_axis.unit_direction).inverse`, `self.calculate_self_T_movable_joint`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 8)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:733 (Sage10kDoor._create_hinge_in_world)`
- Test references: `test/experiments_test/test_sage10k.py:76 (wall_door_handle_world)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:513 (TestFactories.test_door_mounts_on_a_hinge_opposite_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1487 (test_drawer_mounts_on_its_movable_joint_where_it_stands)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1537 (test_a_door_on_a_horizontal_hinge_swings_about_the_edge_opposite_its_handle)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1577 (test_a_mounted_drawer_slides_along_its_axis)` (+3 more)

### Class `IsStorageSpace`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L693-L727`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L693-L727) | **Bases:** `HasRootBody`, `Generic[THasRootBody]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 3 prod, 2 test

A mixin class for semantic annotations that represent storage spaces.

Used to afterthefact add object for example to a table, and have those objects move
with the table when it is moved.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `objects` | `list[THasRootBody]` | `field(default_factory=list, hash=False, kw_only=True)` | The occupants currently contained in/on this annotation. |

#### `IsStorageSpace.add_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L707-L711`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L707-L711) (5 LOC)

```python
@synchronized_attribute_modification
def add_object(self, object: HasRootBody)
```

**Explanation:** Reparents `object.root` under `self.root` in `self._world` using `move_branch(..., enable_unsafe_inside_world_block=True)` and appends `object` to `self.objects`.

**Parameters:**
- `object`: `HasRootBody`

**Implementation Details:**
- Key calls: `self.objects.append`, `self._world.move_branch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 19, tests: 15)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:867 (HasSupportingSurface.infer_objects_on_surface)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:708 (TestFactories.test_sample_points_from_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:707 (TestFactories.test_sample_points_from_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:755 (TestFactories.test_sample_points_from_surface_with_category_of_interest)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:754 (TestFactories.test_sample_points_from_surface_with_category_of_interest)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:753 (TestFactories.test_sample_points_from_surface_with_category_of_interest)` (+10 more)

#### `IsStorageSpace.get_objects_of_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L713-L727`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L713-L727) (15 LOC)

```python
def get_objects_of_type(self, object_type: type[SemanticAnnotation]) -> list[HasRootBody]
```

**Explanation:** Returns all objects of a given type in the semantic annotation.

> **Warning:** object_type does not have to be a subclass of HasRootBody, as some semantic concepts, for example
Food may not necessarily inherit from HasRootBody, but some objects stored in here may inherit from Food as well
as HasRootBody.

**Parameters:**
- `object_type`: `type[SemanticAnnotation]` — The type of the semantic annotations to return.

**Returns:** `list[HasRootBody]` — A list of HasRootBody objects of the given type.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:955 (HasSupportingSurface._build_surface_sampler)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_kitchen_environment.py:131 (test_the_island_worktop_still_carries_its_cooktop)`

### Class `HasSupportingSurface`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L731-L1183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L731-L1183) | **Bases:** `IsStorageSpace`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 16 prod, 0 test

A semantic annotation that represents a supporting surface.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `supporting_surface` | `Region` | `field(default=None)` | The supporting surface region of the semantic annotation. |

#### `HasSupportingSurface.calculate_supporting_surface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L741-L840`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L741-L840) (100 LOC)

```python
def calculate_supporting_surface(self, upward_threshold: float=0.95, clearance_threshold: float=0.5, min_surface_area: float=0.0225) -> Region | None
```

**Explanation:** Automatically detects and materializes a horizontal supporting `Region` on top of `self.root.combined_mesh`. It filters faces whose normal Z exceeds `upward_threshold`, keeps connected face groups with area >= `min_surface_area`, casts upward rays from face centers to retain faces with at least `clearance_threshold` vertical clearance, creates a `Region.from_3d_points` attached to `self.root` via a `FixedConnection`, and registers it via `self.add_supporting_surface`.

**Contract (Docstring):** Calculate the supporting surface region for the semantic annotation, add it to
the world, and set it as the supporting surface of self.

**Parameters:**
- `upward_threshold`: `float` = `0.95` — The threshold for the face normal to be considered upward-facing.
- `clearance_threshold`: `float` = `0.5` — The threshold for the vertical clearance above the surface.
- `min_surface_area`: `float` = `0.0225` — The minimum area for a surface to be considered a supporting surface.

**Returns:** `Region | None` — The supporting surface region, or None if no suitable region could be found.

**Implementation Details:**
- Key calls: `self.add_supporting_surface`, `self._world.add_connection`, `self._world.add_region`, `FixedConnection`, `HomogeneousTransformationMatrix.from_xyz_rpy`, `Region.from_3d_points`, `PrefixedName`, `Point3`, `vertices.mean`, `candidates.submesh` (+13 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 6)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:899 (HasSupportingSurface.sample_points_from_surface)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1143 (HasSupportingSurface.planar_free_space)`
- Test references: `test/semantic_digital_twin_test/test_procthor/test_procthor.py:139 (ProcTHORTestCase.test_room_get_world)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:602 (TestFactories.test_calculate_supporting_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:626 (TestFactories.test_supporting_surface_position_on_top_of_table)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:664 (TestFactories.test_supporting_surface_on_top_of_table_with_origin_at_a_corner)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:758 (TestFactories.test_sample_points_from_surface_with_category_of_interest)` (+1 more)

#### `HasSupportingSurface.infer_objects_on_surface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L842-L867`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L842-L867) (26 LOC)

```python
def infer_objects_on_surface(self)
```

**Explanation:** Runs an EQL query over `self._world.bodies_with_collision` to find all bodies satisfying `SupportedBy(supported=bodies, supporting=self.root)`, maps them to `HasRootBody` semantic annotations in `self._world.semantic_annotations`, and registers any newly discovered annotations via `self.add_object(obj)`.

**Contract (Docstring):** Infer and add objects that are supported by this surface to the storage space.

This method queries the world for bodies that are supported by this annotation's
root body, finds their corresponding semantic annotations, and adds them to the
objects list if they are not already present.

**Implementation Details:**
- Key calls: `self.add_object`, `an(entity((semantic_annotation := variable(HasRootBody, domain=self._world.semantic_annotations))).where(semantic_annota`, `an`, `entity((semantic_annotation := variable(HasRootBody, domain=self._world.semantic_annotations))).where`, `entity`, `variable`, `entity(bodies).where`, `SupportedBy`, `variable_from`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/reasoning/queries.py:53 (semantic_annotations_on_surfaces)`

#### `HasSupportingSurface.add_supporting_surface`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L870-L874`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L870-L874) (5 LOC)

```python
@synchronized_attribute_modification
def add_supporting_surface(self, region: Region)
```

**Explanation:** Reparents `region` under `self.root` via `self._world.move_branch(region, self.root, enable_unsafe_inside_world_block=True)` and assigns it to `self.supporting_surface`.

**Parameters:**
- `region`: `Region`

**Implementation Details:**
- Mutates state: `self.supporting_surface`
- Key calls: `self._world.move_branch`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:839 (HasSupportingSurface.calculate_supporting_surface)`

#### `HasSupportingSurface.sample_points_from_surface`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L876-L935`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L876-L935) (60 LOC)

```python
def sample_points_from_surface(self, body_to_sample_for: HasRootBody | None=None, category_of_interest: type[SemanticAnnotation] | None=None, amount: int=100) -> list[Point3]
```

**Explanation:** Samples `amount` placement `Point3` coordinates in `self.supporting_surface`'s frame, sorted by descending log-likelihood. If `self.supporting_surface` is `None` it computes it first via `calculate_supporting_surface()`, builds a truncated probabilistic circuit via `_build_surface_sampler` bloated by `body_to_sample_for`'s XY extent, draws samples, ranks them by `log_likelihood`, and appends a Z coordinate shifted up by half `body_to_sample_for`'s height.

**Contract (Docstring):** Samples points from a surface around the semantic annotation.

The surface is determined by the supporting surface of the semantic annotation and is truncated by the objects on the surface. The points are sampled
using a Gaussian mixture model.

> **Warning:** Calling this method when the self.supporting_surface is None will cause the method to calculate the
    surface and add it to the world, resulting in model updates being published if the synchronizer is running.

**Parameters:**
- `body_to_sample_for`: `HasRootBody | None` = `None` — The physical object to sample points for.
- `category_of_interest`: `type[SemanticAnnotation] | None` = `None` — The type of object sample points around.
- `amount`: `int` = `100` — The number of points to sample.

**Returns:** `list[Point3]` — A list of sampled points, sorted by distance to the around_object.

**Implementation Details:**
- Key calls: `Point3`, `np.concatenate`, `np.argsort`, `surface_circuit.log_likelihood`, `surface_circuit.sample`, `self._build_surface_sampler`, `np.full`, `body_to_sample_for.root.combined_mesh.extents[:2].max`, `self._world.modify_world`, `self.calculate_supporting_surface`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:716 (TestFactories.test_sample_points_from_surface)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:843 (TestFactories.test_sample_points_from_surface_with_object_and_category_of_interest)`

#### `HasSupportingSurface._build_surface_sampler`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L937-L967`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L937-L967) (31 LOC)

```python
def _build_surface_sampler(self, category_of_interest: type[SemanticAnnotation] | None=None, object_bloat: float=0.1)
```

**Explanation:** Builds a 2D `ProbabilisticCircuit` over the supporting surface excluding regions occupied by existing objects (bloated by `object_bloat`) via `_2d_surface_sample_space_excluding_objects`. If `category_of_interest` matches objects on the surface, it returns a truncated 2D Gaussian mixture centered on those objects via `_2d_gaussian_sampler_from_2d_sample_space` (`variance=1`); otherwise it returns `uniform_measure_of_event(truncated_event_2d)`.

**Contract (Docstring):** Build a probabilistic circuit representing the supporting surface, truncated by
the objects on the surface, and with Gaussian mixtures around the objects of
interest.

**Parameters:**
- `category_of_interest`: `type[SemanticAnnotation] | None` = `None` — The type of object sample points around.
- `object_bloat`: `float` = `0.1` — The amount of bloat to apply to the object event.

**Implementation Details:**
- Key calls: `self._2d_gaussian_sampler_from_2d_sample_space`, `uniform_measure_of_event`, `self.get_objects_of_type`, `self._2d_surface_sample_space_excluding_objects`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:917 (HasSupportingSurface.sample_points_from_surface)`

#### `HasSupportingSurface._2d_surface_sample_space_excluding_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L969-L989`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L969-L989) (21 LOC)

```python
def _2d_surface_sample_space_excluding_objects(self, object_bloat: float) -> Event
```

**Explanation:** Compute a 2D event representing the supporting surface, truncated by the objects
on the surface.

**Parameters:**
- `object_bloat`: `float` — The amount of bloat to apply to the object events.

**Returns:** `Event` — Returns `event_2d`.

**Implementation Details:**
- Key calls: `obj.root.collision.as_bounding_box_collection_in_frame(self.supporting_surface).bounding_box`, `obj.root.collision.as_bounding_box_collection_in_frame`, `bounding_box.enlarge_all`, `bounding_box.simple_event.as_composite_set`, `object_event.marginal`, `event.marginal`, `area_of_self.transform_all_shapes_to_own_frame`, `BoundingBoxCollection.from_shapes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:950 (HasSupportingSurface._build_surface_sampler)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:797 (TestFactories.test_remove_objects_from_sampling_event)`

#### `HasSupportingSurface._2d_gaussian_sampler_from_2d_sample_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L991-L1015`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L991-L1015) (25 LOC)

```python
def _2d_gaussian_sampler_from_2d_sample_space(self, objects_of_interest: list[HasRootBody], variance: float, sample_space: Event) -> ProbabilisticCircuit | None
```

**Explanation:** Constructs an untruncated 2D Gaussian mixture `ProbabilisticCircuit` centered on `objects_of_interest` with standard deviation `variance` via `_untruncated_2d_gaussian_sampler`, aligns `sample_space` variables with `surface_circuit.variables`, and truncates the circuit in place using `surface_circuit.log_truncated_in_place(sample_space)`.

**Contract (Docstring):** Create a Gaussian mixture model from a list of points, truncated by an event.

**Parameters:**
- `objects_of_interest`: `list[HasRootBody]` — Objects of interest to sample around. The Gaussian mixtures will be centered around the positions of these objects on the surface.
- `variance`: `float` — The standard deviation to use for the Gaussian mixtures.
- `sample_space`: `Event` — The event to truncate the Gaussian mixture model with.

**Returns:** `ProbabilisticCircuit | None` — A probabilistic circuit representing the Gaussian mixture model truncated by the event, or None if the event has zero measure.

**Implementation Details:**
- Key calls: `surface_circuit.log_truncated_in_place`, `sample_space.fill_missing_variables`, `self._untruncated_2d_gaussian_sampler`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:960 (HasSupportingSurface._build_surface_sampler)`

#### `HasSupportingSurface._untruncated_2d_gaussian_sampler`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1017-L1064`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1017-L1064) (48 LOC)

```python
def _untruncated_2d_gaussian_sampler(self, objects_of_interest: list[HasRootBody], variance: float) -> ProbabilisticCircuit
```

**Explanation:** Builds an untruncated 2D Gaussian mixture `ProbabilisticCircuit` over `(objects_of_interest, x, y)` in `self.supporting_surface`'s frame. For each object in `objects_of_interest`, it transforms the object's global pose into `self.supporting_surface`, creates a `ProductUnit` combining a Dirac delta on the symbolic object variable with independent `GaussianDistribution` leaves along `SpatialVariables.x` and `SpatialVariables.y` (with scale `variance`), and adds it to the root `SumUnit` with weight `1.0`.

**Contract (Docstring):** Create a Gaussian mixture model from a list of points, without truncation.

This method is extracted from the `_2d_gaussian_sampler_from_2d_sample_space`
method so that the generated distribution can be tested properly, which cannot
be done after truncation.

**Parameters:**
- `objects_of_interest`: `list[HasRootBody]`
- `variance`: `float`

**Returns:** `ProbabilisticCircuit`

**Implementation Details:**
- Key calls: `self._world.transform`, `ProductUnit`, `surface_circuit_root.add_subcircuit`, `make_dirac`, `GaussianDistribution`, `float`, `p_object_root.add_subcircuit`, `leaf`, `Symbolic`, `EventSet.from_iterable` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1008 (HasSupportingSurface._2d_gaussian_sampler_from_2d_sample_space)`
- Test references: `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:760 (TestFactories.test_sample_points_from_surface_with_category_of_interest)`

#### `HasSupportingSurface.spawn_bounding_boxes_as_region`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1066-L1094`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1066-L1094) (29 LOC)

```python
def spawn_bounding_boxes_as_region(self, boxes: BoundingBoxCollection[VolumetricBoundingBox, Point3], name: PrefixedName | None=None, color: Color | None=None) -> Region
```

**Explanation:** Materializes a `BoundingBoxCollection` (such as a free-space graph of convex sets) as a dyed `Region` attached to `self.root` via a `FixedConnection`. Defaults `name` to `PrefixedName('region')` and `color` to translucent green (`rgba=(0.5, 1.0, 0.5, 0.5)`), converts boxes via `boxes.as_shapes()`, and adds both region and connection inside `self._world.modify_world()`.

**Contract (Docstring):** Spawn a collection of bounding boxes as a region, connected to this
annotation's root with a fixed connection.

**Parameters:**
- `boxes`: `BoundingBoxCollection[VolumetricBoundingBox, Point3]` — The bounding boxes to spawn, e.g. the free space of a graph of convex sets.
- `name`: `PrefixedName | None` = `None` — The name of the region. Defaults to "region".
- `color`: `Color | None` = `None` — The color of the region. Defaults to a translucent green.

**Returns:** `Region` — The region.

**Implementation Details:**
- Key calls: `self._world.modify_world`, `self._world.add_region`, `self._world.add_connection`, `FixedConnection`, `Region.from_shape_collection`, `shapes.dye_shapes`, `boxes.as_shapes`, `Color.from_rgba`, `PrefixedName`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs_spawn_region.py:72 (test_spawn_as_region)`

#### `HasSupportingSurface.planar_free_space`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1096-L1183`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1096-L1183) (88 LOC)

```python
def planar_free_space(self, max_height: float=2.0, tolerance: float=0.001, bloat_obstacles: float=0.0, bloat_walls: float=0.0, semantic_wall_annotation: Wall | None=None, obstacle_height_clearance: float=0.01) -> PlanarGraphOfBoundingBoxes
```

**Explanation:** Builds a `PlanarGraphOfBoundingBoxes` representing obstacle-free space above `self.supporting_surface` up to `max_height`. If `self.supporting_surface` is `None`, it computes it first via `calculate_supporting_surface()` (raising `NoSupportingSurfaceError` if none is found); it then constructs a `VolumetricBoundingBox` search volume starting `2 * obstacle_height_clearance` above the surface top and delegates to `PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation` using a `SemanticEnvironmentAnnotation` rooted at `world.root`.

**Contract (Docstring):** Build a graph of the free space above this supporting surface, from the
surface's own top up to `max_height`.

The search space is derived from `supporting_surface`'s own area -- its
x,y extent bounds the navigable region, and the height range determines which
obstacles in the world count as blocking.

> **Warning:** Calling this method when `supporting_surface` is None will
    cause the method to calculate the surface and add it to the world, resulting
    in model updates being published if the synchronizer is running.

**Parameters:**
- `max_height`: `float` = `2.0` — The height of the free space above the surface.
- `tolerance`: `float` = `0.001` — The tolerance for the intersection when calculating the connectivity.
- `bloat_obstacles`: `float` = `0.0` — The amount to bloat the obstacles.
- `bloat_walls`: `float` = `0.0` — The amount to bloat wall obstacles.
- `semantic_wall_annotation`: `Wall | None` = `None` — An optional wall annotation to be considered as an obstacle.
- `obstacle_height_clearance`: `float` = `0.01` — The amount every obstacle bounding box gets expanded by in z, regardless of `bloat_obstacles`/`bloat_walls`. The search space starts comfortably above that many times over above the surface's own top, so the surface's own body never registers as an obstacle to the free space built over it.

**Returns:** `PlanarGraphOfBoundingBoxes` — The graph of the free space above this surface.

**Implementation Details:**
- Key calls: `PlanarGraphOfBoundingBoxes.free_space_from_semantic_annotation`, `SemanticEnvironmentAnnotation`, `BoundingBoxCollection`, `VolumetricBoundingBox`, `self.supporting_surface.area.as_bounding_box_collection_at_origin(origin).bounding_box`, `self.supporting_surface.area.as_bounding_box_collection_at_origin`, `HomogeneousTransformationMatrix`, `world.modify_world`, `self.calculate_supporting_surface`, `NoSupportingSurfaceError`
- Raises: `NoSupportingSurfaceError` (If no surface is attached and none can be derived from this annotation's geometry.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_annotations.py:790 (Floor.navigable_space)`
- Test references: `test/semantic_digital_twin_test/test_worlds/test_gcs.py:694 (test_planar_free_space_uses_the_supporting_surface_as_search_space)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:713 (test_planar_free_space_computes_a_missing_supporting_surface)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:739 (test_planar_free_space_lays_its_path_on_the_surface_top)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:763 (test_planar_free_space_rejects_an_annotation_without_any_surface)`, `test/semantic_digital_twin_test/test_worlds/test_gcs.py:800 (test_path_from_to_answers_every_waypoint_in_the_search_spaces_frame)`

### Class `HasCaseAsRootBody`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1187-L1263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1187-L1263) | **Bases:** `HasSupportingSurface`, `Mixin` | **Decorators:** `@dataclass(eq=False)` | **Class references:** 8 prod, 4 test

A mixin class for semantic annotations that have a case as root body.

#### `HasCaseAsRootBody._hole_direction_axis`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1194-L1202`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1194-L1202) (9 LOC)

```python
@classproperty
@abstractmethod
def _hole_direction_axis(cls) -> Vector3
```

**Explanation:** The unit vector along the direction of the physical hole of the geometry, without
a reference frame.

Used to build this type's default geometry before any instance/root body exists to
serve as a reference frame. Use `hole_direction` instead once an instance
exists.

**Returns:** `Vector3`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `semantic_digital_twin.semantic_annotations.semantic_annotations.Dishwasher._hole_direction_axis`, `semantic_digital_twin.semantic_annotations.semantic_annotations.WashingMachine._hole_direction_axis`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Drawer._hole_direction_axis`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Elevator._hole_direction_axis`, `semantic_digital_twin.semantic_annotations.semantic_annotations.Cabinet._hole_direction_axis`, `semantic_digital_twin.semantic_annotations.semantic_annotations.TumbleDryer._hole_direction_axis`, `semantic_digital_twin.semantic_annotations.semantic_annotations.TrashCan._hole_direction_axis`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1214 (HasCaseAsRootBody.hole_direction)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1231 (HasCaseAsRootBody._create_container_event)`

#### `HasCaseAsRootBody.hole_direction`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1205-L1215`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1205-L1215) (11 LOC)

```python
@property
def hole_direction(self) -> Vector3
```

**Explanation:** Property returning the `Vector3` direction of the container's physical opening (for example `+Z` for an open-top drawer) expressed in `self.root`'s reference frame by wrapping `self._hole_direction_axis.to_np()`. Used cross-package by `coraplex`'s `ElevatorNavigation._pose_infront_of_elevator` to determine which side faces out.

**Contract (Docstring):** The direction of the physical hole of the geometry.

For a drawer for example, this would always be Z.
> **Warning:** This does not describe the axis along, for example, a drawer opens. Its the physical opening where
        you can put something into the drawer.

**Returns:** `Vector3`

**Implementation Details:**
- Key calls: `Vector3.from_iterable`, `self._hole_direction_axis.to_np`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `coraplex/src/coraplex/robot_plans/actions/core/navigation.py:369 (ElevatorNavigation._pose_infront_of_elevator)`
- Test references: `test/coraplex_test/test_designator/test_multi_robot_action_designator.py:1292 (test_elevator_navigation)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:297 (TestFactories.test_hole_direction_carries_the_entity_own_root_as_reference_frame)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:298 (TestFactories.test_hole_direction_carries_the_entity_own_root_as_reference_frame)`

#### `HasCaseAsRootBody._create_container_event`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1218-L1235`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1218-L1235) (18 LOC)

```python
@classmethod
def _create_container_event(cls, scale: Scale, wall_thickness: float) -> Event
```

**Explanation:** Return an event representing a container with walls of a specified thickness.

**Parameters:**
- `scale`: `Scale` — The scale of the container.
- `wall_thickness`: `float` — The thickness of the walls.

**Returns:** `Event` — The event representing the container.

**Implementation Details:**
- Key calls: `outer_box.as_composite_set`, `inner_box.as_composite_set`, `Scale(scale.x - wall_thickness, scale.y - wall_thickness, scale.z - wall_thickness).to_simple_event`, `Scale`, `scale.to_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:1261 (HasCaseAsRootBody.get_default_root_kinematic_structure_entity_specification)`

#### `HasCaseAsRootBody.get_default_root_kinematic_structure_entity_specification`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py:L1238-L1263`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/mixins.py#L1238-L1263) (26 LOC)

```python
@classmethod
def get_default_root_kinematic_structure_entity_specification(cls, name: str | None=None, scale: Scale | None=None, connection_specification: ConnectionSpecification | None=None, *, wall_thickness: float=0.01) -> BodySpecification
```

**Explanation:** Classmethod generating a hollow container `BodySpecification` for case-based annotations (such as shelves, fridges, or drawers). It defaults `scale` to `Scale()`, computes the hollow box event via `cls._create_container_event(scale, wall_thickness)`, and wraps it in `BodySpecification.from_event`. Used cross-package by `experiments.shelf_generation_experiments`.

**Contract (Docstring):** Build the default body specification for a container/case, matching the hollow
geometry generated by `create_with_new_body_in_world`.

**Parameters:**
- `name`: `str | None` = `None` — The name of bodies created from the specification.
- `scale`: `Scale | None` = `None` — The outer scale of the case. Defaults to a unit `Scale` when omitted.
- `connection_specification`: `ConnectionSpecification | None` = `None` — Connection attaching the entity to its parent. `None` defers to the annotation type's default at spawn time.
- `wall_thickness`: `float` = `0.01` — The thickness of the case walls.

**Returns:** `BodySpecification` — A body specification with hollow container geometry.

**Implementation Details:**
- Key calls: `BodySpecification.from_event`, `cls._create_container_event`, `Scale`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 9, dynamic: 0, tests: 12)
- Overrides: `semantic_digital_twin.semantic_annotations.mixins.HasRootBody.get_default_root_kinematic_structure_entity_specification`, `semantic_digital_twin.semantic_annotations.mixins.HasRootKinematicStructureEntity.get_default_root_kinematic_structure_entity_specification`
- Cross-package callers: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:737 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:84 (ApartmentEnvironment._build_shelf)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2188 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:2026 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1587 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1485 (KitchenEnvironment._build_environment_furniture)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:1414 (KitchenEnvironment._build_environment_furniture)` (+3 more)
- Test references: `test/conftest.py:767 (_elevator_world_setup)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:226 (test_fetched_world_accepts_new_specification_spawns)`, `test/semantic_digital_twin_test/test_specifications.py:1604 (test_default_spec_matches_case_body)`, `test/semantic_digital_twin_test/test_specifications.py:1616 (test_default_spec_matches_case_body_with_wall_thickness)`, `test/semantic_digital_twin_test/test_specifications.py:1620 (test_default_spec_matches_case_body_with_wall_thickness)` (+7 more)
