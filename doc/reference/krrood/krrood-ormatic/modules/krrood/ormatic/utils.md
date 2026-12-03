[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.utils`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py) (207 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 0 classes, 9 top-level functions, 9 total functions/methods (8 active, 0 test-only, 1 unreferenced)

## Overview

Provides core ORMatic utility functions used both internally and across experiment/model packages: `create_engine` (pre-wiring KRROOD's `to_json`/`from_json` into SQLAlchemy's JSON serializer), `drop_database` and `_drop_fk_constraints` (dialect-aware teardown capable of dropping cyclic foreign keys across MySQL/PostgreSQL/SQLite), `classes_of_module`, `is_direct_subclass`, `is_data_column`, cached type-hint lookup, and `get_python_type_from_sqlalchemy_column`.

> **Module docstring:** Helpers for the object-relational mapping: finding the classes of modules, creating and
dropping databases, and reading column types.

## Contents

- **Top-Level Functions:** [`classes_of_module`](#classes_of_module), [`_drop_fk_constraints`](#_drop_fk_constraints), [`drop_database`](#drop_database), [`is_direct_subclass`](#is_direct_subclass), [`create_engine`](#create_engine), [`is_data_column`](#is_data_column), [`_get_type_hints_cached`](#_get_type_hints_cached), [`_get_default_type_mappings`](#_get_default_type_mappings), [`get_python_type_from_sqlalchemy_column`](#get_python_type_from_sqlalchemy_column)

## Top-Level Functions

### `classes_of_module`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L29-L40`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L29-L40) (12 LOC)

```python
def classes_of_module(module: types.ModuleType) -> list[type]
```

**Explanation:** Inspects a Python module using `inspect.getmembers` and returns every class whose `__module__` equals `module.__name__`, excluding imported classes. Actively used cross-package (5 prod calls, 20 test calls) by ORM generation scripts (`generate_orm.py`) to collect domain classes belonging to a module.

**Contract (Docstring):** Get all classes of a given module.

**Parameters:**
- `module`: `types.ModuleType` — The module to inspect.

**Returns:** `list[type]` — All classes of the given module.

**Implementation Details:**
- Key calls: `inspect.getmembers`, `inspect.isclass`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (5 sites) (cross-pkg: 5, intra-pkg: 1, dynamic: 0, tests: 20)
- Cross-package callers: `coraplex/scripts/generate_orm.py:15 (<module>)`, `experiments/scripts/generate_orm.py:14 (<module>)`, `experiments/scripts/generate_orm.py:16 (<module>)`, `experiments/scripts/generate_orm.py:19 (<module>)`, `semantic_digital_twin/scripts/parse_procthor_worlds_and_calculate_containment_ratio.py:67 (parse_procthor_worlds_and_calculate_containment_ratio)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:141 (get_classes_of_ormatic_interface)`
- Test references: `test/krrood_test/conftest.py:94 (generate_sqlalchemy_interface)`, `test/krrood_test/conftest.py:95 (generate_sqlalchemy_interface)`, `test/krrood_test/conftest.py:96 (generate_sqlalchemy_interface)`, `test/krrood_test/conftest.py:98 (generate_sqlalchemy_interface)`, `test/krrood_test/conftest.py:100 (generate_sqlalchemy_interface)` (+15 more)

### `_drop_fk_constraints`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L46-L74`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L46-L74) (29 LOC)

```python
def _drop_fk_constraints(engine: Engine, tables: Iterable[str]) -> None
```

**Explanation:** Reflects foreign keys on each table in `tables` via `sqlalchemy.inspect(engine)` and executes dialect-specific `ALTER TABLE ... DROP FOREIGN KEY` (MySQL/MariaDB) or `DROP CONSTRAINT` (PostgreSQL/others) inside a transaction, suppressing per-statement failures for unnamed or already-dropped constraints. Called by `drop_database` to break cyclic foreign-key dependencies before dropping tables.

**Contract (Docstring):** Drops foreign key constraints for the specified tables in the given engine.

This function removes all foreign key constraints for the specified list of tables
using the provided database engine. It supports multiple SQL dialects, including
MySQL, PostgreSQL, SQLite, and others.

**Parameters:**
- `engine`: `Engine` — The SQLAlchemy Engine instance used to interact with the database.
- `tables`: `Iterable[str]` — An iterable of table names whose foreign key constraints need to be dropped.

