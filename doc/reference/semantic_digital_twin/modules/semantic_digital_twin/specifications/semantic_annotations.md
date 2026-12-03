[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.semantic_annotations`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py) (260 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `SemanticAnnotationWithRootSpecification` and part-binding validation (`_validate_part_bindings`) to declaratively spawn semantic annotations together with their root body, child geometry, and mounted part-whole sub-annotations.

> **Module docstring:** Specifications of semantic annotations together with the entities they are rooted in.

## Contents

- **Classes:** [`PartSpecificationBinding`](#class-partspecificationbinding) (0 methods), [`SemanticAnnotationWithRootSpecification`](#class-semanticannotationwithrootspecification) (6 methods)

## Classes

### Class `PartSpecificationBinding`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L52-L71`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L52-L71) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

Nested annotation parts together with the part-whole relationship field they fill.

Parts are held in a list of bindings rather than keyed by field name in a mapping,
so that the nesting is part of the persisted specification instead of being dropped
on the way to the database.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `field_name` | `str` | *(required)* | The name of the part-whole relationship field the parts are mounted onto. |
| `specifications` | `list[SemanticAnnotationWithRootSpecification]` | `field(default_factory=list)` | The part specifications spawned and mounted onto the field. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SemanticAnnotationWithRootSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L75-L260`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L75-L260) | **Bases:** `SpawnSpecification[TSemanticAnnotation]` | **Decorators:** `@dataclass` | **Class references:** 15 prod, 4 test

World-independent description of a semantic annotation rooted in a single kinematic
structure entity.

The annotation's root entity is what attaches to the parent, so its parent
connection lives on `root_specification.connection_specification` and nowhere
else. Leaving it unset fixes the root to its parent.

> **Note:** There is deliberately no way to pass loose connection parameters here. Each
    connection family carries exactly the parameters it uses, so an inapplicable
    parameter is a construction error rather than a silently ignored field.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `semantic_annotation_type` | `type[TSemanticAnnotation]` | *(required)* | The type of the semantic annotation that is a subclass of HasRootKinematicStructureEntity. |
| `root_specification` | `KinematicStructureEntitySpecification` | *(required)* | The specification of the root kinematic structure entity of the annotation.  Its `connection_specification` is the annotation's parent connection. |
| `annotation_kwargs` | `dict[str, Any]` | `field(default_factory=dict)` | Inert keyword arguments passed straight to the annotation constructor, keyed by constructor field name.  Nested annotation parts do not belong here; use `part_bindings`.  > **Note:** These values are of arbitrary type and are therefore not persisted with the     specification. |
| `part_bindings` | `list[PartSpecificationBinding]` | `field(default_factory=list)` | Nested annotation parts, each bound to the part-whole relationship field it fills.  Each part is spawned during `spawn` and mounted via the annotation's `HasParts.add`. |

#### `SemanticAnnotationWithRootSpecification.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L121-L127`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L121-L127) (7 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validate the annotation kwargs and part bindings so misuse fails fast, before
any world mutation.

**Implementation Details:**
- Key calls: `self._validate_part_bindings`, `self._validate_annotation_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `SemanticAnnotationWithRootSpecification.spawn`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L129-L171`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L129-L171) (43 LOC)

```python
def spawn(self, world: World, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> TSemanticAnnotation
```

**Explanation:** Materializes `self.root_specification` into `root_entity`, constructs `self.semantic_annotation_type` with `annotation_kwargs`, and inside `world.modify_world()` attaches the root and spawns its geometry children via `attach_and_spawn_children`, registers the annotation with `world.add_semantic_annotation`, and mounts all bound part specifications via `_mount_part_specifications`. Widely used cross-package in demo scene population.

**Contract (Docstring):** Materialize the annotation in `world`: spawn its root entity, attach it to
`parent`, register the annotation, and spawn its geometry children and mounted
part specifications.

The root's connection is the root specification's
`connection_specification`, falling back to a fixed connection when it is
unset.

**Parameters:**
- `world`: `World` — The world the annotation, its root and its parts are added to.
- `name`: `str | None` = `None` — Overrides the specification's own name. If None, the spec's name is used.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity to attach the root to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Overrides the root specification's stored default pose.

**Returns:** `TSemanticAnnotation` — The materialized semantic annotation.

**Implementation Details:**
- Key calls: `world.modify_world`, `self.root_specification.attach_and_spawn_children`, `world.add_semantic_annotation`, `self._mount_part_specifications`, `FixedConnectionSpecification`, `self.semantic_annotation_type`, `self._resolved_name`, `self.root_specification.to_domain_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 34, dynamic: 2, tests: 35)
- Overrides: `semantic_digital_twin.specifications.base.SpawnSpecification.spawn`
- Cross-package callers: `coraplex/demos/coraplex_bullet_world_demo/demo.py:174 (PlaceSettingObject.spawn)`, `coraplex/demos/coraplex_failure_handling_demo/demo.py:414 (FailureHandlingDemonstration.populate_scene)`, `coraplex/demos/coraplex_garmi_clean_up_demo/demo.py:321 (GarmiCleanUpDemonstration.populate_scene)`, `coraplex/demos/coraplex_hsr_mujoco_demo/demo.py:175 (MilkTransportDemonstration.populate_scene)`, `experiments/src/experiments/real_stretch_apartment_demo/demo.py:137 (StretchApartmentDemonstration.populate_scene)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:381 (RelationalCircuitExperimentShelfLayer.spawn)` (+1 more)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:82 (ApartmentEnvironment._build_shelf)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:140 (ApartmentEnvironment._build_bedside_table)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:162 (ApartmentEnvironment._build_sofa)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:175 (ApartmentEnvironment._build_wall_meshes)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/apartment_environment.py:235 (ApartmentEnvironment._build_wardrobe)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/building_floor.py:78 (SingleDoorRoom.spawn)` (+28 more)
- Test references: `test/conftest.py:765 (_elevator_world_setup)`, `test/semantic_digital_twin_test/test_ros/test_world_fetcher.py:224 (test_fetched_world_accepts_new_specification_spawns)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:98 (TestFactories.test_handle_factory)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:902 (TestFactories.test_handle_with_thickness)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_factories.py:1085 (TestFactories.test_characterize_handle_geometry)` (+30 more)

#### `SemanticAnnotationWithRootSpecification._validate_annotation_kwargs`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L173-L194`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L173-L194) (22 LOC)

