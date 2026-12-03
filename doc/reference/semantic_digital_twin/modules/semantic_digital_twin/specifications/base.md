[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.specifications.base`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/base.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/base.py) (89 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 2 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the declarative `SpawnSpecification` base abstraction for materializing named `World` entities with optional parent attachment and default poses.

> **Module docstring:** The specification base classes every specification derives from.

## Contents

- **Classes:** [`NamedSpecification`](#class-namedspecification) (1 methods), [`SpawnSpecification`](#class-spawnspecification) (1 methods)

## Classes

### Class `NamedSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/base.py:L28-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/base.py#L28-L59) | **Bases:** `ABC` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Base for every specification: it carries a name and normalizes it.

It deliberately declares no materialization contract, so entity-spawn specs and
connection specs can derive their own (incompatible) verbs from it without one
masquerading as the other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str \| None` | *(required)* | The name of entities created from this specification, as a plain string.  `None` defers naming to materialization. |

#### `NamedSpecification._resolved_name`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/base.py:L44-L59`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/base.py#L44-L59) (16 LOC)

```python
def _resolved_name(self, name: str | None=None) -> PrefixedName | None
```

**Explanation:** Normalize the spawn-time name override, or the spec's own name, into a
`PrefixedName`.

A bare string is wrapped into a `PrefixedName`. `None` is preserved so
materialization can fall back to default name generation.

**Parameters:**
- `name`: `str | None` = `None` — Overrides the specification's own name. If None, the spec's name is used.

**Returns:** `PrefixedName | None` — The normalized name, or None when neither name is set.

**Implementation Details:**
- Key calls: `PrefixedName`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within semantic_digital_twin (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `semantic_digital_twin/src/semantic_digital_twin/specifications/connections.py:220 (ConnectionSpecification.connect)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:125 (KinematicStructureEntitySpecification.to_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:498 (BodySpecification.to_domain_object)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:156 (SemanticAnnotationWithRootSpecification.spawn)`

### Class `SpawnSpecification`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/base.py:L63-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/base.py#L63-L89) | **Bases:** `NamedSpecification`, `Generic[TWorldEntity]`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 13 prod, 2 test

Specification for a world entity that materializes itself together with the
connection that attaches it to its parent.

Materialized via `spawn`.

#### `SpawnSpecification.spawn`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/specifications/base.py:L72-L89`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/specifications/base.py#L72-L89) (18 LOC)

```python
@abstractmethod
def spawn(self, world: World, name: str | None=None, parent: KinematicStructureEntity | None=None, parent_T_self: HomogeneousTransformationMatrix | None=None) -> TWorldEntity
```

**Explanation:** Abstract method implemented by all entity and annotation specifications to instantiate a domain object and attach it to `world` under `parent` (defaulting to `world.root`) at `parent_T_self`.

**Contract (Docstring):** Instantiate the World Entity and add it to the given world.

**Parameters:**
- `world`: `World` — The world the entity and its parent connection are added to.
- `name`: `str | None` = `None` — Overrides the specification's own name. If None, the spec's name is used.
- `parent`: `KinematicStructureEntity | None` = `None` — The entity to attach to. If None, `world.root` is used.
- `parent_T_self`: `HomogeneousTransformationMatrix | None` = `None` — Overrides the specification's stored default pose. If None, the stored default is used.

**Returns:** `TWorldEntity` — The materialized world entity.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 7)
- Overridden by: `experiments.shelf_generation_experiments.shelf_schema.RelationalCircuitExperimentObject2D.spawn`, `experiments.shelf_generation_experiments.shelf_schema.RelationalCircuitExperimentShelfLayer.spawn`, `experiments.shelf_generation_experiments.shelf_schema.RelationalCircuitExperimentShelf.spawn`, `semantic_digital_twin.specifications.kinematic_structure_entities.KinematicStructureEntitySpecification.spawn`, `semantic_digital_twin.specifications.semantic_annotations.SemanticAnnotationWithRootSpecification.spawn`
- Polymorphic/dynamic production references: `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:764 (RelationalCircuitExperimentShelf._spawn_corpus_and_slabs)`, `experiments/src/experiments/shelf_generation_experiments/shelf_schema.py:847 (RelationalCircuitExperimentShelf.spawn_objects)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/kinematic_structure_entities.py:162 (KinematicStructureEntitySpecification.attach_and_spawn_children)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:259 (SemanticAnnotationWithRootSpecification._mount_part_specifications)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:166 (WorldSpecification.create_world)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/worlds.py:169 (WorldSpecification.create_world)`
- Test references: `test/semantic_digital_twin_test/test_specifications.py:437 (test_shape_constructors_spawn)`, `test/semantic_digital_twin_test/test_specifications.py:479 (test_shape_constructors_apply_parent_T_self)`, `test/semantic_digital_twin_test/test_specifications.py:1383 (test_spawn_places_the_child_at_parent_T_self_when_its_joint_is_at_zero)`, `test/semantic_digital_twin_test/test_specifications.py:1394 (test_child_swings_about_its_connection_frame_not_its_own_origin)`, `test/semantic_digital_twin_test/test_specifications.py:1560 (test_connection_T_child_survives_orm_round_trip)` (+2 more)
