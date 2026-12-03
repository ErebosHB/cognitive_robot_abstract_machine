[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.collection_shape`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py) (547 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 8 classes, 0 top-level functions, 40 total functions/methods (40 active, 0 test-only, 0 unreferenced)

## Overview

Models arbitrarily nested collection annotations (lists, sets, tuples, `SortedSet`, dicts/mappings, and abstract `collections.abc` equivalents) as a `CollectionShape` of outer-to-inner `CollectionLevel` (`SequenceLevel` and `MappingLevel`) descriptors plus a `leaf_type`. Supplies association-table column naming (`LevelColumnNames`, `AssociationLeafAttribute`), two-phase list-backed reconstruction (`finish_loaded_collection`, `restore_container_types`) so uninitialized keys/elements are not hashed or sorted prematurely, and cached field discovery (`fields_with_containers_to_restore`).

> **Module docstring:** The nesting of the collection a field holds: its containers from the outermost inwards,
and the type of the values at the bottom.

## Contents

- **Classes:** [`LevelColumnNames`](#class-levelcolumnnames) (2 methods), [`AssociationLeafAttribute`](#class-associationleafattribute) (0 methods), [`CollectionEntry`](#class-collectionentry) (0 methods), [`CollectionLevel`](#class-collectionlevel) (7 methods), [`SequenceLevel`](#class-sequencelevel) (6 methods), [`MappingLevel`](#class-mappinglevel) (7 methods), [`CollectionShape`](#class-collectionshape) (18 methods), [`CollectionField`](#class-collectionfield) (0 methods)

## Classes

### Class `LevelColumnNames`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L36-L61`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L36-L61) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 5 prod, 2 test

The names of the columns of an association table that describe one level of a
collection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `depth` | `int` | *(required)* | The depth of the level, 1 for the outermost container. |

#### `LevelColumnNames.index`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L48-L53`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L48-L53) (6 LOC)

```python
@property
def index(self) -> str
```

**Explanation:** Property returning the association-table position column name `f'index_{self.depth}'` for a nesting level (1-based from the outermost container). Used during schema generation in `WrappedTable` and association-row serialization/hydration to preserve element ordering across nested sequences and mappings.

**Returns:** `str` — The name of the column holding the position of an element within its container of the level.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (49 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 169, tests: 70)
- Polymorphic/dynamic production references: `cramph/src/cramph/compiled_tick.py:432 (CompiledTick._create_next_life_cycles)`, `cramph/src/cramph/compiled_tick.py:421 (CompiledTick._create_next_life_cycles)`, `cramph/src/cramph/compiled_tick.py:496 (CompiledTick.settle)`, `cramph/src/cramph/node.py:166 (TransitionCondition.__hash__)`, `cramph/src/cramph/node.py:1152 (StatechartNode.parent_node)`, `cramph/src/cramph/node.py:2342 (StatechartNode.unique_name)` (+163 more)
- Test references: `test/coraplex_test/test_plan/test_plan_statechart.py:538 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:539 (test_an_expanded_action_is_received_with_the_goal_it_reaches)`, `test/coraplex_test/test_plan/test_plan_statechart.py:567 (test_an_expanded_action_is_received_with_the_steps_it_runs)`, `test/coraplex_test/test_plan/test_plan_statechart.py:570 (test_an_expanded_action_is_received_with_the_steps_it_runs)`, `test/cramph_test/test_orm/test_orm.py:211 (TestStatechartSurvivesRoundTrip.test_cancelling_node_is_read_back)` (+65 more)

#### `LevelColumnNames.key`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L56-L61`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L56-L61) (6 LOC)

```python
@property
def key(self) -> str
```

**Explanation:** Read-only property returning `f'key_{self.depth}'`.

**Returns:** `str` — The name of the column, or relationship, holding the key of an element within its container of the level.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 5, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:326 (AssociationRowReader._key)`

### Class `AssociationLeafAttribute`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L64-L77`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L64-L77) | **Bases:** `StrEnum` | **Class references:** 9 prod, 0 test

The attributes of an association table that hold the value of a row.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CollectionEntry`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L84-L97`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L84-L97) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 5 prod, 0 test

