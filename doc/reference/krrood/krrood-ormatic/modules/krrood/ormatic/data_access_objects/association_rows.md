[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.association_rows`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py) (366 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 3 classes, 0 top-level functions, 13 total functions/methods (13 active, 0 test-only, 0 unreferenced)

## Overview

Implements `AssociationRowWriter` and `AssociationRowReader` (with `LoadedContainerPlace`) for serializing arbitrarily nested sequences and mappings into association-table DAO rows and reconstructing them back into domain collections. Preserves empty inner containers via valueless marker rows, handles both scalar-column and mapped-DAO keys/targets, and tracks EQL access paths (`Attribute`/`IndexByValue`) for deferred `AlternativeMapping` replacement.

> **Module docstring:** Writing a collection as the rows of an association table, and reading the rows back
into the collection they describe.

## Contents

- **Classes:** [`AssociationRowWriter`](#class-associationrowwriter) (5 methods), [`LoadedContainerPlace`](#class-loadedcontainerplace) (0 methods), [`AssociationRowReader`](#class-associationrowreader) (8 methods)

## Classes

### Class `AssociationRowWriter`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L38-L157`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L38-L157) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Writes a collection as the rows of an association table, a row without value marking
an empty inner container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship` | `CollectionRelationship` | *(required)* | The collection relationship the rows are written for. |
| `holder` | `DataAccessObject` | *(required)* | The DAO the collection belongs to. |
| `state` | `ToDataAccessObjectState` | *(required)* | The conversion state. |

#### `AssociationRowWriter.write_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L59-L66`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L59-L66) (8 LOC)

```python
def write_rows(self, *, container: AnyCollection) -> list[AssociationDataAccessObject]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `container`: `AnyCollection` — The collection.

**Returns:** `list[AssociationDataAccessObject]` — The rows of the association table describing the collection.

**Implementation Details:**
- Key calls: `self._rows_of_container`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:313 (ToDataAccessObjectConversion._fill_collection_relationship)`

#### `AssociationRowWriter._rows_of_container`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L68-L101`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L68-L101) (34 LOC)

```python
def _rows_of_container(self, *, container: AnyCollection, positions: tuple[AssociationRowPosition, ...]) -> list[AssociationDataAccessObject]
```

**Explanation:** Recursively traverses a nested collection starting at `positions` depth and emits `AssociationDataAccessObject` rows for `AssociationRowWriter.write_rows`. For non-innermost levels whose inner container is non-empty, recurses deeper with an extended `AssociationRowPosition` tuple; for empty inner containers or leaf elements at the innermost level, allocates a placed row via `_placed_row` and populates leaf values via `_set_value` so empty nested containers round-trip losslessly.

**Parameters:**
- `container`: `AnyCollection` — A container of the collection, at the level after the levels of *positions*.
- `positions`: `tuple[AssociationRowPosition, ...]` — The positions of the container in the levels outside it.

**Returns:** `list[AssociationDataAccessObject]` — The rows for the values of the container and of the containers it holds.

**Implementation Details:**
- Recursive implementation.
- Key calls: `enumerate`, `level.collection_level.entries`, `AssociationRowPosition`, `rows.extend`, `self._rows_of_container`, `self._placed_row`, `self._set_value`, `rows.append`, `self.relationship.is_innermost`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:66 (AssociationRowWriter.write_rows)`

#### `AssociationRowWriter._placed_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L103-L125`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L103-L125) (23 LOC)

```python
def _placed_row(self, *, positions: tuple[AssociationRowPosition, ...]) -> AssociationDataAccessObject
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `positions`: `tuple[AssociationRowPosition, ...]` — The positions of the row's value, the outermost level first.

**Returns:** `AssociationDataAccessObject` — A row of the association table placed at the positions, without value.

**Implementation Details:**
- Key calls: `setattr`, `self._referenced_dao`, `self.relationship.association_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:97 (AssociationRowWriter._rows_of_container)`

#### `AssociationRowWriter._set_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L127-L142`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L127-L142) (16 LOC)

