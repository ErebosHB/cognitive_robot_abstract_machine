[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.wrapped_table`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py) (1385 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 7 classes, 1 top-level functions, 64 total functions/methods (57 active, 0 test-only, 7 unreferenced)

## Overview

Models all code-generation table descriptors rendered into SQLAlchemy DAO classes: `TableLike`, `WrappedTable` (locally generated DAO tables), `ExternalTable` (lookup-only stand-ins for upstream dependency DAOs, including part-class relationship synthesis), `AssociationObject` (hashed-name multi-level association tables for nested sequences and mappings), `AssociationReference`, `ColumnConstructor`, and `WrappedTableNotFound`. Resolves joined-table parent chains, secondary-base part tables, polymorphic mapper arguments, and field-to-column/relationship emission.

> **Module docstring:** The tables ORMatic generates or reuses, and the columns and relationships they hold.

## Contents

- **Top-Level Functions:** [`_information_key`](#_information_key)
- **Classes:** [`WrappedTableNotFound`](#class-wrappedtablenotfound) (1 methods), [`ColumnConstructor`](#class-columnconstructor) (1 methods), [`AssociationReference`](#class-associationreference) (2 methods), [`AssociationObject`](#class-associationobject) (6 methods), [`TableLike`](#class-tablelike) (7 methods), [`ExternalTable`](#class-externaltable) (10 methods), [`WrappedTable`](#class-wrappedtable) (36 methods)

## Top-Level Functions

### `_information_key`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L313-L318`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L313-L318) (6 LOC)

```python
def _information_key(key: RelationshipInformationKey) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `key`: `RelationshipInformationKey` — A key of the information a generated relationship carries.

**Returns:** `str` — The key as generated code spells it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:156 (AssociationReference.relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:488 (ExternalTable.part_relationships)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1105 (WrappedTable.create_one_to_one_relationship)`

## Classes

### Class `WrappedTableNotFound`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L47-L55`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L47-L55) | **Bases:** `KeyError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_` | `type` | *(required)* |  |
| `wrapped_field` | `WrappedField` | *(required)* |  |

#### `WrappedTableNotFound.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L51-L55`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L51-L55) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Dataclass post-init hook formatting the `KeyError` message naming both the unmapped `self.type_` and the `self.wrapped_field` that referenced it before passing it to `super().__init__`.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `ColumnConstructor`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L59-L85`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L59-L85) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 32 prod, 0 test

Represents a column constructor that can be used to create a column in SQLAlchemy.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the column. |
| `type` | `str` | *(required)* | The type of the column.  Needs to be like "Mapped[<type>]". |
| `constructor` | `str \| None` | `None` | The constructor call for sqlalchemy of the column. |

#### `ColumnConstructor.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L81-L85`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L81-L85) (5 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Renders a single Python class-body attribute declaration string for Jinja2 emission: `'name: type = constructor'` when `self.constructor` is present, or `'name: type'` for type-annotated declarations without an initializer.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `AssociationReference`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L89-L159`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L89-L159) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A foreign key of an association table to the table of a mapped class, and the
relationship that reads the object it refers to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship_name` | `str` | *(required)* | The name of the relationship. |
| `foreign_key_name` | `str` | *(required)* | The name of the foreign key column. |
| `table` | `TableLike` | *(required)* | The table of the class the foreign key refers to. |
| `is_open` | `bool` | *(required)* | Whether objects of other classes may be referred to, which the table of every stored object then holds. |
| `nullable` | `bool` | *(required)* | Whether a row may refer to no object, as a row marking an empty collection does. |

#### `AssociationReference.foreign_key_column`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L122-L135`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L122-L135) (14 LOC)

```python
@property
def foreign_key_column(self) -> ColumnConstructor
```

**Explanation:** Read-only property returning `ColumnConstructor(name=self.foreign_key_name, type=column_type, constructor=f"mapped_column(ForeignKey('{self.table.full_primary_key_name}'), nullable={self.nullable})")`.

**Returns:** `ColumnConstructor` — The foreign key column.

**Implementation Details:**
- Key calls: `ColumnConstructor`, `module_and_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:294 (AssociationObject.columns)`

#### `AssociationReference.relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L137-L159`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L137-L159) (23 LOC)

```python
def relationship(self, *, association_name: str) -> ColumnConstructor
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `association_name`: `str` — The name of the association class.

**Returns:** `ColumnConstructor` — The relationship reading the object the foreign key refers to.

**Implementation Details:**
- Key calls: `ColumnConstructor`, `_information_key`, `module_and_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:308 (AssociationObject.relationships)`

### Class `AssociationObject`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L163-L310`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L163-L310) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

An association table with a row per value of a collection, rendered with jinja.

A row holds its value's position and key in each level, and the value; a row without
a value marks an empty container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the association class. |
| `left_foreign_key` | `str` | *(required)* | The name of the foreign key column to the row of the object holding the collection. |
| `left_primary_key` | `str` | *(required)* | The full primary key reference of the table of the object holding the collection (e.g., 'TableName.primary_key'). |
| `primary_key_name` | `str` | *(required)* | The name of the primary key column. |
| `shape` | `CollectionShape` | *(required)* | The shape of the collection. |
| `key_references` | `dict[int, AssociationReference]` | *(required)* | The reference to the key's object of every level whose keys are mapped objects, by the depth of the level. |
| `key_columns` | `dict[int, ColumnConstructor]` | *(required)* | The column holding the key of every keyed level whose keys are not mapped objects, by the depth of the level. |
| `target_reference` | `AssociationReference \| None` | *(required)* | The reference to the value's object, if the values are mapped objects. |
| `value_column` | `ColumnConstructor \| None` | *(required)* | The column holding the value, if the values are not mapped objects. |

