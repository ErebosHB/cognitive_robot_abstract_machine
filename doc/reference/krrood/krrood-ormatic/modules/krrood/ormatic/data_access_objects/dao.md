[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.dao`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py) (147 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Declares `DataAccessObject[T]` (combining `ToDataAccessObjectConversion`, `FromDataAccessObjectConversion`, `StoredObjectRowHolder`, and `HasGeneric[T]`) and `PartDataAccessObject[T]` (representing secondary-base table rows outside a class's primary SQLAlchemy joined-table chain). Provides cycle-safe thread-local `__repr__`, cache invalidation on subclass registration, alternative-mapping MRO detection, and part polymorphic column resolution.

> **Module docstring:** The data access object that maps a class to its database rows and back.

## Contents

- **Classes:** [`DataAccessObject`](#class-dataaccessobject) (4 methods), [`PartDataAccessObject`](#class-partdataaccessobject) (2 methods)

## Classes

### Class `DataAccessObject`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L39-L118`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L39-L118) | **Bases:** `ToDataAccessObjectConversion`, `FromDataAccessObjectConversion`, `StoredObjectRowHolder`, `HasGeneric[T]` | **Class references:** 50 prod, 4 test

Base class for Data Access Objects (DAOs), which convert domain object graphs, with
inheritance, circular references and `AlternativeMapping` objects, to their
database rows and back; see `ToDataAccessObjectConversion` and
`FromDataAccessObjectConversion`.

#### `DataAccessObject.__init_subclass__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L52-L58`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L52-L58) (7 LOC)

```python
def __init_subclass__(cls, **kwargs: Any) -> None
```

**Explanation:** Forget the failed lookups of DAO classes, which the new class may answer.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `clear_dao_lookup_caches`, `super().__init_subclass__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:79 (StoredObjectRow.__init_subclass__)`

#### `DataAccessObject._find_alternative_mapping_base`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L61-L75`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L61-L75) (15 LOC)

```python
@classmethod
def _find_alternative_mapping_base(cls) -> type[DataAccessObject] | None
```

**Explanation:** Find the first base class using an alternative mapping.

**Returns:** `type[DataAccessObject] | None` — The base class or None.

**Implementation Details:**
- Key calls: `issubclass`, `base_clazz.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:138 (get_dao_schema)`

#### `DataAccessObject._uses_alternative_mapping`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L79-L87`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L79-L87) (9 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def _uses_alternative_mapping(cls) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether the original class of this DAO class is an `AlternativeMapping`.

**Implementation Details:**
- Key calls: `issubclass`, `cls.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:139 (get_dao_schema)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:155 (_part_classes)`

#### `DataAccessObject.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L89-L118`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L89-L118) (30 LOC)

```python
def __repr__(self) -> str
```

**Explanation:** Formats a cycle-safe string representation listing every non-key data column (`is_data_column`) and non-`None` relationship from the SQLAlchemy mapper. Uses a thread-local `seen` set of object IDs (`_repr_thread_local.seen`) to print `ClassName(...)` upon encountering cyclic back-references and cleans up in a `finally` block.

**Contract (Docstring):** Return a string representation including columns and relationships.

**Returns:** `str` — The string representation.

**Implementation Details:**
- Key calls: `sqlalchemy.inspection.inspect`, `type`, `is_data_column`, `getattr`, `representations.append`, `repr`, `', '.join`, `_repr_thread_local.seen.remove`, `id`, `_repr_thread_local.seen.add` (+2 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `PartDataAccessObject`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L121-L147`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L121-L147) | **Bases:** `DataAccessObject[T]` | **Class references:** 21 prod, 0 test

The row of an object in the table of a base class outside the object's primary
chain, mapped to that base class's table and held by the object's own DAO.

It is never the DAO an object is converted to or loaded as.

#### `PartDataAccessObject.is_part`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L130-L134`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L130-L134) (5 LOC)

```python
@classproperty
def is_part(cls) -> bool
```

**Explanation:** Class-level property returning `True`.

**Returns:** `bool` — True, as overriding `StoredObjectRowHolder.is_part`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.stored_object_row.StoredObjectRowHolder.is_part`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:118 (StoredObjectRow.dao_class_of_table)`

#### `PartDataAccessObject.type_column_key`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:L138-L147`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py#L138-L147) (10 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def type_column_key(cls) -> str | None
```

**Explanation:** Implementation defined in source.

**Returns:** `str | None` — The attribute of the type column of the base class's hierarchy, if the base class's table is the root of that hierarchy and so holds it.

**Implementation Details:**
- Key calls: `sqlalchemy.inspection.inspect`, `get_data_access_object_class`, `cls.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:170 (ToDataAccessObjectConversion._fill_parts)`
