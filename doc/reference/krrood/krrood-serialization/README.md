[Master Index](../../README.md) / [KRROOD](../README.md)

# `krrood-serialization` — Polymorphic Dataclass & Graph JSON Serialization

## 1. Overview & Role in CRAM

`krrood-serialization` is the **universal polymorphic JSON serialization layer** of CRAM (`krrood.adapters`), enabling Python dataclasses, domain objects with custom lifecycles, enums, UUIDs, paths, NumPy arrays, SciPy sparse matrices, exceptions, and cyclic/shared object graphs to round-trip faithfully across processes, ROS 2 synchronization topics, SQLAlchemy JSON columns, disk checkpoints, and perception pipelines.

Imported by **64 distinct production files outside itself** across **13 packages** (`semantic_digital_twin` 21, `giskardpy` 7, `krrood-probabilistic-models` 7, `cramph` 6, `krrood-ormatic` 5, `robokudo` 4, `experiments` 3, `krrood-random-events` 3, `coraplex` 2, `domain_models/krrood_spatial_math` 2, `domain_models/krrood_synchronization` 2, `krrood-development-tools` 1, `krrood-symbolic-math` 1), it accounts for **320 exact cross-package production call hits** — with `from_json` (96 hits) and `to_json` (89 hits) ranking as the #1 and #3 most-called functions in all of `wg09_krrood_foundation`.

Its design enforces CRAM's serialization rule (`SerializationRules` in `AGENTS.md`):
- Every serialized composite payload embeds a `__json_type__` discriminator (`"module.ClassName"`), so `from_json` reconstructs the exact concrete subclass dynamically without requiring caller-supplied schemas.
- Plain dataclasses serialize automatically via `DataclassJSONSerializer` (respecting `JSONMetadata(serialize=False)` and `DataclassOnlyIntrospector`); domain types needing custom encoding subclass `SubclassJSONSerializer` and layer on top of `DataclassJSONSerializer` rather than hand-writing field-by-field serialization.
- Non-owning cross-references (such as kinematic frame UUIDs or statechart node IDs) avoid payload duplication via `ObjectReference`, `ReferenceWriter`, and `DeserializedObjectTracker`.

## 2. Architecture & Subsystems

`krrood-serialization` comprises **9 Python files** (**1,611 LOC**, **48 classes**, **82 callables**) organized into six focused components:

1. **Polymorphic Dispatch & Registry (`json_serializer.py`, `json_field.py`)**:
   - `JSONField` (`StrEnum`) centralizes every protocol key: `__json_type__`, `__is_class__`, `__collection_type__`, `__items__`, `keys`, and `values`.
   - `to_json(obj, **kwargs)` evaluates dispatch in strict precedence order: pass-through pre-serialized dicts with `__json_type__` -> `enum.Enum` (checked before scalars so `IntEnum`/`StrEnum` preserve enum identity) -> `LeafKind.JSON_SCALAR` primitives -> `CollectionKind.ELEMENT_SEQUENCE` sequences -> matching `ReferenceWriter` hooks in `kwargs` -> `SubclassJSONSerializer.to_json` -> Python `type` objects (`ClassJSONSerializer`) -> registered `ExternalClassJSONSerializer`.
   - `from_json(data, **kwargs)` delegates to `SubclassJSONSerializer.from_json`, passing scalars through, mapping sequences recursively, resolving `__json_type__` via `resolve_class_from_full_name`, and dispatching to `ClassJSONSerializer`, `target_cls._from_json`, or `JSONSerializableTypeRegistry().get_external_serializer(clazz=target_cls)`.
   - `JSONSerializableTypeRegistry` (`SingletonMeta`) discovers all `ExternalClassJSONSerializer[T]` subclasses via `recursive_subclasses`, returning exact matches first or the closest superclass serializer by `shortest_inheritance_path_length`.
