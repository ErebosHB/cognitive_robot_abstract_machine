[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.stored_object_row`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py) (458 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 3 classes, 0 top-level functions, 18 total functions/methods (18 active, 0 test-only, 0 unreferenced)

## Overview

Implements `StoredObjectRow`, `StoredObjectColumn`, and `StoredObjectRowHolder` to coordinate the shared `StoredObjectDAO` root identity table and secondary-base part tables across SQLAlchemy sessions. Hooks `Session.before_flush` to add in-memory DAOs/parts, delete companion rows on deletion, and bulk-insert new `StoredObjectDAO` rows with `RETURNING database_id`; hooks `Base.load` to batch-load secondary `PartDataAccessObject` rows across all loaded owners in a single `IN (...)` query.

> **Module docstring:** The row every stored object has in the table of every stored object, and the rows a
DAO's object has outside the DAO's own tables.

## Contents

- **Classes:** [`StoredObjectColumn`](#class-storedobjectcolumn) (0 methods), [`StoredObjectRow`](#class-storedobjectrow) (13 methods), [`StoredObjectRowHolder`](#class-storedobjectrowholder) (5 methods)

## Classes

### Class `StoredObjectColumn`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L44-L58`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L44-L58) | **Bases:** `StrEnum` | **Class references:** 6 prod, 0 test

The columns of the table of every stored object that a selection of the ids and
types of stored objects gives, under the names of the attributes of its rows.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `StoredObjectRow`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L61-L324`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L61-L324) | **Class references:** 10 prod, 2 test

The row every stored object has, whatever its class.

The root table of every generated hierarchy takes its ids from the table of the
mapped subclass, so an object has the same id in the tables of all its mapped base
classes, and the row's type column names the DAO class the object is loaded as.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `object_dao_in_memory` | `DataAccessObject \| None` | `None` | The DAO of the object, while it was created in this process and not loaded. |

#### `StoredObjectRow.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L75-L82`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L75-L82) (8 LOC)

```python
def __init_subclass__(cls, **kwargs: Any) -> None
```

**Explanation:** Insert the rows of new objects into the subclass's table before every flush.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `event.listen`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StoredObjectRow.mapped_class`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L85-L93`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L85-L93) (9 LOC)

```python
@staticmethod
def mapped_class() -> type[StoredObjectRow]
```

**Explanation:** Implementation defined in source.

**Returns:** `type[StoredObjectRow]` — The class mapping the table of every stored object.

**Implementation Details:**
- Key calls: `len`, `StoredObjectTableNotUniqueError`, `StoredObjectRow.__subclasses__`
- Raises: `StoredObjectTableNotUniqueError` (If not exactly one class maps it.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:365 (StoredObjectRowHolder._shares_id_with_stored_object)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:382 (StoredObjectRowHolder.stored_object)`
- Test references: `test/krrood_test/test_ormatic/test_multiple_inheritance.py:56 (test_one_class_maps_the_table_of_every_stored_object)`

#### `StoredObjectRow.object_dao`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L96-L104`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L96-L104) (9 LOC)

```python
@property
def object_dao(self) -> DataAccessObject
```

**Explanation:** Computes and returns the `object_dao` value via `sqlalchemy.orm.object_session(self).get, sqlalchemy.orm.object_session, self.dao_class_of_table`.

**Returns:** `DataAccessObject` — The DAO of the object this row belongs to, loaded as its own class.

**Implementation Details:**
- Key calls: `sqlalchemy.orm.object_session(self).get`, `sqlalchemy.orm.object_session`, `self.dao_class_of_table`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:192 (StoredObjectRow.from_dao)`

#### `StoredObjectRow.dao_class_of_table`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L108-L119`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L108-L119) (12 LOC)

```python
@staticmethod
@lru_cache(maxsize=None)
def dao_class_of_table(*, table_name: str) -> type[DataAccessObject]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `table_name`: `str` — The name of the table of a generated DAO class.

**Returns:** `type[DataAccessObject]` — The DAO class objects of that table are loaded as.

**Implementation Details:**
- Key calls: `next`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:103 (StoredObjectRow.object_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:141 (StoredObjectRow.load_objects_by_class)`

#### `StoredObjectRow.load_objects_by_class`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L122-L152`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L122-L152) (31 LOC)

```python
@classmethod
def load_objects_by_class(cls, *, stored_objects: Sequence[StoredObjectRow | sqlalchemy.Row], load_objects_of_class: Callable[[type[DataAccessObject], list[int]], Iterable[Any]]) -> list[Any]
```

**Explanation:** Groups a sequence of `StoredObjectRow`s (or SQL rows carrying `database_id` and `polymorphic_type`) by concrete DAO class resolved via `dao_class_of_table`, invokes `load_objects_of_class(dao_class, ids)` once per distinct class, indexes loaded objects by `database_id`, and returns them in the exact original input order.

