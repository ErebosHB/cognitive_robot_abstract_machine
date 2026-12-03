[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-ormatic`)](../../../README.md)

# Module `krrood.ormatic.ormatic`

- **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py) (664 lines)
- **Package / Subpackage:** `krrood/krrood-ormatic`
- **Definitions:** 2 classes, 0 top-level functions, 30 total functions/methods (29 active, 0 test-only, 1 unreferenced)

## Overview

Implements the `ORMatic` code-generation orchestrator and `AlternativelyMaps` class-diagram edge type. Coordinates `from_package` discovery across workspace packages and upstream ORM interfaces, builds a `rustworkx` inheritance DAG with deterministic lexicographical topological ordering, promotes field-typed interfaces and multiple-inheritance secondary bases to `open_classes` backed by `StoredObjectDAO` and `PartDataAccessObject` classes, parses all `WrappedTable` fields via `make_all_tables`, and emits formatted SQLAlchemy modules via `to_sqlalchemy_file`.

> **Module docstring:** Generate an SQLAlchemy interface, a data access object per class, from a class diagram.

## Contents

- **Classes:** [`AlternativelyMaps`](#class-alternativelymaps) (0 methods), [`ORMatic`](#class-ormatic) (30 methods)

## Classes

### Class `AlternativelyMaps`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L66-L72`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L66-L72) | **Bases:** `ClassRelation` | **Class references:** 3 prod, 0 test

Edge type that says that the source alternativly maps the target, e.

g. `AlternativeMaps(source=PointMapping, target=Point)` means that PointMapping is
the mapping for Point.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ORMatic`

**Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L76-L664`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L76-L664) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 28 prod, 27 test

ORMatic is a tool for generating SQLAlchemy ORM models from a set of dataclasses.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `class_dependency_graph` | `ClassDiagram` | *(required)* | The class diagram to add the orm for. |
| `interface_information` | `OrmaticInterfaceInformation` | `field(default_factory=OrmaticInterfaceInformation)` | The alternative mappings, type mappings, and externally-mapped classes to use. |
| `ormatic_interface_dependencies` | `list[ModuleType]` | `field(default_factory=list)` | The already-generated ormatic-interface modules this interface builds on, if any.  Every generated interface shares one declarative `Base` (`krrood.ormatic.base.Base`), so any number of dependencies can be listed. |
| `imported_modules` | `SortedSet[str]` | `field(default_factory=SortedSet, init=False)` | A set of modules that need to be imported. |
| `type_annotation_map` | `dict[str, str]` | `field(default_factory=dict, init=False)` | The string version of type mappings that is used in jinja. |
| `inheritance_graph` | `rx.PyDiGraph[int]` | `field(default=None, init=False)` | A graph that represents the inheritance structure of the classes.  Extracted from the class dependency graph. |
| `wrapped_tables` | `dict[WrappedClass, WrappedTable]` | `field(default_factory=dict, init=False)` | The wrapped tables instances for the SQLAlchemy conversion. |
| `external_tables` | `dict[WrappedClass, ExternalTable]` | `field(default_factory=dict, init=False)` | Lookup-only stand-ins for classes already mapped by an ormatic-interface dependency (see `externally_mapped_classes`).  Never rendered by the generator; consulted only to resolve foreign keys, relationships, and parent classes that point at them. |
| `association_objects` | `list[AssociationObject]` | `field(default_factory=list, init=False)` | List of association tables for many-to-many relationships. |

#### `ORMatic.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L148-L193`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L148-L193) (46 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Initializes an `ORMatic` generation session from `class_dependency_graph`, `interface_information`, and `ormatic_interface_dependencies`. Seeds core `imported_modules` (`TypeDict`, `Base`, `StoredObjectDAO`, `Optional`, and dependency modules), merges `DefaultTypeMapping` entries, injects `field_typed_interfaces` into the class diagram, constructs `inheritance_graph`, attaches `AlternativelyMaps` relations, creates `WrappedTable`/`ExternalTable` descriptors in topological order, builds `type_annotation_map`, and gathers all module imports needed by specialized generics, external DAOs, and external part classes.