2. **Built-In External Serializers (`json_serializer.py`, `sparse_array_json_serializer.py`)**:
   - `DataclassJSONSerializer` introspects fields via `DataclassOnlyIntrospector`, skips `JSONMetadata(serialize=False)` fields, wraps non-`list` `CollectionKind.ELEMENT_SEQUENCE` containers with `__collection_type__`/`__items__`, and reconstructs instances via `clazz(**init_kwargs)` (returning `clazz(**...)` directly for dataclasses).
   - Built-in serializers cover `dict` (preserving non-string keys via `keys`/`values` lists), `Enum`, `type` (`__is_class__`), `UUID`, `datetime.timedelta`, `datetime.timezone`, `PurePath`, `range`, `slice`, `re.Pattern`, `Exception`, `numpy.ndarray` (blocking unsupported object/structured dtypes), and `numpy.floating`.
   - `sparse_array_json_serializer.py` is an opt-in module registering `CoordinateSparseArrayJSONSerializer` (`scipy.sparse.coo_array`) and `CompressedSparseRowArrayJSONSerializer` (`scipy.sparse.csr_array`) only when imported, preserving explicitly stored zeros without forcing `scipy` imports on non-sparse consumers.
3. **Context Propagation (`keyword_argument.py`)**:
   - `SerializationKeywordArgument` allows stateful context objects (trackers, frame resolvers, reference writers) to travel invisibly through nested `to_json`/`from_json` `**kwargs` keyed by their fully qualified class name (`_keyword()`), packaged via `create_kwargs()`.
4. **Identity Tracking & Non-Owning References (`deserialized_object_tracker.py`, `object_reference.py`, `ReferenceWriter`)**:
   - `DeserializedObjectTracker[KeyType, TrackedType]` (`SerializationKeywordArgument`) preserves object identity across a JSON document: deserializers register objects via `add(key=..., tracked_object=...)` and resolve references via `get()`/`has()`, with subclassable `_has_untracked`/`_get_untracked` fallback hooks (e.g., looking up existing entities in a `World`).
   - `ObjectReference` serializes `HasID` (and optional `HasName`) objects as lightweight `<subject>_id` / `<subject>_name` fields (`write()`), while subclasses implement `resolve()` during deserialization.
   - `ReferenceWriter[ReferencedType]` (`SerializationKeywordArgument`) intercepts matching objects during `to_json` to emit references instead of full inline encodings.
5. **Shallow JSON Diffing (`json_serializer.py`)**:
   - `shallow_diff_json(before, after)` and `JSONAttributeDiff` compute and apply attribute-level deltas (`AttributeUpdate` / list additions & removals) on serialized payloads for synchronized world-state updates.
6. **Structured Exceptions (`exceptions.py`)**:
   - `JSONSerializationError` hierarchy: `MissingTypeError`, `InvalidTypeFormatError`, `UnknownModuleError`, `ClassNotFoundError`, `ClassNotSerializableError`, `ClassNotDeserializableError`, `UntrackedObjectError`, and NumPy dtype errors (`ArrayElementTypeSerializationError`, `ObjectArraySerializationError`, `StructuredArraySerializationError`).

