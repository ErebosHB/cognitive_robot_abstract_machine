[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.to_dao`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py) (108 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 1 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `ToDataAccessObjectWorkItem`, `ToDataAccessObjectState`, and cached `_get_alternative_mapping_class` for breadth-first domain-to-DAO conversion. Extends `DataAccessObjectState` with a `keep_alive` reference map preventing transient objects (such as intermediate alternative-mapping instances) from being garbage-collected and having their `id()` reused mid-conversion.

## Contents

- **Top-Level Functions:** [`_get_alternative_mapping_class`](#_get_alternative_mapping_class)
- **Classes:** [`ToDataAccessObjectWorkItem`](#class-todataaccessobjectworkitem) (0 methods), [`ToDataAccessObjectState`](#class-todataaccessobjectstate) (3 methods)

## Top-Level Functions

### `_get_alternative_mapping_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:L24-L37`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py#L24-L37) (14 LOC)

```python
@lru_cache(maxsize=None)
def _get_alternative_mapping_class(dao_clazz: type[DataAccessObject]) -> type[AlternativeMapping] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `dao_clazz`: `type[DataAccessObject]` — The DAO class to check.

**Returns:** `type[AlternativeMapping] | None` — The AlternativeMapping class of the DAO's original class, or None.

**Implementation Details:**
- Key calls: `inspect.isclass`, `issubclass`, `get_origin`, `dao_clazz.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:93 (ToDataAccessObjectState.apply_alternative_mapping_if_needed)`

## Classes

### Class `ToDataAccessObjectWorkItem`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:L41-L47`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py#L41-L47) | **Bases:** `DataAccessObjectWorkItem` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Work item for converting an object to a Data Access Object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source_object` | `Any` | *(required)* |  |
| `alternative_base` | `type[DataAccessObject] \| None` | `None` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ToDataAccessObjectState`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:L51-L108`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py#L51-L108) | **Bases:** `DataAccessObjectState[ToDataAccessObjectWorkItem]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 19 prod, 5 test

State for converting objects to Data Access Objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `keep_alive` | `InstanceDict` | `field(default_factory=dict)` | Dictionary that prevents objects from being garbage collected. |

#### `ToDataAccessObjectState.push_work_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:L61-L81`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py#L61-L81) (21 LOC)

```python
def push_work_item(self, *, source_object: Any, dao_instance: DataAccessObject, alternative_base: type[DataAccessObject] | None=None)
```

**Explanation:** Add a new work item to the processing queue.

**Parameters:**
- `source_object`: `Any` — The object being converted.
- `dao_instance`: `DataAccessObject` — The DAO instance being populated.
- `alternative_base`: `type[DataAccessObject] | None` = `None` — Base class for alternative mapping, if any.

**Implementation Details:**
- Key calls: `self.work_items.append`, `ToDataAccessObjectWorkItem`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.base.DataAccessObjectState.push_work_item`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:85 (ToDataAccessObjectConversion.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:410 (ToDataAccessObjectConversion._get_or_queue_dao)`

#### `ToDataAccessObjectState.apply_alternative_mapping_if_needed`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:L83-L98`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py#L83-L98) (16 LOC)

```python
def apply_alternative_mapping_if_needed(self, *, dao_clazz: type[DataAccessObject], source_object: Any) -> Any
```

**Explanation:** Apply an alternative mapping if the DAO class requires it.

**Parameters:**
- `dao_clazz`: `type[DataAccessObject]` — The DAO class to check.
- `source_object`: `Any` — The object being converted.

**Returns:** `Any` — The source object or the result of alternative mapping.

**Implementation Details:**
- Key calls: `alternative_mapping_class.to_dao`, `_get_alternative_mapping_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:70 (ToDataAccessObjectConversion.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:395 (ToDataAccessObjectConversion._get_or_queue_dao)`

#### `ToDataAccessObjectState.register`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:L100-L108`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py#L100-L108) (9 LOC)

```python
def register(self, *, source: Any, target: DataAccessObject) -> None
```

**Explanation:** Register a partially built DAO in the memoization stores.

**Parameters:**
- `source`: `Any` — The source object.
- `target`: `DataAccessObject` — The conversion result.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `id`, `super().register`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 2, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.base.DataAccessObjectState.register`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:80 (ToDataAccessObjectConversion.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:78 (ToDataAccessObjectConversion.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:200 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:399 (ToDataAccessObjectConversion._get_or_queue_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:404 (ToDataAccessObjectConversion._get_or_queue_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:406 (ToDataAccessObjectConversion._get_or_queue_dao)`
