[Master Index](../../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../../README.md)

# Module `semantic_digital_twin.semantic_annotations.part_whole.relationship`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py) (78 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `HasParts`, the concept base class for whole annotations whose fields hold structural parts. Its `add(part=..., field_name=...)` method resolves the matching `IsPartWholeRelationship` field, invokes `part._mount_strategy`, and stores the part on the whole.

> **Module docstring:** The concept class of wholes: annotations whose fields hold their structural parts.

## Contents

- **Classes:** [`HasParts`](#class-hasparts) (2 methods)

## Classes

### Class `HasParts`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:L29-L78`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py#L29-L78) | **Bases:** `HasRootKinematicStructureEntity`, `HasSemanticRelationships`, `Mixin` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 49 prod, 2 test

Base for annotations that have structural *parts* (the part-whole relation).

Each part mixin (such as
`semantic_digital_twin.semantic_annotations.part_whole.furniture_parts.HasDoors`)
declares a part-whole relationship field marked with `IsPartWholeRelationship`.
`add` routes a part to the field whose element type matches it and lets the
part mount itself (`HasRootKinematicStructureEntity._mount_strategy`).

#### `HasParts.add`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:L41-L70`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py#L41-L70) (30 LOC)

```python
@synchronized_attribute_modification
def add(self, *, part: HasRootKinematicStructureEntity, field_name: str='') -> None
```

**Explanation:** Attaches `part` as a structural part of this whole annotation and mounts it in the world. It resolves the target dataclass field via `_choose_field_for_entity(..., relationship_type=IsPartWholeRelationship, field_name=field_name)` (raising `UnknownSemanticRelationshipField`, `NoFieldAcceptsEntity`, or `SeveralFieldsAcceptEntity` on mismatch/ambiguity), invokes `part._mount_strategy(...)` with the field's `IsPartWholeRelationship`, and stores `part` via `_store_in_field`.

**Contract (Docstring):** Add `part` as a structural part, routing it to the matching part-whole
relationship field by type, and record the change in the world.

**Parameters:**
- `part`: `HasRootKinematicStructureEntity` — The part to add.
- `field_name`: `str` = `''` — The name of the part-whole relationship field to add the part to, which resolves the ambiguity when several fields accept `type(part)`. When empty, the field is chosen by type alone.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._store_in_field`, `part._mount_strategy`, `IsPartWholeRelationship.of_wrapped_field`, `self._choose_field_for_entity`
- Raises: `NoFieldAcceptsEntity` (If no part-whole relationship field accepts `type(part)`.); `SeveralFieldsAcceptEntity` (If several part-whole relationship fields accept `type(part)`.); `UnknownSemanticRelationshipField` (If `field_name` names no part-whole relationship field of this annotation.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 2)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:667 (Sage10kDoor.create_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/sage_10k_dataset/schema.py:714 (Sage10kDoor._create_handle_in_world)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/splitting.py:188 (PartSplitter.split)`, `semantic_digital_twin/src/semantic_digital_twin/predefined_maps/kitchen_environment.py:269 (WindowRecess.add_to_wall)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:260 (SemanticAnnotationWithRootSpecification._mount_part_specifications)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:797 (test_semantic_annotation_change_parameter_during_same_modification_block)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_annotation_mass.py:70 (door)`

#### `HasParts.parts`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py:L73-L78`](../../../../../../../semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/part_whole/relationship.py#L73-L78) (6 LOC)

```python
@property
def parts(self) -> list[HasRootKinematicStructureEntity]
```

**Explanation:** Read-only property returning `self.related_entities(relationship_type=IsPartWholeRelationship)`.

**Returns:** `list[HasRootKinematicStructureEntity]` — The structural parts of this annotation, from all of its part-whole relationship fields.

**Implementation Details:**
- Key calls: `self.related_entities`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within semantic_digital_twin (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 6)
- Polymorphic/dynamic production references: `semantic_digital_twin/src/semantic_digital_twin/adapters/part_finding/client.py:72 (RemotePartLocator.locate)`, `semantic_digital_twin/src/semantic_digital_twin/part_finding/locating.py:160 (KnownPartLocator.locate)`, `semantic_digital_twin/src/semantic_digital_twin/world_description/geometry.py:934 (Mesh.package_uri)`
- Test references: `test/semantic_digital_twin_test/test_adapters/test_part_finding_server.py:85 (test_a_repeated_query_is_answered_from_the_cache)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:259 (test_the_defaults_of_a_whole_and_its_parts_survive_the_database)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_default_qualities.py:262 (test_the_defaults_of_a_whole_and_its_parts_survive_the_database)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_fruits.py:80 (test_fruit_takes_each_part_of_its_anatomy)`, `test/semantic_digital_twin_test/test_semantic_annotations/test_screwing_annotations.py:128 (test_bolt_models_head_and_shaft_as_part_whole_relationships)` (+1 more)