**Contract (Docstring):** Decide on the tables of the class diagram's classes and of the interfaces their
fields are typed with, and on the modules the generated interface imports.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.imported_modules.add`, `get_module_of_type`, `external_table.dao_class.original_class`, `sqlalchemy.inspect`, `relationship.info.get`, `self.external_tables.values`, `self.wrapped_tables.values`, `self.imported_modules.update`, `extract_types`, `self.create_type_annotations_map` (+5 more)

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ORMatic.alternative_mappings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L196-L197`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L196-L197) (2 LOC)

```python
@property
def alternative_mappings(self) -> list[type[AlternativeMapping]]
```

**Explanation:** Property returning the list of `AlternativeMapping` subclasses configured in `self.interface_information.alternative_mappings`.

**Returns:** `list[type[AlternativeMapping]]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:204 (FieldToStore.cannot_be_stored)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:237 (ORMatic.field_typed_interfaces)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:323 (ORMatic._add_alternative_mappings_to_class_diagram)`
- Test references: `test/krrood_test/test_ormatic/test_dao_conversion.py:327 (test_from_package_includes_alternative_mappings_when_not_ignoring)`, `test/krrood_test/test_ormatic/test_extension.py:28 (test_extension)`, `test/krrood_test/test_ormatic/test_interface_scope.py:31 (test_interface_takes_no_alternative_mapping_from_a_module_it_does_not_map)`

#### `ORMatic.type_mappings`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L200-L201`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L200-L201) (2 LOC)

```python
@property
def type_mappings(self) -> TypeDict
```

**Explanation:** Property returning a `TypeDict` view wrapping `self.interface_information.type_mappings` so field classification and column generation resolve Python-to-SQLAlchemy column mappings by closest ancestor inheritance distance.

**Returns:** `TypeDict`

**Implementation Details:**
- Key calls: `TypeDict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 4, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:142 (FieldToStore.has_type_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:520 (CustomTypeRule.describe)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:213 (ORMatic._fill_type_mappings)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:212 (ORMatic._fill_type_mappings)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:215 (ORMatic._fill_type_mappings)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:381 (ORMatic.create_type_annotations_map)` (+3 more)
- Test references: `test/krrood_test/test_ormatic/test_default_type_mappings.py:237 (test_given_type_mapping_is_kept_over_the_default)`, `test/krrood_test/test_ormatic/test_default_type_mappings.py:248 (test_default_type_mapping_is_used_when_none_is_given)`, `test/krrood_test/test_ormatic/test_extension.py:29 (test_extension)`, `test/krrood_test/test_ormatic/test_extension.py:30 (test_extension)`

#### `ORMatic.externally_mapped_classes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L204-L205`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L204-L205) (2 LOC)

```python
@property
def externally_mapped_classes(self) -> dict[type, type]
```

**Explanation:** Property returning the `{domain_class: dao_class}` map from `self.interface_information.externally_mapped_classes` tracking every class already mapped in upstream interface dependencies.

**Returns:** `dict[type, type]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 4)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:283 (ORMatic._create_wrapped_tables)`
- Test references: `test/krrood_test/test_ormatic/test_extension.py:44 (test_extension)`, `test/krrood_test/test_ormatic/test_extension.py:71 (test_extension)`, `test/krrood_test/test_ormatic/test_extension.py:74 (test_extension)`, `test/krrood_test/test_ormatic/test_interface_scope.py:57 (test_interface_building_on_nothing_reuses_no_table_of_a_loaded_interface)`

#### `ORMatic._fill_type_mappings`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L207-L216`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L207-L216) (10 LOC)

```python
def _fill_type_mappings(self)
```

**Explanation:** Add the default type mappings for every type that has no mapping yet.

**Implementation Details:**
- Key calls: `self.type_mappings.keys`, `self.imported_modules.add`, `get_module_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:160 (ORMatic.__post_init__)`

#### `ORMatic.field_typed_interfaces`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L219-L241`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L219-L241) (23 LOC)

```python
@cached_property
def field_typed_interfaces(self) -> set[type]
```

**Explanation:** Cached property returning `result`.

**Returns:** `set[type]` — The interfaces that a stored field of a class of the class diagram is typed with; each is mapped as a table without fields.

