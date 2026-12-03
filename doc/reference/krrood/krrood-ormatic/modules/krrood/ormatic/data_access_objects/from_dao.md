[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../../README.md)

# Module `krrood.ormatic.data_access_objects.from_dao`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py) (457 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 6 classes, 1 top-level functions, 16 total functions/methods (16 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FromDataAccessObjectState`, `FromDataAccessObjectWorkItem`, `ObjectInheritingFromAlternativeMapping`, and cached dataclass field-default producers (`_StaticDefault`, `_DefaultFactory`) that drive `from_dao` hydration. Tracks allocated domain instances, synthetic parent DAOs for classes inheriting from alternatively mapped bases, `rustworkx` class-dependency graphs, alternative-mapping reference patches, and single-call conversion caches (`_converted_alternative_mappings`).

## Contents

- **Top-Level Functions:** [`_get_field_defaults`](#_get_field_defaults)
- **Classes:** [`_FieldDefault`](#class-_fielddefault) (1 methods), [`_StaticDefault`](#class-_staticdefault) (1 methods), [`_DefaultFactory`](#class-_defaultfactory) (1 methods), [`FromDataAccessObjectWorkItem`](#class-fromdataaccessobjectworkitem) (0 methods), [`ObjectInheritingFromAlternativeMapping`](#class-objectinheritingfromalternativemapping) (1 methods), [`FromDataAccessObjectState`](#class-fromdataaccessobjectstate) (11 methods)

## Top-Level Functions

### `_get_field_defaults`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L82-L101`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L82-L101) (20 LOC)

```python
@lru_cache(maxsize=None)
def _get_field_defaults(original_clazz: type) -> tuple[_FieldDefault, ...]
```

**Explanation:** Precompute the default values of a domain class for allocation.

**Parameters:**
- `original_clazz`: `type` — The domain class.

**Returns:** `tuple[_FieldDefault, ...]` — The default of each field that has one, in the order the fields are declared, which is the order the class's constructor assigns them in.

**Implementation Details:**
- Key calls: `tuple`, `fields`, `defaults.append`, `_StaticDefault`, `_DefaultFactory`, `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:339 (FromDataAccessObjectState.allocate_and_memoize)`

## Classes

### Class `_FieldDefault`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L34-L48`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L34-L48) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

The default of one field of a domain class, written when the class is allocated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | Name of the dataclass field. |

#### `_FieldDefault.produce`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L45-L48`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L45-L48) (4 LOC)

```python
@abstractmethod
def produce(self) -> Any
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Returns:** `Any` — The value to assign to the field.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.ormatic.data_access_objects.from_dao._StaticDefault.produce`, `krrood.ormatic.data_access_objects.from_dao._DefaultFactory.produce`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:340 (FromDataAccessObjectState.allocate_and_memoize)`

### Class `_StaticDefault`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L52-L63`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L52-L63) | **Bases:** `_FieldDefault` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 1 prod, 0 test

A field default that is a fixed value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` | *(required)* | The literal default value to assign. |

#### `_StaticDefault.produce`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L62-L63`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L62-L63) (2 LOC)

```python
def produce(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The value to assign to the field.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.from_dao._FieldDefault.produce`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:340 (FromDataAccessObjectState.allocate_and_memoize)`

### Class `_DefaultFactory`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L67-L78`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L67-L78) | **Bases:** `_FieldDefault` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 1 prod, 0 test

A field default produced by a zero-argument factory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factory` | `Callable[[], Any]` | *(required)* | Callable that produces a fresh default value when invoked. |

#### `_DefaultFactory.produce`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L77-L78`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L77-L78) (2 LOC)

```python
def produce(self) -> Any
```

**Explanation:** Implementation defined in source.

**Returns:** `Any` — The value to assign to the field.

**Implementation Details:**
- Key calls: `self.factory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.from_dao._FieldDefault.produce`
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:340 (FromDataAccessObjectState.allocate_and_memoize)`

### Class `FromDataAccessObjectWorkItem`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L105-L110`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L105-L110) | **Bases:** `DataAccessObjectWorkItem` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 0 test

Work item for converting a Data Access Object back to a domain object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `domain_object` | `Any` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ObjectInheritingFromAlternativeMapping`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L114-L152`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L114-L152) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A domain object whose class inherits from an alternatively mapped class, and so
takes the attributes it inherits from the domain object of that class's mapping.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `domain_object` | `Any` | *(required)* | The object whose inherited attributes are set. |
| `parent` | `AlternativeMapping` | *(required)* | The mapping of the alternatively mapped base class, built from the object's row. |
| `own_attribute_keys` | `tuple[str, ...]` | *(required)* | The attributes the object's own columns and relationships set, which the parent does not override. |