```python
def _validate_annotation_kwargs(self) -> None
```

**Explanation:** Validate that `annotation_kwargs` carries no part-whole relationship
field.

Such fields must be supplied via `part_bindings` so they are spawned and
mounted.

**Returns:** `None`

**Implementation Details:**
- Key calls: `PartWholeFieldInAnnotationKwargs`, `self._part_whole_fields_by_name`
- Raises: `PartWholeFieldInAnnotationKwargs` (If a key names a part-whole relationship field.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:126 (SemanticAnnotationWithRootSpecification.__post_init__)`

#### `SemanticAnnotationWithRootSpecification._validate_part_bindings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L196-L226`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L196-L226) (31 LOC)

```python
def _validate_part_bindings(self, annotation_type: type[TSemanticAnnotation]) -> None
```

**Explanation:** Verifies every entry in `self.part_bindings` against `annotation_type`'s part-whole relationship fields: raises `UnknownSemanticRelationshipField` if `binding.field_name` is not a declared `IsPartWholeRelationship` field, and raises `PartWholeCardinalityError` if multiple specifications are bound to a singular (non-many-to-many) field.

**Contract (Docstring):** Validate that every binding targets a part-whole relationship field of the
annotation and that only to-many fields are given more than one part.

**Parameters:**
- `annotation_type`: `type[TSemanticAnnotation]` — The annotation type whose part-whole fields are validated against.

**Returns:** `None`

**Implementation Details:**
- Key calls: `part_whole_fields_by_name.get`, `UnknownSemanticRelationshipField`, `list`, `len`, `PartWholeCardinalityError`, `self._part_whole_fields_by_name`
- Raises: `PartWholeCardinalityError` (If several parts target a singular field.); `UnknownSemanticRelationshipField` (If a binding does not name a part- whole relationship field.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:127 (SemanticAnnotationWithRootSpecification.__post_init__)`

#### `SemanticAnnotationWithRootSpecification._part_whole_fields_by_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L228-L239`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L228-L239) (12 LOC)

```python
def _part_whole_fields_by_name(self) -> dict[str, WrappedField]
```

**Explanation:** The annotation type's part-whole relationship fields, keyed by field name.

**Returns:** `dict[str, WrappedField]` — The wrapped part-whole relationship fields, keyed by field name.

**Implementation Details:**
- Key calls: `WrappedClass(clazz=self.semantic_annotation_type).fields_with_metadata`, `WrappedClass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:184 (SemanticAnnotationWithRootSpecification._validate_annotation_kwargs)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:209 (SemanticAnnotationWithRootSpecification._validate_part_bindings)`

#### `SemanticAnnotationWithRootSpecification._mount_part_specifications`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:L241-L260`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py#L241-L260) (20 LOC)

```python
def _mount_part_specifications(self, world: World, instance: HasParts, root_entity: KinematicStructureEntity) -> None
```

**Explanation:** Spawn each nested part and mount it onto `instance` via the part-whole
`HasParts.add`, into the field its binding names.

> **Note:** Assumes `_validate_part_bindings` has already run.

**Parameters:**
- `world`: `World` — The world the parts are added to.
- `instance`: `HasParts` — The annotation the spawned parts are mounted onto.
- `root_entity`: `KinematicStructureEntity` — The annotation's root, which the parts are attached to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `part_specification.spawn`, `instance.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:169 (SemanticAnnotationWithRootSpecification.spawn)`
