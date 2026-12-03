[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.domain_object_finishing`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py) (159 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 1 classes, 1 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Implements `DomainObjectFinisher` to execute the final post-population stages of `from_dao` conversion once all reachable domain objects exist and have their attributes populated. Converts intermediate list-backed association structures into dictionaries and annotated container types (`set`, `tuple`, etc.) via `object.__setattr__` (supporting frozen dataclasses), invokes `__post_init__` on non-alternatively-mapped objects, and finally restores element-comparing containers (`SortedSet`) after initialization completes.

> **Module docstring:** Finishing the domain objects read back from DAOs, once every object they refer to is
populated.

## Contents

- **Top-Level Functions:** [`_has_post_init`](#_has_post_init)
- **Classes:** [`DomainObjectFinisher`](#class-domainobjectfinisher) (5 methods)

## Top-Level Functions

### `_has_post_init`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L30-L35`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L30-L35) (6 LOC)

```python
@lru_cache(maxsize=None)
def _has_post_init(clazz: type) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type` — The class to check.

**Returns:** `bool` — Whether the class defines a `__post_init__`.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:157 (DomainObjectFinisher.call_post_inits)`

## Classes

### Class `DomainObjectFinisher`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L42-L159`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L42-L159) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Finishes the domain objects one conversion from DAOs read back.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `state` | `FromDataAccessObjectState` | *(required)* | The conversion state. |
| `discovery_order` | `list[FromDataAccessObjectWorkItem]` | *(required)* | The work items of the conversion, in the order their DAOs were discovered. |

#### `DomainObjectFinisher.finish_containers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L57-L73`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L57-L73) (17 LOC)

```python
def finish_containers(self) -> None
```

**Explanation:** Convert the lists every domain object holds while it is read back to the
dictionaries and container classes its fields declare.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.state.get`, `id`, `self._finish_association_collections`, `self._restore_container_types`, `processed_ids.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:102 (FromDataAccessObjectConversion._perform_from_dao_conversion)`

#### `DomainObjectFinisher.finish_sorting_containers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L75-L87`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L75-L87) (13 LOC)

```python
def finish_sorting_containers(self) -> None
```

**Explanation:** Convert the lists of the collections whose containers compare their elements,
such as a sorted set, once every domain object is initialised and so comparable.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.state.get`, `id`, `self._restore_container_types`, `processed_ids.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:104 (FromDataAccessObjectConversion._perform_from_dao_conversion)`

#### `DomainObjectFinisher._finish_association_collections`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L90-L112`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L90-L112) (23 LOC)

```python
@staticmethod
def _finish_association_collections(*, data_access_object: DataAccessObject, domain_object: DomainObject) -> None
```

**Explanation:** Turn the entries of every keyed container read back from an association table
into a dictionary, now that the objects they hold are complete.

**Parameters:**
- `data_access_object`: `DataAccessObject` — The DAO the domain object was read back from.
- `domain_object`: `DomainObject` — The domain object.

**Returns:** `None`

**Implementation Details:**
- Key calls: `get_dao_schema`, `type`, `getattr`, `isinstance`, `object.__setattr__`, `relationship.loaded_shape.finish_loaded_collection`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:66 (DomainObjectFinisher.finish_containers)`

#### `DomainObjectFinisher._restore_container_types`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L115-L137`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L115-L137) (23 LOC)

```python
@staticmethod
def _restore_container_types(*, domain_object: DomainObject, sorting_containers: bool) -> None
```

**Explanation:** Convert the lists of the collection fields, nested ones included, to the sets,
tuples and other classes their type hints declare.

**Parameters:**
- `domain_object`: `DomainObject` — The domain object whose fields are converted.
- `sorting_containers`: `bool` — Whether to convert the collections whose containers compare their elements, or all the others.

**Returns:** `None`

**Implementation Details:**
- Key calls: `CollectionShape.fields_with_containers_to_restore`, `type`, `getattr`, `collection_field.shape.restore_container_types`, `object.__setattr__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:70 (DomainObjectFinisher.finish_containers)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:84 (DomainObjectFinisher.finish_sorting_containers)`

#### `DomainObjectFinisher.call_post_inits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:L139-L159`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py#L139-L159) (21 LOC)

```python
def call_post_inits(self) -> None
```

**Explanation:** Call `__post_init__` on every domain object not created by an alternative
mapping, whose constructor already called it.

**Returns:** `None`

**Implementation Details:**
- Key calls: `issubclass`, `work_item.dao_instance.constructable_original_class`, `self.state.get`, `id`, `_has_post_init`, `type`, `domain_object.__post_init__`, `processed_ids.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:103 (FromDataAccessObjectConversion._perform_from_dao_conversion)`