#### `AssociationObject.table_name`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L220-L228`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L220-L228) (9 LOC)

```python
@property
def table_name(self)
```

**Explanation:** This needs to happen this way as it is very likely that association table names will get too long for common SQL
dialects.

**Returns:** The table name encoded as a hash that is stable across different python processes.

**Implementation Details:**
- Key calls: `str`, `int`, `hashlib.sha256(str(self.name).encode('utf-8')).hexdigest`, `hashlib.sha256`, `str(self.name).encode`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AssociationObject.primary_key`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L231-L239`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L231-L239) (9 LOC)

```python
@property
def primary_key(self) -> ColumnConstructor
```

**Explanation:** Property returning the `ColumnConstructor` for the association table's surrogate integer primary key (`mapped_column(Integer, primary_key=True)` under `self.primary_key_name`).

**Returns:** `ColumnConstructor` — The primary key column constructor for this association table.

**Implementation Details:**
- Key calls: `ColumnConstructor`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:368 (StoredObjectRowHolder._shares_id_with_stored_object)`, `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:152 (is_data_column)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:397 (ExternalTable.primary_key_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1069 (row_to_dict)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:189 (ModelReloadSynchronizer.apply_reload)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1255 (test_load_model_serialization_round_trip)`

#### `AssociationObject.index_column_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L242-L247`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L242-L247) (6 LOC)

```python
@property
def index_column_names(self) -> list[str]
```

**Explanation:** Read-only property returning `[level.column_names.index for level in self.shape.levels]`.

**Returns:** `list[str]` — The names of the columns holding the positions of a row's value, the outermost level first, which is the order the rows are read back in.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1217 (WrappedTable.create_many_to_many_relationship)`

#### `AssociationObject.collection_class_constructor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L249-L261`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L249-L261) (13 LOC)

```python
def collection_class_constructor(self, *, ormatic: ORMatic) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `ormatic`: `ORMatic` — The ORMatic instance whose generated module imports what the constructor needs.

**Returns:** `str` — The collection class of the relationship holding the rows: for a collection of one unkeyed level, a list that sets each appended row's position, so rows built without one get their place in the list.

**Implementation Details:**
- Key calls: `module_and_class_name`, `ormatic.imported_modules.add`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1212 (WrappedTable.create_many_to_many_relationship)`

#### `AssociationObject.columns`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L264-L297`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L264-L297) (34 LOC)

```python
@property
def columns(self) -> list[ColumnConstructor]
```

**Explanation:** Property assembling the full ordered list of `ColumnConstructor` definitions for an association table: the `left_foreign_key` pointing to the owning DAO, per-depth `index_d` columns (nullable for depth > 1 to support empty inner containers) plus `key_d` scalar columns or key foreign-key columns for mapping levels, and finally either `target_reference.foreign_key_column` or `value_column`. Rendered by the Jinja2 template (appearing statically unreferenced in Python code).

**Returns:** `list[ColumnConstructor]` — The foreign key to the holding object, the level columns and the value columns, the value's foreign key included.

**Implementation Details:**
- Key calls: `result.append`, `ColumnConstructor`, `module_and_class_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AssociationObject.relationships`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L300-L310`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L300-L310) (11 LOC)

```python
@property
def relationships(self) -> list[ColumnConstructor]
```

**Explanation:** Read-only property returning `[reference.relationship(association_name=self.name) for reference in references]`.

**Returns:** `list[ColumnConstructor]` — The relationships reading the objects of the keys and the value.

**Implementation Details:**
- Key calls: `reference.relationship`, `references.append`, `self.key_references.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (15 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 15, tests: 5)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:111 (DataAccessObject.__repr__)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:250 (CollectionRelationship.from_association_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:282 (CollectionRelationship._association_levels)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:99 (get_dao_schema)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:134 (get_dao_schema)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:235 (DAOAttributeResolutionError.mapped_relationship_names)` (+9 more)
- Test references: `test/krrood_test/test_ormatic/test_bare_generic_field.py:29 (test_bare_generic_field_dao_generation)`, `test/krrood_test/test_ormatic/test_interface_typed_fields.py:30 (test_interface_typed_fields_relate_to_the_base_mapping)`, `test/krrood_test/test_ormatic/test_interface_typed_fields.py:35 (test_interface_typed_fields_relate_to_the_base_mapping)`, `test/krrood_test/test_ormatic/test_ordered_collections.py:78 (test_every_association_relationship_reads_rows_in_order_of_their_positions)`, `test/krrood_test/test_ormatic/test_typevar_field.py:24 (test_typevar_field_dao_generation)`

### Class `TableLike`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L321-L361`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L321-L361) | **Bases:** `ABC` | **Class references:** 12 prod, 0 test

Common interface of `WrappedTable` and `ExternalTable`: something that
names a SQLAlchemy table, whether generated in this run or already mapped by a
dependency.

#### `TableLike.tablename`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L330-L330`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L330-L330) (1 LOC)

```python
@property
@abstractmethod
def tablename(self) -> str
```

**Explanation:** Abstract property returning the unqualified SQLAlchemy table/DAO class name (e.g., `'PointDAO'`) for either a locally generated `WrappedTable` or an upstream `ExternalTable`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 2, tests: 0)
- Overridden by: `krrood.ormatic.wrapped_table.ExternalTable.tablename`, `krrood.ormatic.wrapped_table.WrappedTable.tablename`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:146 (AssociationReference.relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:145 (AssociationReference.relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:342 (TableLike.full_primary_key_name)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1111 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1109 (WrappedTable.create_one_to_one_relationship)`

#### `TableLike.qualified_reference`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L334-L334`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L334-L334) (1 LOC)

```python
@property
@abstractmethod
def qualified_reference(self) -> str
```

**Explanation:** Abstract property returning the Python symbol reference used in generated code to refer to this table's DAO class (unqualified name for local tables, `module.ClassName` for external tables).

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ormatic.wrapped_table.ExternalTable.qualified_reference`, `krrood.ormatic.wrapped_table.WrappedTable.qualified_reference`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1382 (WrappedTable.base_class_name)`

#### `TableLike.primary_key_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L338-L338`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L338-L338) (1 LOC)

```python
@property
@abstractmethod
def primary_key_name(self) -> str
```

**Explanation:** Abstract property returning the primary key column name (typically `'database_id'`) of this table.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.wrapped_table.ExternalTable.primary_key_name`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:342 (TableLike.full_primary_key_name)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:580 (WrappedTable.primary_key)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:610 (WrappedTable.create_mapper_args)`

#### `TableLike.full_primary_key_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L341-L342`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L341-L342) (2 LOC)

```python
@property
def full_primary_key_name(self) -> str
```

**Explanation:** Property returning `'tablename.primary_key_name'`, used in SQLAlchemy `ForeignKey('TableDAO.database_id')` string references.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:134 (AssociationReference.foreign_key_column)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:622 (WrappedTable.qualified_full_primary_key_name)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1079 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1201 (WrappedTable.create_many_to_many_relationship)`

#### `TableLike.qualified_full_primary_key_name`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L346-L346`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L346-L346) (1 LOC)

