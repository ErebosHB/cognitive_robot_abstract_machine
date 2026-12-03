[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.from_dao_conversion`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py) (494 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 0 top-level functions, 17 total functions/methods (17 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FromDataAccessObjectConversion`, the four-phase iterative DFS engine converting a DAO graph back into domain objects. Orchestrates Phase 1 discovery and allocation (`_discover_dependencies`), Phase 2 scalar/relationship/part population (`_fill_domain_objects`), Phase 3 topologically ordered `AlternativeMapping` resolution and inherited-attribute copying, and Phase 4 container finishing and `__post_init__` execution via `DomainObjectFinisher`.

> **Module docstring:** The conversion of DAOs back to the domain objects they map.

## Contents

- **Classes:** [`FromDataAccessObjectConversion`](#class-fromdataaccessobjectconversion) (17 methods)

## Classes

### Class `FromDataAccessObjectConversion`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L47-L494`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L47-L494) | **Class references:** 2 prod, 0 test

The conversion of a DAO back to its domain object, in four phases: discovering every
reachable DAO and allocating its domain object, populating the domain objects,
finishing their containers, and calling their `__post_init__`.

#### `FromDataAccessObjectConversion.from_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L54-L76`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L54-L76) (23 LOC)

```python
def from_dao(self, *, state: FromDataAccessObjectState | None=None) -> DomainObject
```

**Explanation:** Convert the DAO back into a domain object instance.

**Parameters:**
- `state`: `FromDataAccessObjectState | None` = `None` — The conversion state.

**Returns:** `DomainObject` — The converted domain object.

**Implementation Details:**
- Key calls: `self._register_for_conversion`, `self._perform_from_dao_conversion`, `state.resolve_result`, `state.has`, `state.is_initialized`, `state.get`, `FromDataAccessObjectState`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 8, tests: 110)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:322 (AssociationRowReader._key)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:336 (AssociationRowReader._value)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:453 (FromDataAccessObjectConversion._get_or_allocate_domain_object)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:192 (StoredObjectRow.from_dao)`
- Test references: `test/coraplex_test/test_orm/test_ormatic_designator.py:61 (_stored_and_loaded)`, `test/coraplex_test/test_plan/test_plan_execution.py:260 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/cramph_test/test_orm/test_orm.py:80 (store_and_read_back)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1294 (test_sharded_object_pass_keeps_shelf_contents_regardless_of_shard)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:243 (test_theme_dominant_type_survives_a_database_round_trip)` (+105 more)

#### `FromDataAccessObjectConversion._perform_from_dao_conversion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L78-L110`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L78-L110) (33 LOC)

```python
def _perform_from_dao_conversion(self, *, state: FromDataAccessObjectState) -> DomainObject
```

**Explanation:** Orchestrates the full four-phase `from_dao` conversion lifecycle for a top-level root DAO. Sets `state.is_processing = True`, resets per-conversion tracking, allocates and queues the root domain object, runs `_discover_dependencies` (Phase 1 DFS), `_fill_domain_objects` (Phase 2 population), `convert_alternative_mappings_to_domain_objects` and `copy_attributes_inherited_from_alternative_mappings` (Phase 3), and `DomainObjectFinisher` (`finish_containers`, `call_post_inits`, `finish_sorting_containers`, Phase 4), then marks every discovered DAO initialized.

**Contract (Docstring):** Perform the four-phase conversion process.

**Parameters:**
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `DomainObject` — The converted domain object.

**Implementation Details:**
- Key calls: `state.get`, `state.mark_initialized`, `finisher.finish_sorting_containers`, `finisher.call_post_inits`, `finisher.finish_containers`, `DomainObjectFinisher`, `state.copy_attributes_inherited_from_alternative_mappings`, `state.convert_alternative_mappings_to_domain_objects`, `self._fill_domain_objects`, `self._discover_dependencies` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:71 (FromDataAccessObjectConversion.from_dao)`

#### `FromDataAccessObjectConversion._discover_dependencies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L112-L138`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L112-L138) (27 LOC)

```python
def _discover_dependencies(self, *, state: FromDataAccessObjectState, discovery_order: list[FromDataAccessObjectWorkItem]) -> None
```

**Explanation:** Runs Phase 1 depth-first traversal (popping LIFO from `state.work_items` while `state.discovery_mode = True`) to discover and allocate domain shells for every reachable DAO in the object graph. Records each popped item in `discovery_order`, collects all encountered `AlternativeMapping` subclasses, triggers `_fill_from_dao` (which delegates to `_trigger_discovery`), and builds the inter-mapping dependency graph via `state._build_class_dependencies`.

**Contract (Docstring):** Phase 1: Discovery (DFS) to identify all reachable DAOs.

**Parameters:**
- `state`: `FromDataAccessObjectState` — The conversion state.
- `discovery_order`: `list[FromDataAccessObjectWorkItem]` — List to record the discovery order.

**Returns:** `None`

**Implementation Details:**
- Key calls: `state._build_class_dependencies`, `list`, `state.work_items.pop`, `discovery_order.append`, `isinstance`, `collected_types.add`, `type`, `work_item.dao_instance._fill_from_dao`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:97 (FromDataAccessObjectConversion._perform_from_dao_conversion)`

#### `FromDataAccessObjectConversion._fill_domain_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L140-L159`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L140-L159) (20 LOC)

```python
def _fill_domain_objects(self, *, state: FromDataAccessObjectState, discovery_order: list[FromDataAccessObjectWorkItem]) -> None
```

**Explanation:** Phase 2: Filling (Bottom-Up) to initialize domain objects.

Populate all relationships and scalars for all discovered instances. This
ensures that all objects point to each other (even if not yet fully resolved).

**Parameters:**
- `state`: `FromDataAccessObjectState` — The conversion state.
- `discovery_order`: `list[FromDataAccessObjectWorkItem]` — The order in which to process the instances.

**Returns:** `None`

**Implementation Details:**
- Key calls: `state.is_initialized`, `work_item.dao_instance._populate_relationships_and_scalars_from_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:98 (FromDataAccessObjectConversion._perform_from_dao_conversion)`

#### `FromDataAccessObjectConversion._register_for_conversion`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L161-L175`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L161-L175) (15 LOC)

