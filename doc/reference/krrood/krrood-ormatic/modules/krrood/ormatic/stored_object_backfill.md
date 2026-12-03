[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.stored_object_backfill`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py) (240 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 0 top-level functions, 8 total functions/methods (6 active, 1 test-only, 1 unreferenced)

## Overview

Implements `StoredObjectHierarchy` and `StoredObjectBackfill` to migrate legacy databases written before the shared `StoredObjectDAO` table existed. Inspects SQLAlchemy `MetaData` to identify every joined-table hierarchy rooted at `StoredObjectDAO` along with all foreign-key columns referring to it, allocates globally non-overlapping `database_id`s above `largest_id`, updates primary and referring columns in batch, and inserts the corresponding `(database_id, polymorphic_type)` rows into `StoredObjectDAO` via `INSERT ... SELECT UNION ALL`.

> **Module docstring:** Bring a database written before the table of every stored object to it: every row gets
an id no other row holds and its row in
`krrood.ormatic.stored_object.StoredObjectDAO`.

## Contents

- **Classes:** [`StoredObjectHierarchy`](#class-storedobjecthierarchy) (3 methods), [`StoredObjectBackfill`](#class-storedobjectbackfill) (5 methods)

## Classes

### Class `StoredObjectHierarchy`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L33-L110`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L33-L110) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

The tables of one class hierarchy whose root's ids refer to the table of every
stored object, and the columns elsewhere that refer to its rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `Table` | *(required)* | The table of the hierarchy's root class, holding a row for every object in it. |
| `extending_tables` | `tuple[Table, ...]` | *(required)* | The tables whose `database_id` refers, directly or through another of them, to the root's. |
| `referring_columns` | `tuple[Column, ...]` | *(required)* | The columns of any table, other than a `database_id`, that refer to a row of the hierarchy. |

#### `StoredObjectHierarchy.ids_without_stored_object_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L56-L75`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L56-L75) (20 LOC)

```python
def ids_without_stored_object_row(self, *, connection: Connection) -> list[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `connection`: `Connection` — A connection to the database.

**Returns:** `list[int]` — The ids of the root's rows that have no row of their own in the table of every stored object, in ascending order.

**Implementation Details:**
- Key calls: `list`, `connection.scalars`, `select(self.root.c.database_id).where(~has_own_row).order_by`, `select(self.root.c.database_id).where`, `select`, `exists().where`, `exists`, `and_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:206 (StoredObjectBackfill.backfill)`

#### `StoredObjectHierarchy.renumber`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L77-L101`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L77-L101) (25 LOC)

```python
def renumber(self, *, connection: Connection, new_ids: dict[int, int]) -> None
```

**Explanation:** Executes batch SQLAlchemy `UPDATE` statements using `bindparam('old_id')`/`bindparam('new_id')` to renumber `database_id` across `self.root`, every extending subclass table in `self.extending_tables`, and every external foreign-key column in `self.referring_columns`. Requires foreign-key enforcement to be disabled on `connection` while running and short-circuits on empty `new_ids`.

**Contract (Docstring):** Give the rows of the hierarchy their new ids, and every column referring to them
the same.

**Parameters:**
- `connection`: `Connection` — A connection to the database, its foreign keys not enforced.
- `new_ids`: `dict[int, int]` — The new id of each old one; none of them is an id in use.

**Returns:** `None`

**Implementation Details:**
- Key calls: `connection.execute`, `update(column.table).where(column == bindparam('old_id')).values`, `update(column.table).where`, `update`, `bindparam`, `update(table).where(table.c.database_id == bindparam('old_id')).values`, `update(table).where`, `new_ids.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:213 (StoredObjectBackfill.backfill)`

#### `StoredObjectHierarchy.stored_object_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L103-L110`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L103-L110) (8 LOC)

```python
def stored_object_rows(self, *, new_ids: dict[int, int]) -> select
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `new_ids`: `dict[int, int]` — The ids the hierarchy's rows were given.

**Returns:** `select` — The rows of the table of every stored object for them.

**Implementation Details:**
- Key calls: `select(self.root.c.database_id, self.root.c.polymorphic_type).where`, `select`, `self.root.c.database_id.in_`, `list`, `new_ids.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:215 (StoredObjectBackfill.backfill)`

### Class `StoredObjectBackfill`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L117-L240`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L117-L240) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 4 test

Give every row of a database whose tables numbered their rows each on its own an id
that no other row holds, and its row in the table of every stored object.

