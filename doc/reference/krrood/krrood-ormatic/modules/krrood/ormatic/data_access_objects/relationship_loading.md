[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.relationship_loading`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py) (150 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 3 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Optimizes SQLAlchemy relationship loading during `from_dao` object-graph reconstruction through `SessionInformationKey`, `read_single_relationship`, and the `selectin_loading` context manager. Intercepts unloaded many-to-one attributes via `session.get` on their local foreign key (hitting the identity map instead of issuing N+1 lazy loads) and, when `selectin_loading` is active, attaches `selectinload('*')` to top-level selects and bulk-loads entire root mapper tables once per session in `O(tables)` queries.

> **Module docstring:** Loading the objects a DAO's relationships refer to, from the identity map where it holds
them and with one statement per table inside `selectin_loading`.

## Contents

- **Top-Level Functions:** [`_bulk_load_target_table_if_enabled`](#_bulk_load_target_table_if_enabled), [`read_single_relationship`](#read_single_relationship), [`selectin_loading`](#selectin_loading)
- **Classes:** [`SessionInformationKey`](#class-sessioninformationkey) (0 methods)

## Top-Level Functions

### `_bulk_load_target_table_if_enabled`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:L45-L67`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py#L45-L67) (23 LOC)

```python
def _bulk_load_target_table_if_enabled(session: sqlalchemy.orm.Session, target_dao_class: type) -> None
```

**Explanation:** Inside `selectin_loading`, load all rows of the target's root mapper into the
identity map, once per session and root mapper.

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The session to load into.
- `target_dao_class`: `type` — The DAO class about to be fetched.

**Returns:** `None`

**Implementation Details:**
- Key calls: `session.scalars(sqlalchemy.select(root_mapper.class_).execution_options(**{SessionInformationKey.PLAIN_LOAD: True})).all`, `session.scalars`, `sqlalchemy.select(root_mapper.class_).execution_options`, `sqlalchemy.select`, `session.info.setdefault`, `sqlalchemy.inspection.inspect`, `session.info.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:89 (read_single_relationship)`

### `read_single_relationship`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:L70-L100`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py#L70-L100) (31 LOC)

```python
def read_single_relationship(instance: Any, relationship: SingleRelationship) -> DataAccessObject | None
```

**Explanation:** Fast-path reader for single-valued DAO relationships that avoids SQLAlchemy lazy-load SELECTs when the target is already in the session identity map. Returns `getattr(instance, key)` if already loaded in `instance.__dict__`, detached, or lacking a local foreign key; otherwise reads the local FK value, triggers `_bulk_load_target_table_if_enabled` inside `selectin_loading`, fetches the target via `session.get(..., execution_options={PLAIN_LOAD: True})`, and caches it on `instance` with `set_committed_value`.

**Contract (Docstring):** Read the value of a single-valued relationship on a DAO or association object, an
unloaded many-to-one relationship from the identity map by its local foreign key.

**Parameters:**
- `instance`: `Any` — The object to read the relationship from.
- `relationship`: `SingleRelationship` — The relationship to read.

**Returns:** `DataAccessObject | None` — The related DAO instance or None.

**Implementation Details:**
- Key calls: `sqlalchemy.orm.attributes.set_committed_value`, `session.get`, `_bulk_load_target_table_if_enabled`, `getattr`, `sqlalchemy.orm.object_session`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:322 (AssociationRowReader._key)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:336 (AssociationRowReader._value)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:252 (FromDataAccessObjectConversion._populate_from_columns_and_relationships)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:323 (FromDataAccessObjectConversion._discover_related_objects)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:385 (FromDataAccessObjectConversion._objects_of_association_row)`

### `selectin_loading`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:L107-L150`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py#L107-L150) (44 LOC)

```python
@contextmanager
def selectin_loading(session: sqlalchemy.orm.Session) -> Iterator[None]
```

**Explanation:** Context manager (used cross-package and in ORMatic result loading) that accelerates whole-graph reads by ~3x, reducing `from_dao()` database traffic from `O(rows)` to `O(tables)` queries. Registers a temporary `do_orm_execute` listener that appends `selectinload('*')` to non-plain top-level SELECT statements, sets `SessionInformationKey.BULK_LOADING_FLAG` so identity-map misses bulk-load the target root table once per session, and tears down both the listener and strong reference cache on exit.

**Contract (Docstring):** Context manager that optimizes bulk reads of whole object graphs.

Top-level ORM queries executed within its scope use selectin loading for
their relationships. Additionally, identity-map misses during
`DataAccessObject.from_dao` bulk-load the entire table of the missed
class instead of fetching one row at a time, so reconstructing a graph that
spans (most of) the database takes O(tables) instead of O(rows) queries.

Use this context manager when you want call `from_dao()` on the result, as it is ~3 times faster.

Usage::

    with selectin_loading(session):
        dao = session.scalars(select(SomeDAO)).one()
        domain_obj = dao.from_dao()

**Parameters:**
- `session`: `sqlalchemy.orm.Session` — The SQLAlchemy session whose queries should use selectin loading.

**Returns:** `Iterator[None]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `session.info.pop`, `event.remove`, `event.listen`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:242 (reliability_experiment)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:246 (ResultLoading.create_evaluation_context)`
- Test references: `test/krrood_test/test_ormatic/test_interface.py:1263 (test_selectin_loading_preloads_relationships)`, `test/krrood_test/test_ormatic/test_interface.py:1315 (test_selectin_loading_reduces_queries_during_from_dao)`

#### `selectin_loading.<locals>._add_selectin`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:L128-L141`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py#L128-L141) (14 LOC)

```python
def _add_selectin(orm_execute_state: sqlalchemy.orm.ORMExecuteState) -> None
```

**Explanation:** Load the relationships of a top level query's results with selectin loading.

**Parameters:**
- `orm_execute_state`: `sqlalchemy.orm.ORMExecuteState` — The statement about to be executed.

**Returns:** `None`

**Implementation Details:**
- Key calls: `orm_execute_state.invoke_statement`, `orm_execute_state.statement.options`, `selectinload`, `orm_execute_state.execution_options.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `selectin_loading` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

## Classes

### Class `SessionInformationKey`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py:L26-L39`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py#L26-L39) | **Bases:** `StrEnum` | **Class references:** 12 prod, 0 test

Keys of the entries the conversion between DAOs and domain objects writes into
`sqlalchemy.orm.Session.info`.

*No methods defined directly on this class (pure data/enum/marker class).*