#### `ObjectInheritingFromAlternativeMapping.copy_inherited_attributes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L136-L152`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L136-L152) (17 LOC)

```python
def copy_inherited_attributes(self, *, parent_domain_object: Any) -> None
```

**Explanation:** Set every field of the object that the parent's domain object has and the
object's own columns and relationships do not set.

**Parameters:**
- `parent_domain_object`: `Any` — The domain object the parent mapping converted to.

**Returns:** `None`

**Implementation Details:**
- Key calls: `fields`, `hasattr`, `object.__setattr__`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:452 (FromDataAccessObjectState.copy_attributes_inherited_from_alternative_mappings)`

### Class `FromDataAccessObjectState`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L156-L457`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L156-L457) | **Bases:** `DataAccessObjectState[FromDataAccessObjectWorkItem]` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 22 prod, 10 test

State for converting Data Access Objects back to domain objects.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `discovery_mode` | `bool` | `False` | Whether the state is currently in discovery mode. |
| `initialized_ids` | `set[int]` | `field(default_factory=set)` | Set of DAO ids that have been fully initialized. |
| `is_processing` | `bool` | `False` | Whether the state is currently in the processing loop. |
| `synthetic_parent_daos` | `dict[tuple[int, type[DataAccessObject]], DataAccessObject]` | `field(default_factory=dict)` | Cache for synthetic parent DAOs to maintain identity across discovery and filling phases.  Synthentic DAOs are used when the parent of a DAO uses and AlternativeMapping. In this case the, the parent has to be converted using its specialized routine. After that, the child can copy its inherited fields from the parent. |
| `objects_inheriting_from_alternative_mappings` | `list[ObjectInheritingFromAlternativeMapping]` | `field(default_factory=list)` | The objects of this conversion whose classes inherit from an alternatively mapped class, waiting for their parent mappings to be converted. |
| `_class_dependencies` | `rustworkx.PyDiGraph` | `field(default_factory=lambda: rustworkx.PyDiGraph(multigraph=False))` | A rustowkrx graph that tracks the dependencies between classes defined in `AlternativeMapping.required_pre_build_classes` The nodes are the data access object types and the edges represent the dependencies.  An edge (source, target) means that the class `source` needs to be build before `target`. |
| `_alternative_mappings_being_referenced` | `dict[AlternativeMapping, list[tuple[Any, MappedVariable]]]` | `field(default_factory=lambda: defaultdict(list))` | A dictionary that maps remembers all occurrences of an alternative mapping in any column or relationship of a domain object.  This is filled during the `_fill_domain_objects` phase in the `_populate_relationship` method. The keys are the ids of the instances of the alternative mappings and the values are descriptions of how they are referenced. The descriptions are MappedVariable instances from EQL. |
| `_alternative_mappings_being_resolved` | `set[AlternativeMapping]` | `field(default_factory=set)` | The alternative mappings whose conversion has started and not finished, which a reference cycle leads back to. |
| `_converted_alternative_mappings` | `dict[AlternativeMapping, Any]` | `field(default_factory=dict)` | Cache of the final domain objects created from alternative mapping instances.  This guarantees that `to_domain_object` is called exactly once per alternative mapping instance, keeping object identity intact when the same mapping is referenced from multiple places (including the root of the conversion). |

#### `FromDataAccessObjectState.reset_conversion_tracking`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L240-L250`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L240-L250) (11 LOC)

```python
def reset_conversion_tracking(self)
```

**Explanation:** Reset the tracking structures that are only valid for a single top-level
conversion.

This has to be called at the start of every top-level conversion, otherwise
repeated conversions with a shared state accumulate duplicated dependency graph
nodes and stale alternative mapping references.

**Implementation Details:**
- Mutates state: `self._alternative_mappings_being_referenced`, `self._class_dependencies`
- Key calls: `defaultdict`, `rustworkx.PyDiGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:88 (FromDataAccessObjectConversion._perform_from_dao_conversion)`

#### `FromDataAccessObjectState.resolve_alternative_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L252-L283`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L252-L283) (32 LOC)

```python
def resolve_alternative_mapping(self, *, alternative_mapping: AlternativeMapping) -> Any
```

**Explanation:** Converts an `AlternativeMapping` instance into its final domain object at most once by checking and populating `_converted_alternative_mappings`. Before calling `alternative_mapping.to_domain_object()`, tracks `alternative_mapping` in `_alternative_mappings_being_resolved` (preventing infinite recursion on same-class cycles) and recursively resolves any dataclass fields holding another instance of the exact same `AlternativeMapping` subclass.

**Contract (Docstring):** Convert an alternative mapping to its final domain object exactly once per
instance, after the mappings of the same class its fields hold directly, so that
its `AlternativeMapping.to_domain_object` sees their domain objects. The
class dependencies order mappings of different classes.