> **Warning:**
    The database's tables must already have the columns of `metadata`, and its
    foreign keys must not be enforced while `backfill` runs, as SQLite does not
    by default. Changing the constraints themselves is left to a migration tool.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `metadata` | `MetaData` | *(required)* | The tables of the generated interface the database is read with. |
| `hierarchies` | `tuple[StoredObjectHierarchy, ...]` | `field(init=False)` | Every class hierarchy whose root refers to the table of every stored object, in the order of their roots' names. |

#### `StoredObjectBackfill.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L139-L151`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L139-L151) (13 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Find the hierarchies of `metadata`.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.hierarchies`
- Key calls: `tuple`, `self.hierarchy`, `sorted`, `self.metadata.tables.values`, `self.referred_table`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `StoredObjectBackfill.referred_table`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L153-L164`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L153-L164) (12 LOC)

```python
def referred_table(self, *, table: Table) -> Table | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `table`: `Table` — A table of `metadata`.

**Returns:** `Table | None` — The table its `database_id` refers to, or `None` where it refers to none.

**Implementation Details:**
- Key calls: `next`, `iter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:147 (StoredObjectBackfill.__post_init__)`, `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:176 (StoredObjectBackfill.hierarchy)`

#### `StoredObjectBackfill.hierarchy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L166-L192`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L166-L192) (27 LOC)

```python
def hierarchy(self, *, root: Table) -> StoredObjectHierarchy
```

**Explanation:** Constructs a `StoredObjectHierarchy` for a root table by breadth-first expanding all tables in `self.metadata` whose `database_id` foreign key points into the hierarchy (`extending_tables`) and collecting every non-`database_id` column across the schema with a foreign key targeting any member table (`referring_columns`).

**Parameters:**
- `root`: `Table` — The table of a hierarchy's root class.

**Returns:** `StoredObjectHierarchy` — The hierarchy, with its extending tables and the columns referring to it.

**Implementation Details:**
- Key calls: `StoredObjectHierarchy`, `tuple`, `self.metadata.tables.values`, `any`, `members.extend`, `self.referred_table`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:151 (StoredObjectBackfill.__post_init__)`

#### `StoredObjectBackfill.backfill`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L194-L225`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L194-L225) (32 LOC)

```python
def backfill(self, *, connection: Connection) -> None
```

**Explanation:** Migrates a pre-`StoredObjectDAO` database in place on `connection`. Creates the `StoredObjectDAO` table if missing, determines the next free global ID above `largest_id`, allocates fresh sequential IDs for every unindexed root row across all `self.hierarchies`, renumbers each hierarchy and its referring columns via `hierarchy.renumber`, and bulk-inserts all missing `(database_id, polymorphic_type)` rows into `StoredObjectDAO` via `insert(...).from_select(..., union_all(*rows))`.

**Contract (Docstring):** Renumber the rows that have no row in the table of every stored object after
every id in use, and add their rows to it, creating it where it is missing.

**Parameters:**
- `connection`: `Connection` — A connection to the database, its foreign keys not enforced.

**Returns:** `None`

**Implementation Details:**
- Key calls: `connection.execute`, `insert(StoredObjectDAO.__table__).from_select`, `insert`, `union_all`, `hierarchy.stored_object_rows`, `zip`, `hierarchy.renumber`, `dict`, `hierarchy.ids_without_stored_object_row`, `itertools.count` (+2 more)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/krrood_test/test_ormatic/test_stored_object_backfill.py:104 (test_every_row_gets_an_id_of_its_own_and_its_stored_object_row)`, `test/krrood_test/test_ormatic/test_stored_object_backfill.py:124 (test_each_holder_still_refers_to_its_own_storage)`, `test/krrood_test/test_ormatic/test_stored_object_backfill.py:146 (test_backfilling_again_changes_nothing)`, `test/krrood_test/test_ormatic/test_stored_object_backfill.py:150 (test_backfilling_again_changes_nothing)`

#### `StoredObjectBackfill.largest_id`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:L227-L240`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py#L227-L240) (14 LOC)

```python
def largest_id(self, *, connection: Connection) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `connection`: `Connection` — A connection to the database.

**Returns:** `int` — The largest id any root or the table of every stored object holds, or 0 in an empty database.

**Implementation Details:**
- Key calls: `max`, `connection.scalar`, `select`, `func.coalesce`, `func.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:202 (StoredObjectBackfill.backfill)`
