[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.to_dao_conversion`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py) (416 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ToDataAccessObjectConversion`, the iterative BFS engine transforming arbitrary Python domain object graphs (including cycles, inheritance, secondary-base parts, `AlternativeMapping` subclasses, and nested/keyed collections) into SQLAlchemy DAO instances ready for `session.add`. Rejects unexecuted EQL queries (`QueryCannotBePersisted`) and routes `StoredObjectRow`-targeted relationships to `.stored_object`.

> **Module docstring:** The conversion of domain objects to the DAOs that map them.

## Contents

- **Classes:** [`ToDataAccessObjectConversion`](#class-todataaccessobjectconversion) (11 methods)

## Classes

### Class `ToDataAccessObjectConversion`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L39-L416`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L39-L416) | **Class references:** 2 prod, 0 test

The conversion of a domain object to its DAO, which traverses the object graph
breadth first with a queue of work items, converting every reachable object.

#### `ToDataAccessObjectConversion.to_dao`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L46-L94`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L46-L94) (49 LOC)

```python
@classmethod
def to_dao(cls, *, source_object: DomainObject, state: ToDataAccessObjectState | None=None, register: bool=True) -> DataAccessObject
```

**Explanation:** Classmethod entry point converting a `source_object` into an instance of `cls` (a `DataAccessObject` subclass). Refuses EQL queries via `_refuse_queries`, checks `state` memoization, applies any `AlternativeMapping` via `apply_alternative_mapping_if_needed`, allocates and registers `cls()` under both original and mapped IDs, queues the work item, and if this is the top-level entry call drains the BFS queue via `_process_to_dao_queue`.

**Contract (Docstring):** Convert an object to its Data Access Object.

**Parameters:**
- `source_object`: `DomainObject` — The object to convert.
- `state`: `ToDataAccessObjectState | None` = `None` — The conversion state.
- `register`: `bool` = `True` — Whether to register the result in the memo.

**Returns:** `DataAccessObject` — The converted DAO instance.

**Implementation Details:**
- Key calls: `cls._process_to_dao_queue`, `state.push_work_item`, `get_dao_schema`, `len`, `state.register`, `id`, `cls`, `state.apply_alternative_mapping_if_needed`, `state.get`, `ToDataAccessObjectState` (+1 more)
- Raises: `QueryCannotBePersisted` (If the object is an entity query language query.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:285 (to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:95 (ToDataAccessObjectState.apply_alternative_mapping_if_needed)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:194 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:74 (DatabaseTrialStore.add)`
- Test references: `test/krrood_test/dataset/throwing_trials.py:157 (CourtsInADatabase.add)`

#### `ToDataAccessObjectConversion._refuse_queries`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L97-L103`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L97-L103) (7 LOC)

```python
@staticmethod
def _refuse_queries(*, source_object: Any) -> None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `source_object`: `Any` — An object that is to be stored.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `QueryCannotBePersisted`
- Raises: `QueryCannotBePersisted` (If the object is an entity query language query.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:62 (ToDataAccessObjectConversion.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:380 (ToDataAccessObjectConversion._get_or_queue_dao)`

#### `ToDataAccessObjectConversion._process_to_dao_queue`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L106-L127`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L106-L127) (22 LOC)

```python
@classmethod
def _process_to_dao_queue(cls, *, state: ToDataAccessObjectState) -> None
```

**Explanation:** Process the work items for converting objects to DAOs.

This uses a Breadth-First Search (BFS) approach by processing the deque as a
FIFO queue (popleft). New work items for nested relationships are added to the
queue during processing.

**Parameters:**
- `state`: `ToDataAccessObjectState` — The conversion state containing the work_items.

**Returns:** `None`

**Implementation Details:**
- Key calls: `state.work_items.popleft`, `work_item.dao_instance.fill_dao_if_subclass_of_alternative_mapping`, `work_item.dao_instance.fill_dao_default`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:92 (ToDataAccessObjectConversion.to_dao)`

#### `ToDataAccessObjectConversion.fill_dao_default`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L129-L150`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L129-L150) (22 LOC)

```python
def fill_dao_default(self, *, source_object: DomainObject, state: ToDataAccessObjectState) -> None
```

**Explanation:** Populate the DAO instance from a source object.

**Parameters:**
- `source_object`: `DomainObject` — The source object.
- `state`: `ToDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._fill_parts`, `self._fill_relationships_from_plan`, `setattr`, `getattr`, `get_dao_schema`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:125 (ToDataAccessObjectConversion._process_to_dao_queue)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:173 (ToDataAccessObjectConversion._fill_parts)`

#### `ToDataAccessObjectConversion._fill_parts`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L152-L174`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L152-L174) (23 LOC)

```python
def _fill_parts(self, *, source_object: DomainObject, part_classes: tuple[type[PartDataAccessObject], ...], state: ToDataAccessObjectState) -> None
```

**Explanation:** Give this DAO the parts holding its object's rows in the tables of its secondary
bases, filled from the source object.

**Parameters:**
- `source_object`: `DomainObject` — The source object.
- `part_classes`: `tuple[type[PartDataAccessObject], ...]` — The classes of the parts to fill.
- `state`: `ToDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.parts_in_memory`
- Key calls: `part_class`, `part_class.type_column_key`, `setattr`, `type`, `part_dao.fill_dao_default`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:148 (ToDataAccessObjectConversion.fill_dao_default)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:227 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`

#### `ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L176-L231`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L176-L231) (56 LOC)

```python
def fill_dao_if_subclass_of_alternative_mapping(self, *, source_object: DomainObject, alternative_base: type[DataAccessObject], state: ToDataAccessObjectState) -> None
```

**Explanation:** Populates a DAO whose domain class inherits from an alternatively mapped base class. Temporarily pops `source_object` from `state` so `alternative_base.original_class().to_dao(...)` can produce a `parent_dao` without colliding in the memo, restores `self` in `state`, uses `get_alternative_partition_plan` to copy parent data/relationships from `parent_dao` and subclass/intermediate data/relationships from `source_object`, and finally fills secondary-base `_fill_parts`.

**Contract (Docstring):** Populate the DAO instance for an alternatively mapped subclass.

**Parameters:**
- `source_object`: `DomainObject` — The source object.
- `alternative_base`: `type[DataAccessObject]` — The base class using alternative mapping.
- `state`: `ToDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._fill_parts`, `get_dao_schema`, `type`, `self._fill_relationships_from_plan`, `setattr`, `getattr`, `get_alternative_partition_plan`, `state.register`, `alternative_base.original_class().to_dao`, `alternative_base.original_class` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:119 (ToDataAccessObjectConversion._process_to_dao_queue)`

#### `ToDataAccessObjectConversion._fill_relationships_from_plan`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L233-L261`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L233-L261) (29 LOC)

```python
def _fill_relationships_from_plan(self, *, source_object: Any, single_relationships: tuple[SingleRelationship, ...], collection_relationships: tuple[CollectionRelationship, ...], state: ToDataAccessObjectState) -> None
```

**Explanation:** Iterates over precomputed `single_relationships` and `collection_relationships` from a `DataAccessObjectSchema` or `AlternativePartitionPlan`, delegating each to `_fill_single_relationship` or `_fill_collection_relationship` to populate `self` from `source_object`.

**Contract (Docstring):** Populate relationships from a source object using a conversion plan.

**Parameters:**
- `source_object`: `Any` — The source of relationship values.
- `single_relationships`: `tuple[SingleRelationship, ...]` — The single-valued relationship entries.
- `collection_relationships`: `tuple[CollectionRelationship, ...]` — The collection relationship entries.
- `state`: `ToDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self._fill_collection_relationship`, `self._fill_single_relationship`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:142 (ToDataAccessObjectConversion.fill_dao_default)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:215 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:221 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`

#### `ToDataAccessObjectConversion._fill_single_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L263-L290`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L263-L290) (28 LOC)

```python
def _fill_single_relationship(self, *, source_object: Any, relationship: SingleRelationship, state: ToDataAccessObjectState) -> None
```

**Explanation:** Reads `getattr(source_object, relationship.key)` and assigns either `None` or the DAO returned by `get_or_queue_referenced_dao` onto `self`.

**Contract (Docstring):** Populate a single-valued relationship attribute from a source object.

**Parameters:**
- `source_object`: `Any` — The source of the relationship value.
- `relationship`: `SingleRelationship` — The single-valued relationship entry.
- `state`: `ToDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `setattr`, `self.get_or_queue_referenced_dao`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:250 (ToDataAccessObjectConversion._fill_relationships_from_plan)`

#### `ToDataAccessObjectConversion._fill_collection_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L292-L330`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L292-L330) (39 LOC)

```python
def _fill_collection_relationship(self, *, source_object: DomainObject, relationship: CollectionRelationship, state: ToDataAccessObjectState) -> None
```

**Explanation:** Reads `source_collection = getattr(source_object, relationship.key)` and populates the collection relationship on `self`. Uses `AssociationRowWriter.write_rows` when `relationship.association_class` is set; otherwise converts each element via `get_or_queue_referenced_dao` and wraps the result in `list` (for tuples, which SQLAlchemy cannot assign directly) or the original container type.

**Contract (Docstring):** Populate a collection-valued relationship attribute from a source object.

**Parameters:**
- `source_object`: `DomainObject` — The source of the relationship values.
- `relationship`: `CollectionRelationship` — The collection-valued relationship entry.
- `state`: `ToDataAccessObjectState` — The conversion state.

**Returns:** `None`

**Implementation Details:**
- Key calls: `setattr`, `assignable_container_type`, `type`, `self.get_or_queue_referenced_dao`, `AssociationRowWriter`, `writer.write_rows`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:257 (ToDataAccessObjectConversion._fill_relationships_from_plan)`

#### `ToDataAccessObjectConversion.get_or_queue_referenced_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L332-L358`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L332-L358) (27 LOC)

```python
def get_or_queue_referenced_dao(self, *, source_object: Any, state: ToDataAccessObjectState, expected_type: type, target_dao_class: type | None) -> DataAccessObject
```

**Explanation:** Resolves a related domain object into the exact object expected by a relationship column by delegating to `_get_or_queue_dao`. When `target_dao_class` is a `StoredObjectRow` subclass (polymorphic cross-hierarchy reference), returns `dao.stored_object` instead of the concrete DAO itself so the foreign key binds to `StoredObjectDAO`.

**Contract (Docstring):** Resolve an object a relationship refers to into the DAO the relationship holds,
queuing the object's own DAO if necessary.

**Parameters:**
- `source_object`: `Any` — The object referred to.
- `state`: `ToDataAccessObjectState` — The conversion state.
- `expected_type`: `type` — The domain type of the field being filled.
- `target_dao_class`: `type | None` — The DAO class the relationship points to; for the table of every stored object, the relationship holds the object's row in it.

**Returns:** `DataAccessObject` — The DAO the relationship holds.

**Implementation Details:**
- Key calls: `issubclass`, `self._get_or_queue_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:137 (AssociationRowWriter._set_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:152 (AssociationRowWriter._referenced_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:284 (ToDataAccessObjectConversion._fill_single_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:318 (ToDataAccessObjectConversion._fill_collection_relationship)`

#### `ToDataAccessObjectConversion._get_or_queue_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:L360-L416`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py#L360-L416) (57 LOC)

```python
def _get_or_queue_dao(self, *, source_object: Any, state: ToDataAccessObjectState, expected_type: type | None=None) -> DataAccessObject
```

**Explanation:** Resolves or allocates-and-queues the concrete `DataAccessObject` for `source_object` during BFS traversal. Rejects EQL queries via `_refuse_queries`, prioritizes `source_object.__orig_class__` over `expected_type` so parametrized generics keep consistent DAO classes across shared references, reuses memoized DAOs, resolves `get_data_access_object_class` (raising `NoDAOFoundDuringParsingError` if missing), applies alternative mappings, registers the new DAO in `state`, and pushes a BFS work item.

**Contract (Docstring):** Resolve a source object to a DAO, queuing it if necessary.

The parametrized alias an object was constructed through takes precedence over
*expected_type*, so a shared object resolves to the same DAO class whichever
field reaches it.

**Parameters:**
- `source_object`: `Any` — The object to resolve.
- `state`: `ToDataAccessObjectState` — The conversion state.
- `expected_type`: `type | None` = `None` — The expected domain type of the field being filled.

**Returns:** `DataAccessObject` — The corresponding DAO instance.

**Implementation Details:**
- Key calls: `state.push_work_item`, `get_dao_schema`, `id`, `state.register`, `dao_clazz`, `isinstance`, `state.apply_alternative_mapping_if_needed`, `NoDAOFoundDuringParsingError`, `type`, `get_data_access_object_class` (+3 more)
- Raises: `NoDAOFoundDuringParsingError`; `QueryCannotBePersisted` (If the object is an entity query language query.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:351 (ToDataAccessObjectConversion.get_or_queue_referenced_dao)`