```python
def _register_for_conversion(self, *, state: FromDataAccessObjectState) -> DomainObject
```

**Explanation:** Register this DAO for conversion if not already present.

**Parameters:**
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `DomainObject` — The uninitialized domain object.

**Implementation Details:**
- Key calls: `state.get`, `state.has`, `state.allocate_and_memoize`, `self.constructable_original_class`, `state.push_work_item`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:76 (FromDataAccessObjectConversion.from_dao)`

#### `FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L177-L225`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L177-L225) (49 LOC)

```python
def _populate_relationships_and_scalars_from_dao(self, *, domain_object: DomainObject, state: FromDataAccessObjectState) -> None
```

**Explanation:** Populates all scalar columns and relationships onto `domain_object` for `self` during Phase 2. First copies columns and relationships from every secondary-base `PartDataAccessObject` returned by `_parts_and_their_plans`; if `self` has no alternatively mapped base (`_alternative_parent` is `None`), populates all columns and relationships from `get_dao_schema(type(self))`, otherwise uses `get_alternative_partition_plan` to fill only subclass-owned fields and queues an `ObjectInheritingFromAlternativeMapping` to copy inherited attributes after the parent mapping resolves.

**Contract (Docstring):** Populate the relationships and scalar columns of the domain object.

**Parameters:**
- `domain_object`: `DomainObject` — The domain object.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `state.objects_inheriting_from_alternative_mappings.append`, `ObjectInheritingFromAlternativeMapping`, `self._populate_from_columns_and_relationships`, `get_alternative_partition_plan`, `type`, `self._alternative_parent`, `self._parts_and_their_plans`, `part_dao._populate_from_columns_and_relationships`, `get_dao_schema`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:274 (FromDataAccessObjectConversion._fill_from_dao)`

#### `FromDataAccessObjectConversion._populate_from_columns_and_relationships`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L227-L258`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L227-L258) (32 LOC)

```python
def _populate_from_columns_and_relationships(self, *, domain_object: DomainObject, data_column_names: Iterable[str], single_relationships: Iterable[SingleRelationship], collection_relationships: Iterable[CollectionRelationship], state: FromDataAccessObjectState) -> None
```

**Explanation:** Applies a set of scalar column names, `SingleRelationship`s, and `CollectionRelationship`s from `self` onto `domain_object`. Writes scalar values with `object.__setattr__` (bypassing frozen-dataclass restrictions), reads single relationships via `read_single_relationship` into `_populate_single_relationship`, and delegates collections to `_populate_collection_relationship`.

**Contract (Docstring):** Set the given columns and relationships of this DAO on the domain object.