**Implementation Details:**
- Key calls: `list`, `isclass`, `Interface.is_interface`, `wrapped_field.field.name.startswith`, `any`, `alternative_mapping.original_class`, `result.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:250 (ORMatic._add_field_typed_interfaces_to_class_diagram)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:302 (ORMatic._create_wrapped_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:430 (ORMatic.open_classes)`

#### `ORMatic._add_field_typed_interfaces_to_class_diagram`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L243-L264`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L243-L264) (22 LOC)

```python
def _add_field_typed_interfaces_to_class_diagram(self) -> None
```

**Explanation:** Add the interfaces stored fields are typed with to the class diagram, inherited
by the classes of the diagram that name them among their bases.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.class_dependency_graph.add_node`, `self.class_dependency_graph.get_wrapped_class`, `isclass`, `self.class_dependency_graph.add_relation`, `Inheritance`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:161 (ORMatic.__post_init__)`

#### `ORMatic.stored_object_table`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L267-L273`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L267-L273) (7 LOC)

```python
@cached_property
def stored_object_table(self) -> ExternalTable
```

**Explanation:** Cached property returning `ExternalTable(wrapped_clazz=WrappedClass(clazz=object), dao_class=StoredObjectDAO)`.

**Returns:** `ExternalTable` — The table every generated table inherits, which krrood maps once.

**Implementation Details:**
- Key calls: `ExternalTable`, `WrappedClass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:574 (WrappedTable.primary_key)`

#### `ORMatic._create_wrapped_tables`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L275-L309`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L275-L309) (35 LOC)

```python
def _create_wrapped_tables(self) -> None
```

**Explanation:** Iterates over `self.wrapped_classes_in_topological_order` and assigns each class either an `ExternalTable` (if already mapped by an upstream dependency), a `WrappedTable` targeting its `AlternativeMapping` surrogate (if one is registered), a local `WrappedTable` for concrete classes and `field_typed_interfaces`, or skips unreferenced `Interface` classes altogether.

**Contract (Docstring):** Decide on the table of every class of the class diagram: one a dependency maps,
the table of its alternative mapping, its own, or none for an interface no
stored field is typed with.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.externally_mapped_classes.get`, `ExternalTable`, `self.get_alternative_mapping`, `WrappedTable`, `isclass`, `Interface.is_interface`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:164 (ORMatic.__post_init__)`

#### `ORMatic._create_inheritance_graph`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L311-L317`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L311-L317) (7 LOC)

```python
def _create_inheritance_graph(self)
```

**Explanation:** Constructs the `rustworkx.PyDiGraph` `self.inheritance_graph` containing a node per `WrappedClass.index` and a directed edge `(parent_index, child_index)` for every `Inheritance` relation in `self.class_dependency_graph`, enabling deterministic topological sorting during table creation.

**Implementation Details:**
- Mutates state: `self.inheritance_graph`
- Key calls: `self.inheritance_graph.add_edge`, `self.inheritance_graph.add_nodes_from`, `rx.PyDiGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:162 (ORMatic.__post_init__)`

#### `ORMatic._add_alternative_mappings_to_class_diagram`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L319-L333`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L319-L333) (15 LOC)

```python
def _add_alternative_mappings_to_class_diagram(self)
```

**Explanation:** Add alternative mappings to the class diagram.

**Implementation Details:**
- Key calls: `WrappedClass`, `self.class_dependency_graph.add_node`, `self.class_dependency_graph.add_relation`, `AlternativelyMaps`, `self.class_dependency_graph.get_wrapped_class`, `alternative_mapping.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:163 (ORMatic.__post_init__)`

#### `ORMatic.alternatively_maps_relations`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L336-L341`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L336-L341) (6 LOC)

```python
@property
def alternatively_maps_relations(self) -> list[AlternativelyMaps]
```

**Explanation:** Property filtering `self.class_dependency_graph._dependency_graph.edges()` to return all `AlternativelyMaps` edges linking an `AlternativeMapping` subclass node to the domain class node it replaces.

**Returns:** `list[AlternativelyMaps]`

**Implementation Details:**
- Key calls: `self.class_dependency_graph._dependency_graph.edges`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:374 (ORMatic.get_alternative_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:749 (WrappedTable._original_wrapped_for_mapping)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:804 (WrappedTable._to_wrapped_tables_key)`

#### `ORMatic.register_externally_mapped_class`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L344-L361`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L344-L361) (18 LOC)