An element of a container, with the key the container holds it by.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `Any` | `None` | The key of the element, None for a container without keys. |
| `element` | `Any` | *(required)* | The element. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CollectionLevel`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L101-L174`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L101-L174) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 6 prod, 0 test

One container in the nesting of a collection.

While an association table is read back, a container of any level is a list, so
that the objects it holds need not be complete to be added; see
`finish_loaded_container`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container_type` | `type[AnyCollection]` | *(required)* | The class a container of this level is restored as. |
| `depth` | `int` | *(required)* | The position of the level in the nesting, 1 for the outermost container. |

#### `CollectionLevel.column_names`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L121-L126`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L121-L126) (6 LOC)

```python
@property
def column_names(self) -> LevelColumnNames
```

**Explanation:** Read-only property returning `LevelColumnNames(depth=self.depth)`.

**Returns:** `LevelColumnNames` — The names of the columns of an association table that describe this level.

**Implementation Details:**
- Key calls: `LevelColumnNames`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 8, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py:173 (AssociationLevel.column_names)`

#### `CollectionLevel.finished_type`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L130-L134`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L130-L134) (5 LOC)

```python
@property
@abstractmethod
def finished_type(self) -> type
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `type` — The class, list or dictionary, of a container of this level once read back and finished.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.collection_shape.SequenceLevel.finished_type`, `krrood.ormatic.collection_shape.MappingLevel.finished_type`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:516 (CollectionShape._restore_from_level)`

#### `CollectionLevel.entries`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L137-L141`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L137-L141) (5 LOC)

```python
@abstractmethod
def entries(self, *, container: AnyCollection) -> Iterable[CollectionEntry]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `container`: `AnyCollection` — A container of this level.

**Returns:** `Iterable[CollectionEntry]` — Every element of the container with its key, in the container's order.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.collection_shape.SequenceLevel.entries`, `krrood.ormatic.collection_shape.MappingLevel.entries`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:84 (AssociationRowWriter._rows_of_container)`

#### `CollectionLevel.add_loaded_element`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L144-L152`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L144-L152) (9 LOC)

```python
@abstractmethod
def add_loaded_element(self, *, container: list, key: Any, element: Any) -> int
```

**Explanation:** Add an element to a container of this level being read back.

**Parameters:**
- `container`: `list` — The container being read back.
- `key`: `Any` — The key of the element, None for an unkeyed container.
- `element`: `Any` — The element.

**Returns:** `int` — The position of the element in the container.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ormatic.collection_shape.SequenceLevel.add_loaded_element`, `krrood.ormatic.collection_shape.MappingLevel.add_loaded_element`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:296 (AssociationRowReader._add_element)`

#### `CollectionLevel.loaded_element_path`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L155-L159`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L155-L159) (5 LOC)

```python
@abstractmethod
def loaded_element_path(self, *, position: int) -> tuple[int, ...]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `position`: `int` — The position of an element in a container being read back.

**Returns:** `tuple[int, ...]` — The indices leading from the container to the element.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.ormatic.collection_shape.SequenceLevel.loaded_element_path`, `krrood.ormatic.collection_shape.MappingLevel.loaded_element_path`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:309 (AssociationRowReader._add_element)`

#### `CollectionLevel.finish_loaded_container`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L162-L167`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L162-L167) (6 LOC)

```python
@abstractmethod
def finish_loaded_container(self, *, container: list) -> list | dict
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `container`: `list` — A container of this level, read back, whose objects are complete.

**Returns:** `list | dict` — The container as `finished_type`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.collection_shape.SequenceLevel.finish_loaded_container`, `krrood.ormatic.collection_shape.MappingLevel.finish_loaded_container`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:496 (CollectionShape._finish_from_level)`

#### `CollectionLevel.restore_container_type`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L170-L174`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L170-L174) (5 LOC)

```python
@abstractmethod
def restore_container_type(self, *, elements: list | dict) -> AnyCollection
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `elements`: `list | dict` — A finished container, its elements already restored.

**Returns:** `AnyCollection` — The container as `container_type`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.collection_shape.SequenceLevel.restore_container_type`, `krrood.ormatic.collection_shape.MappingLevel.restore_container_type`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:530 (CollectionShape._restore_from_level)`

### Class `SequenceLevel`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L178-L204`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L178-L204) | **Bases:** `CollectionLevel` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 0 test