**Parameters:**
- `domain_object`: `DomainObject` — The domain object.
- `data_column_names`: `Iterable[str]` — The names of the scalar columns to set.
- `single_relationships`: `Iterable[SingleRelationship]` — The single valued relationships to set.
- `collection_relationships`: `Iterable[CollectionRelationship]` — The collection valued relationships to set.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._populate_collection_relationship`, `self._populate_single_relationship`, `read_single_relationship`, `object.__setattr__`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:197 (FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:207 (FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao)`

#### `FromDataAccessObjectConversion._fill_from_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L260-L277`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L260-L277) (18 LOC)

```python
def _fill_from_dao(self, *, domain_object: DomainObject, state: FromDataAccessObjectState) -> DomainObject
```

**Explanation:** Populate the domain object with data from the DAO.

**Parameters:**
- `domain_object`: `DomainObject` — The domain object to populate.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `DomainObject` — The populated domain object.

**Implementation Details:**
- Key calls: `self._populate_relationships_and_scalars_from_dao`, `self._trigger_discovery`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:133 (FromDataAccessObjectConversion._discover_dependencies)`

#### `FromDataAccessObjectConversion._trigger_discovery`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L279-L298`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L279-L298) (20 LOC)

```python
def _trigger_discovery(self, *, domain_object: DomainObject, state: FromDataAccessObjectState) -> DomainObject
```

**Explanation:** Trigger discovery of dependencies without fully populating the object.

**Parameters:**
- `domain_object`: `DomainObject` — The domain object.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `DomainObject` — The domain object.

**Implementation Details:**
- Key calls: `self._alternative_parent`, `self._parts_and_their_plans`, `part_dao._discover_related_objects`, `self._discover_related_objects`, `get_dao_schema`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:271 (FromDataAccessObjectConversion._fill_from_dao)`

#### `FromDataAccessObjectConversion._parts_and_their_plans`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L300-L311`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L300-L311) (12 LOC)

```python
def _parts_and_their_plans(self, *, plan: DataAccessObjectSchema) -> list[tuple[PartDataAccessObject, DataAccessObjectSchema]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `plan`: `DataAccessObjectSchema` — The conversion plan of this DAO's class.

**Returns:** `list[tuple[PartDataAccessObject, DataAccessObjectSchema]]` — The parts this DAO holds, each with the conversion plan of its class.

**Implementation Details:**
- Key calls: `get_dao_schema`, `self.part`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:187 (FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:294 (FromDataAccessObjectConversion._trigger_discovery)`

#### `FromDataAccessObjectConversion._discover_related_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L313-L339`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L313-L339) (27 LOC)

```python
def _discover_related_objects(self, *, plan: DataAccessObjectSchema, state: FromDataAccessObjectState) -> None
```

**Explanation:** Traverses all outgoing single and collection relationships of `self` during Phase 1 discovery to queue related DAOs for allocation. Reads single relationships via `read_single_relationship`, unpacks mapped keys and targets from `AssociationDataAccessObject` rows via `_objects_of_association_row`, and calls `.from_dao(state=state)` on every non-null related DAO so it registers in `state`.

**Contract (Docstring):** Register every object this DAO's relationships refer to for conversion.

**Parameters:**
- `plan`: `DataAccessObjectSchema` — The conversion plan of this DAO's class.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `getattr`, `self._objects_of_association_row`, `referenced.from_dao`, `item.from_dao`, `read_single_relationship`, `value.from_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:293 (FromDataAccessObjectConversion._trigger_discovery)`

#### `FromDataAccessObjectConversion._populate_single_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L341-L365`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L341-L365) (25 LOC)

```python
def _populate_single_relationship(self, *, domain_object: Any, key: str, value: Any, state: FromDataAccessObjectState) -> None
```

**Explanation:** Sets a single-valued relationship attribute `key` on `domain_object` using `object.__setattr__`. Assigns `None` directly when `value` is `None`; otherwise resolves or allocates the target via `_get_or_allocate_domain_object` and, if that target is an `AlternativeMapping`, records `(domain_object, Attribute(key))` in `state._alternative_mappings_being_referenced` for Phase 3 replacement.

**Contract (Docstring):** Populate a single-valued relationship on the domain object.

**Parameters:**
- `domain_object`: `Any` — The domain object.
- `key`: `str` — The attribute name.
- `value`: `Any` — The DAO instance.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `object.__setattr__`, `isinstance`, `state._alternative_mappings_being_referenced[instance].append`, `Attribute`, `self._get_or_allocate_domain_object`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:249 (FromDataAccessObjectConversion._populate_from_columns_and_relationships)`

#### `FromDataAccessObjectConversion._objects_of_association_row`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L368-L392`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L368-L392) (25 LOC)