**Returns:** `None`

**Implementation Details:**
- Key calls: `engine.begin`, `insp.get_foreign_keys`, `fk.get`, `dialect.startswith`, `text`, `suppress`, `conn.execute`, `engine.dialect.name.lower`, `sqlalchemy.inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:101 (drop_database)`

### `drop_database`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L77-L116`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L77-L116) (40 LOC)

```python
def drop_database(engine: Engine) -> None
```

**Explanation:** Drops all tables in the database attached to `engine`, even when tables contain cyclic foreign-key references that defeat SQLAlchemy's `MetaData.drop_all`. Reflects `MetaData`, strips foreign-key constraints via `_drop_fk_constraints`, temporarily toggles `SET FOREIGN_KEY_CHECKS = 0/1` on MySQL/MariaDB, and drops tables in reverse dependency order (`reversed(metadata.sorted_tables)`). Actively used across 6 cross-package production call sites (e.g., experiment preprocessing and benchmark resets).

**Contract (Docstring):** Drops all tables in the given database engine.

This function removes foreign key constraints and tables in reverse dependency
order to ensure that proper  dropping of objects occurs without conflict. For
MySQL/MariaDB, foreign key checks are disabled temporarily during the process.

This method differs from sqlalchemy
`MetaData.drop_all <https://docs.sqlalchemy.org/en/20/core/metadata.html#sqlalchemy.schema.MetaData.drop_all>`_
such that databases containing cyclic     backreferences are also droppable.

**Parameters:**
- `engine`: `Engine` — The SQLAlchemy Engine instance connected to the target database where tables will be dropped.

**Returns:** `None` — None

**Implementation Details:**
- Key calls: `engine.begin`, `conn.execute`, `text`, `reversed`, `table.drop`, `engine.dialect.name.lower().startswith`, `engine.dialect.name.lower`, `_drop_fk_constraints`, `metadata.tables.keys`, `metadata.reflect` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 0, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/reliability.py:253 (reliability_experiment)`, `experiments/src/experiments/querying.py:566 (persist_plan)`, `experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:29 (main)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:919 (Sage10kPreprocessingRun._drop_and_create_processed_schema)`, `semantic_digital_twin/scripts/fetch_and_safe_to_db.py:26 (save_fetched_world)`, `semantic_digital_twin/scripts/parse_procthor_files_and_save_to_database.py:184 (parse_procthor_files_and_save_to_database)`
- Test references: `test/coraplex_test/conftest.py:184 (coraplex_testing_session)`, `test/krrood_test/conftest.py:254 (database)`, `test/semantic_digital_twin_test/conftest.py:69 (in_memory_session_maker)`

### `is_direct_subclass`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L119-L126`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L119-L126) (8 LOC)

```python
def is_direct_subclass(cls: type, *bases: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `*bases`: `type` — The base classes to check against.

**Returns:** `bool` — Whether 'cls' is directly derived from any of the given base classes or is the same class.

**Implementation Details:**
- Key calls: `set`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `create_engine`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L129-L141`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L129-L141) (13 LOC)

```python
def create_engine(url: str | URL, **kwargs: Any) -> Engine
```

**Explanation:** Factory wrapping `sqlalchemy.create_engine` that configures `json_serializer` and `json_deserializer` with `krrood.adapters.json_serializer.to_json`/`from_json` so `SubclassJSONSerializer` columns round-trip automatically through SQLAlchemy `JSON` columns. Widely used cross-package (14 production call sites across `experiments` and benchmarks, plus 25 test calls) as the standard entry point for opening ORMatic databases.

**Contract (Docstring):** Check https://docs.sqlalchemy.org/en/20/core/engines.html#sqlalchemy.create_engine for more information.

**Parameters:**
- `url`: `str | URL` — The database URL.
- `**kwargs`: `Any`

**Returns:** `Engine` — An SQLAlchemy engine that uses the JSON (de)serializer from KRROOD.