**Parameters:**
- `stored_objects`: `Sequence[StoredObjectRow | sqlalchemy.Row]` — Rows of this table, or rows with the `krrood.ormatic.stored_object.StoredObjectDAO.database_id` and `krrood.ormatic.stored_object.StoredObjectDAO.polymorphic_type` of stored objects.
- `load_objects_of_class`: `Callable[[type[DataAccessObject], list[int]], Iterable[Any]]` — Loads the objects of one DAO class from their ids, each of them with its `krrood.ormatic.stored_object.StoredObjectDAO.database_id`.

**Returns:** `list[Any]` — What was loaded for every stored object, in the same order.

**Implementation Details:**
- Key calls: `ids_by_class.items`, `load_objects_of_class`, `cls.dao_class_of_table`, `ids_by_class.setdefault(dao_class, []).append`, `ids_by_class.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:173 (StoredObjectRow.object_daos)`, `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:265 (ResultLoading.load_selected_objects)`

#### `StoredObjectRow.object_daos`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L155-L184`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L155-L184) (30 LOC)

```python
@classmethod
def object_daos(cls, *, session: sqlalchemy.orm.Session, stored_objects: Sequence[StoredObjectRow | sqlalchemy.Row], loader_options: tuple[ExecutableOption, ...]=(), ids_per_statement: int) -> list[DataAccessObject]
```

**Explanation:** Batch-loads concrete `DataAccessObject` instances for a sequence of `StoredObjectRow`s while preserving input order. Delegates grouping to `load_objects_by_class` and executes chunked `SELECT dao_class WHERE database_id IN (...)` statements capped at `ids_per_statement` bindings per statement with the given `loader_options`.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session the rows were loaded with.
- `stored_objects`: `Sequence[StoredObjectRow | sqlalchemy.Row]` — Rows of this table, or rows with the `krrood.ormatic.stored_object.StoredObjectDAO.database_id` and `krrood.ormatic.stored_object.StoredObjectDAO.polymorphic_type` of stored objects.
- `loader_options`: `tuple[ExecutableOption, ...]` = `()` — The options of the statements that load the DAOs.
- `ids_per_statement`: `int` — The most ids one statement binds.

**Returns:** `list[DataAccessObject]` — The DAOs of the rows' objects, in the same order, loaded with one query per DAO class and batch of ids.

**Implementation Details:**
- Key calls: `cls.load_objects_by_class`, `batched`, `session.scalars`, `sqlalchemy.select(dao_class).where(dao_class.database_id.in_(batch)).options`, `sqlalchemy.select(dao_class).where`, `sqlalchemy.select`, `dao_class.database_id.in_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1053 (EQLTranslator._object_daos)`
- Test references: `test/krrood_test/test_ormatic/test_multiple_inheritance.py:217 (test_the_rows_of_stored_objects_load_their_daos_in_batches_and_in_order)`

#### `StoredObjectRow.from_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L186-L192`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L186-L192) (7 LOC)

```python
def from_dao(self, *, state: FromDataAccessObjectState | None=None) -> Any
```

**Explanation:** Convenience bridge converting a `StoredObjectDAO` row directly to its final domain object by resolving `self.object_dao` (either the in-memory DAO or a session lookup by `polymorphic_type` and `database_id`) and calling `.from_dao(state=state)`. Widely invoked across production queries and tests (101 test calls).

**Parameters:**
- `state`: `FromDataAccessObjectState | None` = `None` — The conversion state.

**Returns:** `Any` — The object this row belongs to, converted from its DAO as `DataAccessObject.from_dao` converts it.

**Implementation Details:**
- Key calls: `self.object_dao.from_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 8, tests: 101)
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/database.py:83 (BenchmarkDatabase.run_records)`, `experiments/src/experiments/ormatic_experiments/reliability.py:250 (reliability_experiment)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:325 (FromDataAccessObjectConversion._discover_related_objects)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:339 (FromDataAccessObjectConversion._discover_related_objects)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:336 (FromDataAccessObjectConversion._discover_related_objects)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:477 (FromDataAccessObjectConversion._alternative_parent)` (+2 more)
- Test references: `test/coraplex_test/test_orm/test_ormatic_designator.py:61 (_stored_and_loaded)`, `test/coraplex_test/test_plan/test_plan_execution.py:260 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/cramph_test/test_orm/test_orm.py:80 (store_and_read_back)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1294 (test_sharded_object_pass_keeps_shelf_contents_regardless_of_shard)`, `test/experiments_test/test_circuit_shelves_experiments/test_shelf_schema.py:243 (test_theme_dominant_type_survives_a_database_round_trip)` (+96 more)

#### `StoredObjectRow.insert_rows_of_new_objects`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L196-L218`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L196-L218) (23 LOC)

