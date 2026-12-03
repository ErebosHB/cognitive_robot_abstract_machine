[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.result_loading`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py) (312 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 5 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Configures how `EQLTranslator` hydrates selected objects from the database via the frozen `ResultLoading` dataclass and four `StrEnum` policies: `RelationshipLoading` (`AS_MAPPED`, `ON_ACCESS`, `FOR_CONVERSION`), `SubclassLoading` (`AS_MAPPED`, `ONE_QUERY_PER_CLASS`), `SelectedObjectRestriction` (`BOUND_IDS`, `SELECTION_JOIN`), and `ResultContent` (`DATA_ACCESS_OBJECTS`, `COLUMNS`, `DATABASE_IDS`). Automatically chooses `ONE_QUERY_PER_CLASS` for polymorphic or open-class selections (`ResultLoading.from_query`), attaches subclass-aware `lazyload` options or `selectin_loading` + `GarbageCollectionPause` contexts, and executes batched per-class hydration.

> **Module docstring:** How much of the objects an EQL query selects is loaded from the database, and with
which statements.

## Contents

- **Classes:** [`RelationshipLoading`](#class-relationshiploading) (0 methods), [`SubclassLoading`](#class-subclassloading) (0 methods), [`SelectedObjectRestriction`](#class-selectedobjectrestriction) (0 methods), [`ResultContent`](#class-resultcontent) (0 methods), [`ResultLoading`](#class-resultloading) (8 methods)

## Classes

### Class `RelationshipLoading`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L36-L58`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L36-L58) | **Bases:** `StrEnum` | **Class references:** 6 prod, 12 test

When the relationships of the loaded data access objects are loaded.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SubclassLoading`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L61-L77`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L61-L77) | **Bases:** `StrEnum` | **Class references:** 3 prod, 9 test

How the columns that the classes of the selected objects add to the selected class
are loaded.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `SelectedObjectRestriction`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L80-L96`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L80-L96) | **Bases:** `StrEnum` | **Class references:** 5 prod, 4 test

How a statement that loads the objects of one class keeps to the selected ones.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ResultContent`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L99-L121`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L99-L121) | **Bases:** `StrEnum` | **Class references:** 6 prod, 3 test

What a query's evaluation returns for every selected object.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ResultLoading`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L128-L312`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L128-L312) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 7 prod, 17 test

How the EQL translator loads the objects that a query selects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `relationship_loading` | `RelationshipLoading` | `RelationshipLoading.AS_MAPPED` | When the relationships of the loaded data access objects are loaded. |
| `subclass_loading` | `SubclassLoading` | `SubclassLoading.AS_MAPPED` | How the columns of the selected objects' own classes are loaded. |
| `selected_object_restriction` | `SelectedObjectRestriction` | `SelectedObjectRestriction.BOUND_IDS` | How a statement loading the objects of one class keeps to the selected ones. |
| `result_content` | `ResultContent` | `ResultContent.DATA_ACCESS_OBJECTS` | What the evaluation returns for every selected object. |
| `pauses_garbage_collection` | `bool` | `False` | Whether Python's cyclic garbage collector is kept from running during the evaluation. Use it for large results while no other thread allocates much, since the collector finds next to nothing among the objects a load creates. |
| `ids_per_statement` | `int` | `10000` | The most ids one statement binds. |

#### `ResultLoading.from_query`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L168-L189`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L168-L189) (22 LOC)

```python
@classmethod
def from_query(cls, *, query: HasExpression, relationship_loading: RelationshipLoading=RelationshipLoading.ON_ACCESS) -> ResultLoading
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `query`: `HasExpression` — The EQL query to evaluate, or the object standing for it.
- `relationship_loading`: `RelationshipLoading` = `RelationshipLoading.ON_ACCESS` — When the relationships of the results load.

**Returns:** `ResultLoading` — A result loading that loads the query's objects with few statements, one statement per class where the selected class's objects may be of several classes.

**Implementation Details:**
- Key calls: `cls`, `isinstance`, `cls._selects_several_classes`, `query._get_expression_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1825 (eql_to_sql)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1850 (SQLAlchemyBackend._evaluate)`
- Test references: `test/krrood_test/test_ormatic/test_generic_base_query.py:109 (test_the_result_loading_of_a_query_for_a_generic_base_loads_by_class)`, `test/krrood_test/test_ormatic/test_multiple_inheritance.py:629 (test_the_result_loading_of_a_query_loads_by_class_where_classes_differ)`, `test/krrood_test/test_ormatic/test_multiple_inheritance.py:641 (test_the_result_loading_of_a_set_of_query_loads_its_rows_as_selected)`, `test/krrood_test/test_ormatic/test_multiple_inheritance.py:657 (test_a_translation_without_a_result_loading_takes_the_one_suited_to_its_query)`

#### `ResultLoading._selects_several_classes`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L192-L203`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L192-L203) (12 LOC)

```python
@staticmethod
def _selects_several_classes(*, domain_type: type | None) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `domain_type`: `type | None` — The class a query selects the objects of.

**Returns:** `bool` — Whether those objects may be loaded as other classes than its own.

**Implementation Details:**
- Key calls: `len`, `sqlalchemy.inspect`, `get_mapping_data_access_object_class`, `isinstance`, `get_part_class`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:182 (ResultLoading.from_query)`