```python
@property
@abstractmethod
def qualified_full_primary_key_name(self) -> str
```

**Explanation:** Abstract property returning the Python expression referencing the primary-key attribute on the DAO class (e.g., `'module.ParentDAO.database_id'` or `'ParentDAO.database_id'`) for `inherit_condition` and `ForeignKey(...)`.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.wrapped_table.ExternalTable.qualified_full_primary_key_name`, `krrood.ormatic.wrapped_table.WrappedTable.qualified_full_primary_key_name`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:610 (WrappedTable.create_mapper_args)`

#### `TableLike.domain_class`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L350-L353`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L350-L353) (4 LOC)

```python
@property
@abstractmethod
def domain_class(self) -> type
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `type` — The class whose objects this table holds rows of.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 2, tests: 0)
- Overridden by: `krrood.ormatic.wrapped_table.ExternalTable.domain_class`, `krrood.ormatic.wrapped_table.WrappedTable.domain_class`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:157 (AssociationReference.relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:877 (WrappedTable.secondary_base_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1106 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1098 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1095 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1250 (WrappedTable.association_reference)` (+1 more)

#### `TableLike.own_attribute_names`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L357-L361`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L357-L361) (5 LOC)

```python
@property
@abstractmethod
def own_attribute_names(self) -> set[str]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `set[str]` — The names of the columns and relationships this table maps, including those it inherits where they cannot be told apart.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.wrapped_table.ExternalTable.own_attribute_names`, `krrood.ormatic.wrapped_table.WrappedTable.own_attribute_names`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:926 (WrappedTable.fields)`

### Class `ExternalTable`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L365-L498`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L365-L498) | **Bases:** `TableLike` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

A lookup-only stand-in for a class already mapped by an ormatic-interface
dependency.

It is never rendered by the generator — its columns already exist in the
dependency's generated file. It exists purely so that local tables which use it as a
foreign key target, relationship target, or parent class can resolve it, the same
way they would resolve a locally generated `WrappedTable`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrapped_clazz` | `WrappedClass` | *(required)* | The wrapped (domain) class that this stands in for. |
| `dao_class` | `type` | *(required)* | The `DataAccessObject` subclass that already maps `wrapped_clazz` in the dependency's generated interface. |

#### `ExternalTable.tablename`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L388-L389`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L388-L389) (2 LOC)

```python
@property
def tablename(self) -> str
```

**Explanation:** Returns `self.dao_class.__name__`, matching the SQLAlchemy `__tablename__` defined in the upstream dependency interface.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.tablename`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1163 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1186 (WrappedTable.create_many_to_many_relationship)`

#### `ExternalTable.qualified_reference`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L392-L393`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L392-L393) (2 LOC)

```python
@property
def qualified_reference(self) -> str
```

**Explanation:** Returns the fully qualified `'module.ClassName'` string of `self.dao_class` via `module_and_class_name` so generated code references the imported upstream DAO directly.

**Returns:** `str`

**Implementation Details:**
- Key calls: `module_and_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.qualified_reference`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:401 (ExternalTable.qualified_full_primary_key_name)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:442 (ExternalTable.part_relationships)`

#### `ExternalTable.primary_key_name`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L396-L397`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L396-L397) (2 LOC)

```python
@cached_property
def primary_key_name(self) -> str
```

**Explanation:** Cached property inspecting `self.dao_class` with `sqlalchemy.inspect` and returning the column name of its first primary-key column.

**Returns:** `str`

**Implementation Details:**
- Key calls: `sqlalchemy.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.primary_key_name`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:401 (ExternalTable.qualified_full_primary_key_name)`

#### `ExternalTable.qualified_full_primary_key_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L400-L401`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L400-L401) (2 LOC)

```python
@property
def qualified_full_primary_key_name(self) -> str
```

**Explanation:** Returns `f'{self.qualified_reference}.{self.primary_key_name}'` so child tables in downstream interfaces can write `ForeignKey(upstream.ParentDAO.database_id)` and join conditions against the imported DAO.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.qualified_full_primary_key_name`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:576 (WrappedTable.primary_key)`

#### `ExternalTable.mapped_field_names`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L404-L409`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L404-L409) (6 LOC)

```python
@cached_property
def mapped_field_names(self) -> set[str]
```

**Explanation:** Cached property returning `{prop.key for prop in sqlalchemy.inspect(self.dao_class).attrs}`.