```python
def _set_value(self, *, row: AssociationDataAccessObject, value: Any) -> None
```

**Explanation:** Set the value a row of the association table holds.

**Parameters:**
- `row`: `AssociationDataAccessObject` — The row.
- `value`: `Any` — A value of the collection.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.holder.get_or_queue_referenced_dao`, `setattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:99 (AssociationRowWriter._rows_of_container)`

#### `AssociationRowWriter._referenced_dao`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L144-L157`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L144-L157) (14 LOC)

```python
def _referenced_dao(self, *, source_object: Any, relationship: SingleRelationship) -> DataAccessObject
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `source_object`: `Any` — A key of the collection that a table maps.
- `relationship`: `SingleRelationship` — The relationship of the association table to the key.

**Returns:** `DataAccessObject` — What the relationship holds for the key.

**Implementation Details:**
- Key calls: `self.holder.get_or_queue_referenced_dao`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:118 (AssociationRowWriter._placed_row)`

### Class `LoadedContainerPlace`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L164-L183`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L164-L183) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 8 prod, 0 test

A container of a collection being read back from an association table, and where it
lies within its holder.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container` | `list` | *(required)* | The container, a list while it is read back. |
| `reference` | `Attribute \| IndexByValue` | *(required)* | The access path from the holder of the collection to the container. |
| `path` | `tuple[int, ...]` | `()` | The positions of the container in the levels outside it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `AssociationRowReader`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L187-L366`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L187-L366) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Reads the rows of an association table back into the collection they describe,
whose containers stay lists until the objects they hold are complete.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship` | `CollectionRelationship` | *(required)* | The collection relationship holding the rows. |
| `holder` | `DomainObject` | *(required)* | The domain object the collection belongs to. |
| `state` | `FromDataAccessObjectState` | *(required)* | The conversion state. |
| `collection` | `list` | `field(default_factory=list)` | The collection read back so far. |
| `places_by_path` | `dict[tuple[int, ...], LoadedContainerPlace]` | `field(default_factory=dict)` | The inner containers read back so far, by their positions. |

#### `AssociationRowReader.read_rows`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L220-L227`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L220-L227) (8 LOC)

```python
def read_rows(self, *, rows: Iterable[AssociationDataAccessObject]) -> list
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `rows`: `Iterable[AssociationDataAccessObject]` — The rows of the association table, in the order of their positions.

**Returns:** `list` — The collection the rows describe.

**Implementation Details:**
- Key calls: `self._read_row`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:417 (FromDataAccessObjectConversion._populate_collection_relationship)`

#### `AssociationRowReader._read_row`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L229-L248`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L229-L248) (20 LOC)

```python
def _read_row(self, *, row: AssociationDataAccessObject) -> None
```

**Explanation:** Add the value a row holds, or the empty container it marks, to the collection.

**Parameters:**
- `row`: `AssociationDataAccessObject` — A row of the association table.

**Returns:** `None`

**Implementation Details:**
- Key calls: `getattr`, `self.relationship.is_innermost`, `self._add_element`, `self._value`, `self._inner_place`, `LoadedContainerPlace`, `Attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:226 (AssociationRowReader.read_rows)`

#### `AssociationRowReader._inner_place`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L250-L275`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L250-L275) (26 LOC)

```python
def _inner_place(self, *, row: AssociationDataAccessObject, level: AssociationLevel, place: LoadedContainerPlace, index: int) -> LoadedContainerPlace
```

**Explanation:** Resolves or lazily creates the nested list container at `path = (*place.path, index)` while reading association rows back into memory. When `path` is first encountered, inserts a fresh `[]` into the parent `place` via `_add_element`, caches the resulting `LoadedContainerPlace` in `self.places_by_path`, and returns it for subsequent rows sharing the same prefix path.

**Parameters:**
- `row`: `AssociationDataAccessObject` — A row of the association table.
- `level`: `AssociationLevel` — The level of the container at *place*.
- `place`: `LoadedContainerPlace` — A container the row's value lies in.
- `index`: `int` — The position the row gives within the container at *place*.