```mermaid
flowchart LR
    subgraph Entry["Top-Level API"]
        TJ["to_json(obj, **kwargs)"]
        FJ["from_json(data, **kwargs)"]
        DIFF["shallow_diff_json / JSONAttributeDiff"]
    end

    subgraph Context["SerializationKeywordArgument Context"]
        KW["keyword_argument.py (create_kwargs / _keyword)"]
        RW["ReferenceWriter[T] (intercepts to_json)"]
        DOT["DeserializedObjectTracker[K, V] (from_kwargs / add / has / get)"]
        OREF["ObjectReference (write / resolve HasID)"]
        KW --> RW
        KW --> DOT
        OREF -. "uses tracker/resolver" .-> DOT
    end

    subgraph Dispatch["Polymorphic Dispatch & Registry"]
        SJS["SubclassJSONSerializer (to_json / from_json / _from_json)"]
        REG["JSONSerializableTypeRegistry (SingletonMeta, shortest_inheritance_path_length)"]
        RES["resolve_class_from_full_name"]
    end

    subgraph External["ExternalClassJSONSerializer[T] Built-ins"]
        DJS["DataclassJSONSerializer (DataclassOnlyIntrospector + JSONMetadata)"]
        STD["Dict, Enum, Class, UUID, Timedelta, Timezone, PurePath, Range, Slice, Pattern, Exception"]
        NUM["NumpyNDarray, NumpyFloat"]
        SPA["Opt-in SciPy Sparse (COO, CSR)"]
    end

    TJ -. "1. check ReferenceWriter" .-> RW
    TJ --> SJS
    TJ --> REG
    FJ --> SJS
    SJS --> RES
    SJS --> REG
    REG --> DJS
    REG --> STD
    REG --> NUM
    REG --> SPA
    SJS -. "kwargs propagation" .-> DOT
```

## 3. What Is Currently Used (Active Execution Paths & Workflows)

### Usage Breakdown (`manifest.json` & `repo_index.json`)

Across **82 callables** in 9 modules (**80 active**, **1 test-only**, **1 unreferenced**):
- **18** `ACTIVE_CROSS_PACKAGE` (**320 exact cross-package production call hits**)
- **43** `ACTIVE_INTRA_PACKAGE` (**113** same-package production call hits)
- **19** `ACTIVE_POLYMORPHIC_OVERRIDE` (built-in external serializers & exception message hooks)
- **1** `TEST_ONLY`
- **1** `UNREFERENCED`

### Cross-Package Consumer Distribution

| Consumer Package | Importing Prod Files | Key Call Sites & Workflows |
|---|---:|---|
| `semantic_digital_twin` | 21 | World entities (`WorldEntityWithID`, `ReferencedWorldEntity`, `Connection`, `DegreeOfFreedomVariable`), `WorldEntityWithIDKwargsTracker` (`DeserializedObjectTracker`), `WorldEntityReference` (`ObjectReference`), `AttributeUpdateModification` (`shallow_diff_json`, `JSONAttributeDiff.apply_to_list`), MuJoCo/part-finding adapters |
| `giskardpy` | 7 | ROS 2 `ActionClient`, `MotionServer`, `child_choices`, motion statechart payload and error serialization |
| `krrood-probabilistic-models` | 7 | Causal graph, probabilistic circuit, and MLflow model JSON serialization |
| `cramph` | 6 | Full statechart and incremental `StatechartChangeBlock` serialization (`Statechart.to_json`, `nodes_from_to_json`, `apply_change_block_from_json`, `StatechartNode`, `TransitionCondition`, `StatechartMapping` ORM bridge) |
| `krrood-ormatic` | 5 | Custom SQLAlchemy JSON column types and default type mappings (`custom_types.py`, `default_type_mappings.py`) |
| `robokudo` | 4 | CAS annotation/view codecs (`CameraObservationCodec`, `Open3DPointCloudJSONSerializer`, `NumpyScalarJSONSerializer`) and file writer annotators |
| `experiments` | 3 | Circuit-learning database/runner serialization and experiment persistence |
| `krrood-random-events` | 3 | `ProductAlgebra`, `Set`, and event interval serialization |
| `coraplex` | 2 | `PerceptionQuery.to_json`/`_from_json` and `MoveToReachTrainingEnvironment` backend deserialization |
| `domain_models/krrood_spatial_math` | 2 | `CartesianFrame3DReference` (`ObjectReference`) and `SpatialType` constant/symbolic JSON serialization |
| `domain_models/krrood_synchronization` | 2 | `MessageOrigin` and ROS `TopicSynchronizer` payload codecs |
| `krrood-symbolic-math` | 1 | `SymbolicMathType` expression-graph JSON codecs |

### Top Cross-Package Callables