**Returns:** `set[str]` — Every ORM attribute name already mapped on `dao_class`, including ones inherited from its own (possibly external) ancestors.

**Implementation Details:**
- Key calls: `sqlalchemy.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:418 (ExternalTable.own_attribute_names)`

#### `ExternalTable.domain_class`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L412-L414`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L412-L414) (3 LOC)

```python
@property
def domain_class(self) -> type
```

**Explanation:** Read-only property returning `get_origin(clazz) or clazz`.

**Returns:** `type` — The class whose objects this table holds rows of.

**Implementation Details:**
- Key calls: `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.domain_class`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:436 (ORMatic.open_classes)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:887 (WrappedTable.secondary_base_tables)`

#### `ExternalTable.own_attribute_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L417-L418`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L417-L418) (2 LOC)

```python
@property
def own_attribute_names(self) -> set[str]
```

**Explanation:** Read-only property returning `self.mapped_field_names`.

**Returns:** `set[str]` — The names of the columns and relationships this table maps, including those it inherits where they cannot be told apart.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.own_attribute_names`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:926 (WrappedTable.fields)`

#### `ExternalTable.part_class_name`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L421-L426`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L421-L426) (6 LOC)

```python
@property
def part_class_name(self) -> str
```

**Explanation:** Read-only property returning `f'{self.dao_class.__name__}Part'`.

**Returns:** `str` — The name of a part class a dependent interface generates for this table.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ExternalTable.domain_class_reference`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L429-L433`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L429-L433) (5 LOC)

```python
@property
def domain_class_reference(self) -> str
```

**Explanation:** Read-only property returning `module_and_class_name(self.dao_class.original_class())`.

**Returns:** `str` — The qualified name of the class the table's DAO maps.

**Implementation Details:**
- Key calls: `module_and_class_name`, `self.dao_class.original_class`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ExternalTable.part_relationships`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L436-L498`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L436-L498) (63 LOC)

```python
@property
def part_relationships(self) -> list[ColumnConstructor]
```

**Explanation:** Reconstructs `ColumnConstructor` declarations for every relationship owned directly by `self.dao_class` (`relationship.parent is mapper`) when a downstream interface must emit a `PartDataAccessObject` for an upstream class inherited as a secondary base. Preserves collection ordering (`order_by`, `ordering_list`, `cascade='all, delete-orphan'`), single-valued `post_update=True`, `StoredObjectDAO` `primaryjoin`/`DECLARED_TYPE` metadata, and appends `overlaps='...'` to silence SQLAlchemy overlap warnings.

**Returns:** `list[ColumnConstructor]` — The relationships this table's own DAO class declares, as a part class of the table declares them.

**Implementation Details:**
- Key calls: `module_and_class_name`, `', '.join`, `isclass`, `next`, `iter`, `relationship.info.get`, `_information_key`, `result.append`, `ColumnConstructor`, `sqlalchemy.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1129 (WrappedTable.add_relationship)`

### Class `WrappedTable`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L502-L1385`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L502-L1385) | **Bases:** `TableLike` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

A class that wraps a dataclass and contains all the information needed to create a
SQLAlchemy table from it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrapped_clazz` | `WrappedClass` | *(required)* | The wrapped class that this table wraps. |
| `ormatic` | `ORMatic` | *(required)* | Reference to the ORMatic instance that created this WrappedTable. |
| `builtin_columns` | `list[ColumnConstructor]` | `field(default_factory=list, init=False)` | List of columns that can be directly mapped using builtin types. |
| `custom_columns` | `list[ColumnConstructor]` | `field(default_factory=list, init=False)` | List for custom columns that need to by fully qualified as triple of (name, type, constructor) |
| `foreign_keys` | `list[ColumnConstructor]` | `field(default_factory=list, init=False)` | List of columns that represent foreign keys as triple of (name, type, constructor) |
| `relationships` | `list[ColumnConstructor]` | `field(default_factory=list, init=False)` | List of relationships that should be added to the table. |
| `part_relationships` | `list[ColumnConstructor]` | `field(default_factory=list, init=False)` | The relationships of this table as the part class of an open class declares them. |
| `mapper_args` | `dict[str, str]` | `field(default_factory=dict, init=False)` | Keyword Arguments for the sqlalchemy mapper. |
| `primary_key_name` | `str` | `'database_id'` | The name of the primary key column. |
| `polymorphic_on_name` | `str` | `'polymorphic_type'` | The name of the column that will be used to identify polymorphic identities if any present. |
| `skip_fields` | `list[WrappedField]` | `field(default_factory=list)` | A list of fields that should be skipped when processing the dataclass. |

#### `WrappedTable.primary_key`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L568-L583`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L568-L583) (16 LOC)

```python
@property
def primary_key(self) -> ColumnConstructor
```

**Explanation:** Property generating the `ColumnConstructor` for `database_id` as a deferrable `ForeignKey` (`deferrable=True, initially='DEFERRED'`) pointing to `self.parent_table` (for joined-table subclasses) or `self.ormatic.stored_object_table` (`StoredObjectDAO`, for root tables). Deferring constraint checks allows parts and secondary rows to flush in any order before commit.

**Returns:** `ColumnConstructor` — The primary key, which refers to the row of the parent table, or to the object's row in the table of every stored object for a root table. The reference is checked at commit, since a flush may insert a part first.

**Implementation Details:**
- Key calls: `ColumnConstructor`, `module_and_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py:368 (StoredObjectRowHolder._shares_id_with_stored_object)`, `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:152 (is_data_column)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:397 (ExternalTable.primary_key_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1069 (row_to_dict)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/ros/world_synchronizer.py:189 (ModelReloadSynchronizer.apply_reload)`
- Test references: `test/semantic_digital_twin_test/test_ros/test_world_synchronizer.py:1255 (test_load_model_serialization_round_trip)`

