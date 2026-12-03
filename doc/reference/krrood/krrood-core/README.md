[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-core` — Core OOP Patterns, Class Diagrams, Symbol Graph & Source Analysis

## 1. Overview & Role in CRAM

`krrood-core` is the **lightweight structural spine of the entire CRAM monorepo**. Shipped as an independent pure-Python distribution (`dependencies`: only `typing-extensions`, `rustworkx`, and `sortedcontainers`), it is imported by **356 distinct production files** across **every workspace package** — `semantic_digital_twin` (81 files), `krrood-eql` (41), `giskardpy` (29), `krrood-probabilistic-models` (29), `robokudo` (28), `krrood-development-tools` (20), `experiments` (18), `coraplex` (15), `krrood-ormatic` (14), `krrood-probabilistic` (11), `cramph` (9), `krrood-ontomatic` (9), `krrood-rdr` (9), `krrood-code-generation` (8), `krrood-serialization` (6), `cognitive_robot_abstract_machine` (5), `domain_models/krrood_synchronization` (5), `krrood-planning` (4), `segmind` (4), `domain_models/krrood_compute_resources` (3), `domain_models/krrood_spatial_math` (3), `krrood-symbolic-math` (2), `scripts` (1), `agent_skills.py` (1), and `.claude` live-session scripts (1).

To guarantee that a plain `pip install krrood-core` imports cleanly on every platform without pulling heavy robotics or ML stacks, `krrood-core/pyproject.toml` declares a `[tool.krrood.core-boundary]` enforced by `krrood check`: core modules may import only `typing-extensions`, `rustworkx`, `numpy`, `ordered-set`, `sortedcontainers`, and the Python standard library at module level (optional integrations such as `krrood.ontomatic`'s `DescriptorAwareIntrospector` are imported lazily inside functions).

Core responsibilities provided by `krrood-core`:
- **Structured Exceptions & Singletons**: `DataclassException` (chaining `__cause__`/`__context__` as dataclass fields) and thread-safe `SingletonMeta`.
- **Reusable OOP & Dataclass Patterns**: `SubClassSafeGeneric`, `Interface`, `Mixin`/`ParameterMixin`, `FieldMetadata`/`JSONMetadata`, `DataclassFieldDescriptor`, `Role` + `RoleRegistry`, `SpecificityRankedAlternative`/`SpecificityRule`, per-owner thread-safe `memoize`/`copy_memoize`, `classproperty`, `FloatEnum`, `PathEnumeration`, `HasID`/`HasName`, `Bounds`, `HasFactoryAndKwargs`, `DataclassDeepcopyMixin`, `HashedByIdentity`, `CartesianProductByRankSum`, and `@called_positionally`.
- **Class Diagram Metamodel (`krrood.class_diagrams`)**: UML-style `ClassDiagram` over `rustworkx.PyDiGraph` capturing classes, specialized generics, inheritance, field associations, role-taker associations, `WrappedField` type resolution, `AttributeIntrospector`, `CallSignature`, `CallArguments`, `LeafKind`, `CollectionKind`, and `@factory_method` classification.
- **Process-Wide Symbol Graph (`krrood.symbol_graph`)**: Singleton `SymbolGraph` tracking live weak-referenced `Symbol` instances (`WrappedInstance`) and `PredicateClassRelation` edges for symbolic querying and reasoning.
- **AST Source & Import Analysis (`krrood.source_analysis`)**: Static `ModuleGraph` dependency discovery, lazy `DeferredImportScope` execution for `if TYPE_CHECKING:` forward references, and top-level definition/import extraction.

## 2. Architecture & Subsystems

`krrood-core` comprises **46 Python files** (**8,886 LOC**, **102 classes**, **441 callables**) organized into five tightly layered subsystems:

1. **Core Primitives & Reflection (`exceptions.py`, `singleton.py`, `bounds.py`, `utils.py`)**:
   - `DataclassException` enforces ABC abstract checks in `__post_init__` (since `BaseException.__new__` bypasses standard ABC checks), composes `error_message()` + `suggest_correction()`, normalizes `__str__`, and exposes `__cause__`/`__context__` through `CauseLink`/`ContextLink` descriptors (`raised_from`, `raised_while_handling`).
   - `SingletonMeta` serializes per-class singleton instantiation with a reentrant `RLock` and detects same-thread circular construction via `_is_being_created`.
   - `utils.py` provides `recursive_subclasses`, `shortest_inheritance_path_length`, `get_full_class_name`, `resolve_class_from_full_name`, `get_generic_type_parameters`, `own_dataclass_fields`, `get_existing_field_by_name`, filesystem-to-import-path resolution (`get_import_root_from_path`, `get_import_path_from_path`, `get_relative_import`), and `is_dynamic_class`.
2. **Design Patterns (`krrood/patterns/`, 21 modules)**:
   - **Generic & Interface Engine**: `SubClassSafeGeneric` hooks `__init_subclass__` to transitively substitute bound `TypeVar` and `TypeVarTuple` parameters (including `Unpack` flattening and cycle detection) into subclass `Field` copies and `__annotations__`, while `Interface.__new__` blocks direct instantiation of nominal interfaces and `DataclassFieldDescriptorOwner` preserves inherited descriptors across subclass field re-declarations.
   - **Metadata & Caching**: `FieldMetadata` stores type-keyed metadata (`{type(self): self}`) inside `dataclasses.field(metadata=...)`; `caching.py` implements both `weak_key_cache` (weak-keyed class memoization) and per-owner `MemoizationCache` (`memoize`, `copy_memoize`, `clear_memoization_cache`) attached to each receiver's `__dict__` with per-key `RLock` synchronization and clean `deepcopy`/`pickle` reset.
   - **Pure-Composition Roles**: `Role(Symbol, Generic[T], SubClassSafeGeneric)` wraps a `role_taker: T` with identity equality (`is`), delegates undeclared reads to `role_taker`, guards against accidental delegation of `@factory_method` constructors (`DelegatedFactoryMethodError`), rejects undeclared attribute writes (`RoleAttributeNotDeclaredError`), and registers transitively in weak-referenced `RoleRegistry`.
   - **Specificity Selection & Deferred Construction**: `SpecificityRankedAlternative` / `SpecificityRule` discover concrete subclasses and select the unique `mro_depth`-maximum winner via `sole_maximum` (raising `AmbiguousRuleError` on ties); `HasFactoryAndKwargs` validates and recursively executes deferred factory trees; `CartesianProductByRankSum` lazily iterates multi-factor products ordered by rank sum.
3. **Class Diagram Introspection (`krrood/class_diagrams/`, 13 modules)**:
   - `ClassDiagram` constructs a `rustworkx.PyDiGraph` of `WrappedClass` and `WrappedSpecializedGeneric` nodes connected by `Inheritance`, `Association`, `HasRoleTaker`, and `AssociationThroughRoleTaker` edges.
   - `WrappedField` resolves forward-referenced annotations (including `Annotated` and `TypeAliasType`) using `class_diagrams/utils.py`'s mtime- and import-generation-cached `DeferredImportScope`, classifies collections/optionals/unions/generics (`CollectionKind`, `LeafKind`), and validates runtime values (`accepts_value`, `accepts_element`).
   - `DataclassOnlyIntrospector` discovers dataclass fields (honoring `JSONMetadata` opt-in/opt-out), `CallSignature`/`CallArguments` handle memoized signature binding and structural hashing, `FactoryMethodRegistry`/`@factory_method` tag factory constructors, and `progress_report.py` streams structured JSON progress lines during large diagram builds.
4. **Symbol Graph (`krrood/symbol_graph/symbol_graph.py`)**:
   - `Symbol.__new__` automatically inserts instances (when `_cache_instances_=True` and `_persist_instance_=True`) as weak-referenced `WrappedInstance` nodes into the singleton `SymbolGraph._instance_graph` (`PyDiGraph`).
   - Maintains O(1) lookup tables (`_instance_index`, `_class_to_wrapped_instances`, `_relation_index`), exposes `get_instances_of_type`, incoming/outgoing `PredicateClassRelation` traversals, `remove_dead_instances`, `to_dot`, `SymbolGraph.clear()`, and `GarbageCollectionPause`.
5. **Source Analysis (`krrood/source_analysis/`, 3 modules)**:
   - `ModuleGraph` + `ModuleLevelImportFinder` statically map module-level runtime imports (excluding `if TYPE_CHECKING:` and function bodies) across distributions.
   - `import_scope.py` executes module-level imports into live dictionaries or lazy `DeferredImportScope` mappings.
   - `source_extraction.py` extracts sorted import lists and top-level `ExtractedDefinition` function/class source blocks with `LineSpan` metadata.

```mermaid
flowchart TB
    subgraph Foundation["Core Primitives & Reflection"]
        EXC["exceptions.py (DataclassException, CauseLink, ContextLink)"]
        SGL["singleton.py (SingletonMeta)"]
        UTL["utils.py (recursive_subclasses, get_full_class_name, generic/path helpers)"]
        BND["bounds.py (BoundsInterface, Bounds)"]
    end

    subgraph Patterns["krrood.patterns (21 Modules)"]
        SSG["SubClassSafeGeneric (TypeVar/TypeVarTuple field narrowing)"]
        INTF["Interface / Mixin / ParameterMixin / HasID / HasName"]
        DFD["DataclassFieldDescriptor & Owner"]
        FMD["FieldMetadata & JSONMetadata"]
        CACHE["caching.py (memoize, copy_memoize, weak_key_cache)"]
        SPEC["specificity_ranking.py (SpecificityRule, sole_maximum, mro_depth)"]
        ROLE["Role & RoleRegistry (weak inverse index)"]
        MISC["classproperty, called_positionally, HasFactoryAndKwargs, DataclassDeepcopyMixin, CartesianProductByRankSum"]
    end

    subgraph SourceAnalysis["krrood.source_analysis (3 Modules)"]
        IG["ModuleGraph & ModuleLevelImportFinder"]
        IS["import_scope.py (get_scope_from_imports, DeferredImportScope)"]
        SE["source_extraction.py (extract_imports_from, extract_function/class_source)"]
    end

    subgraph ClassDiag["krrood.class_diagrams (13 Modules)"]
        CD["ClassDiagram (rustworkx.PyDiGraph of WrappedClass & Relations)"]
        WF["WrappedField (lazy type resolution, CollectionKind, LeafKind)"]
        AI["AttributeIntrospector / DataclassOnlyIntrospector"]
        CS["CallSignature & CallArguments"]
        FM["FactoryMethodRegistry & @factory_method"]
        PR["progress_report.py (ClassDiagramProgress)"]
    end

    subgraph SymGraph["krrood.symbol_graph"]
        SG["SymbolGraph (SingletonMeta, PyDiGraph of WrappedInstance & PredicateClassRelation)"]
        SYM["Symbol (auto-cached weakref instances)"]
    end

    EXC --> DFD
    SSG --> INTF
    SSG --> UTL
    SSG --> CD
    ROLE --> SYM
    ROLE --> SSG
    ROLE --> FM
    CD --> WF
    CD --> AI
    CD --> FMD
    CD --> UTL
    WF --> IS
    SG --> SGL
    SG --> CD
    SG --> SYM
    IG --> UTL
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Across **441 callables** in 46 modules (**406 active**, **5 test-only**, **30 unreferenced**):
- **38** `ACTIVE_CROSS_PACKAGE` (**250 exact cross-package production call hits**, plus **356** production files importing `krrood-core` across every package in CRAM)
- **258** `ACTIVE_INTRA_PACKAGE` (**640** same-package production call hits across `krrood-*`)
- **57** `ACTIVE_POLYMORPHIC_OVERRIDE` (exception `error_message`/`suggest_correction` implementations, descriptor hooks)
- **53** `ACTIVE_FRAMEWORK_HOOK` (dunders including `__post_init__`, `__new__`, `__get__`/`__set__`, `__deepcopy__`, `__hash__`/`__eq__`)
- **5** `TEST_ONLY`
- **30** `UNREFERENCED`

### Highest-Traffic Cross-Package APIs

| Callable | Cross-Pkg Hits | Same-Pkg Hits | Test Hits | Primary Production Consumers & Workflows |
|---|---:|---:|---:|---|
| `FieldMetadata.as_dict` | 96 | 5 | 19 | `coraplex` actions (`Action`, `PlaceAction`), `cramph` (`StatechartNode`, `StatementNode`, `expanded_child_field`), `semantic_digital_twin` semantic relationships & specs |
| `called_positionally` | 46 | 12 | 37 | `coraplex` failure diagnosis, `cramph`, `giskardpy`, `semantic_digital_twin`, `.claude` live-session scripts (exempts external-caller positional methods from `krrood check`) |
| `memoize` | 31 | 18 | 12 | `semantic_digital_twin` (`CollisionManager`, `BulletCollisionDetector`, `ForwardKinematicsManager`), `giskardpy` (`BrakingProfile._solve_fastest_braking`), `krrood_synchronization` (`MessageOrigin.to_json`) |
| `recursive_subclasses` | 16 | 17 | 10 | `coraplex` Sphinx extension (`ParameterMixinMap`), `experiments` (`IsolatedBenchmarkSession`, ORMatic scalability), `krrood-serialization`, `krrood-ormatic`, `krrood-eql` |
| `get_full_class_name` | 10 | 21 | 10 | `cramph` (`StatechartNode.to_json`), `giskardpy` (`MotionServer.serialize_error`), `robokudo` CAS codecs, `semantic_digital_twin` (`MujocoEnumJSONSerializer`) |
| `clear_memoization_cache` | 10 | 3 | 2 | `semantic_digital_twin` (`ForwardKinematicsManager.on_model_change`, `CollisionManager.update_collision_matrix`, `BulletCollisionDetector.reset_cache`), `giskardpy` (`Giskard.setup`) |
| `DataclassOnlyIntrospector.discover` | 10 | 3 | 0 | `coraplex` (`Action.designator_parameter`), `semantic_digital_twin` (`HasRobotParts`, `ConnectionSpecification`, `World.add_semantic_annotation_recursively`) |
| `SymbolGraph.clear` | 7 | 0 | 6 | `experiments` (`IsolatedBenchmarkSession`, `eql_experiments/monitoring_profile.py`) isolating benchmark sessions |
| `get_generic_type_parameters` | 5 | 5 | 5 | `semantic_digital_twin` (`HasFingers`, `HasTwoFingers`, `MobileBase`, `ConnectionSpecification`, `KinematicStructureEntitySpecification`) |
| `SubClassSafeGeneric.get_generic_type_parameters` | 4 | 3 | 1 | `giskardpy` (`CommandFormat.message_type`), `semantic_digital_twin` (`LatestMessageSubscriber`, `SpatialTypeMarkerRenderer`, `GraphOfBoundingBoxes`) |
| `SubClassSafeGeneric.get_type_of_generic_parameter` | 3 | 7 | 14 | `cramph` (`ChildChooser.node_type`), `semantic_digital_twin` (`GraspStrategy.statement`, `AxisAlignedBox._corner_at`) |
| `WrappedClass.fields_with_metadata` / `WrappedField.is_many_to_many_relationship` / `type_endpoint` / `is_optional` | 6 | 32 | 19 | `semantic_digital_twin` part-finding (`PartRelationshipInspector`) and `HasSemanticRelationships` field storage |
| `sole_maximum` / `mro_depth` / `concrete_subclasses` | 3 | 13 | 7 | `cramph` (`ChildChooserAccess.chooser_for`), `semantic_digital_twin` (`CameraDistortion.get_type_for_model`), `krrood-code-generation`, `krrood-ormatic`, `krrood-eql` |
| `ClassDiagramProgress.from_line` / `is_progress_wanted` / `module_level_imports` | 3 | 3 | 6 | Root `cognitive_robot_abstract_machine` ORM generation orchestrator (`orm_generation.py`, `orm_interfaces.py`) |

### Active Live Workflows Powered by `krrood-core`

1. **Class-Creation Type Narrowing & Nominal Interfaces**: Every time a parameterized domain class (such as `ChildChooser[T]`, `GraspStrategy[T]`, `Role[T]`, or `SourceEmitter[T]`) is subclassed with a concrete type argument, `SubClassSafeGeneric.__init_subclass__` automatically resolves substitutions across the MRO and narrows inherited dataclass `Field` types and `__annotations__`, enabling ORMatic, JSON serialization, and EQL to inspect exact concrete field types.
2. **Hot-Path Kinematics & Collision Memoization**: `semantic_digital_twin` and `giskardpy` decorate expensive kinematics/collision queries with `@memoize` and `@copy_memoize`, invalidating per-instance caches atomically via `clear_memoization_cache(self)` on world model mutations.
3. **ORM & Schema Generation Pipeline**: `ClassDiagram` (fed by `classes_of_package`, `WrappedField`, `DeferredImportScope`, and `ClassDiagramProgress`) builds the complete UML class graph consumed by `krrood-ormatic` and `scripts/regenerate_all_orm.py` across all 7 workspace ORM interfaces.
4. **Static Core-Boundary & CI Analysis**: `krrood.source_analysis.import_graph.ModuleGraph` powers `krrood-development-tools`'s `CoreBoundaryChecker` and CI affected-test selection.

### Test-Only & Unreferenced Summary

- **Test-Only (5)**:
  - `extract_imports_from` (14 test hits) — AST import extraction helper exercised in source-analysis tests.
  - `Role.has_role` (9 test hits) and `@factory_method` / `WrappedClass.factory_methods` (5 test hits) — role membership predicate and explicit factory-method marker verified in `krrood-core` tests (production code currently uses implicit `is_factory_method` classification and `Role.roles_for` / `RoleRegistry`).
  - `SubClassSafeGeneric._substitutions_bind_a_concrete_type` (3 test hits) — helper distinguishing concrete bindings from type-variable renames.
- **Unreferenced (30)**:
  - **Framework/protocol hooks called indirectly by Python or Graphviz**: `classproperty.__isabstractmethod__` (read by `abc.ABCMeta`), `PathEnumeration.with_segments` (called internally by `pathlib.Path` `/` operations), and `PredicateClassRelation.color` / `WrappedInstance.color` (read dynamically during DOT export).
  - **Dormant `ClassDiagram` & `WrappedField` query helpers (21)**: Graph/field introspection accessors such as `ClassDiagram.ensure_wrapped_class`, `get_common_role_taker_associations`, `get_incoming_associations_with_condition`, `get_neighbors_with_relation_type`, `get_outgoing_neighbors_with_relation_type`, `get_roles_of_class`, `inheritance_subgraph_without_unreachable_nodes`, `role_takers`, `wrapped_classes_of_inheritance_subgraph_in_topological_order`, `Association.many_to_many`, `WrappedClass.own_fields`, `WrappedClass.name_with_entire_path`, `WrappedField._find_class_by_name`, `is_collection_of_builtins`, `is_collection_of_types`, `is_enum`, `is_many_to_one_relationship`, `is_required`, `FactoryMethodRegistry.names_for`, and `get_class_unique_name`.
  - **Other dormant helpers (5)**: `Role.get_root_role_taker_type`, `Role.role_taker_roles`, `SymbolGraph.get_incoming_relations_with_type`, `SymbolGraph.get_outgoing_relations_with_type`, and `get_default_values_for_dataclass`.

## 4. Key Classes & Abstractions

| Class / Symbol | Module | Purpose & Key Details |
|---|---|---|
| `DataclassException` | `krrood.exceptions` | Abstract base for all CRAM custom exceptions; forces `error_message()` and `suggest_correction()`, checks `__abstractmethods__` in `__post_init__`, and exposes `__cause__`/`__context__` as dataclass fields via `CauseLink`/`ContextLink`. |
| `SingletonMeta` | `krrood.singleton` | Thread-safe singleton metaclass with `RLock`, circular-construction detection, and `clear_instance()`. |
| `SubClassSafeGeneric` | `krrood.patterns.subclass_safe_generic` | Generic field-narrowing engine handling `TypeVar`, `TypeVarTuple`, `Unpack`, transitive substitutions, and `get_type_of_generic_parameter()`. |
| `Interface` / `Mixin` / `ParameterMixin` | `krrood.patterns.interface`, `mixin` | Nominal interface guard (`Interface.__new__` forbids direct instantiation) and behavior/parameter mixin markers. |
| `DataclassFieldDescriptor` / `DataclassFieldDescriptorOwner` | `krrood.patterns.dataclass_field_descriptor` | Standard descriptor base (`read`/`write`) for externally stored dataclass fields preserved across subclass re-declarations. |
| `FieldMetadata` / `JSONMetadata` | `krrood.patterns.field_metadata` | Type-keyed metadata attachment (`as_dict`, `of_field`, `of_wrapped_field`) for dataclass `field(metadata=...)`. |
| `MemoizationCache` / `memoize` / `copy_memoize` / `weak_key_cache` | `krrood.patterns.caching` | Per-owner thread-safe caching (with `RLock` per key, frozen-dataclass support, `deepcopy`/`pickle` reset) and weak-keyed class memoization. |
| `Role` / `RoleRegistry` | `krrood.patterns.role`, `role_registry` | Pure-composition role delegation with strict identity, factory-method guarding, write protection, and weak-referenced transitive taker-to-role indexing. |
| `SpecificityRankedAlternative` / `SpecificityRule` | `krrood.patterns.specificity_ranking` | Open-closed rule family selecting the unique `mro_depth`-highest applicable subclass and raising `AmbiguousRuleError` on ties. |
| `ClassDiagram` / `WrappedClass` / `WrappedField` | `krrood.class_diagrams` | `rustworkx.PyDiGraph` UML metamodel with lazy forward-ref type resolution, collection/optional/relationship analysis, and DOT export. |
| `SymbolGraph` / `Symbol` / `WrappedInstance` / `PredicateClassRelation` | `krrood.symbol_graph.symbol_graph` | Singleton weak-referenced runtime instance and predicate-relation graph backing symbolic reasoning and EQL queries. |
| `ModuleGraph` / `DeferredImportScope` | `krrood.source_analysis` | Static runtime import graph and lazy `TYPE_CHECKING` import execution scope. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **46 Python files** and **441 functions/methods** (406 active, 5 test-only, 30 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-core/src/krrood/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.bounds`](modules/krrood/bounds.md) | [`bounds.py`](../../../../krrood/krrood-core/src/krrood/bounds.py) | 2 | 0 | 0 | 0 | 0 | Defines the generic axis-aligned region abstractions `BoundsInterface[T]` (an `Interface` combining `Generic[T]` and `SubClassS... |
| `krrood.class_diagrams` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.class_diagrams.attribute_introspector`](modules/krrood/class_diagrams/attribute_introspector.md) | [`attribute_introspector.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/attribute_introspector.py) | 3 | 5 | 5 | 0 | 0 | Defines the attribute discovery strategy used by `ClassDiagram`, `DataclassJSONSerializer`, `coraplex`, and `semantic_digital_t... |
| [`krrood.class_diagrams.call_arguments`](modules/krrood/class_diagrams/call_arguments.md) | [`call_arguments.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/call_arguments.py) | 1 | 6 | 6 | 0 | 0 | Implements the frozen `CallArguments` dataclass bundling positional and keyword arguments of a call with structural equality an... |
| [`krrood.class_diagrams.call_signature`](modules/krrood/class_diagrams/call_signature.md) | [`call_signature.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/call_signature.py) | 1 | 6 | 6 | 0 | 0 | Provides the frozen `CallSignature` dataclass wrapping `inspect.Signature` with memoized construction (`from_callable`), full a... |
| [`krrood.class_diagrams.class_diagram`](modules/krrood/class_diagrams/class_diagram.md) | [`class_diagram.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py) | 9 | 79 | 65 | 1 | 13 | Core UML-style metamodel engine of CRAM (`ClassDiagram`, `WrappedClass`, `WrappedSpecializedGeneric`, `ClassRelation`, `Inherit... |
| [`krrood.class_diagrams.collection_kind`](modules/krrood/class_diagrams/collection_kind.md) | [`collection_kind.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/collection_kind.py) | 2 | 3 | 3 | 0 | 0 | Defines `CollectionKind` (`ELEMENT_SEQUENCE` = `list`, `tuple`, `set`, `frozenset`, `SortedSet`; `MAPPING` = `dict`), `AnyColle... |
| [`krrood.class_diagrams.exceptions`](modules/krrood/class_diagrams/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/exceptions.py) | 7 | 14 | 14 | 0 | 0 | Declares seven `DataclassException` classes for class-diagram introspection and reflection: `ClassIsUnMappedInClassDiagram`, `F... |
| [`krrood.class_diagrams.factory_method_registry`](modules/krrood/class_diagrams/factory_method_registry.md) | [`factory_method_registry.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/factory_method_registry.py) | 1 | 3 | 2 | 0 | 1 | Implements the `FactoryMethodRegistry` singleton storing a `WeakKeyDictionary[type, set[str]]` mapping declaring classes to exp... |
| [`krrood.class_diagrams.leaf_kind`](modules/krrood/class_diagrams/leaf_kind.md) | [`leaf_kind.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/leaf_kind.py) | 1 | 0 | 0 | 0 | 0 | Defines the `LeafKind` enum partitioning scalar leaf types recognized by `krrood`: `JSON_SCALAR` (`int`, `float`, `str`, `bool`... |
| [`krrood.class_diagrams.method_classifier`](modules/krrood/class_diagrams/method_classifier.md) | [`method_classifier.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/method_classifier.py) | 1 | 7 | 6 | 1 | 0 | Classifies factory classmethods via `FactoryMethodMarker` (a descriptor enforcing placement above `@classmethod` and registerin... |
| [`krrood.class_diagrams.mocking`](modules/krrood/class_diagrams/mocking.md) | [`mocking.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/mocking.py) | 2 | 1 | 1 | 0 | 0 | Provides lightweight base markers `MockedModule` and `MockedClass` (whose `__new__` always raises `MockedClassInstantiationErro... |
| [`krrood.class_diagrams.progress_report`](modules/krrood/class_diagrams/progress_report.md) | [`progress_report.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/progress_report.py) | 3 | 4 | 4 | 0 | 0 | Implements structured stdout progress reporting (`ClassDiagramProgress`, `ProgressEnvironmentVariable`, `is_progress_wanted()`,... |
| [`krrood.class_diagrams.utils`](modules/krrood/class_diagrams/utils.md) | [`utils.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/utils.py) | 3 | 20 | 19 | 0 | 1 | Type-hint and module inspection toolkit backing `ClassDiagram` and downstream tools (`classes_of_module`, `classes_of_package`,... |
| [`krrood.class_diagrams.wrapped_field`](modules/krrood/class_diagrams/wrapped_field.md) | [`wrapped_field.py`](../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py) | 2 | 41 | 35 | 0 | 6 | Implements `WrappedField` and `TypeResolutionError`, wrapping a dataclass `Field` with lazy type-hint resolution (`resolved_typ... |
| [`krrood.exceptions`](modules/krrood/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-core/src/krrood/exceptions.py) | 15 | 28 | 28 | 0 | 0 | Establishes CRAM's repository-wide structured exception hierarchy rooted at `DataclassException` (combining `Exception`, the `C... |
| `krrood.patterns` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-core/src/krrood/patterns/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.patterns.caching`](modules/krrood/patterns/caching.md) | [`caching.py`](../../../../krrood/krrood-core/src/krrood/patterns/caching.py) | 3 | 18 | 18 | 0 | 0 | Provides two memory-safe memoization mechanisms tailored to CRAM's object and class hierarchies: `weak_key_cache` (a single-arg... |
| [`krrood.patterns.called_positionally`](modules/krrood/patterns/called_positionally.md) | [`called_positionally.py`](../../../../krrood/krrood-core/src/krrood/patterns/called_positionally.py) | 0 | 1 | 1 | 0 | 0 | Provides the zero-overhead `@called_positionally` identity decorator marking methods that external frameworks or Python itself ... |
| [`krrood.patterns.cartesian_product`](modules/krrood/patterns/cartesian_product.md) | [`cartesian_product.py`](../../../../krrood/krrood-core/src/krrood/patterns/cartesian_product.py) | 1 | 5 | 5 | 0 | 0 | Implements `CartesianProductByRankSum`, a lazy Cartesian product iterator over arbitrary `factors` (including one-shot generato... |
| [`krrood.patterns.classproperty`](modules/krrood/patterns/classproperty.md) | [`classproperty.py`](../../../../krrood/krrood-core/src/krrood/patterns/classproperty.py) | 1 | 3 | 2 | 0 | 1 | Implements the generic `classproperty[T]` descriptor allowing class-level read-only constants and computed attributes to be acc... |
| [`krrood.patterns.dataclass_deep_copy`](modules/krrood/patterns/dataclass_deep_copy.md) | [`dataclass_deep_copy.py`](../../../../krrood/krrood-core/src/krrood/patterns/dataclass_deep_copy.py) | 2 | 1 | 1 | 0 | 0 | Provides `DeepCopyOfField` (`SHARED`) and `DataclassDeepcopyMixin(Mixin, Interface)` for dataclasses that must be deep-copied b... |
| [`krrood.patterns.dataclass_field_descriptor`](modules/krrood/patterns/dataclass_field_descriptor.md) | [`dataclass_field_descriptor.py`](../../../../krrood/krrood-core/src/krrood/patterns/dataclass_field_descriptor.py) | 2 | 7 | 7 | 0 | 0 | Implements the standardized descriptor pattern for dataclass fields backed by external or computed storage: abstract `Dataclass... |
| [`krrood.patterns.exceptions`](modules/krrood/patterns/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-core/src/krrood/patterns/exceptions.py) | 7 | 14 | 14 | 0 | 0 | Declares seven `DataclassException` subclasses raised by `krrood.patterns` primitives: `DelegatedFactoryMethodError` and `RoleA... |
| [`krrood.patterns.factory_and_kwargs`](modules/krrood/patterns/factory_and_kwargs.md) | [`factory_and_kwargs.py`](../../../../krrood/krrood-core/src/krrood/patterns/factory_and_kwargs.py) | 1 | 8 | 8 | 0 | 0 | Defines the generic `HasFactoryAndKwargs[T]` dataclass mixin representing deferred recursive object construction via `_factory_... |
| [`krrood.patterns.field_metadata`](modules/krrood/patterns/field_metadata.md) | [`field_metadata.py`](../../../../krrood/krrood-core/src/krrood/patterns/field_metadata.py) | 2 | 3 | 3 | 0 | 0 | Defines `FieldMetadata`, the base class for type-keyed dataclass `field(metadata=...)` descriptors, alongside `JSONMetadata(ser... |
| [`krrood.patterns.float_enumeration`](modules/krrood/patterns/float_enumeration.md) | [`float_enumeration.py`](../../../../krrood/krrood-core/src/krrood/patterns/float_enumeration.py) | 1 | 0 | 0 | 0 | 0 | Defines `FloatEnum(float, ReprEnum)`, a numeric enumeration base class mirroring `IntEnum` and `StrEnum` for floating-point con... |
| [`krrood.patterns.has_generic`](modules/krrood/patterns/has_generic.md) | [`has_generic.py`](../../../../krrood/krrood-core/src/krrood/patterns/has_generic.py) | 1 | 3 | 3 | 0 | 0 | Implements `HasGeneric[T]`, a lightweight generic base class providing `lru_cache`-memoized `original_class()` (extracting the ... |
| [`krrood.patterns.hashed_by_identity`](modules/krrood/patterns/hashed_by_identity.md) | [`hashed_by_identity.py`](../../../../krrood/krrood-core/src/krrood/patterns/hashed_by_identity.py) | 1 | 1 | 1 | 0 | 0 | Defines the `HashedByIdentity(Mixin)` base class overriding `__hash__` to return `id(self)` so mutable objects remain hashable ... |
| [`krrood.patterns.identifier_and_name`](modules/krrood/patterns/identifier_and_name.md) | [`identifier_and_name.py`](../../../../krrood/krrood-core/src/krrood/patterns/identifier_and_name.py) | 2 | 0 | 0 | 0 | 0 | Declares two foundational identity interfaces: `HasID(Mixin, Interface)` specifying a unique `id: UUID` attribute for non-ownin... |
| [`krrood.patterns.interface`](modules/krrood/patterns/interface.md) | [`interface.py`](../../../../krrood/krrood-core/src/krrood/patterns/interface.py) | 1 | 2 | 2 | 0 | 0 | Defines `Interface(ABC)`, CRAM's explicit nominal interface marker replacing `typing.Protocol` (which is banned by `krrood chec... |
| [`krrood.patterns.mixin`](modules/krrood/patterns/mixin.md) | [`mixin.py`](../../../../krrood/krrood-core/src/krrood/patterns/mixin.py) | 2 | 0 | 0 | 0 | 0 | Declares the `Mixin(ABC)` marker for behavior-only mixin classes and the `@dataclass(eq=False, repr=False, kw_only=True)` `Para... |
| [`krrood.patterns.path_enumeration`](modules/krrood/patterns/path_enumeration.md) | [`path_enumeration.py`](../../../../krrood/krrood-core/src/krrood/patterns/path_enumeration.py) | 1 | 3 | 2 | 0 | 1 | Implements `PathEnumeration(Path, ReprEnum)`, an enumeration whose members are `pathlib.Path` instances that participate in `/`... |
| [`krrood.patterns.role`](modules/krrood/patterns/role.md) | [`role.py`](../../../../krrood/krrood-core/src/krrood/patterns/role.py) | 1 | 19 | 16 | 1 | 2 | Implements CRAM's pure-composition Role design pattern via `Role(Symbol, Generic[T], SubClassSafeGeneric)`. A `Role` wraps an u... |
| [`krrood.patterns.role_registry`](modules/krrood/patterns/role_registry.md) | [`role_registry.py`](../../../../krrood/krrood-core/src/krrood/patterns/role_registry.py) | 1 | 3 | 3 | 0 | 0 | Implements `RoleRegistry`, the runtime inverse index mapping each role taker's `id(role_taker)` to weak references of all `Role... |
| [`krrood.patterns.specificity_ranking`](modules/krrood/patterns/specificity_ranking.md) | [`specificity_ranking.py`](../../../../krrood/krrood-core/src/krrood/patterns/specificity_ranking.py) | 2 | 10 | 10 | 0 | 0 | Provides domain-agnostic specificity-ranked selection primitives (`maxima`, `sole_maximum`, `mro_depth`, `concrete_subclasses`)... |
| [`krrood.patterns.subclass_safe_generic`](modules/krrood/patterns/subclass_safe_generic.md) | [`subclass_safe_generic.py`](../../../../krrood/krrood-core/src/krrood/patterns/subclass_safe_generic.py) | 1 | 14 | 13 | 1 | 0 | Implements `SubClassSafeGeneric(ABC)`, the metaprogramming engine that automatically narrows inherited dataclass field types an... |
| [`krrood.singleton`](modules/krrood/singleton.md) | [`singleton.py`](../../../../krrood/krrood-core/src/krrood/singleton.py) | 1 | 2 | 2 | 0 | 0 | Provides `SingletonMeta`, a thread-safe metaclass enforcing one instance per class via a reentrant `_construction_lock` (`threa... |
| `krrood.source_analysis` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-core/src/krrood/source_analysis/__init__.py) | 0 | 0 | 0 | 0 | 0 | Reading and analysing Python source code without running it. |
| [`krrood.source_analysis.import_graph`](modules/krrood/source_analysis/import_graph.md) | [`import_graph.py`](../../../../krrood/krrood-core/src/krrood/source_analysis/import_graph.py) | 4 | 10 | 10 | 0 | 0 | Implements static import-dependency graph analysis over Python source trees: `PythonSourceFile`, `ModuleLevelImportFinder` (an ... |
| [`krrood.source_analysis.import_scope`](modules/krrood/source_analysis/import_scope.md) | [`import_scope.py`](../../../../krrood/krrood-core/src/krrood/source_analysis/import_scope.py) | 2 | 19 | 19 | 0 | 0 | Builds runtime name-binding scopes by parsing a Python file, source string, or AST and executing its module-level imports (`get... |
| [`krrood.source_analysis.source_extraction`](modules/krrood/source_analysis/source_extraction.md) | [`source_extraction.py`](../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py) | 3 | 11 | 10 | 1 | 0 | Provides AST-based extraction of import statements (`extract_imports_from` with library exclusion and optional relative-to-abso... |
| `krrood.symbol_graph` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-core/src/krrood/symbol_graph/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| [`krrood.symbol_graph.symbol_graph`](modules/krrood/symbol_graph/symbol_graph.md) | [`symbol_graph.py`](../../../../krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py) | 6 | 41 | 37 | 0 | 4 | Implements CRAM's process-wide symbolic object and relation registry (`Symbol`, `WrappedInstance`, `PredicateClassRelation`, `S... |
| [`krrood.utils`](modules/krrood/utils.md) | [`utils.py`](../../../../krrood/krrood-core/src/krrood/utils.py) | 0 | 26 | 25 | 0 | 1 | Standard-library reflection and path-resolution utilities shared across `krrood` and higher-level CRAM packages: subclass trave... |
<!-- END_MODULE_INDEX -->
