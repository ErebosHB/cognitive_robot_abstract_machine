[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.helper`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py) (285 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 0 classes, 11 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Provides cached lookup utilities resolving domain classes to their `DataAccessObject`, `PartDataAccessObject`, or `AlternativeMapping` subclasses (`get_data_access_object_class`, `get_mapping_data_access_object_class`, `get_part_class`, `get_alternative_mapping`, `clear_dao_lookup_caches`) and the primary public persistence entry point `to_dao`. Handles `__main__`/`__mp_main__` entry-point class reloading via file-and-qualname matching (`_same_domain_class`) and bare-to-parametrized generic leaf resolution (`_get_concrete_generic_subclass`).

> **Module docstring:** Looks up the data access object class and alternative mapping of a class.

## Contents

- **Top-Level Functions:** [`_same_domain_class`](#_same_domain_class), [`_get_clazz_by_original_clazz`](#_get_clazz_by_original_clazz), [`_maps_parametrization_of`](#_maps_parametrization_of), [`_get_concrete_generic_subclass`](#_get_concrete_generic_subclass), [`get_mapping_data_access_object_class`](#get_mapping_data_access_object_class), [`_resolve_alternative_mapping`](#_resolve_alternative_mapping), [`get_data_access_object_class`](#get_data_access_object_class), [`get_part_class`](#get_part_class), [`clear_dao_lookup_caches`](#clear_dao_lookup_caches), [`get_alternative_mapping`](#get_alternative_mapping), [`to_dao`](#to_dao)

## Top-Level Functions

### `_same_domain_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L24-L57`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L24-L57) (34 LOC)

```python
def _same_domain_class(candidate: type, original_clazz: type) -> bool
```

**Explanation:** Determines whether a DAO's mapped `candidate` class equals `original_clazz`, accounting for Python script (`__main__`) and multiprocessing `spawn` worker (`__mp_main__`) re-execution. Returns `True` immediately on equality, otherwise checks whether either module is `__main__` or `__mp_main__` and falls back to comparing `__qualname__` and `inspect.getfile(...)` so two genuinely different modules with matching class names are never conflated.

**Contract (Docstring):** Whether *candidate* is the domain class a DAO subclass was mapped against, allowing
for one of the two to have been loaded as a process's entry point.

A module run as a script's or `-m`'s entry point executes under the name
`__main__`. The `spawn` multiprocessing start method then re-executes that same
module in every worker it starts, under the name `__mp_main__` -- a synthetic name
CPython uses precisely to keep this reload from colliding with a worker's own,
separate `__main__`. Either way, a class the module defines is a distinct object
there from the one obtained by importing the module normally elsewhere in the same
process, even though both come from the same class body. Plain identity comparison
would then treat whichever one is not *original_clazz* as an unmapped class, so this
falls back to matching by defining file and qualified name -- but only when one side
was loaded under one of those two entry-point names, so two classes that merely
share a name in genuinely different modules are never conflated.

**Parameters:**
- `candidate`: `type` — A candidate class found while searching DAO subclasses.
- `original_clazz`: `type` — The domain class being resolved.

**Returns:** `bool` — Whether they are the same domain class.

**Implementation Details:**
- Key calls: `inspect.getfile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:76 (_get_clazz_by_original_clazz)`

### `_get_clazz_by_original_clazz`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L61-L80`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L61-L80) (20 LOC)

```python
@lru_cache(maxsize=None)
def _get_clazz_by_original_clazz(base_clazz: type, original_clazz: type, excluded_clazz: type | None=None) -> type | None
```

**Explanation:** Find a subclass that maps to a specific domain class.

**Parameters:**
- `base_clazz`: `type` — The base class to search from.
- `original_clazz`: `type` — The domain class to match.
- `excluded_clazz`: `type | None` = `None` — A subclass of *base_clazz* whose subclasses never match.

**Returns:** `type | None` — The matching subclass or None.

**Implementation Details:**
- Key calls: `recursive_subclasses`, `issubclass`, `_same_domain_class`, `subclass.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:161 (get_mapping_data_access_object_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:203 (get_data_access_object_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:233 (get_part_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:244 (clear_dao_lookup_caches)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:266 (get_alternative_mapping)`

### `_maps_parametrization_of`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L83-L96`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L83-L96) (14 LOC)

```python
def _maps_parametrization_of(dao_clazz: type, generic_clazz: type) -> bool
```

**Explanation:** Check whether a DAO class maps a parametrization of a bare generic class.

**Parameters:**
- `dao_clazz`: `type` — The candidate DAO class.
- `generic_clazz`: `type` — The bare generic domain class.

**Returns:** `bool` — True if the DAO maps a parametrization (e.g. `C[float]`) of `generic_clazz`.

**Implementation Details:**
- Key calls: `get_origin`, `dao_clazz.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:126 (_get_concrete_generic_subclass)`

### `_get_concrete_generic_subclass`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L100-L138`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L100-L138) (39 LOC)

```python
@lru_cache(maxsize=None)
def _get_concrete_generic_subclass(base_dao: type[DataAccessObject], original_clazz: type) -> type[DataAccessObject] | None
```