#### `WrappedTable.create_mapper_args`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L585-L614`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L585-L614) (30 LOC)

```python
def create_mapper_args(self) -> None
```

**Explanation:** Populates `self.mapper_args` for SQLAlchemy joined-table polymorphic inheritance. For root tables (`parent_table is None`), unconditionally appends the `polymorphic_type` `String(255)` column and sets `polymorphic_on` and `polymorphic_identity` so downstream packages can always subclass them; for child tables, sets `polymorphic_identity`, explicit `inherit_condition`, and `polymorphic_load='selectin'` to batch subclass loads.

**Contract (Docstring):** Declare the table's polymorphic identity and how it joins its parent table; a
root table also gets the type column of its hierarchy.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.mapper_args.update`, `self.custom_columns.append`, `ColumnConstructor`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:984 (WrappedTable.parse_fields)`

#### `WrappedTable.qualified_reference`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L617-L618`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L617-L618) (2 LOC)

```python
@property
def qualified_reference(self) -> str
```

**Explanation:** Overrides `TableLike.qualified_reference` to return the local unqualified `self.tablename`, since local tables are defined in the same generated module.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.wrapped_table.TableLike.qualified_reference) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.qualified_reference`

#### `WrappedTable.qualified_full_primary_key_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L621-L622`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L621-L622) (2 LOC)

```python
@property
def qualified_full_primary_key_name(self) -> str
```

**Explanation:** Overrides `TableLike.qualified_full_primary_key_name` to return `self.full_primary_key_name` (`'TableDAO.database_id'`).

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.qualified_full_primary_key_name`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:576 (WrappedTable.primary_key)`

#### `WrappedTable.tablename`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L625-L628`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L625-L628) (4 LOC)

```python
@cached_property
def tablename(self)
```

**Explanation:** Cached property deriving the generated DAO class and SQL table name as `f'{self.wrapped_clazz.name}DAO'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.tablename`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:602 (WrappedTable.create_mapper_args)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:609 (WrappedTable.create_mapper_args)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:618 (WrappedTable.qualified_reference)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:913 (WrappedTable.part_class_name)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1091 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1147 (WrappedTable.create_many_to_many_relationship)` (+1 more)

#### `WrappedTable.parent_table`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L631-L694`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L631-L694) (64 LOC)

```python
@cached_property
def parent_table(self) -> TableLike | None
```

**Explanation:** Cached property resolving the primary joined-table inheritance parent (`TableLike | None`) in three fallback stages: (1) direct `Inheritance` predecessors in the class diagram graph, (2) nearest mapped MRO ancestor via `_find_direct_parent_wrapped`, and (3) for `AlternativeMapping` tables, mapping back to the original class's parent and resolving whether that parent itself has an alternative mapping or external table.

**Contract (Docstring):** Resolve the parent DAO table for this table.

This first tries to use a direct inheritance relation from the class diagram. If
that is not available, it tries to find a parent via MRO. If that is not
available and this table is an alternative mapping, it resolves the parent
through the original classes' inheritance and maps back to the correct DAO
table.

**Returns:** `TableLike | None` — The parent `WrappedTable` or `None` if there is no parent.

**Implementation Details:**
- Key calls: `self.ormatic.table_for`, `self._to_wrapped_tables_key`, `self._resolve_alternative_parent_wrapped`, `self._find_original_parent_wrapped`, `self._original_wrapped_for_mapping`, `self._find_direct_parent_wrapped`, `self.ormatic.class_dependency_graph._dependency_graph.predecessors`, `self.ormatic.class_dependency_graph._dependency_graph.get_edge_data`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:574 (WrappedTable.primary_key)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:591 (WrappedTable.create_mapper_args)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:610 (WrappedTable.create_mapper_args)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:863 (WrappedTable.primary_chain_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:877 (WrappedTable.secondary_base_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:953 (WrappedTable.fields)` (+5 more)

#### `WrappedTable._find_direct_parent_wrapped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L698-L740`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L698-L740) (43 LOC)

```python
def _find_direct_parent_wrapped(self) -> WrappedClass | None
```

**Explanation:** Walks `mro[1:]` of `self.wrapped_clazz.clazz` (handling `GenericAlias` via `get_origin`), skipping `object` and classes absent from `class_dependency_graph`, and returns the first ancestor `WrappedClass` present in either `ormatic.wrapped_tables` or `ormatic.external_tables`.

**Contract (Docstring):** Return the first mapped parent `WrappedClass` from the MRO.

This iterates through the MRO (Method Resolution Order) of the class and returns
the first parent class that has a corresponding wrapped table.

**Returns:** `WrappedClass | None`

**Implementation Details:**
- Key calls: `self.ormatic.class_dependency_graph.get_wrapped_class`, `isinstance`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:667 (WrappedTable.parent_table)`

#### `WrappedTable._original_wrapped_for_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L742-L752`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L742-L752) (11 LOC)

```python
def _original_wrapped_for_mapping(self, *, mapping_wrapped: WrappedClass) -> WrappedClass | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `mapping_wrapped`: `WrappedClass` — The mapping class as a `WrappedClass`.

**Returns:** `WrappedClass | None` — The original class `WrappedClass` for an alternative mapping.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:674 (WrappedTable.parent_table)`

#### `WrappedTable._find_original_parent_wrapped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L754-L768`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L754-L768) (15 LOC)

```python
def _find_original_parent_wrapped(self, *, original_wrapped: WrappedClass) -> WrappedClass | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `original_wrapped`: `WrappedClass` — The original class wrapped node.

**Returns:** `WrappedClass | None` — The original parent `WrappedClass` of the given original class.

**Implementation Details:**
- Key calls: `len`, `self.ormatic.inheritance_graph.predecessors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:680 (WrappedTable.parent_table)`

#### `WrappedTable._resolve_alternative_parent_wrapped`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L770-L782`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L770-L782) (13 LOC)

```python
def _resolve_alternative_parent_wrapped(self, *, original_parent_wrapped: WrappedClass) -> WrappedClass
```

**Explanation:** Return the mapping parent if available, otherwise the original parent.

**Parameters:**
- `original_parent_wrapped`: `WrappedClass` — The original parent wrapped node.

**Returns:** `WrappedClass` — The wrapped node to use as parent in DAO generation.

**Implementation Details:**
- Key calls: `self.ormatic.get_alternative_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:684 (WrappedTable.parent_table)`

#### `WrappedTable._to_wrapped_tables_key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L784-L807`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L784-L807) (24 LOC)

```python
def _to_wrapped_tables_key(self, *, wrapped: WrappedClass) -> WrappedClass
```

**Explanation:** Translate a mapping wrapped node to the original wrapped for table lookup.

`wrapped_tables` are keyed by the original class nodes, even if an alternative
mapping is used. This ensures we always use the correct key.

**Parameters:**
- `wrapped`: `WrappedClass`

**Returns:** `WrappedClass`

**Implementation Details:**
- Key calls: `issubclass`, `isinstance`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:687 (WrappedTable.parent_table)`

#### `WrappedTable.is_alternatively_mapped`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L810-L821`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L810-L821) (12 LOC)