**Parameters:**
- `alternative_mapping`: `AlternativeMapping` — The alternative mapping instance to convert.

**Returns:** `Any` — The final domain object.

**Implementation Details:**
- Recursive implementation.
- Key calls: `self._alternative_mappings_being_resolved.discard`, `alternative_mapping.to_domain_object`, `fields`, `getattr`, `type`, `object.__setattr__`, `self.resolve_alternative_mapping`, `self._alternative_mappings_being_resolved.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:293 (FromDataAccessObjectState.resolve_result)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:435 (FromDataAccessObjectState.convert_alternative_mappings_to_domain_objects)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:453 (FromDataAccessObjectState.copy_attributes_inherited_from_alternative_mappings)`
- Test references: `test/krrood_test/test_ormatic/test_dao_conversion.py:67 (test_an_alternative_mapping_is_handed_the_domain_object_it_holds)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:109 (test_each_holder_of_the_same_type_is_handed_its_own_held_domain_object)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:112 (test_each_holder_of_the_same_type_is_handed_its_own_held_domain_object)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:184 (test_a_declared_dependency_decides_where_holding_disagrees)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:182 (test_a_declared_dependency_decides_where_holding_disagrees)`

#### `FromDataAccessObjectState.resolve_result`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L285-L294`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L285-L294) (10 LOC)

```python
def resolve_result(self, *, result: Any) -> Any
```

**Explanation:** Resolve a memoized conversion result to its final domain object.

**Parameters:**
- `result`: `Any` — The memoized result, possibly an alternative mapping instance.

**Returns:** `Any` — The final domain object.

**Implementation Details:**
- Key calls: `isinstance`, `self.resolve_alternative_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:68 (FromDataAccessObjectConversion.from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:74 (FromDataAccessObjectConversion.from_dao)`

#### `FromDataAccessObjectState.is_initialized`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L296-L303`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L296-L303) (8 LOC)

```python
def is_initialized(self, *, dao_instance: DataAccessObject) -> bool
```

**Explanation:** Check if the given DAO instance has been fully initialized.

**Parameters:**
- `dao_instance`: `DataAccessObject` — The DAO instance to check.

**Returns:** `bool` — True if fully initialized.

**Implementation Details:**
- Key calls: `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:67 (FromDataAccessObjectConversion.from_dao)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:156 (FromDataAccessObjectConversion._fill_domain_objects)`

#### `FromDataAccessObjectState.mark_initialized`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L305-L311`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L305-L311) (7 LOC)

```python
def mark_initialized(self, *, dao_instance: DataAccessObject)
```

**Explanation:** Mark the given DAO instance as fully initialized.

**Parameters:**
- `dao_instance`: `DataAccessObject` — The DAO instance to mark.

**Implementation Details:**
- Key calls: `self.initialized_ids.add`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:107 (FromDataAccessObjectConversion._perform_from_dao_conversion)`

#### `FromDataAccessObjectState.push_work_item`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L313-L324`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L313-L324) (12 LOC)

```python
def push_work_item(self, *, dao_instance: DataAccessObject, domain_object: Any)
```

**Explanation:** Add a new work item to the processing queue.

**Parameters:**
- `dao_instance`: `DataAccessObject` — The DAO instance being converted.
- `domain_object`: `Any` — The domain object being populated.