```python
@staticmethod
def register_externally_mapped_class(*, dao_class: type, externally_mapped_classes: dict[type, type]) -> None
```

**Explanation:** Register the domain class(es) `dao_class` maps as already-mapped, so a
dependent interface reuses `dao_class` instead of regenerating it.

**Parameters:**
- `dao_class`: `type`
- `externally_mapped_classes`: `dict[type, type]`

**Returns:** `None`

**Implementation Details:**
- Key calls: `issubclass`, `original_class.original_class`, `isclass`, `dao_class.original_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/helper.py:161 (get_classes_of_ormatic_interface)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:591 (ORMatic.from_package)`

#### `ORMatic.get_alternative_mapping`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L363-L377`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L363-L377) (15 LOC)

```python
def get_alternative_mapping(self, *, wrapped_class: WrappedClass) -> WrappedClass | None
```

**Explanation:** Finds and returns an alternative mapping for the given wrapped class, if one
exists, based on the relations specified in `alternatively_maps_relations`.

**Parameters:**
- `wrapped_class`: `WrappedClass` — The wrapped class for which an alternative mapping is to be searched.

**Returns:** `WrappedClass | None` — An alternate mapping of the type WrappedClass if found, otherwise None.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:290 (ORMatic._create_wrapped_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:779 (WrappedTable._resolve_alternative_parent_wrapped)`

#### `ORMatic.create_type_annotations_map`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L379-L386`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L379-L386) (8 LOC)

```python
def create_type_annotations_map(self)
```

**Explanation:** Populates `self.type_annotation_map` with `{qualified_python_type_name: qualified_sqlalchemy_type_name}` strings for Jinja2 template rendering (`Base.type_mappings`) and registers both source and target type modules in `self.imported_modules`.

**Implementation Details:**
- Mutates state: `self.type_annotation_map`
- Key calls: `self.type_mappings.items`, `module_and_class_name`, `self.imported_modules.add`, `get_module_of_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:165 (ORMatic.__post_init__)`

#### `ORMatic.wrapped_classes_in_topological_order`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L389-L412`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L389-L412) (24 LOC)

```python
@property
def wrapped_classes_in_topological_order(self) -> list[WrappedClass]
```

**Explanation:** Sibling classes with no ordering constraint between them are emitted in a stable order keyed
on the class identity, so generation does not depend on the (hash-seed-dependent) order in
which classes were discovered. In particular, parametrised generic variants such as
`GenericClass[float]` and `GenericClass[int]` — which share a `__name__` — get a
deterministic relative order.

**Returns:** `list[WrappedClass]` — All wrapped classes in topological order (a parent precedes its children).

**Implementation Details:**
- Key calls: `rx.lexicographical_topological_sort`, `self._topological_tie_break_key`, `wrapped_by_index.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:281 (ORMatic._create_wrapped_tables)`

#### `ORMatic._topological_tie_break_key`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L415-L419`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L415-L419) (5 LOC)

```python
@staticmethod
def _topological_tie_break_key(*, wrapped_class: WrappedClass) -> str
```

**Explanation:** keeps parametrised generic variants (`GenericClass[float]` vs `GenericClass[int]`)
distinct even where their `__name__` coincides.

**Parameters:**
- `wrapped_class`: `WrappedClass`

**Returns:** `str` — A stable, total-ordering string for a wrapped class — its `str` form, which

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:404 (ORMatic.wrapped_classes_in_topological_order)`

#### `ORMatic.open_classes`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L422-L439`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L422-L439) (18 LOC)

```python
@cached_property
def open_classes(self) -> set[type]
```

**Explanation:** Cached property returning `result`.

**Returns:** `set[type]` — The mapped classes whose objects may lie outside their table's hierarchy: interfaces with a table, and every class that some mapped class inherits next to its primary chain. Fields typed with one of them refer to `krrood.ormatic.stored_object.StoredObjectDAO`, and they get a part class for their rows held by other classes' DAOs.