```python
@property
def is_alternatively_mapped(self)
```

**Explanation:** Property checking whether `self.wrapped_clazz.clazz` (unwrapping generic origins if needed) is a subclass of `AlternativeMapping`, returning `False` cleanly if `issubclass` raises `TypeError`.

**Implementation Details:**
- Key calls: `issubclass`, `isinstance`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:671 (WrappedTable.parent_table)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:830 (WrappedTable.domain_class)`

#### `WrappedTable.domain_class`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L824-L832`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L824-L832) (9 LOC)

```python
@cached_property
def domain_class(self) -> type
```

**Explanation:** Cached property returning `get_origin(clazz) or clazz`.

**Returns:** `type` — The class whose objects this table holds, which for an alternative mapping is the class it maps.

**Implementation Details:**
- Key calls: `get_origin`, `clazz.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.domain_class`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:850 (WrappedTable.mapped_ancestor_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:897 (WrappedTable.is_interface)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:896 (WrappedTable.is_interface)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:906 (WrappedTable.has_part_class)`

#### `WrappedTable.own_attribute_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L835-L841`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L835-L841) (7 LOC)

```python
@property
def own_attribute_names(self) -> set[str]
```

**Explanation:** Read-only property returning `{column.name for column in self.builtin_columns} | {column.name for column in self.custom_columns} | {column.name for column in self.foreign_keys} | {column.name for column in self`.

**Returns:** `set[str]` — The names of the columns and relationships this table maps, including those it inherits where they cannot be told apart.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.wrapped_table.TableLike.own_attribute_names`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:926 (WrappedTable.fields)`

#### `WrappedTable.mapped_ancestor_tables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L844-L854`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L844-L854) (11 LOC)

```python
@cached_property
def mapped_ancestor_tables(self) -> list[TableLike]
```

**Explanation:** Cached property returning `result`.

**Returns:** `list[TableLike]` — The tables of the mapped base classes of the domain class, nearest first.

**Implementation Details:**
- Key calls: `self.ormatic.tables_by_class.get`, `any`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:881 (WrappedTable.secondary_base_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:925 (WrappedTable.fields)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:967 (WrappedTable.parse_fields)`

#### `WrappedTable.primary_chain_tables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L857-L867`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L857-L867) (11 LOC)

```python
@cached_property
def primary_chain_tables(self) -> list[TableLike]
```

**Explanation:** Cached property returning `result`.

**Returns:** `list[TableLike]` — The tables this table inherits, from its parent table up to the root table of its hierarchy.

**Implementation Details:**
- Key calls: `result.append`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:883 (WrappedTable.secondary_base_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:925 (WrappedTable.fields)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:967 (WrappedTable.parse_fields)`

#### `WrappedTable.secondary_base_tables`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L870-L889`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L870-L889) (20 LOC)

```python
@cached_property
def secondary_base_tables(self) -> list[TableLike]
```

**Explanation:** Cached property returning `[table for table in self.mapped_ancestor_tables if not any((table is chain_table for chain_table in self.primary_chain_tables)) and (not (parent_class is not None and issubclass(pa`.

**Returns:** `list[TableLike]` — The tables of the mapped base classes outside the primary chain whose rows this table's DAO holds as parts; those its parent table's class already has are left to the parent table.

**Implementation Details:**
- Key calls: `any`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:437 (ORMatic.open_classes)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:482 (ORMatic.external_tables_needing_part_classes)`

#### `WrappedTable.is_interface`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L892-L898`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L892-L898) (7 LOC)

```python
@cached_property
def is_interface(self) -> bool
```

**Explanation:** Cached property returning `isclass(self.domain_class) and Interface.is_interface(class_=self.domain_class)`.

**Returns:** `bool` — Whether the domain class is an interface, mapped without fields.

**Implementation Details:**
- Key calls: `isclass`, `Interface.is_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:920 (WrappedTable.fields)`

#### `WrappedTable.has_part_class`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L901-L906`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L901-L906) (6 LOC)

```python
@property
def has_part_class(self) -> bool
```

**Explanation:** Read-only property returning `self.domain_class in self.ormatic.open_classes`.

**Returns:** `bool` — Whether the domain class is open, so other classes' DAOs hold rows of this table through a part class.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedTable.part_class_name`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L909-L913`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L909-L913) (5 LOC)

```python
@property
def part_class_name(self) -> str
```

**Explanation:** Read-only property returning `f'{self.tablename}Part'`.

**Returns:** `str` — The name of the part class of this table.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedTable.fields`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L916-L959`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L916-L959) (44 LOC)

