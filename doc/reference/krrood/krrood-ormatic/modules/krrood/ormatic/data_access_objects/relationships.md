[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.relationships`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py) (337 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 6 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Defines structured metadata descriptors for DAO relationships inspected from SQLAlchemy mappers: `AssociationDataAccessObject`, `RelationshipInformationKey`, `SingleRelationship`, `AssociationLevel`, `AssociationRowPosition`, and `CollectionRelationship`. Extracts local foreign-key attributes, declared domain types (including `krrood_declared_type` overrides for `StoredObjectDAO` targets), and multi-level association-table index/key schemas.

> **Module docstring:** The relationships of a DAO class, as the conversion between DAOs and domain objects
reads them.

## Contents

- **Classes:** [`AssociationDataAccessObject`](#class-associationdataaccessobject) (2 methods), [`RelationshipInformationKey`](#class-relationshipinformationkey) (0 methods), [`SingleRelationship`](#class-singlerelationship) (3 methods), [`AssociationLevel`](#class-associationlevel) (2 methods), [`AssociationRowPosition`](#class-associationrowposition) (0 methods), [`CollectionRelationship`](#class-collectionrelationship) (5 methods)

## Classes

### Class `AssociationDataAccessObject`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L32-L52`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L32-L52) | **Class references:** 15 prod, 2 test

Base class for association objects in the Data Access Object layer.
Association objects are used to map many-to-many relationships that
require additional information or identity for each association,
such as when duplicates are allowed in a collection.

#### `AssociationDataAccessObject.target`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L41-L45`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L41-L45) (5 LOC)

```python
@property
def target(self) -> DataAccessObject
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Returns:** `DataAccessObject` — The target Data Access Object of this association.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:137 (AssociationRowWriter._set_value)`

#### `AssociationDataAccessObject.target[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L48-L52`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L48-L52) (5 LOC)

```python
@target.setter
def target(self, value: DataAccessObject) -> None
```

**Explanation:** No-op / placeholder implementation (`pass`, `...`, or `NotImplementedError`).

**Parameters:**
- `value`: `DataAccessObject` — The target Data Access Object of this association.

**Returns:** `None`

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:137 (AssociationRowWriter._set_value)`

### Class `RelationshipInformationKey`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L58-L69`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L58-L69) | **Bases:** `StrEnum` | **Class references:** 12 prod, 0 test

Keys of the information a generated relationship carries for the conversion between
DAOs and domain objects.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SingleRelationship`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L73-L138`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L73-L138) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 24 prod, 0 test

Metadata for a single-valued (many-to-one or one-to-one) DAO relationship.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `str` | *(required)* | The attribute name of the relationship on the DAO. |
| `domain_type` | `type` | *(required)* | The expected domain type of the related object. |
| `foreign_key_attribute` | `str \| None` | `None` | The attribute name of the local foreign key column for many-to-one relationships, or `None` if the foreign key is on the remote side. |
| `target_dao_class` | `type \| None` | `None` | The DAO class this relationship points to. |

#### `SingleRelationship.is_single_valued`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L94-L101`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L94-L101) (8 LOC)

```python
@staticmethod
def is_single_valued(*, relationship: RelationshipProperty) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relationship`: `RelationshipProperty` — A relationship of a DAO class.

**Returns:** `bool` — Whether the relationship holds at most one object.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:100 (get_dao_schema)`

#### `SingleRelationship.declared_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L104-L112`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L104-L112) (9 LOC)

```python
@staticmethod
def declared_type(*, relationship: RelationshipProperty) -> type
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `relationship`: `RelationshipProperty` — A relationship of a DAO class.

**Returns:** `type` — The domain type of the objects the relationship holds.

**Implementation Details:**
- Key calls: `relationship.mapper.class_.original_class`, `relationship.info.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:262 (CollectionRelationship.from_association_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:300 (CollectionRelationship._association_levels)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:104 (get_dao_schema)`

#### `SingleRelationship.from_relationship_property`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L115-L138`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L115-L138) (24 LOC)

```python
@classmethod
def from_relationship_property(cls, *, relationship: RelationshipProperty, domain_type: type) -> SingleRelationship
```

**Explanation:** Describe a relationship, recording the local foreign key of a many-to-one
relationship so that `krrood.ormatic.data_access_objects.relationship_loading.read_single_relationship`
resolves the related object from the identity map instead of a lazy load.

**Parameters:**
- `relationship`: `RelationshipProperty` — The SQLAlchemy relationship property to inspect.
- `domain_type`: `type` — The expected domain type of the related object.

**Returns:** `SingleRelationship` — The description of the relationship.

**Implementation Details:**
- Key calls: `cls`, `len`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:267 (CollectionRelationship.from_association_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:298 (CollectionRelationship._association_levels)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:102 (get_dao_schema)`

### Class `AssociationLevel`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L145-L173`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L145-L173) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 10 prod, 0 test

A level of a collection an association table holds, and the relationship to the
objects of its keys if they are mapped.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collection_level` | `CollectionLevel` | *(required)* | The level, whose containers are read back as lists and dictionaries. |
| `key_relationship` | `SingleRelationship \| None` | `None` | The relationship to the object of a row's key, for a level keyed by mapped objects. |

#### `AssociationLevel.is_keyed`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L162-L166`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L162-L166) (5 LOC)

```python
@property
def is_keyed(self) -> bool
```

**Explanation:** Read-only property returning `isinstance(self.collection_level, MappingLevel)`.