**Explanation:** Resolves a bare generic domain class (such as `DerivativeMap`) mapped to an empty polymorphic base DAO to its unique concrete parametrized leaf DAO subclass (such as `DerivativeMap[float]`), if one exists. Inspects `recursive_subclasses(base_dao)` for subclasses matching `_maps_parametrization_of`, filters to leaves with no further parametrized descendants, and returns the leaf only when unambiguous (`len == 1`).

**Contract (Docstring):** Find the unique concrete DAO subclass for a bare generic domain class.

A bare generic domain class (for example `DerivativeMap`) maps to an empty
polymorphic base DAO, while its parametrizations (for example
`DerivativeMap[float]`) map to concrete data-bearing leaf DAOs. A runtime instance
of the bare generic carries no type argument, so it must be persisted through such a
concrete leaf.

**Parameters:**
- `base_dao`: `type[DataAccessObject]` — The DAO resolved for the bare generic class.
- `original_clazz`: `type` — The bare generic domain class.

**Returns:** `type[DataAccessObject] | None` — The unique concrete leaf subclass DAO, or None when `original_clazz` is not a bare generic, `base_dao` already maps a parametrization, or the leaf is ambiguous.

**Implementation Details:**
- Key calls: `len`, `any`, `issubclass`, `recursive_subclasses`, `_maps_parametrization_of`, `get_origin`, `base_dao.original_class`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:217 (get_data_access_object_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:245 (clear_dao_lookup_caches)`

### `get_mapping_data_access_object_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L142-L165`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L142-L165) (24 LOC)

```python
@lru_cache(maxsize=None)
def get_mapping_data_access_object_class(original_clazz: type) -> type[DataAccessObject] | None
```

**Explanation:** Retrieve the DAO class that maps a domain class itself.

Its table holds the rows of the objects of the domain class and of all its mapped
subclasses, so a query for the domain class selects from it.

**Parameters:**
- `original_clazz`: `type` — The domain class.

**Returns:** `type[DataAccessObject] | None` — The DAO class mapping the domain class, or None.

**Implementation Details:**
- Key calls: `_get_clazz_by_original_clazz`, `_resolve_alternative_mapping`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:196 (get_data_access_object_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:246 (clear_dao_lookup_caches)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:375 (AttributeChainResolver.extract_base_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:690 (EQLTranslator._require_dao_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:888 (EQLTranslator._find_dao_in_expression)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:1290 (EQLTranslator._handle_attribute_equality_join)` (+2 more)
- Test references: `test/krrood_test/test_ormatic/test_multiple_inheritance.py:561 (test_a_limited_query_loads_the_objects_it_selected_when_joining_its_selection)`

### `_resolve_alternative_mapping`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L168-L177`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L168-L177) (10 LOC)

```python
def _resolve_alternative_mapping(original_clazz: type) -> type
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `original_clazz`: `type` — A domain class.

**Returns:** `type` — The alternative mapping that stores the domain class, if one does, and the domain class otherwise.

**Implementation Details:**
- Key calls: `get_alternative_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:163 (get_mapping_data_access_object_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:199 (get_data_access_object_class)`

### `get_data_access_object_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L181-L221`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L181-L221) (41 LOC)

```python
@lru_cache(maxsize=None)
def get_data_access_object_class(original_clazz: type, expected_type: type | None=None) -> type[DataAccessObject] | None
```

**Explanation:** Cached lookup resolving a domain class `original_clazz` (and optional relationship `expected_type`) to the concrete `DataAccessObject` subclass used for persistence. Prefers `expected_type`'s DAO when `mapped_clazz == get_origin(expected_type)` (more specific parametrized generic), otherwise resolves the most specific polymorphic DAO (upgrading bare generics via `_get_concrete_generic_subclass`), falling back to `expected_dao` if no direct mapping exists. Used both internally and cross-package.

**Contract (Docstring):** Retrieve the DAO class for a domain class.

**Parameters:**
- `original_clazz`: `type` — The domain class.
- `expected_type`: `type | None` = `None` — The expected domain type (from relationship).

**Returns:** `type[DataAccessObject] | None` — The corresponding DAO class or None.

**Implementation Details:**
- Key calls: `_get_concrete_generic_subclass`, `get_origin`, `_get_clazz_by_original_clazz`, `_resolve_alternative_mapping`, `get_mapping_data_access_object_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 7, dynamic: 0, tests: 10)
- Cross-package callers: `experiments/src/experiments/confidence_aware_eql/confidence_model.py:86 (_build_grounding_query)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:143 (PartDataAccessObject.type_column_key)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:247 (clear_dao_lookup_caches)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:281 (to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:388 (ToDataAccessObjectConversion._get_or_queue_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:550 (DomainValueExtractor.extract_from_variable)`, `krrood/krrood-probabilistic/src/krrood/parametrization/feature_extraction/feature_extractor.py:122 (FeatureExtractor._data_access_object_class_of)` (+1 more)
- Test references: `test/coraplex_test/test_orm/test_ormatic_designator.py:100 (test_actions_of_every_shape_are_stored_as_actions)`, `test/cramph_test/test_orm/test_orm.py:238 (test_rviz_visualization_has_no_table)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:362 (test_dao_lookup_recovers_after_late_dao_definition)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:367 (test_dao_lookup_recovers_after_late_dao_definition)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:391 (test_bare_generic_resolves_to_unique_concrete_subclass)` (+5 more)

### `get_part_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L225-L233`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L225-L233) (9 LOC)

```python
@lru_cache(maxsize=None)
def get_part_class(original_clazz: type) -> type | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `original_clazz`: `type` — A domain class.

**Returns:** `type | None` — The part class holding rows of the domain class's table for objects of other classes, which only an open class has; None for a closed class.

**Implementation Details:**
- Key calls: `_get_clazz_by_original_clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:249 (clear_dao_lookup_caches)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/schema.py:160 (_part_classes)`, `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:718 (EQLTranslator._translate_entity)`, `krrood/krrood-ormatic/src/krrood/ormatic/result_loading.py:198 (ResultLoading._selects_several_classes)`

### `clear_dao_lookup_caches`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L236-L249`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L236-L249) (14 LOC)