#### `ResultLoading.loads_selected_rows`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L206-L214`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L206-L214) (9 LOC)

```python
@property
def loads_selected_rows(self) -> bool
```

**Explanation:** Read-only property returning `self.subclass_loading == SubclassLoading.AS_MAPPED and self.result_content == ResultContent.DATA_ACCESS_OBJECTS`.

**Returns:** `bool` — Whether the evaluation loads the data access objects from the rows the translated query selects, as the mappers declare.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:980 (EQLTranslator._evaluate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1083 (EQLTranslator._evaluate_set_of)`

#### `ResultLoading.build_loader_options`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L216-L234`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L216-L234) (19 LOC)

```python
def build_loader_options(self, *, loaded_classes: Iterable[Any]) -> tuple[ExecutableOption, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `loaded_classes`: `Iterable[Any]` — The data access object classes, or aliases of them, that a statement loads.

**Returns:** `tuple[ExecutableOption, ...]` — The options the statement takes, reaching also the relationships that subclasses of the loaded classes declare.

**Implementation Details:**
- Key calls: `lazyload`, `map`, `sqlalchemy.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1032 (EQLTranslator._build_loader_options_of_selected_classes)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1056 (EQLTranslator._object_daos)`, `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:290 (ResultLoading._build_loading_statements)`

#### `ResultLoading.create_evaluation_context`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L237-L247`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L237-L247) (11 LOC)

```python
@contextmanager
def create_evaluation_context(self, *, session: Session) -> Iterator[None]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `session`: `Session` — The session the evaluation loads with.

**Returns:** `Iterator[None]` — The context an evaluation with this result loading runs in.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `ExitStack`, `stack.enter_context`, `GarbageCollectionPause`, `selectin_loading`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:968 (EQLTranslator.evaluate)`

#### `ResultLoading.load_selected_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L249-L274`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L249-L274) (26 LOC)

```python
def load_selected_objects(self, *, session: Session, selection: Select, selected_objects: Sequence[sqlalchemy.Row]) -> list[Any]
```

**Explanation:** Hydrates selected `(database_id, polymorphic_type)` rows in order by grouping them per concrete DAO class via `StoredObjectRow.load_objects_by_class` and executing the statements produced by `_build_loading_statements` through `_execute` (yielding either `DataAccessObject` instances or raw column rows).

**Parameters:**
- `session`: `Session` — The session to load with.
- `selection`: `Select` — The statement that selected the objects.
- `selected_objects`: `Sequence[sqlalchemy.Row]` — The `krrood.ormatic.stored_object.StoredObjectDAO.database_id` and `krrood.ormatic.stored_object.StoredObjectDAO.polymorphic_type` of every selected object, as *selection* gave them.

**Returns:** `list[Any]` — The data access object or the row of every selected object, in the order of *selected_objects*.

**Implementation Details:**
- Key calls: `StoredObjectRow.load_objects_by_class`, `self._build_loading_statements`, `self._execute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1003 (EQLTranslator._evaluate_entity)`

#### `ResultLoading._build_loading_statements`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L276-L302`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L276-L302) (27 LOC)

```python
def _build_loading_statements(self, *, dao_class: type[DataAccessObject], ids: list[int], selection: Select) -> Iterator[Select]
```

**Explanation:** Builds per-class SQLAlchemy `Select` statements for `load_selected_objects`. Selects either `inspect(dao_class).selectable` (for `ResultContent.COLUMNS`) or `select(dao_class)` with `build_loader_options` (for `DATA_ACCESS_OBJECTS`), and restricts rows either by chunked `database_id.in_(batch)` batches (`BOUND_IDS`, sized by `ids_per_statement`) or by joining `selection.subquery()` on `(database_id, polymorphic_type)` (`SELECTION_JOIN`).

**Parameters:**
- `dao_class`: `type[DataAccessObject]` — The class the objects load as.
- `ids`: `list[int]` — The ids of the selected objects of that class.
- `selection`: `Select` — The statement that selected the objects.

**Returns:** `Iterator[Select]` — The statements that load those objects.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `statement.join(selected, selected.c[StoredObjectColumn.DATABASE_ID] == dao_class.database_id).where`, `statement.join`, `selection.subquery`, `batched`, `statement.where`, `dao_class.database_id.in_`, `sqlalchemy.inspect`, `sqlalchemy.select(tables).select_from`, `sqlalchemy.select`, `sqlalchemy.select(dao_class).options` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:269 (ResultLoading.load_selected_objects)`

#### `ResultLoading._execute`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:L304-L312`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py#L304-L312) (9 LOC)

```python
def _execute(self, *, session: Session, statement: Select) -> Iterator[Any]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `session`: `Session` — The session to execute with.
- `statement`: `Select` — A statement `_build_loading_statements` made.

**Returns:** `Iterator[Any]` — What the statement loads: data access objects or rows.

**Implementation Details:**
- Key calls: `iter`, `session.scalars`, `session.execute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:272 (ResultLoading.load_selected_objects)`