A container of elements without keys, such as a list or a set; a set's elements
keep the order it iterates them in.

#### `SequenceLevel.finished_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L185-L186`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L185-L186) (2 LOC)

```python
@property
def finished_type(self) -> type
```

**Explanation:** Read-only property returning `list`.

**Returns:** `type` — The class, list or dictionary, of a container of this level once read back and finished.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.finished_type`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:516 (CollectionShape._restore_from_level)`

#### `SequenceLevel.entries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L188-L189`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L188-L189) (2 LOC)

```python
def entries(self, *, container: AnyCollection) -> Iterable[CollectionEntry]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `container`: `AnyCollection` — A container of this level.

**Returns:** `Iterable[CollectionEntry]` — Every element of the container with its key, in the container's order.

**Implementation Details:**
- Key calls: `CollectionEntry`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.entries`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:84 (AssociationRowWriter._rows_of_container)`

#### `SequenceLevel.add_loaded_element`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L191-L193`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L191-L193) (3 LOC)

```python
def add_loaded_element(self, *, container: list, key: Any, element: Any) -> int
```

**Explanation (Inherited from `krrood.ormatic.collection_shape.CollectionLevel.add_loaded_element`):** Add an element to a container of this level being read back.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `container`: `list` — The container being read back.
- `key`: `Any` — The key of the element, None for an unkeyed container.
- `element`: `Any` — The element.

**Returns:** `int` — The position of the element in the container.

**Implementation Details:**
- Key calls: `len`, `container.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.collection_shape.CollectionLevel.add_loaded_element) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.add_loaded_element`

#### `SequenceLevel.loaded_element_path`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L195-L196`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L195-L196) (2 LOC)

```python
def loaded_element_path(self, *, position: int) -> tuple[int, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `position`: `int` — The position of an element in a container being read back.

**Returns:** `tuple[int, ...]` — The indices leading from the container to the element.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.collection_shape.CollectionLevel.loaded_element_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.loaded_element_path`

#### `SequenceLevel.finish_loaded_container`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L198-L199`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L198-L199) (2 LOC)

```python
def finish_loaded_container(self, *, container: list) -> list
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `container`: `list` — A container of this level, read back, whose objects are complete.

**Returns:** `list` — The container as `finished_type`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.finish_loaded_container`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:496 (CollectionShape._finish_from_level)`

#### `SequenceLevel.restore_container_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L201-L204`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L201-L204) (4 LOC)

```python
def restore_container_type(self, *, elements: list) -> AnyCollection
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `elements`: `list` — A finished container, its elements already restored.

**Returns:** `AnyCollection` — The container as `container_type`.

**Implementation Details:**
- Key calls: `self.container_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.restore_container_type`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:530 (CollectionShape._restore_from_level)`

### Class `MappingLevel`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L208-L251`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L208-L251) | **Bases:** `CollectionLevel` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 0 test

A container of elements by key, such as a dictionary.

Read back, it is a list of `[key, element]` entries until it is finished, since
the key of an entry is hashed only once it is complete.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `key_type` | `Any` | *(required)* | The type of the keys. |

#### `MappingLevel.finished_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L222-L223`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L222-L223) (2 LOC)

```python
@property
def finished_type(self) -> type
```

**Explanation:** Read-only property returning `dict`.

**Returns:** `type` — The class, list or dictionary, of a container of this level once read back and finished.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.finished_type`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:516 (CollectionShape._restore_from_level)`

#### `MappingLevel.entries`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L225-L229`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L225-L229) (5 LOC)

```python
def entries(self, *, container: AnyCollection) -> Iterable[CollectionEntry]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `container`: `AnyCollection` — A container of this level.

**Returns:** `Iterable[CollectionEntry]` — Every element of the container with its key, in the container's order.

**Implementation Details:**
- Key calls: `CollectionEntry`, `container.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.entries`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:84 (AssociationRowWriter._rows_of_container)`

#### `MappingLevel.add_loaded_element`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L231-L233`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L231-L233) (3 LOC)

```python
def add_loaded_element(self, *, container: list, key: Any, element: Any) -> int
```