```python
@classmethod
@called_positionally
def insert_rows_of_new_objects(cls, session: sqlalchemy.orm.Session, flush_context: Any, instances: Any) -> None
```

**Explanation:** Before a session flushes, add the DAOs and parts that its new objects hold in
memory, insert the rows of all new objects, give their DAOs and parts the rows'
ids, and delete the other rows of the objects it deletes.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session about to flush.
- `flush_context`: `Any` — The flush's unit of work.
- `instances`: `Any` — The objects the flush was asked for.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cls._insert_rows`, `isinstance`, `get_dao_schema`, `type`, `cls._delete_rows_of_deleted_objects`, `cls._add_objects_held_in_memory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:81 (StoredObjectRow.__init_subclass__)`

#### `StoredObjectRow._insert_rows`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L221-L242`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L221-L242) (22 LOC)

```python
@classmethod
def _insert_rows(cls, *, session: sqlalchemy.orm.Session, daos: list[DataAccessObject]) -> None
```

**Explanation:** Insert the rows of new DAOs' objects in one statement and give the rows, the
DAOs and their parts the ids the database chose.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session about to flush.
- `daos`: `list[DataAccessObject]` — New DAOs whose objects have no row yet.

**Returns:** `None`

**Implementation Details:**
- Key calls: `zip`, `(dao.parts_in_memory or {}).values`, `cls._make_row_persistent`, `session.execute(sqlalchemy.insert(cls.__table__).returning(cls.__table__.c.database_id, sort_by_parameter_order=True), [`, `session.execute`, `sqlalchemy.insert(cls.__table__).returning`, `sqlalchemy.insert`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:218 (StoredObjectRow.insert_rows_of_new_objects)`

#### `StoredObjectRow._make_row_persistent`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L245-L269`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L245-L269) (25 LOC)

```python
@classmethod
def _make_row_persistent(cls, *, session: sqlalchemy.orm.Session, row: StoredObjectRow, database_id: int) -> None
```

**Explanation:** Transitions a `StoredObjectRow` that was pre-inserted via bulk `INSERT ... RETURNING database_id` in `before_flush` into the proper SQLAlchemy instance state so the upcoming flush does not try to insert it a second time. Expunges if already in `session`, sets `row.database_id`, calls `make_transient_to_detached(row)`, and—if referenced by any pending relationship—evicts any stale identity-map entry holding a reused ID before re-adding `row` as persistent.

**Contract (Docstring):** Turn a row inserted outside the flush into a stored object of the session if a
field already refers to it, or into a detached one otherwise.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session about to flush.
- `row`: `StoredObjectRow` — The inserted row.
- `database_id`: `int` — The id the database chose for the row.

**Returns:** `None`

**Implementation Details:**
- Key calls: `session.add`, `session.expunge`, `session.identity_map.get`, `cls.__mapper__.identity_key_from_primary_key`, `make_transient_to_detached`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:242 (StoredObjectRow._insert_rows)`

#### `StoredObjectRow._add_objects_held_in_memory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L272-L289`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L272-L289) (18 LOC)

```python
@classmethod
def _add_objects_held_in_memory(cls, *, session: sqlalchemy.orm.Session) -> None
```

**Explanation:** Add the DAOs of the objects whose new rows of this table a session holds, since
a field referring to an object holds only its row, and the parts of the new
DAOs, together with what they refer to in turn.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session about to flush.

**Returns:** `None`

**Implementation Details:**
- Key calls: `cls._objects_held_in_memory`, `session.add_all`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:208 (StoredObjectRow.insert_rows_of_new_objects)`

#### `StoredObjectRow._objects_held_in_memory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L292-L303`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L292-L303) (12 LOC)

```python
@classmethod
def _objects_held_in_memory(cls, *, new_object: Any) -> list[DataAccessObject]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `new_object`: `Any` — An object a session is about to insert.

**Returns:** `list[DataAccessObject]` — The DAO of the object a new row of this table belongs to, or the parts of a new DAO.

**Implementation Details:**
- Key calls: `isinstance`, `list`, `new_object.parts_in_memory.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:284 (StoredObjectRow._add_objects_held_in_memory)`

#### `StoredObjectRow._delete_rows_of_deleted_objects`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L306-L324`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L306-L324) (19 LOC)

```python
@staticmethod
def _delete_rows_of_deleted_objects(*, session: sqlalchemy.orm.Session) -> None
```

**Explanation:** Delete the rows that the objects of the DAOs a session is about to delete have
in the table of every stored object and in the tables of their secondary bases.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session about to flush.

**Returns:** `None`

**Implementation Details:**
- Key calls: `list`, `isinstance`, `get_dao_schema`, `type`, `dao.part`, `sqlalchemy.inspect`, `session.delete`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:209 (StoredObjectRow.insert_rows_of_new_objects)`

### Class `StoredObjectRowHolder`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L330-L453`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L330-L453) | **Class references:** 7 prod, 0 test