1. `from_json` (**96** cross-pkg, **29** same-pkg, **166** test) and `to_json` (**89** cross-pkg, **27** same-pkg, **177** test) — ubiquitous entry points across CRAM.
2. `SubclassJSONSerializer.to_json` (**34** cross-pkg) and `SubclassJSONSerializer.from_json` (**12** cross-pkg) — polymorphic base hooks overridden by `StatechartNode`, `PerceptionQuery`, `SpatialType`, `WorldEntityWithID`, etc.
3. `DeserializedObjectTracker.get` (**23** cross-pkg), `from_kwargs` (**20** cross-pkg), `add` (**3** cross-pkg), and `has` (**2** cross-pkg) — identity-preserving graph reconstruction in `cramph`, `coraplex`, `semantic_digital_twin`, and `robokudo`.
4. `SerializationKeywordArgument.create_kwargs` (**19** cross-pkg) — injects trackers/writers at serialization boundaries (`Statechart.apply_change_block_from_json`, `StatechartMapping.to_domain_object`).
5. `DataclassJSONSerializer.to_json` (**5** cross-pkg) and `from_json` (**4** cross-pkg) — invoked directly by `SubclassJSONSerializer` implementations that delegate standard fields while customizing special ones.
6. `ObjectReference.write` (**4** cross-pkg), `id_key` (**4** cross-pkg), and `name_key` (**2** cross-pkg) — frame and entity reference encoding in `krrood_spatial_math` and `semantic_digital_twin`.
7. `shallow_diff_json` & `JSONAttributeDiff.apply_to_list` (**1** cross-pkg each) — live incremental attribute synchronization in `semantic_digital_twin`'s `world_modification.py`.

### Test-Only & Unreferenced Summary

- **Test-Only (1)**: `SubclassJSONSerializer.update_from_json_diff` (3 test hits) — applies a `JSONAttributeDiff` directly to a `SubclassJSONSerializer` instance in unit tests (production `semantic_digital_twin` currently applies `JSONAttributeDiff.apply_to_list` and diffs inside `AttributeUpdateModification`).
- **Unreferenced (1)**: `ObjectReference.resolve` — abstract method flagged as unreferenced by static call matching because callers invoke concrete subclass implementations (`CartesianFrame3DReference.resolve`, `WorldEntityReference.resolve`).

## 4. Key Classes & Abstractions

| Class / Function | Module | Purpose & Key Details |
|---|---|---|
| `to_json` / `from_json` | `krrood.adapters.json_serializer` | Top-level recursive polymorphic JSON encoder and decoder propagating `**kwargs` context. |
| `SubclassJSONSerializer` | `krrood.adapters.json_serializer` | Mixin for domain classes providing custom `to_json` / `_from_json` hooks with automatic `__json_type__` tagging. |
| `ExternalClassJSONSerializer[T]` | `krrood.adapters.json_serializer` | `HasGeneric[T]` extension hook for serializing third-party/stdlib classes without modifying them; auto-discovered by `JSONSerializableTypeRegistry`. |
| `DataclassJSONSerializer` | `krrood.adapters.json_serializer` | Default serializer for arbitrary Python dataclasses respecting `DataclassOnlyIntrospector`, `JSONMetadata`, and typed collection wrappers. |
| `JSONSerializableTypeRegistry` | `krrood.adapters.json_serializer` | `SingletonMeta` registry selecting the exact or closest superclass `ExternalClassJSONSerializer`. |
| `SerializationKeywordArgument` | `krrood.adapters.keyword_argument` | Base mixin for kwargs-propagated context objects keyed by fully qualified class name. |
| `DeserializedObjectTracker[K, V]` | `krrood.adapters.deserialized_object_tracker` | Deduplication and reference-resolution registry shared across nested `from_json` calls (`from_kwargs`, `add`, `has`, `get`). |
| `ObjectReference` / `ReferenceWriter[T]` | `krrood.adapters.object_reference`, `json_serializer` | Non-owning `HasID`/`HasName` reference serialization and interception hooks. |
| `JSONAttributeDiff` / `shallow_diff_json` | `krrood.adapters.json_serializer` | Shallow delta computation and list/attribute diff application for live state synchronization. |
| `JSONField` | `krrood.adapters.json_field` | `StrEnum` of reserved JSON envelope keys (`__json_type__`, `__is_class__`, `__collection_type__`, `__items__`, `keys`, `values`). |
| `CoordinateSparseArrayJSONSerializer` / `CompressedSparseRowArrayJSONSerializer` | `krrood.adapters.sparse_array_json_serializer` | Opt-in `scipy.sparse` `coo_array` and `csr_array` serializers preserving explicit zeros. |

