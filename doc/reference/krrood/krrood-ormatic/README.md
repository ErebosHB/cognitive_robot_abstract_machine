[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-ormatic` — Automated SQLAlchemy ORM Generation & EQL-to-SQL Bridge

## 1. Overview & Role in CRAM

`krrood-ormatic` (`krrood.ormatic`) automatically generates full SQLAlchemy 2.0 declarative ORM layers from ordinary Python dataclasses and translates Entity Query Language (`krrood-eql`) queries directly into native SQLAlchemy `SELECT` statements. It removes hand-written database schemas across the CRAM stack while preserving Python inheritance hierarchies, cyclic object graphs, arbitrary nested/keyed collections, third-party types, and cross-package modularity.

Across the workspace, `krrood-ormatic` is imported by **27 production files** and **67 test files** (accounting for **61 exact cross-package production call hits**, **384 inferred production hits**, and **792 test hits**), and drives **all 7 workspace ORM interfaces** managed centrally by `cognitive_robot_abstract_machine.orm_interfaces` (`scripts/regenerate_all_orm.py`):

```
krrood.probabilistic_models -> semantic_digital_twin -> cramph -> { segmind, giskardpy -> coraplex -> experiments }
```

Each package's `scripts/generate_orm.py` invokes `ORMatic.from_package(...)` referencing upstream generated `ormatic_interface.py` modules, so downstream packages inherit and link against upstream SQLAlchemy tables without duplicating definitions—all sharing a single `Base` metadata registry (`krrood.ormatic.base`) and a single global polymorphic identity table (`StoredObjectDAO` in `krrood.ormatic.stored_object`).

Dependencies: `krrood-core`, `krrood-serialization`, `krrood-code-generation`, `krrood-eql`, `sqlalchemy`, `numpy`, `rustworkx`, and `sortedcontainers`.

## 2. Architecture & Subsystems

`krrood-ormatic` spans **32 substantive modules** (35 files total, **11,247 LOC**, **151 classes**, **487 callables**) plus the Jinja2 template `templates/sqlalchemy_model.py.jinja`, organized into five cohesive subsystems:

### 2.1 Code Generation Pipeline (`ormatic.py`, `wrapped_table.py`, `field_storage.py`, `collection_shape.py`, `helper.py`, `sqlalchemy_generator.py`)

1. **Package Discovery & Upstream Chaining (`ORMatic.from_package`, `OrmaticInterfaceChain`)**: Inspects target Python packages via `ClassDiagram`, while `OrmaticInterfaceChain` walks `Base.registry.mappers` across upstream `ormatic_interface.py` dependencies to discover already-mapped `DataAccessObject`s and `AlternativeMapping`s.
2. **Inheritance DAG & Open-Class Promotion (`ORMatic`)**: Builds a `rustworkx` inheritance DAG with deterministic lexicographical topological order. Any abstract/interface base used as a field type—or any secondary base class in multiple inheritance outside a class's single primary joined-table chain—is promoted into `open_classes` backed by the shared `StoredObjectDAO` identity table and companion `PartDataAccessObject` tables.
3. **Rule-Based Field Storage Classification (`field_storage.py`, `default_type_mappings.py`, `type_dict.py`)**: Uses mutually exclusive `SpecificityRule` families (`FieldStorageRule` -> `FieldStorage`, `ValueStorageRule` -> `ValueStorage`) to classify every field and collection leaf into `NOT_STORED`, `TYPE`, `BUILTIN`, `MANY_TO_ONE`, `MANY_TO_MANY`, `CUSTOM_TYPE`, or `JSON` (using `TypeDict` inheritance-distance matching and `DefaultTypeMapping` defaults, raising `AmbiguousRuleError` if two rules overlap).
4. **Arbitrary Nested & Keyed Collections (`collection_shape.py`, `wrapped_table.py`)**: Parses arbitrarily nested combinations of `list`, `set`, `tuple`, `SortedSet`, and `dict`/`Mapping` annotations into a `CollectionShape` of `SequenceLevel`/`MappingLevel` descriptors, emitting hashed-name multi-level `AssociationObject` tables (`AssociationReference`, `LevelColumnNames`) that preserve ordering, keys, and even empty nested containers.
5. **Template Emission (`sqlalchemy_generator.py`)**: Renders `WrappedTable`, `ExternalTable`, `PartDataAccessObject`, and `AssociationObject` descriptors through `templates/sqlalchemy_model.py.jinja` and formats the generated `ormatic_interface.py` with Ruff.

### 2.2 Shared Identity, Custom Column Types & Legacy Backfill (`base.py`, `stored_object.py`, `stored_object_row.py`, `custom_types.py`, `stored_object_backfill.py`)

- **`Base` & `StoredObjectDAO`**: Every ORMatic-generated DAO shares a row in `StoredObjectDAO` (`database_id` global integer PK + `polymorphic_type` table-name discriminator). `StoredObjectRowHolder` hooks SQLAlchemy's `Session.before_flush` (auto-adding in-memory DAOs/parts, cascading companion deletions, and bulk-inserting `StoredObjectDAO` rows with `RETURNING database_id`) and `Base.load` (batch-loading secondary `PartDataAccessObject` rows across all loaded owners in one `IN (...)` query).
- **Custom SQLAlchemy Column Types (`custom_types.py`)**: Built atop generic `ValueType[T]`, `TextValueType[T]`, and `NumpyScalarType[T]` `TypeDecorator` bases covering `type` (`TypeType`), polymorphic `Enum`s (`PolymorphicEnumType`), `JSONData` (`JSONDataType`), UTC-normalized `datetime` (`DateTimeType`), `ZoneInfo`, `Fraction`, `complex`, `Path`, IPv4/IPv6 addresses/networks, `bytearray`, `np.ndarray` (`NumpyType`, `NumpyArrayType`), NumPy scalars, and `np.datetime64`.
- **Legacy Schema Migration (`stored_object_backfill.py`)**: `StoredObjectBackfill` and `StoredObjectHierarchy` inspect SQLAlchemy `MetaData` to renumber legacy joined-table hierarchies onto globally non-overlapping `database_id`s and populate `StoredObjectDAO` via `INSERT ... SELECT UNION ALL`.

### 2.3 Bidirectional Object-Graph Conversion (`data_access_objects/`)

- **Cached Schema Planning (`schema.py`, `relationships.py`, `helper.py`)**: `get_dao_schema` caches per-DAO-class `DataAccessObjectSchema` descriptors (data columns, `SingleRelationship`, `CollectionRelationship`, secondary `PartDataAccessObject`s, and `AlternativePartitionPlan` for subclasses inheriting from alternatively mapped classes), eliminating repeated SQLAlchemy mapper reflection on hot paths. `helper.py` provides `to_dao`, cached class lookups (`get_data_access_object_class`, `get_part_class`, `get_alternative_mapping`), `__main__`/`__mp_main__` class-identity reconciliation, and bare-to-parametrized generic leaf matching.
- **`AlternativeMapping[T]` (`alternative_mappings.py`, `symbol_graph_mappings.py`, `conversion_order.py`)**: Lets domain classes whose native layout cannot be table-mapped directly (e.g., `World`, `Statechart`, `SymbolGraph`, Python functions via `FunctionMapping`, exceptions via `ExceptionMapping`) persist through a dataclass surrogate. During `from_dao`, `conversion_order.py` computes a valid topological order over `AlternativeMapping` classes using `rustworkx` (combining explicit `DeclaredOrder` from `required_pre_build_classes` with implicit `HoldingOrder` from field containment, raising `ConversionOrderCycle` on unresolvable cycles).
- **Domain -> DAO (`to_dao.py`, `to_dao_conversion.py`, `association_rows.py`)**: `ToDataAccessObjectConversion` performs iterative BFS with identity memoization (`DataAccessObjectState`, `keep_alive` preventing transient `id()` reuse) to handle arbitrary reference cycles, secondary-base parts, `AlternativeMapping`s, and multi-level `AssociationRowWriter` serialization while rejecting unexecuted EQL queries (`QueryCannotBePersisted`).
- **DAO -> Domain (`from_dao.py`, `from_dao_conversion.py`, `domain_object_finishing.py`, `relationship_loading.py`)**: `FromDataAccessObjectConversion` runs a deterministic four-phase iterative DFS:
  1. **Phase 1 — Discovery & Allocation**: Traverses reachable DAOs, allocates uninitialized domain shells (`__new__`), and collects `AlternativeMapping` dependency edges.
  2. **Phase 2 — Population**: Hydrates scalar columns, single relationships (intercepting unloaded many-to-one attributes via `read_single_relationship` + `session.get` identity-map lookups to avoid N+1 queries), secondary-base parts, and list-backed nested associations (`AssociationRowReader`).
  3. **Phase 3 — Ordered Alternative Resolution**: Resolves `AlternativeMapping` surrogates in topological order, patches deferred references, and copies inherited attributes onto subclasses of alternatively mapped bases (`ObjectInheritingFromAlternativeMapping`).
  4. **Phase 4 — Container Finishing & `__post_init__` (`DomainObjectFinisher`)**: Materializes `dict`/`set`/`tuple` containers via `object.__setattr__` (safe for frozen dataclasses), runs `__post_init__`, and finally restores element-comparing containers (`SortedSet`) only after every object is fully initialized.

### 2.4 EQL-to-SQLAlchemy Compiler & Result Hydration (`eql_interface.py`, `result_loading.py`)

- **`EQLTranslator` / `eql_to_sql` / `SQLAlchemyBackend`**: Compiles EQL `Entity`, `SetOf`, `Match`, `AND`/`OR`/`Not`, correlated `Exists`, `Comparator`s (including equality joins, scalar predicates, `contains`/`in_`/`not_contains`), `CaseWhen`, SQL aggregators (`CountAll`, `Count`, `Max`, `Min`, `Average`, `Sum`), and `WHERE`/`GROUP BY`/`HAVING`/`ORDER BY`/`LIMIT`/`DISTINCT` directly into SQLAlchemy `Select` statements via modular sub-translators (`VariableTypeExtractor`, `AttributeChainResolver`, `RelationshipResolver`, `OperatorMapper`, `DomainValueExtractor`, `JoinManager`). Supports polymorphic inheritance, `StoredObjectDAO` open classes, secondary-base part joins, and generic subclass column coalescing.
- **`ResultLoading` & `selectin_loading`**: Selects optimal hydration strategies (`RelationshipLoading`, `SubclassLoading.ONE_QUERY_PER_CLASS`, `SelectedObjectRestriction`, `ResultContent`). When `selectin_loading` is active, bulk-loads root mapper tables once per session in `O(tables)` queries while pausing GC (`GarbageCollectionPause`) during mass hydration.

```mermaid
flowchart TB
    subgraph CodeGen["Build-Time ORM Generation"]
        PKG["Python Dataclasses & AlternativeMappings"]
        CD["ClassDiagram + OrmaticInterfaceChain"]
        ORM["ORMatic (from_package, make_all_tables)"]
        RULES["FieldStorageRule / ValueStorageRule / CollectionShape"]
        WT["WrappedTable / ExternalTable / AssociationObject"]
        GEN["SQLAlchemyGenerator (sqlalchemy_model.py.jinja + Ruff)"]
        OUT["Generated ormatic_interface.py"]
        PKG --> CD --> ORM
        ORM --> RULES --> WT --> GEN --> OUT
    end

    subgraph RuntimeDB["Shared Runtime Schema & Session Hooks"]
        BASE["Base (DeclarativeBase) + StoredObjectDAO"]
        HOOKS["StoredObjectRowHolder (before_flush bulk insert, Base.load part batching)"]
        CT["custom_types.py (NumPy, Enum, Type, JSON, DateTime, Path, IP)"]
        OUT --> BASE
        BASE --> HOOKS
        OUT --> CT
    end

    subgraph Conversion["Bidirectional Graph Conversion (data_access_objects/)"]
        SCHEMA["DataAccessObjectSchema (cached) + Helper Lookups"]
        TODAO["to_dao -> ToDataAccessObjectConversion (BFS + AssociationRowWriter)"]
        FROMDAO["from_dao -> FromDataAccessObjectConversion (4-Phase DFS + Topological AlternativeMapping + DomainObjectFinisher)"]
        RLOAD["selectin_loading & read_single_relationship"]
        SCHEMA --> TODAO
        SCHEMA --> FROMDAO
        RLOAD --> FROMDAO
    end

    subgraph Query["EQL-to-SQL Compilation & Hydration"]
        EQL["krrood-eql Query (Entity / SetOf / Match / Aggregators)"]
        TRANS["eql_to_sql / EQLTranslator / SQLAlchemyBackend"]
        RL["ResultLoading (ONE_QUERY_PER_CLASS / AS_MAPPED)"]
        EQL --> TRANS --> RL --> FROMDAO
    end

    TODAO --> BASE
    BASE --> TRANS
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Out of **487 total callables** across 32 substantive modules:
- **18** `ACTIVE_CROSS_PACKAGE` (**61 exact cross-package production call hits**, **384 inferred production hits**, **792 test hits**)
- **362** `ACTIVE_INTRA_PACKAGE` (**593 exact same-package production hits**)
- **60** `ACTIVE_POLYMORPHIC_OVERRIDE`
- **16** `ACTIVE_FRAMEWORK_HOOK`
- **1** `TEST_ONLY`
- **29** `UNREFERENCED` + **1** `FRAMEWORK_HOOK_INACTIVE_CLASS` (30 total)

### Cross-Package Consumer Distribution

| Consumer Package | Distinct Importing Prod Files | Exact X-Pkg Call Hits | Primary ORMatic Workflows |
|---|---:|---:|---|
| `experiments` | 9 | 32 | `BenchmarkDatabase` (`create_engine`, `to_dao`, `eql_to_sql`, `EQLTranslator.evaluate`), ORM reliability & scalability benchmarks (`selectin_loading`, `get_classes_of_ormatic_interface`, `drop_database`), confidence-aware EQL (`get_data_access_object_class`, `get_dao_schema`), Sage10k scene persistence, `scripts/generate_orm.py` |
| `semantic_digital_twin` | 7 | 15 | `scripts/generate_orm.py` (`ORMatic.from_package`, `make_all_tables`, `to_sqlalchemy_file`), `WorldMapping` & custom `AlternativeMapping`s (`orm/model.py`), ProcTHOR / world database ingestion scripts (`create_engine`, `to_dao`, `drop_database`), ROS world synchronizer |
| `krrood` (`probabilistic-models`, `probabilistic`) | 5 | (same-pkg) | `krrood-probabilistic-models/scripts/generate_orm.py` (root workspace ORM interface), custom ORM types, relational probabilistic circuits, trial databases |
| `cramph` | 2 | 3 | `scripts/generate_orm.py`, `StatechartMapping` (`cramph/orm/model.py`) |
| `giskardpy` | 2 | 4 | `scripts/generate_orm.py`, ROS 2 Giskard persistence (`create_engine`) |
| `coraplex` | 1 | 4 | `scripts/generate_orm.py` (`ORMatic.from_package`, `classes_of_module`, `make_all_tables`, `to_sqlalchemy_file`) |
| `segmind` | 1 | 3 | `scripts/generate_orm.py` |

### Top Actively-Called Cross-Package APIs

| Callable | Exact X-Pkg Prod Hits | Inferred Prod Hits | Test Hits | Key Production Consumers |
|---|---:|---:|---:|---|
| `utils.create_engine` | 14 | 0 | 25 | `experiments` (`BenchmarkDatabase`, `reliability`, `querying`, `sage_10k`), `semantic_digital_twin`, `giskardpy` |
| `data_access_objects.helper.to_dao` | 8 | 0 | 150 | `experiments` (`BenchmarkDatabase.store`, `persist_plan`, `reliability`), `semantic_digital_twin` |
| `ORMatic.make_all_tables` / `ORMatic.to_sqlalchemy_file` | 7 / 7 | 0 / 0 | 7 / 7 | All 7 workspace `scripts/generate_orm.py` generators (plus scalability benchmarks) |
| `ORMatic.from_package` | 6 | 0 | 4 | Workspace `scripts/generate_orm.py` generators across 6 downstream packages (+ `probabilistic-models`) |
| `utils.drop_database` | 6 | 0 | 3 | `experiments` (`reliability`, `querying`, `sage_10k`), `semantic_digital_twin` |
| `utils.classes_of_module` | 5 | 0 | 20 | `coraplex`, `experiments`, `semantic_digital_twin` ORM generator scripts |
| `eql_interface.eql_to_sql` / `EQLTranslator.evaluate` | 2 / 1 | 0 / 0 | 79 / 65 | `experiments` (`BenchmarkDatabase.run_records`, `querying.run_experiment`) |
| `StoredObjectRow.from_dao` | 0 | 8 | 101 | Invoked polymorphically on every generated DAO subclass during database reads |
| `LevelColumnNames.index` | 0 | 169 | 70 | Used across association-table codegen and row serialization |
| `selectin_loading` / `get_data_access_object_class` / `get_dao_schema` | 1 / 1 / 1 | 0 | 2 / 10 / 0 | `experiments` (`reliability.py`, `confidence_model.py`) |

### Live Production Workflows

1. **Workspace-Wide ORM Interface Regeneration (`scripts/regenerate_all_orm.py`)**: Generated `ormatic_interface.py` files are git-ignored; `WORKSPACE_ORM_INTERFACES.regenerate()` executes all 7 package `scripts/generate_orm.py` scripts in topological dependency order, emitting SQLAlchemy DAO classes linked via `OrmaticInterfaceChain` onto the single shared `Base` and `StoredObjectDAO`.
2. **Domain Object Persistence (`create_engine` -> `to_dao` -> `session.commit`)**: Callers create engines pre-wired with KRROOD's JSON serializer (`create_engine`), transform rich domain graphs (`World`, `Statechart`, `Plan`, benchmark records) via `to_dao`, and rely on `StoredObjectRowHolder`'s `before_flush` hooks to insert companion `StoredObjectDAO` and secondary-base `PartDataAccessObject` rows automatically.
3. **Database-Backed EQL Querying (`eql_to_sql` -> `evaluate` -> `from_dao`)**: Experiments and benchmark databases write ordinary EQL queries and compile them with `eql_to_sql(query, session)`. `ResultLoading.from_query` automatically picks `ONE_QUERY_PER_CLASS` for polymorphic/open-class targets and reconstructs full Python graphs via `FromDataAccessObjectConversion` (with optional `selectin_loading` bulk table preloading).
4. **Dialect-Safe Teardown (`drop_database`)**: Experiment pipelines and test fixtures tear down databases containing cyclic foreign keys across SQLite, MySQL, and PostgreSQL by stripping FK constraints prior to `Base.metadata.drop_all`.

### Test-Only & Unreferenced Callables

- **Test-Only (1)** + **Inactive Framework Hook (1)**:
  - `StoredObjectBackfill.backfill` (`TEST_ONLY`, 4 test hits) and `StoredObjectBackfill.__post_init__` (`FRAMEWORK_HOOK_INACTIVE_CLASS`) — one-off migration utility for backfilling pre-`StoredObjectDAO` legacy databases, verified by tests rather than invoked in everyday runtime paths.
- **Unreferenced (29)** — predominantly SQLAlchemy and Jinja2 framework hooks invoked dynamically outside static Python call-graph resolution:
  - **15 SQLAlchemy `TypeDecorator` callbacks in `custom_types.py`** (`process_bind_param` / `process_result_value` on `TextValueType`, `NumpyScalarType`, `TypeType`, `PolymorphicEnumType`, `JSONDataType`, `DateTimeType`, `ByteArrayType`, `NumpyType`, `NumpyArrayType`) — invoked internally by SQLAlchemy at SQL bind/fetch time whenever those column types are used.
  - **7 Jinja2 template properties in `wrapped_table.py`** (`AssociationObject.table_name`/`columns`, `ExternalTable.part_class_name`/`domain_class_reference`, `WrappedTable.has_part_class`/`part_class_name`/`base_class_name`) — accessed directly from `templates/sqlalchemy_model.py.jinja` during code generation.
  - **7 remaining helpers**: `DataAccessObjectState.push_work_item` (abstract base signature), `EQLTranslator.root_condition`, `ValueStorageRule.storage` (abstract rule contract), `ORMatic.foreign_key_name`, `TypeDict.get`/`values`, and `utils.is_direct_subclass`.

## 4. Key Classes & Abstractions

| Class / Symbol | Module | Role & Key Details |
|---|---|---|
| `ORMatic` | `ormatic.py` | Build-time orchestrator (`from_package`, `make_all_tables`, `to_sqlalchemy_file`) building inheritance DAGs, open classes, part tables, and association tables. |
| `Base` / `StoredObjectDAO` | `base.py` / `stored_object.py` | Shared SQLAlchemy `DeclarativeBase` and universal polymorphic root table (`database_id`, `polymorphic_type`) unifying all workspace ORM interfaces. |
| `DataAccessObject[T]` / `PartDataAccessObject[T]` | `data_access_objects/dao.py` | Mixin bases inherited by every generated primary DAO table and secondary-base multiple-inheritance part table. |
| `AlternativeMapping[T]` | `data_access_objects/alternative_mappings.py` | Surrogate persistence base for non-table-mappable types (includes `FunctionMapping`, `ExceptionMapping`, `SymbolGraphMapping`, `WrappedInstanceMapping`). |
| `to_dao` / `ToDataAccessObjectConversion` | `data_access_objects/helper.py`, `to_dao_conversion.py` | Public entry point and iterative BFS converter serializing cyclic domain graphs, parts, and nested associations into SQLAlchemy DAOs. |
| `FromDataAccessObjectConversion` / `DomainObjectFinisher` | `data_access_objects/from_dao_conversion.py`, `domain_object_finishing.py` | Four-phase iterative DFS hydrator with topologically ordered `AlternativeMapping` resolution (`conversion_order.py`) and safe container/`__post_init__` finalization. |
| `DataAccessObjectSchema` / `CollectionShape` | `data_access_objects/schema.py`, `collection_shape.py` | Cached mapper/field conversion plans and recursive nested sequence/mapping shape descriptors driving association-table layout and two-phase container restoration. |
| `StoredObjectRowHolder` / `selectin_loading` | `data_access_objects/stored_object_row.py`, `relationship_loading.py` | SQLAlchemy session lifecycle hooks for bulk `StoredObjectDAO` inserts, batched part loading, identity-map single-relationship reads, and `O(tables)` bulk preloading. |
| `EQLTranslator` / `eql_to_sql` / `SQLAlchemyBackend` | `eql_interface.py` | Full compiler translating `krrood-eql` symbolic queries, joins, negation/exists, and aggregations into SQLAlchemy `Select` statements. |
| `ResultLoading` | `result_loading.py` | Declarative hydration policy (`RelationshipLoading`, `SubclassLoading`, `SelectedObjectRestriction`, `ResultContent`) automatically optimizing polymorphic/open-class queries. |
| `WrappedTable` / `ExternalTable` / `AssociationObject` | `wrapped_table.py` | Intermediate code-generation models rendered via `SQLAlchemyGenerator` and `templates/sqlalchemy_model.py.jinja`. |
| `FieldStorageRule` / `ValueStorageRule` / `TypeDict` | `field_storage.py`, `type_dict.py` | Mutually exclusive specificity-rule classifiers and inheritance-distance type registry governing column vs. relationship vs. JSON mapping decisions. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **35 Python files** and **487 functions/methods** (456 active, 1 test-only, 30 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.ormatic` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.ormatic._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.ormatic.base`](modules/krrood/ormatic/base.md) | [`base.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/base.py) | 1 | 0 | 0 | 0 | 0 | Defines the shared SQLAlchemy `DeclarativeBase` subclass `Base` inherited by `StoredObjectDAO` and every generated ORMatic DAO ... |
| [`krrood.ormatic.collection_shape`](modules/krrood/ormatic/collection_shape.md) | [`collection_shape.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/collection_shape.py) | 8 | 40 | 40 | 0 | 0 | Models arbitrarily nested collection annotations (lists, sets, tuples, `SortedSet`, dicts/mappings, and abstract `collections.a... |
| [`krrood.ormatic.custom_types`](modules/krrood/ormatic/custom_types.md) | [`custom_types.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/custom_types.py) | 30 | 20 | 5 | 0 | 15 | Provides SQLAlchemy `TypeDecorator` implementations for Python and NumPy types that lack native SQL column representations. Bui... |
| `krrood.ormatic.data_access_objects` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.ormatic.data_access_objects.alternative_mappings`](modules/krrood/ormatic/data_access_objects/alternative_mappings.md) | [`alternative_mappings.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py) | 3 | 11 | 11 | 0 | 0 | Defines `AlternativeMapping[T]`, the base class for surrogate persistence adapters that serialize domain types whose native str... |
| [`krrood.ormatic.data_access_objects.association_rows`](modules/krrood/ormatic/data_access_objects/association_rows.md) | [`association_rows.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/association_rows.py) | 3 | 13 | 13 | 0 | 0 | Implements `AssociationRowWriter` and `AssociationRowReader` (with `LoadedContainerPlace`) for serializing arbitrarily nested s... |
| [`krrood.ormatic.data_access_objects.base`](modules/krrood/ormatic/data_access_objects/base.md) | [`base.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py) | 2 | 5 | 4 | 0 | 1 | Defines the shared type aliases (`DomainObject`, `InstanceDict`, `WorkItemT`) and abstract conversion scaffolding (`DataAccessO... |
| [`krrood.ormatic.data_access_objects.conversion_order`](modules/krrood/ormatic/data_access_objects/conversion_order.md) | [`conversion_order.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/conversion_order.py) | 4 | 10 | 10 | 0 | 0 | Computes a valid topological conversion order for `AlternativeMapping` classes during `from_dao` hydration using `rustworkx`. C... |
| [`krrood.ormatic.data_access_objects.dao`](modules/krrood/ormatic/data_access_objects/dao.md) | [`dao.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py) | 2 | 6 | 6 | 0 | 0 | Declares `DataAccessObject[T]` (combining `ToDataAccessObjectConversion`, `FromDataAccessObjectConversion`, `StoredObjectRowHol... |
| [`krrood.ormatic.data_access_objects.domain_object_finishing`](modules/krrood/ormatic/data_access_objects/domain_object_finishing.md) | [`domain_object_finishing.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py) | 1 | 6 | 6 | 0 | 0 | Implements `DomainObjectFinisher` to execute the final post-population stages of `from_dao` conversion once all reachable domai... |
| [`krrood.ormatic.data_access_objects.from_dao`](modules/krrood/ormatic/data_access_objects/from_dao.md) | [`from_dao.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py) | 6 | 16 | 16 | 0 | 0 | Implements `FromDataAccessObjectState`, `FromDataAccessObjectWorkItem`, `ObjectInheritingFromAlternativeMapping`, and cached da... |
| [`krrood.ormatic.data_access_objects.from_dao_conversion`](modules/krrood/ormatic/data_access_objects/from_dao_conversion.md) | [`from_dao_conversion.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py) | 1 | 17 | 17 | 0 | 0 | Implements `FromDataAccessObjectConversion`, the four-phase iterative DFS engine converting a DAO graph back into domain object... |
| [`krrood.ormatic.data_access_objects.helper`](modules/krrood/ormatic/data_access_objects/helper.md) | [`helper.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py) | 0 | 11 | 11 | 0 | 0 | Provides cached lookup utilities resolving domain classes to their `DataAccessObject`, `PartDataAccessObject`, or `AlternativeM... |
| [`krrood.ormatic.data_access_objects.relationship_loading`](modules/krrood/ormatic/data_access_objects/relationship_loading.md) | [`relationship_loading.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationship_loading.py) | 1 | 4 | 4 | 0 | 0 | Optimizes SQLAlchemy relationship loading during `from_dao` object-graph reconstruction through `SessionInformationKey`, `read_... |
| [`krrood.ormatic.data_access_objects.relationships`](modules/krrood/ormatic/data_access_objects/relationships.md) | [`relationships.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/relationships.py) | 6 | 12 | 12 | 0 | 0 | Defines structured metadata descriptors for DAO relationships inspected from SQLAlchemy mappers: `AssociationDataAccessObject`,... |
| [`krrood.ormatic.data_access_objects.schema`](modules/krrood/ormatic/data_access_objects/schema.md) | [`schema.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py) | 2 | 3 | 3 | 0 | 0 | Computes and caches per-DAO-class conversion plans (`DataAccessObjectSchema` via `get_dao_schema` and `AlternativePartitionPlan... |
| [`krrood.ormatic.data_access_objects.stored_object_row`](modules/krrood/ormatic/data_access_objects/stored_object_row.md) | [`stored_object_row.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/stored_object_row.py) | 3 | 18 | 18 | 0 | 0 | Implements `StoredObjectRow`, `StoredObjectColumn`, and `StoredObjectRowHolder` to coordinate the shared `StoredObjectDAO` root... |
| [`krrood.ormatic.data_access_objects.symbol_graph_mappings`](modules/krrood/ormatic/data_access_objects/symbol_graph_mappings.md) | [`symbol_graph_mappings.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/symbol_graph_mappings.py) | 2 | 4 | 4 | 0 | 0 | Provides built-in `AlternativeMapping` implementations `SymbolGraphMapping` and `WrappedInstanceMapping` for persisting a `krro... |
| [`krrood.ormatic.data_access_objects.to_dao`](modules/krrood/ormatic/data_access_objects/to_dao.md) | [`to_dao.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py) | 2 | 4 | 4 | 0 | 0 | Defines `ToDataAccessObjectWorkItem`, `ToDataAccessObjectState`, and cached `_get_alternative_mapping_class` for breadth-first ... |
| [`krrood.ormatic.data_access_objects.to_dao_conversion`](modules/krrood/ormatic/data_access_objects/to_dao_conversion.md) | [`to_dao_conversion.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py) | 1 | 11 | 11 | 0 | 0 | Implements `ToDataAccessObjectConversion`, the iterative BFS engine transforming arbitrary Python domain object graphs (includi... |
| [`krrood.ormatic.default_type_mappings`](modules/krrood/ormatic/default_type_mappings.md) | [`default_type_mappings.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/default_type_mappings.py) | 2 | 0 | 0 | 0 | 0 | Defines the frozen `TypeMapping` dataclass and `DefaultTypeMapping` enum cataloging every default Python-to-SQLAlchemy column t... |
| [`krrood.ormatic.eql_interface`](modules/krrood/ormatic/eql_interface.md) | [`eql_interface.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py) | 20 | 80 | 79 | 0 | 1 | Implements the EQL-to-SQLAlchemy compiler and evaluator (`EQLTranslator`, `eql_to_sql`, and `SQLAlchemyBackend`) together with ... |
| [`krrood.ormatic.exceptions`](modules/krrood/ormatic/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/exceptions.py) | 13 | 22 | 22 | 0 | 0 | Defines thirteen domain-specific exceptions raised during ORM code generation, DAO conversion, schema inspection, and EQL-to-SQ... |
| [`krrood.ormatic.field_storage`](modules/krrood/ormatic/field_storage.md) | [`field_storage.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py) | 17 | 38 | 37 | 0 | 1 | Decides how `ORMatic` persists each dataclass field and each key/value inside collections using mutually exclusive `Specificity... |
| [`krrood.ormatic.helper`](modules/krrood/ormatic/helper.md) | [`helper.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py) | 2 | 4 | 4 | 0 | 0 | Introspects already-generated ORMatic interface modules so downstream packages can build on them without duplicating tables. De... |
| [`krrood.ormatic.ormatic`](modules/krrood/ormatic/ormatic.md) | [`ormatic.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py) | 2 | 30 | 29 | 0 | 1 | Implements the `ORMatic` code-generation orchestrator and `AlternativelyMaps` class-diagram edge type. Coordinates `from_packag... |
| [`krrood.ormatic.result_loading`](modules/krrood/ormatic/result_loading.md) | [`result_loading.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py) | 5 | 8 | 8 | 0 | 0 | Configures how `EQLTranslator` hydrates selected objects from the database via the frozen `ResultLoading` dataclass and four `S... |
| [`krrood.ormatic.sqlalchemy_generator`](modules/krrood/ormatic/sqlalchemy_generator.md) | [`sqlalchemy_generator.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/sqlalchemy_generator.py) | 1 | 2 | 2 | 0 | 0 | Wraps `krrood.code_generation.generator.CodeGenerator` in `SQLAlchemyGenerator` to render `ORMatic`'s `WrappedTable`, `External... |
| [`krrood.ormatic.stored_object`](modules/krrood/ormatic/stored_object.md) | [`stored_object.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object.py) | 1 | 0 | 0 | 0 | 0 | Declares `StoredObjectDAO`, the shared SQLAlchemy root table (`StoredObjectDAO`) inheriting from `Base` and `StoredObjectRow` t... |
| [`krrood.ormatic.stored_object_backfill`](modules/krrood/ormatic/stored_object_backfill.md) | [`stored_object_backfill.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py) | 2 | 8 | 6 | 1 | 1 | Implements `StoredObjectHierarchy` and `StoredObjectBackfill` to migrate legacy databases written before the shared `StoredObje... |
| [`krrood.ormatic.type_dict`](modules/krrood/ormatic/type_dict.md) | [`type_dict.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py) | 1 | 11 | 9 | 0 | 2 | Implements `TypeDict`, a mapping keyed by Python `type` objects that resolves lookups to the closest registered ancestor via `k... |
| [`krrood.ormatic.utils`](modules/krrood/ormatic/utils.md) | [`utils.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/utils.py) | 0 | 9 | 8 | 0 | 1 | Provides core ORMatic utility functions used both internally and across experiment/model packages: `create_engine` (pre-wiring ... |
| [`krrood.ormatic.wrapped_table`](modules/krrood/ormatic/wrapped_table.md) | [`wrapped_table.py`](../../../../krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py) | 7 | 64 | 57 | 0 | 7 | Models all code-generation table descriptors rendered into SQLAlchemy DAO classes: `TableLike`, `WrappedTable` (locally generat... |
<!-- END_MODULE_INDEX -->
