[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.patterns.has_generic`

- **Source:** [`krrood/krrood-core/src/krrood/patterns/has_generic.py`](../../../../../../../krrood/krrood-core/src/krrood/patterns/has_generic.py) (65 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `HasGeneric[T]`, a lightweight generic base class providing `lru_cache`-memoized `original_class()` (extracting the first generic type argument from `__orig_bases__`, or raising `NoGenericError`) and `constructable_original_class()` (stripping parameterized `_GenericAlias` wrappers via `get_origin()` so DAO/serializer factories can instantiate the runtime class). Used by `ExternalClassJSONSerializer` and ORM mapping bases.

> **Module docstring:** A base class for classes that carry a generic type argument.

## Contents

- **Classes:** [`HasGeneric`](#class-hasgeneric) (3 methods)

## Classes

### Class `HasGeneric`

**Source:** [`krrood/krrood-core/src/krrood/patterns/has_generic.py:L16-L65`](../../../../../../../krrood/krrood-core/src/krrood/patterns/has_generic.py#L16-L65) | **Bases:** `Generic[T]` | **Class references:** 7 prod, 2 test

Base class for classes that carry a generic type argument.

#### `HasGeneric.original_class`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/has_generic.py:L23-L33`](../../../../../../../krrood/krrood-core/src/krrood/patterns/has_generic.py#L23-L33) (11 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def original_class(cls) -> T
```

**Explanation:** Get the concrete generic argument.

**Returns:** `T` — The generic type argument.

**Implementation Details:**
- Key calls: `NoGenericError`, `cls._generic_argument`
- Raises: `NoGenericError` (If no generic argument is found.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 36, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/has_generic.py:44 (HasGeneric.constructable_original_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:85 (DataAccessObject._uses_alternative_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/dao.py:143 (PartDataAccessObject.type_column_key)`, `krrood/krrood-serialization/src/krrood/adapters/json_serializer.py:489 (ExternalClassJSONSerializer.matches_generic_type)`
- Test references: `test/krrood_test/conftest.py:131 (generate_sqlalchemy_interface)`, `test/krrood_test/test_ormatic/test_has_generic.py:19 (test_has_generic)`, `test/krrood_test/test_ormatic/test_has_generic.py:25 (test_no_generic)`, `test/krrood_test/test_ormatic/test_specialized_generic_imports.py:59 (test_specialized_generic_with_argument_from_another_package_imports)`, `test/semantic_digital_twin_test/test_orm/test_alternative_mapping_access_paths.py:77 (test_every_field_of_an_alternative_mapping_is_reachable_on_its_domain_class)`

#### `HasGeneric.constructable_original_class`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/has_generic.py:L37-L48`](../../../../../../../krrood/krrood-core/src/krrood/patterns/has_generic.py#L37-L48) (12 LOC)

```python
@classmethod
@lru_cache(maxsize=None)
def constructable_original_class(cls) -> T
```

**Explanation:** Return the constructable original class.

Use this for object allocation in from_dao cycles, as Generic Aliases cannot be
constructed directly.

**Returns:** `T`

**Implementation Details:**
- Key calls: `type`, `get_origin`, `cls.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:150 (DomainObjectFinisher.call_post_inits)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:93 (FromDataAccessObjectConversion._perform_from_dao_conversion)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:172 (FromDataAccessObjectConversion._register_for_conversion)`

#### `HasGeneric._generic_argument`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/patterns/has_generic.py:L51-L65`](../../../../../../../krrood/krrood-core/src/krrood/patterns/has_generic.py#L51-L65) (15 LOC)

```python
@classmethod
def _generic_argument(cls) -> type | None
```

**Explanation:** Extract the generic argument from the class hierarchy.

**Returns:** `type | None` — The generic type or None.

**Implementation Details:**
- Key calls: `filter`, `isinstance`, `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/patterns/has_generic.py:30 (HasGeneric.original_class)`