**Implementation Details:**
- Key calls: `self.wrapped_tables.values`, `result.update`, `self.external_tables.values`, `self.part_class_of_external_table`, `result.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:906 (WrappedTable.has_part_class)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1095 (WrappedTable.create_one_to_one_relationship)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1250 (WrappedTable.association_reference)`

#### `ORMatic.tables_by_class`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L442-L453`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L442-L453) (12 LOC)

```python
@cached_property
def tables_by_class(self) -> dict[type, TableLike]
```

**Explanation:** Cached property returning `{wrapped_class.clazz: table for wrapped_class, table in [*self.external_tables.items(), *self.wrapped_tables.items()]}`.

**Returns:** `dict[type, TableLike]` — The table of every mapped class, specialized generics included, generated here or by a dependency.

**Implementation Details:**
- Key calls: `self.external_tables.items`, `self.wrapped_tables.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:851 (WrappedTable.mapped_ancestor_tables)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1050 (WrappedTable.get_table_of_class)`

#### `ORMatic.part_class_of_external_table`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L456-L471`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L456-L471) (16 LOC)

```python
@staticmethod
def part_class_of_external_table(*, external_table: ExternalTable) -> type[PartDataAccessObject] | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `external_table`: `ExternalTable` — A table a dependency maps.

**Returns:** `type[PartDataAccessObject] | None` — A part class an interface already generated for the table, if any.

**Implementation Details:**
- Key calls: `next`, `recursive_subclasses`, `part_class.__dict__.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:432 (ORMatic.open_classes)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:485 (ORMatic.external_tables_needing_part_classes)`

#### `ORMatic.external_tables_needing_part_classes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L474-L489`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L474-L489) (16 LOC)

```python
@property
def external_tables_needing_part_classes(self) -> list[ExternalTable]
```

**Explanation:** Read-only property returning `result`.

**Returns:** `list[ExternalTable]` — The tables of dependencies that a class of this interface inherits next to its primary base, but that no interface generated a part class for yet; this interface generates them.

**Implementation Details:**
- Key calls: `self.wrapped_tables.values`, `isinstance`, `self.part_class_of_external_table`, `any`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:179 (ORMatic.__post_init__)`

#### `ORMatic.mapped_classes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L492-L495`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L492-L495) (4 LOC)

```python
@property
def mapped_classes(self) -> list[type]
```

**Explanation:** Property returning the combined list of all domain classes mapped in this run (both locally generated `wrapped_tables` keys and reused `external_tables` keys), consulted by `FieldToStore.is_mapped` when classifying relationships.

**Returns:** `list[type]`

**Implementation Details:**
- Key calls: `self.wrapped_tables.keys`, `self.external_tables.keys`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:136 (FieldToStore.is_mapped)`
- Test references: `test/krrood_test/test_ormatic/test_interface_scope.py:78 (test_an_interface_maps_no_serializer_of_a_class_outside_our_control)`, `test/krrood_test/test_ormatic/test_interface_scope.py:81 (test_an_interface_maps_no_serializer_of_a_class_outside_our_control)`

#### `ORMatic.field_classifier`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L498-L503`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L498-L503) (6 LOC)

```python
@cached_property
def field_classifier(self) -> FieldClassifier
```

**Explanation:** Cached property returning `FieldClassifier(ormatic=self)`.

**Returns:** `FieldClassifier` — The classifier that decides how each field of the mapped classes is stored.

**Implementation Details:**
- Key calls: `FieldClassifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:993 (WrappedTable.parse_field)`
- Test references: `test/krrood_test/test_ormatic/test_field_storage.py:74 (test_field_is_stored_the_way_its_type_calls_for)`, `test/krrood_test/test_ormatic/test_field_storage.py:108 (test_classification_logs_how_the_field_is_stored)`

#### `ORMatic.table_for`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L505-L515`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L505-L515) (11 LOC)

```python
def table_for(self, *, wrapped_class: WrappedClass) -> TableLike
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `wrapped_class`: `WrappedClass` — The wrapped class to find the table of.

**Returns:** `TableLike` — The `WrappedTable` generated for it, or the `ExternalTable` standing in for it if it is already mapped by a dependency.

**Implementation Details:**
- Raises: `KeyError` (If neither exists for the given class.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:663 (WrappedTable.parent_table)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:669 (WrappedTable.parent_table)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:694 (WrappedTable.parent_table)`