**Returns:** `LoadedContainerPlace` — The inner container at the position, added if this is its first row.

**Implementation Details:**
- Key calls: `self._add_element`, `LoadedContainerPlace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:248 (AssociationRowReader._read_row)`

#### `AssociationRowReader._add_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L277-L312`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L277-L312) (36 LOC)

```python
def _add_element(self, *, row: AssociationDataAccessObject, level: AssociationLevel, place: LoadedContainerPlace, element: Any) -> LoadedContainerPlace
```

**Explanation:** Inserts a reconstructed element (either a leaf value or an inner container list) together with its row key into `place.container` using `collection_level.add_loaded_element`. Builds EQL access paths (`Attribute`/`IndexByValue`) via `_reference_through` for both the key (if keyed) and the element, registering any `AlternativeMapping` placeholders in `state._alternative_mappings_being_referenced` so they are swapped for final domain objects in Phase 3.

**Contract (Docstring):** Add an element, with the key the row gives it, to the container at *place*.

**Parameters:**
- `row`: `AssociationDataAccessObject` — A row of the association table.
- `level`: `AssociationLevel` — The level of the container at *place*.
- `place`: `LoadedContainerPlace` — The container.
- `element`: `Any` — The element.

**Returns:** `LoadedContainerPlace` — Where the element lies.

**Implementation Details:**
- Key calls: `LoadedContainerPlace`, `self._remember_alternative_mapping`, `self._reference_through`, `collection_level.loaded_element_path`, `collection_level.loaded_key_path`, `collection_level.add_loaded_element`, `self._key`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:244 (AssociationRowReader._read_row)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:267 (AssociationRowReader._inner_place)`

#### `AssociationRowReader._key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L314-L327`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L314-L327) (14 LOC)

```python
def _key(self, *, row: AssociationDataAccessObject, level: AssociationLevel) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `row`: `AssociationDataAccessObject` — A row of the association table.
- `level`: `AssociationLevel` — A level of the collection.

**Returns:** `Any` — The key the row gives its element in the level, the domain object of a mapped key, None for an unkeyed level.

**Implementation Details:**
- Key calls: `getattr`, `read_single_relationship(row, level.key_relationship).from_dao`, `read_single_relationship`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:295 (AssociationRowReader._add_element)`

#### `AssociationRowReader._value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L329-L338`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L329-L338) (10 LOC)

```python
def _value(self, *, row: AssociationDataAccessObject) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `row`: `AssociationDataAccessObject` — A row of the association table.

**Returns:** `Any` — The value the row holds, the domain object of a mapped value.

**Implementation Details:**
- Key calls: `read_single_relationship(row, self.relationship.association_target_relationship).from_dao`, `read_single_relationship`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:245 (AssociationRowReader._read_row)`

#### `AssociationRowReader._reference_through`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L341-L351`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L341-L351) (11 LOC)

```python
@staticmethod
def _reference_through(*, reference: Attribute | IndexByValue, path: tuple[int, ...]) -> Attribute | IndexByValue
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `reference`: `Attribute | IndexByValue` — The access path to a container.
- `path`: `tuple[int, ...]` — The indices leading from the container to one of its elements.

**Returns:** `Attribute | IndexByValue` — The access path to the element.

**Implementation Details:**
- Key calls: `IndexByValue`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:302 (AssociationRowReader._add_element)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:307 (AssociationRowReader._add_element)`

#### `AssociationRowReader._remember_alternative_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:L353-L366`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py#L353-L366) (14 LOC)

```python
def _remember_alternative_mapping(self, *, value: Any, reference: Attribute | IndexByValue) -> None
```

**Explanation:** Remember to replace the value at the reference by its domain object, if it is an
alternative mapping.

**Parameters:**
- `value`: `Any` — A key or element read back.
- `reference`: `Attribute | IndexByValue` — The access path from the holder to the value.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `self.state._alternative_mappings_being_referenced[value].append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:300 (AssociationRowReader._add_element)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:311 (AssociationRowReader._add_element)`