**Explanation (Inherited from `krrood.ormatic.collection_shape.CollectionLevel.add_loaded_element`):** Add an element to a container of this level being read back.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `container`: `list` — The container being read back.
- `key`: `Any` — The key of the element, None for an unkeyed container.
- `element`: `Any` — The element.

**Returns:** `int` — The position of the element in the container.

**Implementation Details:**
- Key calls: `len`, `container.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.collection_shape.CollectionLevel.add_loaded_element) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.add_loaded_element`

#### `MappingLevel.loaded_element_path`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L235-L236`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L235-L236) (2 LOC)

```python
def loaded_element_path(self, *, position: int) -> tuple[int, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `position`: `int` — The position of an element in a container being read back.

**Returns:** `tuple[int, ...]` — The indices leading from the container to the element.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.ormatic.collection_shape.CollectionLevel.loaded_element_path) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.loaded_element_path`

#### `MappingLevel.loaded_key_path`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L238-L243`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L238-L243) (6 LOC)

```python
def loaded_key_path(self, *, position: int) -> tuple[int, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `position`: `int` — The position of an entry in a container being read back.

**Returns:** `tuple[int, ...]` — The indices leading from the container to the entry's key.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py:304 (AssociationRowReader._add_element)`

#### `MappingLevel.finish_loaded_container`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L245-L246`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L245-L246) (2 LOC)

```python
def finish_loaded_container(self, *, container: list) -> dict
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `container`: `list` — A container of this level, read back, whose objects are complete.

**Returns:** `dict` — The container as `finished_type`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.finish_loaded_container`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:496 (CollectionShape._finish_from_level)`

#### `MappingLevel.restore_container_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L248-L251`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L248-L251) (4 LOC)

```python
def restore_container_type(self, *, elements: dict) -> AnyCollection
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `elements`: `dict` — A finished container, its elements already restored.

**Returns:** `AnyCollection` — The container as `container_type`.

**Implementation Details:**
- Key calls: `self.container_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.collection_shape.CollectionLevel.restore_container_type`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:530 (CollectionShape._restore_from_level)`

### Class `CollectionShape`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L258-L530`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L258-L530) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 0 test

The containers of a collection, from the outermost inwards, and the type of the
values the innermost containers hold.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `levels` | `tuple[CollectionLevel, ...]` | *(required)* | The containers, the outermost first. |
| `leaf_type` | `Any` | *(required)* | The type of the values the innermost containers hold. |

#### `CollectionShape.from_annotation`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L275-L282`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L275-L282) (8 LOC)

```python
@classmethod
def from_annotation(cls, *, annotation: Any) -> CollectionShape | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — The annotation of a field.

**Returns:** `CollectionShape | None` — The shape of the collection the annotation declares, or None if it declares none; an unparameterized sequence holds values of any type, and a dictionary needs its key and value types.

**Implementation Details:**
- Key calls: `cls._from_annotation_at_depth`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:400 (CollectionShape.fields_with_containers_to_restore)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:170 (FieldToStore.collection_shape)`

#### `CollectionShape._from_annotation_at_depth`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L285-L305`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L285-L305) (21 LOC)

```python
@classmethod
def _from_annotation_at_depth(cls, *, annotation: Any, depth: int) -> CollectionShape | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — The annotation of a container at *depth*, or of a leaf.
- `depth`: `int` — The depth a container declared by *annotation* has.

**Returns:** `CollectionShape | None` — The shape from *depth* inwards, or None if *annotation* declares no parameterized collection.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls`, `cls._leaf_type`, `cls._from_annotation_at_depth`, `cls._level_and_element_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:282 (CollectionShape.from_annotation)`

#### `CollectionShape.restored_container_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L308-L325`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L308-L325) (18 LOC)

```python
@classproperty
def restored_container_types(cls) -> dict[type, type[AnyCollection]]
```

**Explanation:** Class-level property returning `{**{sequence_class: sequence_class for sequence_class in CollectionKind.ELEMENT_SEQUENCE.value}, collections.abc.Sequence: list, collections.abc.MutableSequence: list, collections.`.