```python
@staticmethod
def _objects_of_association_row(*, row: AssociationDataAccessObject, relationship: CollectionRelationship) -> list[DataAccessObject]
```

**Explanation:** Extracts every mapped `DataAccessObject` referenced by a single association-table row (both mapped `key_relationship` entries across all `relationship.levels` and `relationship.association_target_relationship` when present). Reads each via `read_single_relationship` and filters out `None` values (such as valueless empty-container marker rows).

**Parameters:**
- `row`: `AssociationDataAccessObject` — A row of the association table of the relationship.
- `relationship`: `CollectionRelationship` — A collection relationship holding rows of an association table.

**Returns:** `list[DataAccessObject]` — The DAOs of the mapped keys and the mapped value the row refers to.

**Implementation Details:**
- Key calls: `read_single_relationship`, `single_relationships.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:333 (FromDataAccessObjectConversion._discover_related_objects)`

#### `FromDataAccessObjectConversion._populate_collection_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L394-L441`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L394-L441) (48 LOC)

```python
def _populate_collection_relationship(self, *, domain_object: DomainObject, relationship: CollectionRelationship, state: FromDataAccessObjectState) -> None
```

**Explanation:** Populates a collection-valued relationship attribute `relationship.key` on `domain_object`. Delegates association-table collections to `AssociationRowReader.read_rows`; for direct collection relationships, resolves every element DAO into a fresh `list` (preventing aliasing with the SQLAlchemy collection) and records `IndexByValue` paths for any `AlternativeMapping` elements so Phase 3 replaces them in place.

**Contract (Docstring):** Populate a collection relationship on the domain object.

**Parameters:**
- `domain_object`: `DomainObject` — The domain object.
- `relationship`: `CollectionRelationship` — The collection relationship.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `object.__setattr__`, `list`, `enumerate`, `isinstance`, `state._alternative_mappings_being_referenced[instance].append`, `IndexByValue`, `Attribute`, `self._get_or_allocate_domain_object`, `AssociationRowReader`, `reader.read_rows` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:256 (FromDataAccessObjectConversion._populate_from_columns_and_relationships)`

#### `FromDataAccessObjectConversion._get_or_allocate_domain_object`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L443-L453`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L443-L453) (11 LOC)

```python
def _get_or_allocate_domain_object(self, *, dao_instance: DataAccessObject, state: FromDataAccessObjectState) -> Any
```

**Explanation:** Resolve a DAO to a domain object, allocating it if necessary.

**Parameters:**
- `dao_instance`: `DataAccessObject` — The DAO to resolve.
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `Any` — The corresponding domain object.

**Implementation Details:**
- Key calls: `dao_instance.from_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:360 (FromDataAccessObjectConversion._populate_single_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:422 (FromDataAccessObjectConversion._populate_collection_relationship)`

#### `FromDataAccessObjectConversion._alternative_parent`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L455-L477`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L455-L477) (23 LOC)

```python
def _alternative_parent(self, *, state: FromDataAccessObjectState) -> AlternativeMapping | None
```

**Explanation:** The alternative mapping of the alternatively mapped base class that the domain
object of this DAO inherits from, built from the base's columns of this DAO.

**Parameters:**
- `state`: `FromDataAccessObjectState` — The conversion state.

**Returns:** `AlternativeMapping | None` — The alternative mapping, or `None` if the DAO has no alternatively mapped base class or is an alternative mapping itself.

**Implementation Details:**
- Key calls: `state.synthetic_parent_daos[cache_key].from_dao`, `self._create_filled_parent_dao`, `id`, `get_dao_schema`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:195 (FromDataAccessObjectConversion._populate_relationships_and_scalars_from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:297 (FromDataAccessObjectConversion._trigger_discovery)`

#### `FromDataAccessObjectConversion._create_filled_parent_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:L479-L494`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py#L479-L494) (16 LOC)

```python
def _create_filled_parent_dao(self, *, base_clazz: type[DataAccessObject]) -> DataAccessObject
```

**Explanation:** Create a parent DAO instance populated from the current DAO.

**Parameters:**
- `base_clazz`: `type[DataAccessObject]` — The parent DAO class.

**Returns:** `DataAccessObject` — The populated parent DAO instance.

**Implementation Details:**
- Key calls: `setattr`, `getattr`, `get_dao_schema`, `base_clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:474 (FromDataAccessObjectConversion._alternative_parent)`