```python
@cached_property
def fields(self) -> list[WrappedField]
```

**Explanation:** Cached property computing the exact subset of `self.wrapped_clazz.fields` owned by this table. Returns `[]` for fieldless `Interface` tables, excludes any field name already mapped on `primary_chain_tables` or `mapped_ancestor_tables`, and when inheriting from a locally generated alternatively mapped parent, also removes fields from the original parent class that the alternative mapping intentionally omitted.

**Returns:** `list[WrappedField]` — The list of fields specified only in this associated dataclass that should be mapped.

**Implementation Details:**
- Key calls: `isinstance`, `self.parent_table.wrapped_clazz.clazz.original_class`, `self.ormatic.class_dependency_graph.get_wrapped_class`, `inherited_mapped_names.update`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:971 (WrappedTable.parse_fields)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_relations.py:48 (test_the_fields_to_an_attribute_start_at_the_class)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:243 (test_a_part_attribute_is_reached_through_its_collection)`, `test/krrood_test/test_feature_extraction/test_relational_structure_learning.py:237 (test_a_part_attribute_is_reached_through_its_collection)`, `test/semantic_digital_twin_test/test_orm/exception_fields_without_ros.py:31 (main)`

#### `WrappedTable.parse_fields`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L962-L984`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L962-L984) (23 LOC)

```python
@memoize
def parse_fields(self) -> None
```

**Explanation:** Create the columns and relationships of this table, after those of the tables of
its mapped base classes, which store the fields those classes declare.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.create_mapper_args`, `logger.info`, `f.field.name.startswith`, `self.parse_field`, `isinstance`, `table.parse_fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:519 (ORMatic.make_all_tables)`

#### `WrappedTable.parse_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L986-L1004`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L986-L1004) (19 LOC)

```python
def parse_field(self, *, wrapped_field: WrappedField)
```

**Explanation:** Create the column or relationship that stores the field, in the way the ORMatic
field classifier decides on.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to store.

**Implementation Details:**
- Key calls: `column_creators[storage]`, `self.ormatic.field_classifier.classify`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:982 (WrappedTable.parse_fields)`

#### `WrappedTable.create_builtin_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1006-L1019`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1006-L1019) (14 LOC)

```python
def create_builtin_column(self, *, wrapped_field: WrappedField)
```

**Explanation:** Create a column for a builtin value SQLAlchemy maps by itself.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to create the column for.

**Implementation Details:**
- Key calls: `self.builtin_columns.append`, `self.value_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:998 (WrappedTable.parse_field)`

#### `WrappedTable.create_type_type_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1021-L1039`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1021-L1039) (19 LOC)

```python
def create_type_type_column(self, *, wrapped_field: WrappedField)
```

**Explanation:** Create a column for a field of type `Type`.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to extract type information from.

**Implementation Details:**
- Key calls: `self.custom_columns.append`, `ColumnConstructor`, `module_and_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:997 (WrappedTable.parse_field)`

#### `WrappedTable.get_table_of_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1041-L1053`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1041-L1053) (13 LOC)

```python
def get_table_of_class(self, *, clazz: type, wrapped_field: WrappedField) -> TableLike
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type` — A class a field refers to.
- `wrapped_field`: `WrappedField` — The field referring to it.

**Returns:** `TableLike` — The table, generated here or by a dependency, mapping the class.

**Implementation Details:**
- Key calls: `WrappedTableNotFound`, `self.ormatic.tables_by_class.get`
- Raises: `WrappedTableNotFound` (If no table maps the class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1074 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1158 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1179 (WrappedTable.create_many_to_many_relationship)`

#### `WrappedTable.create_one_to_one_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1055-L1120`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1055-L1120) (66 LOC)

```python
def create_one_to_one_relationship(self, *, wrapped_field: WrappedField)
```

**Explanation:** Emits a nullable `ForeignKey(..., use_alter=True)` column and a lazy `uselist=False, post_update=True` SQLAlchemy relationship for a `FieldStorage.MANY_TO_ONE` field. When the target class is in `ormatic.open_classes`, targets `StoredObjectDAO` with an explicit `primaryjoin` and `RelationshipInformationKey.DECLARED_TYPE` info metadata; otherwise targets the concrete `target_wrapped_table.tablename` directly.

**Contract (Docstring):** Create a one-to-one relationship with using the given field.

This adds a foreign key and a relationship to this table.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to get the information from.

**Implementation Details:**
- Key calls: `self.add_relationship`, `ColumnConstructor`, `module_and_class_name`, `self.ormatic.imported_modules.add`, `_information_key`, `self.foreign_keys.append`, `self.get_table_of_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:999 (WrappedTable.parse_field)`

#### `WrappedTable.add_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1122-L1135`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1122-L1135) (14 LOC)

```python
def add_relationship(self, *, column_constructor: ColumnConstructor) -> None
```

**Explanation:** Add a relationship to this table, and its copy to the table's part class.

**Parameters:**
- `column_constructor`: `ColumnConstructor` — The relationship.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.part_relationships.append`, `ColumnConstructor`, `self.relationships.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1114 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1219 (WrappedTable.create_many_to_many_relationship)`

#### `WrappedTable.create_many_to_many_relationship`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1137-L1232`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1137-L1232) (96 LOC)

```python
def create_many_to_many_relationship(self, *, wrapped_field: WrappedField)
```

**Explanation:** Generates an `AssociationObject` table and a `selectin`-loaded `cascade='all, delete-orphan'` ordered relationship for a `FieldStorage.MANY_TO_MANY` field (covering lists, sets, tuples, dicts, and nested collections). Configures per-level key references or key value columns for `MappingLevel`s, sets leaf `target_reference` or `value_column` (nullable when nested to encode empty inner containers), registers the association object on `self.ormatic.association_objects`, and binds `order_by` over all depth index columns.

**Contract (Docstring):** Store the collection the field holds in an association table, with a row per
value, and add the relationship reading its rows in the collection's order.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field holding the collection.

**Implementation Details:**
- Key calls: `self.add_relationship`, `ColumnConstructor`, `', '.join`, `association_table.collection_class_constructor`, `module_and_class_name`, `self.ormatic.association_objects.append`, `AssociationObject`, `self.tablename.lower`, `self.get_table_of_class`, `self.association_reference` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1000 (WrappedTable.parse_field)`

#### `WrappedTable.association_reference`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1234-L1259`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1234-L1259) (26 LOC)