**Implementation Details:**
- Key calls: `create_sqlalchemy_engine`, `json.dumps`, `to_json`, `from_json`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (14 sites) (cross-pkg: 14, intra-pkg: 2, dynamic: 0, tests: 25)
- Cross-package callers: `experiments/src/experiments/circuit_learning/database.py:59 (BenchmarkDatabase.__post_init__)`, `experiments/src/experiments/ormatic_experiments/reliability.py:233 (reliability_experiment)`, `experiments/src/experiments/querying.py:565 (persist_plan)`, `experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:28 (main)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:918 (Sage10kPreprocessingRun._drop_and_create_processed_schema)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/preprocess_sage10k.py:936 (Sage10kPreprocessingRun._discover_shelves_and_rooms)` (+8 more)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:57 (DatabaseTrialStore.session)`, `krrood/krrood-probabilistic/src/krrood/parametrization/trials/database.py:64 (DatabaseTrialStore.prepare)`
- Test references: `test/coraplex_test/conftest.py:179 (coraplex_testing_session)`, `test/cramph_test/test_orm/test_orm.py:38 (session)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocess_sage10k_entry_point.py:68 (test_entry_point_writes_objects_across_its_own_worker_processes)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1149 (_populated_sqlite_engine)`, `test/experiments_test/test_circuit_shelves_experiments/test_preprocessing/test_preprocessing.py:1173 (test_sharded_object_pass_writes_every_object_exactly_once)` (+20 more)

### `is_data_column`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L144-L155`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L144-L155) (12 LOC)

```python
def is_data_column(column: Column) -> bool
```

**Explanation:** Check if a column contains data.

**Parameters:**
- `column`: `Column` — The SQLAlchemy column to check.

**Returns:** `bool` — True if it is a data column.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:107 (DataAccessObject.__repr__)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:129 (get_dao_schema)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:250 (get_alternative_partition_plan)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:245 (get_alternative_partition_plan)`
- Test references: `test/krrood_test/test_ormatic/test_interface.py:511 (test_inheriting_from_inherited_class)`

### `_get_type_hints_cached`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L159-L166`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L159-L166) (8 LOC)

```python
@lru_cache(maxsize=None)
def _get_type_hints_cached(clazz: type) -> dict[str, Any]
```

**Explanation:** Get type hints for a class.

**Parameters:**
- `clazz`: `type`

**Returns:** `dict[str, Any]`

**Implementation Details:**
- Key calls: `get_type_hints`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py:399 (CollectionShape.fields_with_containers_to_restore)`

### `_get_default_type_mappings`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L170-L176`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L170-L176) (7 LOC)

```python
@lru_cache(maxsize=None)
def _get_default_type_mappings()
```

**Explanation:** Implementation defined in source.

**Returns:** The (cached) default type mappings used by ORMatic.

**Implementation Details:**
- Key calls: `ORMatic.get_type_mappings`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:187 (get_python_type_from_sqlalchemy_column)`

### `get_python_type_from_sqlalchemy_column`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/utils.py:L179-L207`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py#L179-L207) (29 LOC)

```python
def get_python_type_from_sqlalchemy_column(column: Column)
```

**Explanation:** Infers the Python type represented by an SQLAlchemy `Column`. Checks whether `type(column.type)` matches a value in `ORMatic.get_type_mappings()` (reversing the mapping), otherwise falls back to `column.type.python_type` (guarding against both `NotImplementedError` and SQLAlchemy 2.1+'s generic `object` fallback by raising `UnsupportedColumnType`), and raises `TypeError` if multiple Python types map to the same column type.

**Contract (Docstring):** This function returns the python type of an sqlalchemy column.

**Parameters:**
- `column`: `Column` — The sqlalchemy column.

**Returns:** The python type of the column.

**Implementation Details:**
- Key calls: `len`, `TypeError`, `type`, `type_mappings.values`, `type_mappings.items`, `UnsupportedColumnType`, `_get_default_type_mappings`
- Raises: `TypeError`; `UnsupportedColumnType` (If the column type names no specific python type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:213 (FeatureExtractor._process_attributes)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:260 (FeatureExtractor._type_of_column_value)`
- Test references: `test/krrood_test/test_ormatic/test_utils.py:57 (test_sqlalchemy_column_type_extraction)`, `test/krrood_test/test_ormatic/test_utils.py:58 (test_sqlalchemy_column_type_extraction)`, `test/krrood_test/test_ormatic/test_utils.py:59 (test_sqlalchemy_column_type_extraction)`, `test/krrood_test/test_ormatic/test_utils.py:60 (test_sqlalchemy_column_type_extraction)`, `test/krrood_test/test_ormatic/test_utils.py:73 (test_sqlalchemy_column_type_extraction)` (+1 more)