<!-- BEGIN_MODULE_INDEX -->
## Complete Module Index

This package directory covers **9 Python files** and **82 functions/methods** (80 active, 1 test-only, 1 unreferenced).

| Module | Source | Classes | Callables | Active | Test-Only | Unref | Summary |
|---|---|---:|---:|---:|---:|---:|---|
| `krrood.adapters` *(exports/metadata only)* | [`__init__.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/__init__.py) | 0 | 0 | 0 | 0 | 0 | Package initializer / re-exports. |
| `krrood.adapters._version` *(exports/metadata only)* | [`_version.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/_version.py) | 0 | 0 | 0 | 0 | 0 | Generated package version constant. |
| [`krrood.adapters.deserialized_object_tracker`](modules/krrood/adapters/deserialized_object_tracker.md) | [`deserialized_object_tracker.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/deserialized_object_tracker.py) | 1 | 6 | 6 | 0 | 0 | Defines `DeserializedObjectTracker[KeyType, TrackedType]`, a generic `SerializationKeywordArgument` carried through nested `fro... |
| [`krrood.adapters.exceptions`](modules/krrood/adapters/exceptions.md) | [`exceptions.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/exceptions.py) | 11 | 17 | 17 | 0 | 0 | Declares the `JSONSerializationError` hierarchy of `DataclassException` subclasses covering missing or malformed `__json_type__... |
| [`krrood.adapters.json_field`](modules/krrood/adapters/json_field.md) | [`json_field.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/json_field.py) | 1 | 0 | 0 | 0 | 0 | Defines the `JSONField` `StrEnum` centralizing the structural envelope keys used by `krrood-serialization`: `TYPE` (`"__json_ty... |
| [`krrood.adapters.json_serializer`](modules/krrood/adapters/json_serializer.md) | [`json_serializer.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/json_serializer.py) | 30 | 49 | 48 | 1 | 0 | Core polymorphic JSON serialization engine for CRAM, exposing top-level `to_json()` and `from_json()` functions, the `SubclassJ... |
| [`krrood.adapters.keyword_argument`](modules/krrood/adapters/keyword_argument.md) | [`keyword_argument.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/keyword_argument.py) | 1 | 2 | 2 | 0 | 0 | Provides `SerializationKeywordArgument`, a mixin for context objects (such as `DeserializedObjectTracker` and `ReferenceWriter`... |
| [`krrood.adapters.object_reference`](modules/krrood/adapters/object_reference.md) | [`object_reference.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/object_reference.py) | 1 | 4 | 3 | 0 | 1 | Defines the abstract `ObjectReference` dataclass for serializing non-owning references to `HasID` (and optionally `HasName`) ob... |
| [`krrood.adapters.sparse_array_json_serializer`](modules/krrood/adapters/sparse_array_json_serializer.md) | [`sparse_array_json_serializer.py`](../../../../krrood/krrood-serialization/src/krrood/adapters/sparse_array_json_serializer.py) | 3 | 4 | 4 | 0 | 0 | Optional opt-in module registering `CoordinateSparseArrayJSONSerializer` (`scipy.sparse.coo_array`) and `CompressedSparseRowArr... |
<!-- END_MODULE_INDEX -->