#### `ORMatic.make_all_tables`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L517-L519`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L517-L519) (3 LOC)

```python
def make_all_tables(self)
```

**Explanation:** Primary generation step (7 cross-package production call sites across `generate_orm.py` scripts) that triggers `table.parse_fields()` on every `WrappedTable` in `self.wrapped_tables`, populating columns, foreign keys, single/collection relationships, association tables, and mapper arguments in ancestor-first order.

**Implementation Details:**
- Key calls: `self.wrapped_tables.values`, `table.parse_fields`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 1, dynamic: 0, tests: 7)
- Cross-package callers: `coraplex/scripts/generate_orm.py:34 (<module>)`, `cramph/scripts/generate_orm.py:32 (<module>)`, `experiments/scripts/generate_orm.py:32 (<module>)`, `experiments/src/experiments/ormatic_experiments/scalability.py:239 (_ormatic_scalability_experiment)`, `giskardpy/scripts/generate_orm.py:40 (<module>)`, `segmind/scripts/generate_orm.py:44 (<module>)` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/generate_orm.py:33 (<module>)`
- Test references: `test/krrood_test/conftest.py:151 (generate_sqlalchemy_interface)`, `test/krrood_test/test_ormatic/test_extension.py:47 (test_extension)`, `test/krrood_test/test_ormatic/test_frozen_dataclass.py:37 (_generate_interface)`, `test/krrood_test/test_ormatic/test_frozenset_collection_relationship.py:38 (module)`, `test/krrood_test/test_ormatic/test_sorted_set_collection_relationship.py:40 (module)` (+2 more)

#### `ORMatic.get_type_mappings`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L522-L527`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L522-L527) (6 LOC)

```python
@classmethod
def get_type_mappings(cls) -> TypeDict
```

**Explanation:** Implementation defined in source.

**Returns:** `TypeDict` — The default type mappings that are used by ORMatic.

**Implementation Details:**
- Key calls: `cls`, `ClassDiagram`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/utils.py:176 (_get_default_type_mappings)`

#### `ORMatic.foreign_key_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L529-L533`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L529-L533) (5 LOC)

```python
def foreign_key_name(self, *, wrapped_field: WrappedField) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `wrapped_field`: `WrappedField`

**Returns:** `str` — A foreign key name for the given field.

**Implementation Details:**
- Key calls: `wrapped_field.clazz.clazz.__name__.lower`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ORMatic.to_sqlalchemy_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L535-L543`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L535-L543) (9 LOC)

```python
def to_sqlalchemy_file(self, *, file: TextIO)
```

**Explanation:** Primary output entry point (7 cross-package production call sites) that instantiates `SQLAlchemyGenerator(ormatic=self)` and writes the Jinja2-rendered, ruff-formatted SQLAlchemy declarative ORM module to `file`.

**Contract (Docstring):** Generate a Python file with SQLAlchemy declarative mappings from the ORMatic
models.

**Parameters:**
- `file`: `TextIO` — The file to write to

**Implementation Details:**
- Key calls: `sqlalchemy_generator.to_sqlalchemy_file`, `SQLAlchemyGenerator`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (7 sites) (cross-pkg: 7, intra-pkg: 1, dynamic: 0, tests: 7)
- Cross-package callers: `coraplex/scripts/generate_orm.py:40 (<module>)`, `cramph/scripts/generate_orm.py:38 (<module>)`, `experiments/scripts/generate_orm.py:42 (<module>)`, `experiments/src/experiments/ormatic_experiments/scalability.py:244 (_ormatic_scalability_experiment)`, `giskardpy/scripts/generate_orm.py:46 (<module>)`, `segmind/scripts/generate_orm.py:50 (<module>)` (+1 more)
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/generate_orm.py:44 (<module>)`
- Test references: `test/krrood_test/conftest.py:160 (generate_sqlalchemy_interface)`, `test/krrood_test/test_ormatic/test_extension.py:52 (test_extension)`, `test/krrood_test/test_ormatic/test_frozen_dataclass.py:41 (_generate_interface)`, `test/krrood_test/test_ormatic/test_frozenset_collection_relationship.py:45 (module)`, `test/krrood_test/test_ormatic/test_sorted_set_collection_relationship.py:47 (module)` (+2 more)