**Returns:** `dict[type, type[AnyCollection]]` — The class a container is restored as, by the origin of the annotation declaring it.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:341 (CollectionShape._level_and_element_type)`

#### `CollectionShape._level_and_element_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L328-L358`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L328-L358) (31 LOC)

```python
@classmethod
def _level_and_element_type(cls, *, annotation: Any, depth: int) -> tuple[CollectionLevel, Any] | None
```

**Explanation:** Parses one layer of a Python type annotation at nesting depth `depth` into a `(CollectionLevel, inner_element_type)` pair or `None` if the annotation is not a recognized collection. Handles unparameterized sequence types as `SequenceLevel(..., Any)`, maps generic origins through `restored_container_types`, builds `MappingLevel` for two-argument mappings (`key_type, value_type`), and collapses multi-argument sequence/tuple annotations (ignoring `Ellipsis`) via `_common_type`.

**Parameters:**
- `annotation`: `Any` — An annotation.
- `depth`: `int` — The depth of the container the annotation declares.

**Returns:** `tuple[CollectionLevel, Any] | None` — The level the annotation declares with the type of its elements, or None if it declares no parameterized collection.

**Implementation Details:**
- Key calls: `SequenceLevel`, `cls._common_type`, `dict.fromkeys`, `len`, `MappingLevel`, `cls.restored_container_types.get`, `get_args`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:294 (CollectionShape._from_annotation_at_depth)`

#### `CollectionShape._leaf_type`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L361-L375`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L361-L375) (15 LOC)

```python
@classmethod
def _leaf_type(cls, *, annotation: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — The annotation of the values the innermost containers hold.

**Returns:** `Any` — The type of the values: a bounded type variable's bound, and the `_common_type` of a union's members other than None.

**Implementation Details:**
- Key calls: `get_origin`, `cls._common_type`, `get_args`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:303 (CollectionShape._from_annotation_at_depth)`

#### `CollectionShape._common_type`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L378-L386`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L378-L386) (9 LOC)

```python
@staticmethod
def _common_type(*, types: list[Any]) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `types`: `list[Any]` — Distinct types.

**Returns:** `Any` — The only type, else the lowest common base class of the types, or their union if they have none.

**Implementation Details:**
- Key calls: `common_base_class`, `reduce`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:351 (CollectionShape._level_and_element_type)`, `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:370 (CollectionShape._leaf_type)`

#### `CollectionShape.fields_with_containers_to_restore`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L390-L405`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L390-L405) (16 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def fields_with_containers_to_restore(cls, *, clazz: type) -> tuple[CollectionField, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type` — A domain class.

**Returns:** `tuple[CollectionField, ...]` — Every field of the class annotated with a collection that holds a container read back as another class, such as a set or a tuple.

**Implementation Details:**
- Key calls: `tuple`, `_get_type_hints_cached(clazz).items`, `_get_type_hints_cached`, `cls.from_annotation`, `result.append`, `CollectionField`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:126 (DomainObjectFinisher._restore_container_types)`

#### `CollectionShape.leaf_types`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L408-L414`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L408-L414) (7 LOC)

```python
@property
def leaf_types(self) -> tuple[Any, ...]
```

**Explanation:** Computes and returns the `leaf_types` value via `get_origin, get_args`.

**Returns:** `tuple[Any, ...]` — The members of `leaf_type` if it is a union, else the leaf type.

**Implementation Details:**
- Key calls: `get_origin`, `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:478 (ManyToManyRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:545 (JSONRule.applies)`

#### `CollectionShape.key_types`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L417-L423`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L417-L423) (7 LOC)

```python
@property
def key_types(self) -> tuple[Any, ...]
```

**Explanation:** Read-only property returning `tuple((level.key_type for level in self.levels if isinstance(level, MappingLevel)))`.

**Returns:** `tuple[Any, ...]` — The types of the keys of every keyed level, the outermost first.

**Implementation Details:**
- Key calls: `tuple`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:483 (ManyToManyRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:545 (JSONRule.applies)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1329 (WrappedTable.create_json_column)`

#### `CollectionShape.containers_that_sort_their_elements`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L426-L431`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L426-L431) (6 LOC)

```python
@classproperty
def containers_that_sort_their_elements(cls) -> tuple[type, ...]
```

**Explanation:** Class-level property returning `(SortedSet,)`.