The rows a DAO's object has outside the DAO's own tables: its row in the table of
every stored object, and its parts in the tables of its secondary bases.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stored_object_in_memory` | `StoredObjectRow \| None` | `None` | The row of the DAO's object in the table of every stored object, once it was asked for. |
| `parts_in_memory` | `dict[type[PartDataAccessObject], PartDataAccessObject \| None] \| None` | `None` | The parts of the DAO's object by their classes, once created or loaded; None for a part that the object does not have. |

#### `StoredObjectRowHolder.is_part`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L351-L356`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L351-L356) (6 LOC)

```python
@classproperty
def is_part(cls) -> bool
```

**Explanation:** Class-level property returning `False`.

**Returns:** `bool` — Whether objects of this class are parts held by the DAO of another object, rather than the DAO an object is converted to or loaded as.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.data_access_objects.dao.PartDataAccessObject.is_part`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:366 (StoredObjectRowHolder._shares_id_with_stored_object)`

#### `StoredObjectRowHolder._shares_id_with_stored_object`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L360-L372`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L360-L372) (13 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def _shares_id_with_stored_object(cls) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the objects of this DAO class take their ids from their rows in the table of every stored object.

**Implementation Details:**
- Key calls: `any`, `sqlalchemy.inspection.inspect`, `StoredObjectRow.mapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:137 (get_dao_schema)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:152 (_part_classes)`

#### `StoredObjectRowHolder.stored_object`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L375-L392`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L375-L392) (18 LOC)

```python
@property
def stored_object(self) -> StoredObjectRow
```

**Explanation:** Computes and returns the `stored_object` value via `stored_object_class, sqlalchemy.orm.object_session(self).get, sqlalchemy.orm.object_session, StoredObjectRow.mapped_class`.

**Returns:** `StoredObjectRow` — The row of this DAO's object in the table of every stored object, created for an object that was never stored.

**Implementation Details:**
- Mutates state: `self.stored_object_in_memory`
- Key calls: `stored_object_class`, `sqlalchemy.orm.object_session(self).get`, `sqlalchemy.orm.object_session`, `StoredObjectRow.mapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:357 (ToDataAccessObjectConversion.get_or_queue_referenced_dao)`

#### `StoredObjectRowHolder.part`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L394-L430`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L394-L430) (37 LOC)

```python
def part(self, *, part_class: type[PartDataAccessObject]) -> PartDataAccessObject | None
```

**Explanation:** Retrieves the secondary-base `PartDataAccessObject` of class `part_class` belonging to `self`, batch-loading parts for all owners registered by `register_owner_of_unloaded_parts` in a single `SELECT part_class WHERE database_id IN (...)` query. Returns cached `parts_in_memory` immediately if already loaded, returns `None` for unsaved transient objects, and raises `PartOfDetachedObjectNotLoadedError` if `self` is detached without having loaded that part.

**Parameters:**
- `part_class`: `type[PartDataAccessObject]` — The class of one of the parts of this DAO's class.

**Returns:** `PartDataAccessObject | None` — The part of this DAO's object of that class, if the object has one.

**Implementation Details:**
- Key calls: `owners_by_id.items`, `parts_by_id.get`, `session.scalars`, `sqlalchemy.select(part_class).where(part_class.database_id.in_(owners_by_id)).execution_options`, `sqlalchemy.select(part_class).where`, `sqlalchemy.select`, `part_class.database_id.in_`, `owners.add`, `session.info.get(SessionInformationKey.OWNERS_OF_UNLOADED_PARTS, {}).pop`, `session.info.get` (+3 more)
- Raises: `PartOfDetachedObjectNotLoadedError` (If this DAO was loaded, left its session and never loaded that part.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:310 (FromDataAccessObjectConversion._parts_and_their_plans)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:320 (StoredObjectRow._delete_rows_of_deleted_objects)`

#### `StoredObjectRowHolder.register_owner_of_unloaded_parts`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:L434-L453`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py#L434-L453) (20 LOC)

```python
@staticmethod
@called_positionally
def register_owner_of_unloaded_parts(target: Any, context: sqlalchemy.orm.QueryContext) -> None
```

**Explanation:** When a DAO that has parts is loaded, remember it, so its parts are loaded
together with those of the other DAOs loaded meanwhile.

**Parameters:**
- `target`: `Any` — The loaded object.
- `context`: `sqlalchemy.orm.QueryContext` — The query that loaded it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `owners.setdefault(part_class, weakref.WeakSet()).add`, `owners.setdefault`, `weakref.WeakSet`, `context.session.info.setdefault`, `get_dao_schema`, `type`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:457 (<module>)`
