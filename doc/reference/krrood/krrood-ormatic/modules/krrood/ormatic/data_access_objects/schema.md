[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.schema`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py) (264 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 3 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Computes and caches per-DAO-class conversion plans (`DataAccessObjectSchema` via `get_dao_schema` and `AlternativePartitionPlan` via `get_alternative_partition_plan`). Avoids repeated SQLAlchemy mapper inspection and MRO traversal on `to_dao`/`from_dao` hot paths by pre-classifying data columns, single/collection relationships, secondary-base `PartDataAccessObject` classes, and parent-vs-own partitions for subclasses of alternatively mapped classes.

> **Module docstring:** The class level metadata of a DAO class that the conversion between DAOs and domain
objects reads, computed once per class.

## Contents

- **Top-Level Functions:** [`get_dao_schema`](#get_dao_schema), [`_part_classes`](#_part_classes), [`get_alternative_partition_plan`](#get_alternative_partition_plan)
- **Classes:** [`DataAccessObjectSchema`](#class-dataaccessobjectschema) (0 methods), [`AlternativePartitionPlan`](#class-alternativepartitionplan) (0 methods)

## Top-Level Functions

### `get_dao_schema`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:L88-L140`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py#L88-L140) (53 LOC)

```python
@lru_cache(maxsize=None)
def get_dao_schema(dao_class: type[DataAccessObject]) -> DataAccessObjectSchema
```

**Explanation:** Memoized (`lru_cache`) inspector that builds a `DataAccessObjectSchema` for any `DataAccessObject` subclass once per process. Classifies SQLAlchemy mapper columns (`is_data_column`) and relationships (distinguishing single-valued, direct collection, and `AssociationDataAccessObject` relationships), discovers secondary-base `_part_classes`, and records `shares_id_with_stored_object`, `alternative_base`, and `uses_alternative_mapping`. Heavily used internally (18 call sites) and cross-package.

**Contract (Docstring):** Build (and cache) the conversion plan for a DAO class.

**Parameters:**
- `dao_class`: `type[DataAccessObject]` — The DAO class to build the plan for.

**Returns:** `DataAccessObjectSchema` — The conversion plan.

**Implementation Details:**
- Key calls: `DataAccessObjectSchema`, `tuple`, `is_data_column`, `_part_classes`, `dao_class._shares_id_with_stored_object`, `dao_class._find_alternative_mapping_base`, `dao_class._uses_alternative_mapping`, `SingleRelationship.is_single_valued`, `single_relationships.append`, `SingleRelationship.from_relationship_property` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 18, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:86 (_build_grounding_query)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:100 (DomainObjectFinisher._finish_association_collections)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:186 (FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:292 (FromDataAccessObjectConversion._trigger_discovery)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:308 (FromDataAccessObjectConversion._parts_and_their_plans)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:466 (FromDataAccessObjectConversion._alternative_parent)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:489 (FromDataAccessObjectConversion._create_filled_parent_dao)` (+12 more)

### `_part_classes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:L143-L167`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py#L143-L167) (25 LOC)

```python
def _part_classes(*, dao_class: type[DataAccessObject], mapper: sqlalchemy.orm.Mapper) -> tuple[type[PartDataAccessObject], ...]
```

**Explanation:** Walks the MRO of a DAO's domain class (unwrapping `AlternativeMapping` and generic origins) to collect every `PartDataAccessObject` subclass corresponding to secondary base classes whose tables are not part of the DAO's own joined-table `mapper.tables`. Returns an empty tuple immediately for DAOs that do not share IDs with `StoredObjectDAO`.

**Parameters:**
- `dao_class`: `type[DataAccessObject]` — A DAO class.
- `mapper`: `sqlalchemy.orm.Mapper` — The mapper of the DAO class.

**Returns:** `tuple[type[PartDataAccessObject], ...]` — The part classes of the mapped base classes of the DAO class's domain class whose tables lie outside the mapper's tables.

**Implementation Details:**
- Key calls: `tuple`, `get_part_class`, `any`, `result.append`, `get_origin`, `dao_class._uses_alternative_mapping`, `domain_class.original_class`, `dao_class.original_class`, `dao_class._shares_id_with_stored_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:136 (get_dao_schema)`

### `get_alternative_partition_plan`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:L219-L264`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py#L219-L264) (46 LOC)

```python
@lru_cache(maxsize=None)
def get_alternative_partition_plan(dao_class: type, alternative_base: type) -> AlternativePartitionPlan
```

**Explanation:** Memoized (`lru_cache`) planner that splits a subclass DAO's columns and relationships into those owned by its `alternative_base` versus those belonging to intermediate ancestors or the subclass itself. Used by both `to_dao` (`fill_dao_if_subclass_of_alternative_mapping`) and `from_dao` (`_populate_relationships_and_scalars_from_dao`) so subclasses of alternatively mapped classes serialize and reconstruct inherited and own fields cleanly.

**Contract (Docstring):** Build (and cache) the column/relationship partition between a DAO class and its
alternatively mapped base class.

**Parameters:**
- `dao_class`: `type` — The DAO class.
- `alternative_base`: `type` — The alternatively mapped base class.

**Returns:** `AlternativePartitionPlan` — The partition plan.

**Implementation Details:**
- Key calls: `AlternativePartitionPlan`, `tuple`, `is_data_column`, `set`, `get_dao_schema`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:206 (FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:202 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`

## Classes

### Class `DataAccessObjectSchema`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:L35-L84`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py#L35-L84) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 8 prod, 0 test

Precomputed, class-level metadata used by the to_dao/from_dao hot paths.

All information in here is derived from the SQLAlchemy mapper and the generic
arguments of a DAO class. Computing it once per class avoids repeated mapper
introspection, relationship classification and MRO walks per converted instance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_column_names` | `tuple[str, ...]` | *(required)* | Names of all data columns (no primary keys, foreign keys or polymorphic markers). |
| `single_relationships` | `tuple[SingleRelationship, ...]` | *(required)* | Single-valued relationships of this DAO class. |
| `collection_relationships` | `tuple[CollectionRelationship, ...]` | *(required)* | Collection-valued relationships of this DAO class. |
| `relationship_keys` | `tuple[str, ...]` | *(required)* | The keys of all relationships of the DAO class. |
| `part_classes` | `tuple[type[PartDataAccessObject], ...]` | *(required)* | The classes of the parts holding the rows of the DAO's objects in the tables of their mapped base classes outside the DAO class's own tables. |
| `shares_id_with_stored_object` | `bool` | *(required)* | Whether the DAO's object takes its id from its row in the table of every stored object. |
| `alternative_base` | `type \| None` | *(required)* | The first base class of the DAO that maps to an AlternativeMapping, if any. |
| `uses_alternative_mapping` | `bool` | *(required)* | Whether the DAO class itself maps to an AlternativeMapping. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AlternativePartitionPlan`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:L174-L215`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py#L174-L215) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

Precomputed partition of columns and relationships between a DAO class and its
alternatively mapped base class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parent_data_column_names` | `tuple[str, ...]` | *(required)* | Data column names that belong to the alternatively mapped base. |
| `own_data_column_names` | `tuple[str, ...]` | *(required)* | Data column names that belong to this DAO's own tables. |
| `intermediate_attribute_keys` | `tuple[str, ...]` | *(required)* | Column attribute keys of intermediate ancestors not covered by the parent. |
| `parent_single_relationships` | `tuple[SingleRelationship, ...]` | *(required)* | Single-valued relationships that belong to the alternatively mapped base. |
| `parent_collection_relationships` | `tuple[CollectionRelationship, ...]` | *(required)* | Collection relationships that belong to the alternatively mapped base. |
| `own_single_relationships` | `tuple[SingleRelationship, ...]` | *(required)* | Single-valued relationships that belong to this DAO's own tables, i.e. those not covered by the alternatively mapped base. |
| `own_collection_relationships` | `tuple[CollectionRelationship, ...]` | *(required)* | Collection relationships that belong to this DAO's own tables, i.e. those not covered by the alternatively mapped base. |

*No methods defined directly on this class (pure data/enum/marker class).*