#### `ORMatic.default_ignored_classes`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L546-L556`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L546-L556) (11 LOC)

```python
@classproperty
def default_ignored_classes(cls) -> set[type]
```

**Explanation:** Class-level property returning `{SubclassJSONSerializer, ExternalClassJSONSerializer, *recursive_subclasses(ExternalClassJSONSerializer)}`.

**Returns:** `set[type]` — The classes `from_package` never maps, whatever it is told to ignore: classes that give behaviour but describe nothing to store, such as the serializer mixin and every serializer of a class outside our control.

**Implementation Details:**
- Key calls: `recursive_subclasses`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:610 (ORMatic.from_package)`

#### `ORMatic.from_package`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:L559-L664`](../../../../../../../krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py#L559-L664) (106 LOC)

```python
@classmethod
def from_package(cls, *, packages: list[ModuleType], ormatic_interface_dependencies: list[ModuleType], ignored_classes: set[type], type_mappings: dict[type, type], ignore_krrood_test_classes: bool=True) -> ORMatic
```

**Explanation:** High-level factory classmethod (6 cross-package production call sites across `coraplex`, `cramph`, `giskardpy`, `experiments`, and `semantic_digital_twin` ORM scripts) that scans `packages` for dataclasses, inherits upstream tables and mappings transitively via `OrmaticInterfaceChain`, discovers `AlternativeMapping` subclasses from `packages` and `krrood` (filtering `krrood_test` when `ignore_krrood_test_classes=True`), excludes `ignored_classes | default_ignored_classes`, builds a sorted `ClassDiagram`, and returns a configured `ORMatic` instance.

**Contract (Docstring):** Create an instance from a list of packages, dependencies, and ignored classes.

The interface reuses the tables of its dependencies and of every interface they
build on, and takes the alternative mappings of those interfaces, of *packages*
and of krrood itself, whatever else is loaded in the process.

**Parameters:**
- `packages`: `list[ModuleType]` — The packages that should be scanned for dataclasses.
- `ormatic_interface_dependencies`: `list[ModuleType]` — The dependent ormatic_interfaces.
- `ignored_classes`: `set[type]` — The classes that should be ignored, besides the `default_ignored_classes`.
- `type_mappings`: `dict[type, type]` — The type mappings that should be used.
- `ignore_krrood_test_classes`: `bool` = `True` — Rather to ignore classes from the krrood test package.

**Returns:** `ORMatic` — The ORMatic instance.

**Implementation Details:**
- Key calls: `ORMatic`, `OrmaticInterfaceInformation`, `list`, `ClassDiagram`, `sorted`, `all_type_mappings.update`, `alternative_mapping.original_class`, `is_dataclass`, `issubclass`, `set` (+9 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (6 sites) (cross-pkg: 6, intra-pkg: 1, dynamic: 0, tests: 4)
- Cross-package callers: `coraplex/scripts/generate_orm.py:24 (<module>)`, `cramph/scripts/generate_orm.py:23 (<module>)`, `experiments/scripts/generate_orm.py:23 (<module>)`, `giskardpy/scripts/generate_orm.py:31 (<module>)`, `segmind/scripts/generate_orm.py:34 (<module>)`, `semantic_digital_twin/scripts/generate_orm.py:77 (generate_orm)`
- Intra-package callers: `krrood/krrood-probabilistic-models/scripts/generate_orm.py:24 (<module>)`
- Test references: `test/krrood_test/test_ormatic/test_dao_conversion.py:320 (test_from_package_includes_alternative_mappings_when_not_ignoring)`, `test/krrood_test/test_ormatic/test_interface_scope.py:21 (test_interface_takes_no_alternative_mapping_from_a_module_it_does_not_map)`, `test/krrood_test/test_ormatic/test_interface_scope.py:49 (test_interface_building_on_nothing_reuses_no_table_of_a_loaded_interface)`, `test/krrood_test/test_ormatic/test_interface_scope.py:70 (test_an_interface_maps_no_serializer_of_a_class_outside_our_control)`