**Returns:** `bool` — Whether the containers of the level hold their elements by key.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:299 (AssociationRowReader._add_element)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:325 (AssociationRowReader._key)`

#### `AssociationLevel.column_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L169-L173`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L169-L173) (5 LOC)

```python
@property
def column_names(self) -> LevelColumnNames
```

**Explanation:** Read-only property returning `self.collection_level.column_names`.

**Returns:** `LevelColumnNames` — The names of the columns of the association table for this level.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:326 (AssociationRowReader._key)`

### Class `AssociationRowPosition`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L177-L195`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L177-L195) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 0 test

Where a row of an association table places its value in one level of a collection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `level` | `AssociationLevel` | *(required)* | The level. |
| `index` | `int` | *(required)* | The position of the element in its container of the level. |
| `key` | `Any` | `None` | The key of the element, for a keyed level. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CollectionRelationship`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L199-L337`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L199-L337) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 18 prod, 0 test

Metadata for a collection-valued (one-to-many or many-to-many) DAO relationship.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `str` | *(required)* | The attribute name of the relationship on the DAO. |
| `association_class` | `type \| None` | *(required)* | The association DAO class used as an intermediary, or `None` for direct collection relationships. |
| `domain_type` | `type` | *(required)* | The expected domain type of the values in the collection; `object` for values no table maps. |
| `association_target_relationship` | `SingleRelationship \| None` | `None` | The `target` relationship of the association class, if the values are mapped objects. Used to resolve association targets via the identity map instead of lazy loads. |
| `target_dao_class` | `type \| None` | *(required)* | The DAO class of the values in the collection, if they are mapped objects. |
| `levels` | `tuple[AssociationLevel, ...]` | `()` | The levels of the collection an association table holds, the outermost first. |
| `holds_values_in_column` | `bool` | `False` | Whether the association table holds each value in a column of its own rather than as a reference to a mapped object. |

#### `CollectionRelationship.from_association_class`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L241-L272`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L241-L272) (32 LOC)

```python
@classmethod
def from_association_class(cls, *, key: str, association_class: type) -> CollectionRelationship
```

**Explanation:** Inspects an SQLAlchemy `AssociationDataAccessObject` class to construct its `CollectionRelationship` metadata. Extracts nesting levels via `_association_levels`; if no `target` relationship exists, marks `holds_values_in_column=True` (`domain_type=object`), otherwise inspects the `target` relationship for its declared domain type, target DAO class, and `SingleRelationship` descriptor.

**Parameters:**
- `key`: `str` — The attribute name of the relationship on the DAO.
- `association_class`: `type` — The association DAO class the relationship holds rows of.

**Returns:** `CollectionRelationship` — The description of the collection whose values the rows hold, read from the columns and relationships of the association class.

**Implementation Details:**
- Key calls: `cls`, `SingleRelationship.from_relationship_property`, `SingleRelationship.declared_type`, `cls._association_levels`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:113 (get_dao_schema)`

#### `CollectionRelationship._association_levels`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L275-L312`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L275-L312) (38 LOC)

```python
@staticmethod
def _association_levels(*, association_class: type) -> tuple[AssociationLevel, ...]
```

**Explanation:** Inspects an association DAO mapper's attributes for sequential 1-based depth columns (`index_1`, `key_1`, `index_2`, `key_2`, ...) until an `index_d` attribute is absent. Produces `SequenceLevel` for unkeyed levels and `MappingLevel` for keyed levels, additionally attaching a `SingleRelationship` descriptor whenever `key_d` is a mapped relationship rather than a scalar column.

**Parameters:**
- `association_class`: `type` — An association DAO class.

**Returns:** `tuple[AssociationLevel, ...]` — The levels of the collection its rows describe, read from its index and key columns, the outermost first.

**Implementation Details:**
- Key calls: `tuple`, `count`, `LevelColumnNames`, `levels.append`, `AssociationLevel`, `SequenceLevel`, `SingleRelationship.from_relationship_property`, `SingleRelationship.declared_type`, `MappingLevel`, `sqlalchemy.inspection.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:251 (CollectionRelationship.from_association_class)`

#### `CollectionRelationship.loaded_shape`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L315-L322`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L315-L322) (8 LOC)

```python
@property
def loaded_shape(self) -> CollectionShape
```

**Explanation:** Read-only property returning `CollectionShape(levels=tuple((level.collection_level for level in self.levels)), leaf_type=self.domain_type)`.

**Returns:** `CollectionShape` — The shape of the collection as an association table holds it.

**Implementation Details:**
- Key calls: `CollectionShape`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:111 (DomainObjectFinisher._finish_association_collections)`

#### `CollectionRelationship.has_keyed_level`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L325-L329`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L325-L329) (5 LOC)

```python
@property
def has_keyed_level(self) -> bool
```

**Explanation:** Read-only property returning `any((level.is_keyed for level in self.levels))`.

**Returns:** `bool` — Whether a container of the collection holds its elements by key.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:103 (DomainObjectFinisher._finish_association_collections)`

#### `CollectionRelationship.is_innermost`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:L331-L337`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py#L331-L337) (7 LOC)

```python
def is_innermost(self, *, level: AssociationLevel) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `level`: `AssociationLevel` — One of `levels`.

**Returns:** `bool` — Whether the containers of the level hold the values of the collection rather than other containers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:81 (AssociationRowWriter._rows_of_container)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:243 (AssociationRowReader._read_row)`