**Implementation Details:**
- Key calls: `self.work_items.append`, `FromDataAccessObjectWorkItem`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overrides: `krrood.ormatic.data_access_objects.base.DataAccessObjectState.push_work_item`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:95 (FromDataAccessObjectConversion._perform_from_dao_conversion)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:174 (FromDataAccessObjectConversion._register_for_conversion)`

#### `FromDataAccessObjectState.allocate_and_memoize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L326-L342`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L326-L342) (17 LOC)

```python
def allocate_and_memoize(self, *, dao_instance: DataAccessObject, original_clazz: type) -> Any
```

**Explanation:** Allocate a new instance and store it in the memoization dictionary.

Initializes default values for dataclass fields.

**Parameters:**
- `dao_instance`: `DataAccessObject` — The DAO instance to register.
- `original_clazz`: `type` — The domain class to instantiate.

**Returns:** `Any` — The uninitialized domain object instance.

**Implementation Details:**
- Key calls: `self.register`, `_get_field_defaults`, `object.__setattr__`, `field_default.produce`, `original_clazz.__new__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:92 (FromDataAccessObjectConversion._perform_from_dao_conversion)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:171 (FromDataAccessObjectConversion._register_for_conversion)`

#### `FromDataAccessObjectState._build_class_dependencies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L344-L365`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L344-L365) (22 LOC)

```python
def _build_class_dependencies(self, *, alternative_mapping_types: list[type[AlternativeMapping]])
```

**Explanation:** Build the class dependencies for the given types that can be used to infer the
built order. This method should only take Alternative Mapping types as input as
these are the only types that can have order sensitive dependencies.

**Parameters:**
- `alternative_mapping_types`: `list[type[AlternativeMapping]]` — The types to build the dependency graph for.

**Implementation Details:**
- Key calls: `self._build_dependencies_of_alternative_mapping`, `self._class_dependencies.add_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:137 (FromDataAccessObjectConversion._discover_dependencies)`
- Test references: `test/krrood_test/test_ormatic/test_dao_conversion.py:51 (test_an_alternative_mapping_is_handed_the_domain_object_it_holds)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:91 (test_each_holder_of_the_same_type_is_handed_its_own_held_domain_object)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:126 (test_mappings_that_hold_each_other_have_no_conversion_order)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:167 (test_a_declared_dependency_decides_where_holding_disagrees)`

#### `FromDataAccessObjectState._build_dependencies_of_alternative_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L367-L408`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L367-L408) (42 LOC)

```python
def _build_dependencies_of_alternative_mapping(self, *, alternative_mapping: type[AlternativeMapping], concrete_alternative_mappings: list[type[AlternativeMapping]], types_to_index: dict[type, int])
```

**Explanation:** Populates `_class_dependencies` edges for a single `alternative_mapping` type during Phase 1 discovery. For each domain type listed in `alternative_mapping.required_pre_build_classes()`, scans all discovered `concrete_alternative_mappings` whose `original_class()` is a subclass of that domain type and inserts a `DeclaredOrder` edge from the prerequisite mapping to `alternative_mapping`.

**Contract (Docstring):** Builds the dependencies of a given alternative mapping and updates the internal
class dependency graph.

**Parameters:**
- `alternative_mapping`: `type[AlternativeMapping]` — The alternative mapping for which dependencies are being resolved.
- `concrete_alternative_mappings`: `list[type[AlternativeMapping]]` — A list of Alternative Mapping types discovered during the discovery phase.
- `types_to_index`: `dict[type, int]` — A dictionary mapping Alternative Mapping types to their respective indices in the dependency graph.

**Implementation Details:**
- Key calls: `alternative_mapping.required_pre_build_classes`, `concrete_alternative_mapping.original_class`, `isclass`, `issubclass`, `self._class_dependencies.add_edge`, `DeclaredOrder`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:361 (FromDataAccessObjectState._build_class_dependencies)`

#### `FromDataAccessObjectState.convert_alternative_mappings_to_domain_objects`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L410-L444`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L410-L444) (35 LOC)

```python
def convert_alternative_mappings_to_domain_objects(self)
```

**Explanation:** Executes Phase 3 of `from_dao` conversion by grouping all referenced `AlternativeMapping` instances by type and sorting their classes via `ConversionOrder(...).sort_types()` (appending any pre-converted types not in the graph). Resolves each mapping via `resolve_alternative_mapping` and rewrites every recorded `(referencing_instance, reference)` slot in place via `reference._set_external_root_instance_value_`.

**Contract (Docstring):** Convert all alternative mappings registered in
`_alternative_mappings_being_referenced` to domain objects.

Update all the references of other domain objects to the newly created domain
objects. The class dependency graph determines the conversion order so that the
alternative mappings respect their dependencies.

**Implementation Details:**
- Key calls: `self.resolve_alternative_mapping`, `reference._set_external_root_instance_value_`, `set`, `ConversionOrder(declared_dependencies=self._class_dependencies, references=self._alternative_mappings_being_referenced).`, `ConversionOrder`, `instances_by_type[type(instance)].append`, `type`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:99 (FromDataAccessObjectConversion._perform_from_dao_conversion)`
- Test references: `test/krrood_test/test_ormatic/test_dao_conversion.py:65 (test_an_alternative_mapping_is_handed_the_domain_object_it_holds)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:107 (test_each_holder_of_the_same_type_is_handed_its_own_held_domain_object)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:140 (test_mappings_that_hold_each_other_have_no_conversion_order)`, `test/krrood_test/test_ormatic/test_dao_conversion.py:180 (test_a_declared_dependency_decides_where_holding_disagrees)`

#### `FromDataAccessObjectState.copy_attributes_inherited_from_alternative_mappings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:L446-L457`](../../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py#L446-L457) (12 LOC)

```python
def copy_attributes_inherited_from_alternative_mappings(self) -> None
```

**Explanation:** Convert the parent mapping of every object whose class inherits from an
alternatively mapped class, and copy the inherited attributes onto the object.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.objects_inheriting_from_alternative_mappings.clear`, `inheriting_object.copy_inherited_attributes`, `self.resolve_alternative_mapping`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao_conversion.py:100 (FromDataAccessObjectConversion._perform_from_dao_conversion)`