```python
def association_reference(self, *, relationship_name: str, foreign_key_name: str, table: TableLike, nullable: bool) -> AssociationReference
```

**Explanation:** Builds an `AssociationReference` pointing from an association table column/relationship to `table`. Detects whether `table.domain_class` is in `self.ormatic.open_classes` (registering its module in `imported_modules` so `DECLARED_TYPE` can be emitted) to decide between a direct target relationship and a polymorphic `StoredObjectDAO` relationship.

**Parameters:**
- `relationship_name`: `str` — The name of the relationship reading the object.
- `foreign_key_name`: `str` — The name of the foreign key column.
- `table`: `TableLike` — The table of the class of the objects referred to.
- `nullable`: `bool` — Whether a row may refer to no object.

**Returns:** `AssociationReference` — The reference of an association table of this table to objects of the class of *table*.

**Implementation Details:**
- Key calls: `AssociationReference`, `self.ormatic.imported_modules.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1161 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1184 (WrappedTable.create_many_to_many_relationship)`

#### `WrappedTable.value_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1261-L1293`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1261-L1293) (33 LOC)

```python
def value_column(self, *, name: str, value_type: type, nullable: bool, storage: ValueStorage) -> ColumnConstructor
```

**Explanation:** Builds a `ColumnConstructor` for a scalar or JSON column (`name`, `value_type`, `nullable`, `storage`). Emits `Mapped[Any]` with `JSON` for `ValueStorage.JSON`; for `ValueStorage.COLUMN`, imports `value_type.__module__`, resolves any explicit column type via `_column_type` (`sqlalchemy.types.Text` for `str` or mapped custom `TypeDecorator`), wraps optional types in `Optional[...]`, and emits `mapped_column(..., use_existing_column=True)`.

**Parameters:**
- `name`: `str` — The name of the column.
- `value_type`: `type` — The type of the values the column holds.
- `nullable`: `bool` — Whether the column may hold None.
- `storage`: `ValueStorage` — How the values are stored, `ValueStorage.COLUMN` or `ValueStorage.JSON`.

**Returns:** `ColumnConstructor` — A column holding the values: for a column of their own type, text for a string, the type mapping's column type for a mapped type, else the type SQLAlchemy derives.

**Implementation Details:**
- Key calls: `ColumnConstructor`, `', '.join`, `module_and_class_name`, `self.ormatic.imported_modules.add`, `self._column_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1013 (WrappedTable.create_builtin_column)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1168 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1191 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1366 (WrappedTable.create_custom_type)`

#### `WrappedTable._column_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1295-L1310`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1295-L1310) (16 LOC)

```python
def _column_type(self, *, value_type: type) -> str | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value_type`: `type` — A type with a column type of its own.

**Returns:** `str | None` — The column type to name for values of the type, or None where SQLAlchemy derives it from the annotation.

**Implementation Details:**
- Key calls: `module_and_class_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1281 (WrappedTable.value_column)`

#### `WrappedTable.create_json_column`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1312-L1357`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1312-L1357) (46 LOC)

```python
def create_json_column(self, *, wrapped_field: WrappedField)
```

**Explanation:** Creates a `JSON`-typed `ColumnConstructor` in `self.custom_columns` for a `FieldStorage.JSON` field. Annotates nested or keyed collections as `Mapped[Any]`, scalar JSON-serializable objects as `Mapped[T]` / `Mapped[Optional[T]]`, and flat unkeyed collections as `Mapped[Set[T]]` or `Mapped[List[T]]`, while adding required imports to `self.ormatic.imported_modules`.

**Contract (Docstring):** Create a JSON column for a value, or a collection of values, that krrood's JSON
serializer can write.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to extract the information from.

**Implementation Details:**
- Key calls: `self.custom_columns.append`, `ColumnConstructor`, `module_and_class_name`, `self.ormatic.imported_modules.add`, `isclass`, `issubclass`, `FieldToStore`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1002 (WrappedTable.parse_field)`

#### `WrappedTable.create_custom_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1359-L1372`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1359-L1372) (14 LOC)

```python
def create_custom_type(self, *, wrapped_field: WrappedField)
```

**Explanation:** Create a column of the type the type mappings give for the field's type.

**Parameters:**
- `wrapped_field`: `WrappedField` — The field to create the column for.

**Implementation Details:**
- Key calls: `self.custom_columns.append`, `self.value_column`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1001 (WrappedTable.parse_field)`

#### `WrappedTable.base_class_name`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1375-L1382`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1375-L1382) (8 LOC)

```python
@property
def base_class_name(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The reference to the DAO class of the parent table, or the declarative base for a root table.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedTable.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:L1384-L1385`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py#L1384-L1385) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `WrappedTable` by `hash(self.wrapped_clazz)` so table objects can be stored in sets and used as dictionary keys during ORM generation.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
