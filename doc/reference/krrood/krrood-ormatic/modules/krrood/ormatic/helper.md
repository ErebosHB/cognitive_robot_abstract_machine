[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.helper`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py) (169 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 1 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Introspects already-generated ORMatic interface modules so downstream packages can build on them without duplicating tables. Defines `OrmaticInterfaceInformation`, `OrmaticInterfaceChain` (transitively walking SQLAlchemy mapper inheritance chains and relationship targets across `Base.registry.mappers` to find all upstream modules, concrete `DataAccessObject` classes, and `AlternativeMapping`s), and `get_classes_of_ormatic_interface`.

> **Module docstring:** Reads which classes, mappings and type mappings generated ORM interfaces hold.

## Contents

- **Top-Level Functions:** [`get_classes_of_ormatic_interface`](#get_classes_of_ormatic_interface)
- **Classes:** [`OrmaticInterfaceInformation`](#class-ormaticinterfaceinformation) (0 methods), [`OrmaticInterfaceChain`](#class-ormaticinterfacechain) (3 methods)

## Top-Level Functions

### `get_classes_of_ormatic_interface`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py:L130-L169`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py#L130-L169) (40 LOC)

```python
def get_classes_of_ormatic_interface(interface: ModuleType) -> OrmaticInterfaceInformation
```

**Explanation:** Extracts an `OrmaticInterfaceInformation` summary from an imported ORMatic interface module. Collects all non-part `DataAccessObject` classes defined directly in `interface` (separating `AlternativeMapping` targets from regular classes), registers every transitive DAO from `OrmaticInterfaceChain` into `externally_mapped_classes`, and merges `interface.Base.type_mappings`. Used by `ORMatic.from_package` and cross-package ORM generation scripts.

**Contract (Docstring):** Get all classes and alternative mappings of an existing ormatic interface.

**Parameters:**
- `interface`: `ModuleType` — The ormatic interface to extract the information from.

**Returns:** `OrmaticInterfaceInformation`

**Implementation Details:**
- Key calls: `information.type_mappings.update`, `OrmaticInterfaceChain`, `ORMatic.register_externally_mapped_class`, `filter`, `issubclass`, `cls.original_class`, `isclass`, `information.alternative_mappings.append`, `information.classes.append`, `original_class.original_class` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 7)
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:54 (build_cram_class_sets)`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:599 (ORMatic.from_package)`
- Test references: `test/krrood_test/test_ormatic/test_extension.py:26 (test_extension)`, `test/krrood_test/test_ormatic/test_extension.py:62 (test_extension)`, `test/krrood_test/test_ormatic/test_frozen_dataclass.py:53 (test_ormatic_round_trips_a_frozen_dataclass)`, `test/krrood_test/test_ormatic/test_frozenset_collection_relationship.py:53 (module)`, `test/krrood_test/test_ormatic/test_sorted_set_collection_relationship.py:55 (module)` (+2 more)

## Classes

### Class `OrmaticInterfaceInformation`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py:L26-L52`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py#L26-L52) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 6 test

Classes, alternative mappings, type mappings, and externally-mapped classes read
from an existing ormatic interface.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `classes` | `list[type]` | `field(default_factory=list)` | The domain classes mapped in the interface. |
| `alternative_mappings` | `list[type[AlternativeMapping]]` | `field(default_factory=list)` | The alternative mappings used in the interface. |
| `type_mappings` | `dict` | `field(default_factory=dict)` | The type mappings used in the interface. |
| `externally_mapped_classes` | `dict[type, type]` | `field(default_factory=dict)` | Maps every domain class already mapped anywhere in this interface's dependency chain to the `DataAccessObject` subclass that maps it, so a dependent interface can import and reuse that DAO instead of regenerating it. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `OrmaticInterfaceChain`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py:L59-L124`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py#L59-L124) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Loaded ormatic interfaces together with every loaded interface they build on.

An interface builds on another when one of its tables inherits from, or relates
to, a table of the other.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `interfaces` | `list[ModuleType]` | *(required)* | The interfaces the chain starts from. |

#### `OrmaticInterfaceChain.module_names`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py:L73-L98`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py#L73-L98) (26 LOC)

```python
@cached_property
def module_names(self) -> set[str]
```

**Explanation:** Cached property performing a breadth-first traversal over `Base.registry.mappers` starting from `self.interfaces` to discover every upstream ORMatic interface module transitively referenced via SQLAlchemy mapper inheritance (`mapper.iterate_to_root()`) or `mapper.relationships`. Returns the full set of module names in the dependency closure.

**Returns:** `set[str]` — The names of the modules of the interfaces and of every interface they build on, directly or through other interfaces.

**Implementation Details:**
- Key calls: `mapped_classes_by_module.get`, `pending.pop`, `sqlalchemy.inspect`, `mapper.iterate_to_root`, `module_names.add`, `pending.append`, `list`, `mapped_classes_by_module.setdefault(mapper.class_.__module__, []).append`, `mapped_classes_by_module.setdefault`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:111 (OrmaticInterfaceChain.data_access_objects)`
- Test references: `test/krrood_test/test_declared_dependencies.py:37 (run_with_blocked_modules)`, `test/krrood_test/test_declared_dependencies.py:71 (test_every_module_loads_with_only_declared_dependencies)`, `test/krrood_test/test_declared_dependencies.py:120 (test_a_distribution_declaring_a_core_lists_only_the_modules_of_its_core)`

#### `OrmaticInterfaceChain.data_access_objects`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py:L101-L112`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py#L101-L112) (12 LOC)

```python
@cached_property
def data_access_objects(self) -> list[type[DataAccessObject]]
```

**Explanation:** Cached property returning `[mapper.class_ for mapper in Base.registry.mappers if issubclass(mapper.class_, DataAccessObject) and (not issubclass(mapper.class_, PartDataAccessObject)) and (mapper.class_.__mod`.

**Returns:** `list[type[DataAccessObject]]` — The data access objects of the interfaces in the chain that objects are converted to, leaving out part classes and the table of every stored object.

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:121 (OrmaticInterfaceChain.alternative_mappings)`, `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:160 (get_classes_of_ormatic_interface)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:590 (ORMatic.from_package)`

#### `OrmaticInterfaceChain.alternative_mappings`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/helper.py:L115-L124`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/helper.py#L115-L124) (10 LOC)

```python
@cached_property
def alternative_mappings(self) -> list[type[AlternativeMapping]]
```

**Explanation:** Cached property returning `[data_access_object.original_class() for data_access_object in self.data_access_objects if isclass(data_access_object.original_class()) and issubclass(data_access_object.original_c`.

**Returns:** `list[type[AlternativeMapping]]` — The alternative mappings the interfaces in the chain map.

**Implementation Details:**
- Key calls: `data_access_object.original_class`, `isclass`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 3, tests: 1)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:602 (ORMatic.from_package)`
- Test references: `test/krrood_test/test_ormatic/test_extension.py:28 (test_extension)`
