[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.base`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py) (102 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 0 top-level functions, 5 total functions/methods (4 active, 0 test-only, 1 unreferenced)

## Overview

Defines the shared type aliases (`DomainObject`, `InstanceDict`, `WorkItemT`) and abstract conversion scaffolding (`DataAccessObjectWorkItem`, `DataAccessObjectState`) used by both `to_dao` and `from_dao` graph traversals. Provides identity-keyed (`id(source)`) memoization (`has`, `get`, `register`, `pop`) and a `deque` work queue to break reference cycles and preserve object identity.

> **Module docstring:** The work items and states the conversions between DAOs and domain objects share.

## Contents

- **Classes:** [`DataAccessObjectWorkItem`](#class-dataaccessobjectworkitem) (0 methods), [`DataAccessObjectState`](#class-dataaccessobjectstate) (5 methods)

## Classes

### Class `DataAccessObjectWorkItem`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L34-L39`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L34-L39) | **Bases:** `abc.ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Abstract base class for conversion work items.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `dao_instance` | `DataAccessObject` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DataAccessObjectState`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L43-L102`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L43-L102) | **Bases:** `Generic[WorkItemT]`, `abc.ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

Abstract base class for conversion states.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `memo` | `InstanceDict` | `field(default_factory=dict)` | Cache for converted objects to prevent duplicates and handle circular references. |
| `work_items` | `deque[WorkItemT]` | `field(default_factory=deque)` | Deque of work items to be processed. |

#### `DataAccessObjectState.push_work_item`

- **Kind:** `abstractmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L59-L66`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L59-L66) (8 LOC)

```python
@abc.abstractmethod
def push_work_item(self, *args: Any, **kwargs: Any) -> None
```

**Explanation:** Add a new work item to the processing queue.

**Parameters:**
- `*args`: `Any` — Positional arguments for the work item.
- `**kwargs`: `Any` — Keyword arguments for the work item.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.ormatic.data_access_objects.from_dao.FromDataAccessObjectState.push_work_item`, `krrood.ormatic.data_access_objects.to_dao.ToDataAccessObjectState.push_work_item`

#### `DataAccessObjectState.has`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L68-L75`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L68-L75) (8 LOC)

```python
def has(self, *, source: Any) -> bool
```

**Explanation:** Check if the given source object has already been converted.

**Parameters:**
- `source`: `Any` — The object to check.

**Returns:** `bool` — True if already converted.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:53 (AlternativeMapping.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:67 (FromDataAccessObjectConversion.from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:91 (FromDataAccessObjectConversion._perform_from_dao_conversion)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:170 (FromDataAccessObjectConversion._register_for_conversion)`
- Test references: `test/krrood_test/dataset/shared_references.py:33 (KeyedElement._from_json)`, `test/krrood_test/test_utils/test_deserialized_object_tracker.py:47 (test_has_is_true_only_after_add)`, `test/krrood_test/test_utils/test_deserialized_object_tracker.py:49 (test_has_is_true_only_after_add)`

#### `DataAccessObjectState.get`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L77-L84`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L77-L84) (8 LOC)

```python
def get(self, *, source: Any) -> Any | None
```

**Explanation:** Get the converted object for the given source object.

**Parameters:**
- `source`: `Any` — The source object.

**Returns:** `Any | None` — The converted object if it exists.

**Implementation Details:**
- Key calls: `self.memo.get`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (10 sites) (cross-pkg: 0, intra-pkg: 10, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/alternative_mappings.py:54 (AlternativeMapping.to_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:64 (DomainObjectFinisher.finish_containers)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:82 (DomainObjectFinisher.finish_sorting_containers)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:155 (DomainObjectFinisher.call_post_inits)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:68 (FromDataAccessObjectConversion.from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:95 (FromDataAccessObjectConversion._perform_from_dao_conversion)` (+4 more)

#### `DataAccessObjectState.register`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L86-L93`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L86-L93) (8 LOC)

```python
def register(self, *, source: Any, target: Any) -> None
```

**Explanation:** Register a conversion result in the memoization store.

**Parameters:**
- `source`: `Any` — The source object.
- `target`: `Any` — The conversion result.

**Returns:** `None`

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overridden by: `krrood.ormatic.data_access_objects.to_dao.ToDataAccessObjectState.register`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:341 (FromDataAccessObjectState.allocate_and_memoize)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao.py:107 (ToDataAccessObjectState.register)`

#### `DataAccessObjectState.pop`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py:L95-L102`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/base.py#L95-L102) (8 LOC)

```python
def pop(self, *, source: Any) -> Any | None
```

**Explanation:** Remove and return the conversion result for the given source object.

**Parameters:**
- `source`: `Any` — The source object.

**Returns:** `Any | None` — The conversion result if it existed.

**Implementation Details:**
- Key calls: `self.memo.pop`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/to_dao_conversion.py:191 (ToDataAccessObjectConversion.fill_dao_if_subclass_of_alternative_mapping)`