```python
def clear_dao_lookup_caches() -> None
```

**Explanation:** Clear all caches that map domain classes to DAO classes.

This has to be called whenever a new DataAccessObject or AlternativeMapping subclass
is created, since previously failed lookups (cached as None) would otherwise stay
stale forever.

**Returns:** `None`

**Implementation Details:**
- Key calls: `get_part_class.cache_clear`, `get_alternative_mapping.cache_clear`, `get_data_access_object_class.cache_clear`, `get_mapping_data_access_object_class.cache_clear`, `_get_concrete_generic_subclass.cache_clear`, `_get_clazz_by_original_clazz.cache_clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:40 (AlternativeMapping.__init_subclass__)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:58 (DataAccessObject.__init_subclass__)`

### `get_alternative_mapping`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L253-L266`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L253-L266) (14 LOC)

```python
@lru_cache(maxsize=None)
def get_alternative_mapping(original_clazz: type) -> type[AlternativeMapping] | None
```

**Explanation:** Retrieve the alternative mapping for a domain class.

**Parameters:**
- `original_clazz`: `type` — The domain class.

**Returns:** `type[AlternativeMapping] | None` — The corresponding alternative mapping or None.

**Implementation Details:**
- Key calls: `_get_clazz_by_original_clazz`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:174 (_resolve_alternative_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:248 (clear_dao_lookup_caches)`

### `to_dao`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py:L269-L285`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/helper.py#L269-L285) (17 LOC)

```python
def to_dao(source_object: Any, state: ToDataAccessObjectState | None=None) -> DataAccessObject
```

**Explanation:** Primary public cross-package entry point (8 production call sites, 150 test calls) for converting any mapped domain object into its SQLAlchemy `DataAccessObject` graph. Resolves the concrete DAO class via `get_data_access_object_class(type(source_object))` (raising `NoDAOFoundError` if unmapped), creates a `ToDataAccessObjectState` if none is supplied, and delegates to `dao_clazz.to_dao(source_object=source_object, state=state)`.

**Contract (Docstring):** Convert an object to its corresponding DAO.

**Parameters:**
- `source_object`: `Any` — The object to convert.
- `state`: `ToDataAccessObjectState | None` = `None` — The conversion state.

**Returns:** `DataAccessObject` — The converted DAO instance.

**Implementation Details:**
- Key calls: `dao_clazz.to_dao`, `ToDataAccessObjectState`, `NoDAOFoundError`, `get_data_access_object_class`, `type`
- Raises: `NoDAOFoundError`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (8 sites) (cross-pkg: 8, intra-pkg: 0, dynamic: 0, tests: 150)
- Cross-package callers: `experiments/src/experiments/circuit_learning/database.py:72 (BenchmarkDatabase.store)`, `experiments/src/experiments/ormatic_experiments/reliability.py:230 (reliability_experiment)`, `experiments/src/experiments/querying.py:569 (persist_plan)`, `experiments/src/experiments/sage_10k/create_sage10k_scene_in_database.py:42 (main)`, `experiments/src/experiments/shelf_generation_experiments/preprocessing/record_writer.py:49 (BatchedRecordWriter.store)`, `semantic_digital_twin/scripts/fetch_and_safe_to_db.py:41 (save_fetched_world)` (+2 more)
- Test references: `test/coraplex_test/test_orm/test_ormatic_designator.py:56 (_stored_and_loaded)`, `test/coraplex_test/test_orm/test_ormatic_designator.py:174 (test_a_plan_whose_transport_still_holds_queries_cannot_be_stored)`, `test/coraplex_test/test_plan/test_plan_execution.py:256 (test_a_plan_given_up_on_keeps_the_stalled_tasks_in_its_stored_history)`, `test/coraplex_test/test_tool_based_actions.py:338 (test_mixing_action_orm_roundtrip)`, `test/coraplex_test/test_training_environments.py:27 (test_move_to_reach)` (+145 more)