**Returns:** `tuple[type, ...]` — The container classes that compare their elements, so that a container of them is restored only once the objects it holds are initialised.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:439 (CollectionShape.sorts_its_elements)`

#### `CollectionShape.sorts_its_elements`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L434-L441`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L434-L441) (8 LOC)

```python
@property
def sorts_its_elements(self) -> bool
```

**Explanation:** Read-only property returning `any((level.container_type in self.containers_that_sort_their_elements for level in self.levels))`.

**Returns:** `bool` — Whether a container of the collection compares its elements.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:129 (DomainObjectFinisher._restore_container_types)`

#### `CollectionShape.has_containers_to_restore`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L444-L449`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L444-L449) (6 LOC)

```python
@property
def has_containers_to_restore(self) -> bool
```

**Explanation:** Read-only property returning `any((level.container_type not in (list, dict) for level in self.levels))`.

**Returns:** `bool` — Whether a container of the collection is of another class than the lists and dictionaries it is read back as.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:401 (CollectionShape.fields_with_containers_to_restore)`

#### `CollectionShape.is_nested`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L452-L456`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L452-L456) (5 LOC)

```python
@property
def is_nested(self) -> bool
```

**Explanation:** Read-only property returning `len(self.levels) > 1`.

**Returns:** `bool` — Whether a container holds other containers, which may be empty.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:258 (AssociationObject.collection_class_constructor)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1194 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1188 (WrappedTable.create_many_to_many_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1328 (WrappedTable.create_json_column)`

#### `CollectionShape.has_keyed_level`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L459-L463`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L459-L463) (5 LOC)

```python
@property
def has_keyed_level(self) -> bool
```

**Explanation:** Read-only property returning `any((isinstance(level, MappingLevel) for level in self.levels))`.

**Returns:** `bool` — Whether a container of the collection holds its elements by key.

**Implementation Details:**
- Key calls: `any`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:103 (DomainObjectFinisher._finish_association_collections)`

#### `CollectionShape.finish_loaded_collection`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L465-L471`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L465-L471) (7 LOC)

```python
def finish_loaded_collection(self, *, value: list) -> list | dict
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `list` — A collection of this shape read back from an association table, whose objects are complete.

**Returns:** `list | dict` — The collection with every container finished as a list or dictionary.

**Implementation Details:**
- Key calls: `self._finish_from_level`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:111 (DomainObjectFinisher._finish_association_collections)`

#### `CollectionShape._finish_from_level`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L473-L496`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L473-L496) (24 LOC)

```python
def _finish_from_level(self, *, value: list, level_index: int) -> list | dict
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `list` — A container of the level at *level_index*, read back.
- `level_index`: `int` — The index of the level in `levels`.

**Returns:** `list | dict` — The container and the containers it holds, finished.

**Implementation Details:**
- Recursive implementation.
- Key calls: `level.finish_loaded_container`, `len`, `isinstance`, `self._finish_from_level`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:471 (CollectionShape.finish_loaded_collection)`

#### `CollectionShape.restore_container_types`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L498-L505`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L498-L505) (8 LOC)

```python
def restore_container_types(self, *, value: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A collection of this shape whose containers are lists and dictionaries, as read back from the database.

**Returns:** `Any` — The collection with every container of its annotated class; a value that is not a list or dictionary where one is expected is returned as it is.

**Implementation Details:**
- Key calls: `self._restore_from_level`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:132 (DomainObjectFinisher._restore_container_types)`

#### `CollectionShape._restore_from_level`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L507-L530`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L507-L530) (24 LOC)

```python
def _restore_from_level(self, *, value: Any, level_index: int) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A container of the level at *level_index*.
- `level_index`: `int` — The index of the level in `levels`.

**Returns:** `Any` — The container and the containers it holds as their annotated classes.

**Implementation Details:**
- Recursive implementation.
- Key calls: `level.restore_container_type`, `isinstance`, `self._restore_from_level`, `value.items`, `type`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:505 (CollectionShape.restore_container_types)`

### Class `CollectionField`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:L534-L547`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py#L534-L547) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A field of a class annotated with a collection, and the shape of that collection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_name` | `str` | *(required)* | The name of the field. |
| `shape` | `CollectionShape` | *(required)* | The shape of the collection the field holds. |

*No methods defined directly on this class (pure data/enum/marker class).*
