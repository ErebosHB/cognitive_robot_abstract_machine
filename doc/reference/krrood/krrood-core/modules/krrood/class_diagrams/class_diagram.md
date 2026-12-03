[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.class_diagram`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py) (1481 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 9 classes, 1 top-level functions, 79 total functions/methods (65 active, 1 test-only, 13 unreferenced)

## Overview

Core UML-style metamodel engine of CRAM (`ClassDiagram`, `WrappedClass`, `WrappedSpecializedGeneric`, `ClassRelation`, `Inheritance`, `Association`, `HasRoleTaker`, `AssociationThroughRoleTaker`, `make_specialized_dataclass`). Builds a `rustworkx.PyDiGraph` of classes, specialized generic aliases, inheritance edges, field associations, and transitive role-taker associations; feeds `krrood-ormatic`, `krrood-ontomatic`, `krrood-eql`, `semantic_digital_twin`, and Graphviz `.dot`/`.svg` export.

> **Module docstring:** The diagram of a set of classes: the classes, their fields, and the inheritance and
association relations between them.

## Contents

- **Top-Level Functions:** [`make_specialized_dataclass`](#make_specialized_dataclass)
- **Classes:** [`ClassRelation`](#class-classrelation) (2 methods), [`Inheritance`](#class-inheritance) (1 methods), [`Association`](#class-association) (6 methods), [`HasRoleTaker`](#class-hasroletaker) (1 methods), [`AssociationThroughRoleTaker`](#class-associationthroughroletaker) (4 methods), [`ParseError`](#class-parseerror) (0 methods), [`WrappedClass`](#class-wrappedclass) (14 methods), [`WrappedSpecializedGeneric`](#class-wrappedspecializedgeneric) (3 methods), [`ClassDiagram`](#class-classdiagram) (47 methods)

## Top-Level Functions

### `make_specialized_dataclass`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1399-L1481`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1399-L1481) (83 LOC)

```python
@memoize
def make_specialized_dataclass(alias: _GenericAlias) -> type
```

**Explanation:** Memoized dynamic class builder synthesizing a concrete dataclass for a specialized generic alias (e.g., `GenericClass[float]`). Maps `template_class.__parameters__` to `get_args(alias)`, resolves each field's hint with `resolve_type`, clones dataclass field defaults/flags plus `{"__origin_field__": f}` metadata, preserves `frozen`/`eq`/`order`/`kw_only`/`slots` options, and calls `dataclasses.make_dataclass` subclassing `template_class`.

**Contract (Docstring):** Build a concrete dataclass for a fully specialized generic alias, e.g.,
GenericClass[float].

The resulting class is intended for internal use only and should never be used
directly.

**Parameters:**
- `alias`: `_GenericAlias` — The fully specialized generic alias to build a dataclass for.

**Returns:** `type` — A concrete dataclass corresponding to the provided alias.

**Implementation Details:**
- Key calls: `dataclasses.make_dataclass`, `hasattr`, `getattr`, `'_'.join`, `repr`, `dataclasses.fields`, `resolved_hints.get`, `resolve_type`, `dict`, `kwargs.pop` (+8 more)
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:495 (WrappedSpecializedGeneric.class_to_introspect)`
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:121 (test_make_specialized_dataclass)`

## Classes

### Class `ClassRelation`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L67-L109`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L67-L109) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 0 test

Abstract base class representing a relationship between two classes in a UML class
diagram.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `WrappedClass` | *(required)* | The source class in the relation. |
| `target` | `WrappedClass` | *(required)* | The target class in the relation. |
| `index` | `int \| None` | `field(init=False, default=None)` | The index of the relation in the dependency graph.  This is used to uniquely identify the relation. |
| `inferred` | `bool` | `field(default=False, init=False)` | Whether this relation was inferred (e.g. associations from role takers) or explicitly defined. |

#### `ClassRelation.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L96-L100`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L96-L100) (5 LOC)

```python
def __str__(self)
```

**Explanation:** Return the relation name for display purposes.

**Returns:** Returns `f'{self.__class__.__name__}'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.class_diagram.Inheritance.__str__`, `krrood.class_diagrams.class_diagram.Association.__str__`, `krrood.class_diagrams.class_diagram.HasRoleTaker.__str__`, `krrood.parametrization.causal_relation.CausalRelation.__str__`

#### `ClassRelation.color`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L103-L109`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L103-L109) (7 LOC)

```python
@property
def color(self) -> str
```

**Explanation:** Default edge color used when visualizing the relation.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1283 (ClassDiagram.graph_to_dot)`

### Class `Inheritance`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L113-L123`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L113-L123) | **Bases:** `ClassRelation` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 3 test

Represents an inheritance (generalization) relationship in UML.

This is an "is-a" relationship where the source class inherits from the target
class. In UML notation, this is represented by a solid line with a hollow triangle
pointing to the parent class.

#### `Inheritance.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L122-L123`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L122-L123) (2 LOC)

```python
def __str__(self)
```

**Explanation (Inherited from `krrood.class_diagrams.class_diagram.ClassRelation.__str__`):** Return the relation name for display purposes.

Returns a human-readable string representation of the instance.

**Returns:** Returns `f'isSuperClassOf'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.ClassRelation.__str__`

### Class `Association`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L127-L179`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L127-L179) | **Bases:** `ClassRelation` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 19 prod, 0 test

Represents a general association relationship between two classes.

This is the most general form of relationship, indicating that instances of one
class are connected to instances of another class. In UML notation, this is shown as
a solid line.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrapped_field` | `WrappedField` | *(required)* | The field in the source class that creates this association with the target class. |

#### `Association.get_original_source_instance_given_this_relation_source_instance`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L141-L152`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L141-L152) (12 LOC)

```python
def get_original_source_instance_given_this_relation_source_instance(self, *, source_instance: Any)
```

**Explanation:** Given a source instance, returns the original source instance that has the
wrapped field of this association.

**Parameters:**
- `source_instance`: `Any`

**Returns:** Returns `source_instance`.

**Implementation Details:**
- Key calls: `isinstance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.class_diagram.AssociationThroughRoleTaker.get_original_source_instance_given_this_relation_source_instance`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:251 (AssociationThroughRoleTaker.get_original_source_instance_given_this_relation_source_instance)`

#### `Association.many_to_many`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L155-L162`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L155-L162) (8 LOC)

```python
@cached_property
def many_to_many(self) -> bool
```

**Explanation:** Whether the association is one-to-many (True) or many-to-one (False).

**Returns:** `bool` — Returns `self.wrapped_field.is_many_to_many_relationship and (not self.wrapped_field.is_type_type)`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Association.get_key`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L164-L170`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L164-L170) (7 LOC)

```python
def get_key(self, *, include_field_name: bool=False) -> tuple
```

**Explanation:** A tuple representing the key of the association.

**Parameters:**
- `include_field_name`: `bool` = `False`

**Returns:** `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:834 (ClassDiagram.get_association_keys_by_source)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:865 (ClassDiagram.to_subdiagram_without_inherited_associations)`
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:36 (test_every_association_between_two_classes_is_keyed)`

#### `Association.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L172-L173`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L172-L173) (2 LOC)

```python
def __str__(self)
```

**Explanation (Inherited from `krrood.class_diagrams.class_diagram.ClassRelation.__str__`):** Return the relation name for display purposes.

Returns a human-readable string representation of the instance.

**Returns:** Returns `f'has-{self.wrapped_field.public_name}'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.ClassRelation.__str__`
- Overridden by: `krrood.class_diagrams.class_diagram.HasRoleTaker.__str__`

#### `Association.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L175-L176`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L175-L176) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes an `Association` by `(self.__class__, self.source.index, self.target.index)` so relations between the same endpoints in the dependency graph can be placed in hash-based collections.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.class_diagram.AssociationThroughRoleTaker.__hash__`

#### `Association.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L178-L179`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L178-L179) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Defines equality between `Association` instances by comparing `hash(self) == hash(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.class_diagram.AssociationThroughRoleTaker.__eq__`

### Class `HasRoleTaker`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L183-L190`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L183-L190) | **Bases:** `Association` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 9 prod, 2 test

This is an association between a role and a role taker where the role class contains
a role taker field.

#### `HasRoleTaker.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L189-L190`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L189-L190) (2 LOC)

```python
def __str__(self)
```

**Explanation (Inherited from `krrood.class_diagrams.class_diagram.ClassRelation.__str__`):** Return the relation name for display purposes.

Returns a human-readable string representation of the instance.

**Returns:** Returns `f'role-taker({self.wrapped_field.public_name})'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.Association.__str__`, `krrood.class_diagrams.class_diagram.ClassRelation.__str__`

### Class `AssociationThroughRoleTaker`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L194-L270`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L194-L270) | **Bases:** `Association` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 3 prod, 2 test

This is an association between a role and a role taker where the role taker class
contains an association.

This applies transitively to the role taker's role takers and so on. The path is a
list of fields that are traversed to get to the target class.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `wrapped_field` | `WrappedField` | `field(init=False)` | The last field in the path that is the association to the target class. |
| `association_path` | `list[Association]` | *(required)* | The path of associations that are traversed to get to the target class. |
| `field_path` | `list[WrappedField]` | `field(init=False)` | The path of fields that are traversed to get to the target class. |
| `inferred` | `bool` | `field(init=False, default=True)` | Redefined inferred to be always true, and never initialized through the init method. |

#### `AssociationThroughRoleTaker.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L223-L232`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L223-L232) (10 LOC)

```python
def __post_init__(self)
```

**Explanation:** Flattens any nested `AssociationThroughRoleTaker` segments inside `self.association_path` into a flat sequence of direct `Association` hops, derives `self.field_path` from each hop's `wrapped_field`, and binds `self.wrapped_field` to the final target-owning field (`self.field_path[-1]`).

**Implementation Details:**
- Mutates state: `self.association_path`, `self.field_path`, `self.wrapped_field`
- Key calls: `isinstance`, `flat_association_path.extend`, `flat_association_path.append`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `AssociationThroughRoleTaker.get_original_source_instance_given_this_relation_source_instance`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L235-L257`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L235-L257) (23 LOC)

```python
@memoize
def get_original_source_instance_given_this_relation_source_instance(self, *, source_instance: Any)
```

**Explanation:** Resolve the instance that actually owns the target, following the role-taker
path.

Walks every field in the path except the last (the association to the target),
so the returned instance is the role taker on which the target association is
declared.

**Parameters:**
- `source_instance`: `Any` — The role instance this association starts from.

**Returns:** The instance along the role-taker path that owns the target association.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `getattr`, `super().get_original_source_instance_given_this_relation_source_instance`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.class_diagrams.class_diagram.Association.get_original_source_instance_given_this_relation_source_instance) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.Association.get_original_source_instance_given_this_relation_source_instance`

#### `AssociationThroughRoleTaker.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L259-L267`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L259-L267) (9 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes an inferred role-taker association by `(self.__class__, self.source.index, tuple(self.association_path), self.target.index)`, distinguishing distinct multi-hop paths between the same role and target class.

**Implementation Details:**
- Key calls: `hash`, `tuple`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.Association.__hash__`

#### `AssociationThroughRoleTaker.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L269-L270`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L269-L270) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Checks equality between `AssociationThroughRoleTaker` instances by comparing `hash(self) == hash(other)`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.Association.__eq__`

### Class `ParseError`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L273-L279`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L273-L279) | **Bases:** `TypeError` | **Class references:** 3 prod, 0 test

Error that will be raised when the parser encounters something that can/should not
be parsed.

For instance, Union types

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WrappedClass`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L283-L479`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L283-L479) | **Bases:** `Generic[T]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 26 test

A node wrapper around a Python class used in the class diagram graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `index` | `int \| None` | `field(init=False, default=None)` | The class unique index in the graph. |
| `clazz` | `type[T]` | *(required)* | The class to be wrapped. |
| `_class_diagram` | `ClassDiagram \| None` | `field(init=False, hash=False, default=None, repr=False)` | The class diagram where this class is part of. |
| `_wrapped_field_name_map_` | `dict[str, WrappedField]` | `field(init=False, hash=False, default_factory=dict, repr=False)` | A mapping from field name to its WrappedField instance. |

#### `WrappedClass.fields_with_metadata`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L312-L323`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L312-L323) (12 LOC)

```python
def fields_with_metadata(self, *, metadata_type: type[FieldMetadata]) -> list[WrappedField]
```

**Explanation:** Filters `self.fields` in declaration order and returns every `WrappedField` carrying metadata of class `metadata_type` (detected via `metadata_type.of_wrapped_field`). Used cross-package (e.g., `coraplex` and `semantic_digital_twin`) to query domain-annotated fields.

**Parameters:**
- `metadata_type`: `type[FieldMetadata]`

**Returns:** `list[WrappedField]` — the fields of this class carrying metadata of *metadata_type*, in declaration order.

**Implementation Details:**
- Key calls: `metadata_type.of_wrapped_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 8)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:64 (HasSemanticRelationships.semantic_relationship_fields)`, `semantic_digital_twin/src/semantic_digital_twin/specifications/semantic_annotations.py:236 (SemanticAnnotationWithRootSpecification._part_whole_fields_by_name)`
- Test references: `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:82 (test_only_marked_fields_are_discovered_in_declaration_order)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:93 (test_inherited_marked_fields_are_discovered)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:105 (test_discovery_discriminates_between_metadata_types)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:116 (test_class_without_marked_fields_discovers_nothing)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:125 (test_non_dataclass_discovers_nothing)` (+3 more)

#### `WrappedClass._get_introspector`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L325-L333`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L325-L333) (9 LOC)

```python
def _get_introspector(self) -> AttributeIntrospector
```

**Explanation:** Implementation defined in source.

**Returns:** `AttributeIntrospector` — The introspector to use for finding the fields to wrap in a WrappedField.

**Implementation Details:**
- Key calls: `DataclassOnlyIntrospector`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:375 (WrappedClass.fields)`

#### `WrappedClass.class_to_introspect`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L336-L340`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L336-L340) (5 LOC)

```python
@cached_property
def class_to_introspect(self) -> type
```

**Explanation:** Cached property returning `self.clazz`.

**Returns:** `type` — The class where the introspector should be called on.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.class_diagram.WrappedSpecializedGeneric.class_to_introspect`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:377 (WrappedClass.fields)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:141 (WrappedField.resolved_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:185 (WrappedField._names_bound_by_declaring_modules_)`

#### `WrappedClass.roles`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L343-L357`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L343-L357) (15 LOC)

```python
@cached_property
def roles(self) -> tuple[WrappedClass, ...]
```

**Explanation:** A tuple of roles that this class plays, represented by the HasRoleTaker
instances.

There are HasRoleTaker edges connecting the roles to this class.

**Returns:** `tuple[WrappedClass, ...]` — Returns `tuple([self._class_diagram.role_association_subgraph[n] for n, _, _ in self._class_diagram.role_association_subgraph.in_edges(self.index)])`.

**Implementation Details:**
- Key calls: `tuple`, `self._class_diagram.role_association_subgraph.in_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1089 (ClassDiagram._infer_role_associations_for_role_taker_association)`

#### `WrappedClass.own_fields`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L360-L365`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L360-L365) (6 LOC)

```python
@cached_property
def own_fields(self) -> list[WrappedField]
```

**Explanation:** Cached property returning only the subset of `self.fields` declared directly on `self.clazz` itself (excluding inherited fields), determined via `own_dataclass_fields(self.clazz)`. Currently `UNREFERENCED` outside tests.

**Returns:** `list[WrappedField]`

**Implementation Details:**
- Key calls: `own_dataclass_fields`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedClass.fields`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L368-L390`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L368-L390) (23 LOC)

```python
@cached_property
def fields(self) -> list[WrappedField]
```

**Explanation:** Return wrapped fields discovered by the diagram’s attribute introspector.

Public names from the introspector are used to index `_wrapped_field_name_map_`.

**Returns:** `list[WrappedField]` — Returns `list(self._wrapped_field_name_map_.values())`.

**Implementation Details:**
- Key calls: `introspector.discover`, `WrappedField`, `list`, `self._wrapped_field_name_map_.values`, `logging.error`, `ParseError`, `self._get_introspector`
- Raises: `ParseError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 10, tests: 15)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:321 (WrappedClass.fields_with_metadata)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:363 (WrappedClass.own_fields)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:405 (WrappedClass.get_field)`, `krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:103 (get_wrapped_field)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:931 (WrappedTable.fields)`
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:94 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:96 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:100 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:101 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_cyclic_imports.py:12 (test_unfinished_type_field_info)` (+10 more)

#### `WrappedClass.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L393-L397`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L393-L397) (5 LOC)

```python
@property
def name(self) -> str
```

**Explanation:** Read-only property returning `self.clazz.__name__`.

**Returns:** `str` — The name of the class that is wrapped.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 62, tests: 7)
- Overridden by: `krrood.class_diagrams.class_diagram.WrappedSpecializedGeneric.name`
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:626 (WrappedTable.tablename)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:119 (StatisticEndpoint.name)`
- Test references: `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:86 (test_only_marked_fields_are_discovered_in_declaration_order)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:97 (test_inherited_marked_fields_are_discovered)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:109 (test_discovery_discriminates_between_metadata_types)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:139 (_dataclass_field)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:39 (get_field_by_name)` (+2 more)

#### `WrappedClass.get_field`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L399-L408`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L399-L408) (10 LOC)

```python
def get_field(self, *, name: str) -> WrappedField
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `name`: `str` — The public name of one of the class's fields.

**Returns:** `WrappedField` — That field.

**Implementation Details:**
- Key calls: `FieldIsUnMappedInClassDiagram`
- Raises: `FieldIsUnMappedInClassDiagram` (If the class has no field of that name.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:80 (AttributeEndpoint.along)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/causal_structure/learning.py:853 (RelationalCausalStructureLearner.record_in_class_diagram)`
- Test references: `test/krrood_test/test_eql/test_causal/test_causal_relations.py:52 (test_the_fields_to_an_attribute_start_at_the_class)`, `test/krrood_test/test_eql/test_causal/test_causal_relations.py:51 (test_the_fields_to_an_attribute_start_at_the_class)`, `test/krrood_test/test_eql/test_causal/test_causal_relations.py:61 (test_a_field_the_class_lacks_raises)`, `test/krrood_test/test_eql/test_causal/test_latent_confounding.py:198 (learned_structure)`, `test/krrood_test/test_eql/test_causal/test_learned_adjustment.py:151 (summer_structures)` (+5 more)

#### `WrappedClass.factory_methods`

- **Kind:** `cached_property` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L411-L416`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L411-L416) (6 LOC)

```python
@cached_property
def factory_methods(self) -> tuple[str, ...]
```

**Explanation:** Cached property returning `factory_method_names(self.clazz)`.

**Returns:** `tuple[str, ...]` — The names of the factory classmethods of the wrapped class (see `krrood.class_diagrams.method_classifier.is_factory_method`).

**Implementation Details:**
- Key calls: `factory_method_names`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/krrood_test/test_patterns/test_role.py:401 (test_wrapped_class_exposes_factory_methods)`, `test/krrood_test/test_patterns/test_role.py:402 (test_wrapped_class_exposes_factory_methods)`, `test/krrood_test/test_patterns/test_role.py:403 (test_wrapped_class_exposes_factory_methods)`

#### `WrappedClass.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L418-L419`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L418-L419) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `WrappedClass` node by `(self.index, self.clazz)` for use in sets, memoization keys, and rustworkx node indexing.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedClass.name_with_entire_path`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L422-L423`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L422-L423) (2 LOC)

```python
@property
def name_with_entire_path(self) -> str
```

**Explanation:** Property returning the module-qualified class name via `module_and_class_name(self.clazz)`. Currently `UNREFERENCED`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `module_and_class_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.class_diagrams.class_diagram.WrappedSpecializedGeneric.name_with_entire_path`

#### `WrappedClass.names_in_postponed_annotations`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L428-L440`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L428-L440) (13 LOC)

```python
@staticmethod
def names_in_postponed_annotations(*, clazz: type) -> set[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `clazz`: `type` — The class whose own annotations are read, not those of its bases.

**Returns:** `set[str]` — The names that the postponed annotations of the class use, such as `shapes` and `Polygon` for an annotation `list[shapes.Polygon]`.

**Implementation Details:**
- Key calls: `vars(clazz).get('__annotations__', {}).values`, `vars(clazz).get`, `vars`, `isinstance`, `ast.walk`, `ast.parse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:454 (WrappedClass.modules_named_in_annotations)`

#### `WrappedClass.modules_named_in_annotations`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L443-L458`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L443-L458) (16 LOC)

```python
@cached_property
def modules_named_in_annotations(self) -> tuple[types.ModuleType, ...]
```

**Explanation:** Cached property returning `tuple(modules.values())`.

**Returns:** `tuple[types.ModuleType, ...]` — The modules that the postponed annotations of the wrapped class and of its bases name, such as the module `shapes` for an annotation `shapes.Polygon`.

**Implementation Details:**
- Key calls: `tuple`, `modules.values`, `inspect.getmodule`, `self.names_in_postponed_annotations`, `vars(owner_module).get`, `vars`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:473 (WrappedClass.resolve_name_in_annotated_modules)`

#### `WrappedClass.resolve_name_in_annotated_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L460-L479`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L460-L479) (20 LOC)

```python
def resolve_name_in_annotated_modules(self, *, name: str) -> Any | None
```

**Explanation:** Resolve a name that an alias of another module refers to, but that the module of
the wrapped class never binds: an annotation `shapes.Tree` reaches a recursive
alias `Tree = Union[Polygon, list["Tree"]]` whose name only `shapes` binds.

**Parameters:**
- `name`: `str` — The name to resolve.

**Returns:** `Any | None` — The one object of that name in a loaded module among `modules_named_in_annotations` and their submodules, or None if there is none or more than one.

**Implementation Details:**
- Key calls: `next`, `iter`, `candidates.values`, `len`, `id`, `vars`, `loaded_package_modules`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/utils.py:273 (resolve_name_in_hierarchy)`

### Class `WrappedSpecializedGeneric`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L483-L499`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L483-L499) | **Bases:** `WrappedClass` | **Decorators:** `@dataclass(kw_only=True, unsafe_hash=True)` | **Class references:** 1 prod, 2 test

Specialization of WrappedClass for completely parameterized generic types, e.g.
Generic[float].

#### `WrappedSpecializedGeneric.name_with_entire_path`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L490-L491`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L490-L491) (2 LOC)

```python
@property
def name_with_entire_path(self) -> str
```

**Explanation:** Overrides `WrappedClass.name_with_entire_path` to return `str(self.clazz)` so parameterized generic aliases render with their concrete type arguments. Currently `UNREFERENCED`.

**Returns:** `str`

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.WrappedClass.name_with_entire_path`

#### `WrappedSpecializedGeneric.class_to_introspect`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L494-L495`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L494-L495) (2 LOC)

```python
@cached_property
def class_to_introspect(self)
```

**Explanation:** Cached property returning `make_specialized_dataclass(self.clazz)`.

**Returns:** The class where the introspector should be called on.

**Implementation Details:**
- Key calls: `make_specialized_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.WrappedClass.class_to_introspect`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:499 (WrappedSpecializedGeneric.name)`

#### `WrappedSpecializedGeneric.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L498-L499`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L498-L499) (2 LOC)

```python
@property
def name(self)
```

**Explanation:** Read-only property returning `self.class_to_introspect.__name__`.

**Returns:** The name of the class that is wrapped.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 7, tests: 0)
- Overrides: `krrood.class_diagrams.class_diagram.WrappedClass.name`
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:169 (Association.get_key)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:406 (WrappedClass.get_field)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1060 (ClassDiagram._create_association_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1281 (ClassDiagram.graph_to_dot)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1432 (make_specialized_dataclass)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1454 (make_specialized_dataclass)` (+1 more)

### Class `ClassDiagram`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L503-L1395`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L503-L1395) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 23 prod, 50 test

A graph of classes and their relations discovered via attribute introspection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `classes` | `list[type]` | *(required)* | A list of classes to be represented in the diagram. |
| `introspector` | `AttributeIntrospector` | `field(default_factory=DataclassOnlyIntrospector, init=True, repr=False)` | The attribute introspector used to discover class attributes. |
| `_dependency_graph` | `rx.PyDiGraph[WrappedClass, ClassRelation]` | `field(default_factory=rx.PyDiGraph, init=False)` | A directed graph representing class relationships. |
| `_cls_wrapped_cls_map` | `dict[type, WrappedClass]` | `field(default_factory=dict, init=False, repr=False)` | A mapping of class types to their corresponding wrapped class instances. |

#### `ClassDiagram.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L534-L538`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L534-L538) (5 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initialize the diagram with the provided classes and build relations.

**Implementation Details:**
- Key calls: `self._rebuild_diagram`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram._rebuild_diagram`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L540-L554`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L540-L554) (15 LOC)

```python
def _rebuild_diagram(self, *, classes: Iterable[type]) -> None
```

**Explanation:** Resets `_cls_wrapped_cls_map` and `_dependency_graph`, registers each class in `classes` (collecting specialized generic dataclasses separately while registering their bare origin class via `add_node`), materializes nodes for all specialized generic type hints via `_create_nodes_for_specialized_generic_type_hints`, and builds all inheritance, association, and inferred role-taker relations via `_create_all_relations`.

**Parameters:**
- `classes`: `Iterable[type]`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self._cls_wrapped_cls_map`, `self._dependency_graph`, `self.classes`
- Key calls: `self._create_all_relations`, `self._create_nodes_for_specialized_generic_type_hints`, `is_dataclass`, `get_origin`, `generics.append`, `self.add_node`, `rx.PyDiGraph`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:538 (ClassDiagram.__post_init__)`

#### `ClassDiagram.get_roles_of_class`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L556-L566`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L556-L566) (11 LOC)

```python
def get_roles_of_class(self, *, cls: type) -> tuple[WrappedClass[Role], ...]
```

**Explanation:** Get all roles that are subclasses of the given class.

**Returns:** `tuple[WrappedClass[Role], ...]` — A tuple of role classes that are roles for the given class (the role taker).

**Implementation Details:**
- Key calls: `self.get_incoming_neighbors_with_relation_type`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.role_takers`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L569-L586`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L569-L586) (18 LOC)

```python
@cached_property
def role_takers(self) -> tuple[type, ...]
```

**Explanation:** Cached property returning `tuple(all_takers)`.

**Returns:** `tuple[type, ...]` — all classes that are role takers.

**Implementation Details:**
- Key calls: `tuple`, `isinstance`, `issubclass`, `wrapped_class.clazz.get_role_taker_type`, `get_origin`, `all_takers.append`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.get_outgoing_associations_with_condition`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L588-L603`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L588-L603) (16 LOC)

```python
def get_outgoing_associations_with_condition(self, *, clazz: type | WrappedClass, condition: Callable[[Association], bool]) -> Iterator[Association]
```

**Explanation:** Get all outgoing associations that match the condition.

**Parameters:**
- `clazz`: `type | WrappedClass` — The source class or wrapped class for which outgoing edges are to be retrieved.
- `condition`: `Callable[[Association], bool]` — The condition to filter relations by.

**Returns:** `Iterator[Association]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_outgoing_relations`, `isinstance`, `condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1071 (ClassDiagram._create_association_relations_inferred_from_role_takers)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:413 (PropertyDescriptor.get_association_of_source_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:441 (PropertyDescriptor.get_superproperties_associations)`

#### `ClassDiagram.get_incoming_associations_with_condition`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L605-L620`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L605-L620) (16 LOC)

```python
def get_incoming_associations_with_condition(self, *, clazz: type | WrappedClass, condition: Callable[[Association], bool]) -> Iterator[Association]
```

**Explanation:** Get all incoming associations that match the condition.

**Parameters:**
- `clazz`: `type | WrappedClass` — The target (class or wrapped class) for which incoming associations are to be retrieved.
- `condition`: `Callable[[Association], bool]` — The condition to filter relations by.

**Returns:** `Iterator[Association]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_incoming_relations`, `isinstance`, `condition`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.get_outgoing_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L622-L634`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L622-L634) (13 LOC)

```python
def get_outgoing_relations(self, *, clazz: type | WrappedClass) -> Iterable[ClassRelation]
```

**Explanation:** Get all outgoing edge relations of the given class.

**Parameters:**
- `clazz`: `type | WrappedClass` — The source class or wrapped class for which outgoing edges are to be retrieved.

**Returns:** `Iterable[ClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_out_edges`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:601 (ClassDiagram.get_outgoing_associations_with_condition)`

#### `ClassDiagram.get_incoming_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L636-L648`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L636-L648) (13 LOC)

```python
def get_incoming_relations(self, *, clazz: type | WrappedClass) -> Iterable[ClassRelation]
```

**Explanation:** Get all incoming edge relations of the given class.

**Parameters:**
- `clazz`: `type | WrappedClass` — The target class or wrapped class for which incoming edges are to be retrieved.

**Returns:** `Iterable[ClassRelation]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.get_in_edges`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:618 (ClassDiagram.get_incoming_associations_with_condition)`

#### `ClassDiagram.get_common_role_taker_associations`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L651-L674`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L651-L674) (24 LOC)

```python
@memoize
def get_common_role_taker_associations(self, *, cls1: type | WrappedClass, cls2: type | WrappedClass) -> tuple[HasRoleTaker | None, HasRoleTaker | None]
```

**Explanation:** Return pair of role-taker associations if both classes point to the same target.

The method checks whether both classes have a HasRoleTaker association to the
same target class and returns the matching associations, otherwise ``(None,
None)``.

**Parameters:**
- `cls1`: `type | WrappedClass`
- `cls2`: `type | WrappedClass`

**Returns:** `tuple[HasRoleTaker | None, HasRoleTaker | None]`

**Implementation Details:**
- Key calls: `self._dependency_graph.in_edges`, `isinstance`, `self.get_role_taker_associations_of_cls`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.get_role_taker_associations_of_cls`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L677-L689`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L677-L689) (13 LOC)

```python
@memoize
def get_role_taker_associations_of_cls(self, *, cls: type | WrappedClass) -> HasRoleTaker | None
```

**Explanation:** Return the role-taker association of a class if present.

A role taker is a field that is a one-to-one relationship and is not optional.

**Returns:** `HasRoleTaker | None`

**Implementation Details:**
- Key calls: `self.get_out_edges`, `isinstance`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:663 (ClassDiagram.get_common_role_taker_associations)`

#### `ClassDiagram.get_neighbors_with_relation_type`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L692-L713`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L692-L713) (22 LOC)

```python
@memoize
def get_neighbors_with_relation_type(self, *, cls: type | WrappedClass, relation_type: type[ClassRelation]) -> tuple[WrappedClass, ...]
```

**Explanation:** Return all neighbors of a class whose connecting edge matches the relation type.

**Parameters:**
- `relation_type`: `type[ClassRelation]` — The type of the relation to filter edges by.

**Returns:** `tuple[WrappedClass, ...]` — A tuple containing the neighbors of the class, filtered by the specified relation type.

**Implementation Details:**
- Key calls: `tuple`, `self._dependency_graph.get_node_data`, `self._dependency_graph.adj(wrapped_cls.index).items`, `self._dependency_graph.adj`, `edge_filter_func`, `isinstance`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.get_outgoing_neighbors_with_relation_type`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L716-L734`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L716-L734) (19 LOC)

```python
@memoize
def get_outgoing_neighbors_with_relation_type(self, *, cls: type | WrappedClass, relation_type: type[ClassRelation]) -> tuple[WrappedClass, ...]
```

**Explanation:** Caches and retrieves the outgoing neighbors of a given class with a specific
relation type using the dependency graph.

**Parameters:**
- `relation_type`: `type[ClassRelation]`

**Returns:** `tuple[WrappedClass, ...]` — A tuple containing the outgoing neighbors of the class, filtered by the specified relation type.

**Implementation Details:**
- Key calls: `tuple`, `find_successors_by_edge`, `isinstance`, `self.get_wrapped_class`
- Raises: `Exception` (Any exceptions raised internally by `find_successors_by_edge` or during class wrapping.)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.get_incoming_neighbors_with_relation_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L737-L746`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L737-L746) (10 LOC)

```python
@memoize
def get_incoming_neighbors_with_relation_type(self, *, cls: type | WrappedClass, relation_type: type[ClassRelation]) -> tuple[WrappedClass, ...]
```

**Explanation:** Memoized graph query resolving `cls` to its `WrappedClass` and calling `self._dependency_graph.find_predecessors_by_edge` to return a tuple of predecessor `WrappedClass` nodes connected by edges matching `isinstance(edge, relation_type)`. Used by `get_roles_of_class` to find all roles attached to a role taker.

**Parameters:**
- `relation_type`: `type[ClassRelation]`

**Returns:** `tuple[WrappedClass, ...]`

**Implementation Details:**
- Key calls: `tuple`, `find_predecessors_by_edge`, `isinstance`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:564 (ClassDiagram.get_roles_of_class)`

#### `ClassDiagram.get_out_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L749-L763`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L749-L763) (15 LOC)

```python
@memoize
def get_out_edges(self, *, cls: type | WrappedClass) -> tuple[ClassRelation, ...]
```

**Explanation:** Caches and retrieves the outgoing edges (relations) for the provided class in a
dependency graph.

**Returns:** `tuple[ClassRelation, ...]` — A tuple of outgoing edges (relations) associated with the provided class.

**Implementation Details:**
- Key calls: `tuple`, `self._dependency_graph.out_edges`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:634 (ClassDiagram.get_outgoing_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:686 (ClassDiagram.get_role_taker_associations_of_cls)`, `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:208 (CausalRelationsOfClass.relations)`
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:82 (test_an_added_relation_is_among_the_outgoing_relations)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:90 (test_an_added_relation_is_among_the_outgoing_relations)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:100 (test_a_removed_relation_is_no_longer_among_the_outgoing_relations)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:104 (test_a_removed_relation_is_no_longer_among_the_outgoing_relations)`

#### `ClassDiagram.get_in_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L765-L779`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L765-L779) (15 LOC)

```python
def get_in_edges(self, *, cls: type | WrappedClass) -> tuple[ClassRelation, ...]
```

**Explanation:** Caches and retrieves the incoming edges (relations) for the provided class in a
dependency graph.

**Returns:** `tuple[ClassRelation, ...]` — A tuple of incoming edges (relations) associated with the provided class.

**Implementation Details:**
- Key calls: `tuple`, `self._dependency_graph.in_edges`, `self.get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:648 (ClassDiagram.get_incoming_relations)`

#### `ClassDiagram.parent_map`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L782-L791`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L782-L791) (10 LOC)

```python
@property
def parent_map(self)
```

**Explanation:** Build parent map from inheritance edges: child_idx -> set(parent_idx)

**Returns:** Returns `parent_map`.

**Implementation Details:**
- Key calls: `isinstance`, `parent_map.setdefault(child_index, set()).add`, `parent_map.setdefault`, `set`, `self._dependency_graph.weighted_edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:798 (ClassDiagram.all_ancestors)`

#### `ClassDiagram.all_ancestors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L793-L810`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L793-L810) (18 LOC)

```python
def all_ancestors(self, *, node_index: int) -> set[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node_index`: `int` — The index of a class in the dependency graph.

**Returns:** `set[int]` — The indices of every class it inherits from, directly or indirectly.

**Implementation Details:**
- Key calls: `stack.pop`, `parent_map.get`, `set`, `seen.add`, `stack.append`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:868 (ClassDiagram.to_subdiagram_without_inherited_associations)`

#### `ClassDiagram.get_association_keys_by_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L812-L836`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L812-L836) (25 LOC)

```python
def get_association_keys_by_source(self, *, include_field_name: bool=False) -> dict[int, set[tuple]]
```

**Explanation:** Scans `self._dependency_graph.weighted_edge_list()` and groups `Association.get_key(include_field_name=...)` tuples into a dict keyed by each edge's source node index. Used by `to_subdiagram_without_inherited_associations` to detect redundant inherited associations.

**Contract (Docstring):** Fetches association keys grouped by their source from the internal dependency
graph.

This method traverses the edges of the dependency graph, identifies
associations, and groups their keys by their source nodes. Optionally includes
the field name of associations in the resulting keys.

:include_field_name: Optional; If True, includes the field name in the
association keys. Defaults to False.

**Parameters:**
- `include_field_name`: `bool` = `False`

**Returns:** `dict[int, set[tuple]]` — A dictionary where the keys are source node identifiers (int), and the values are sets of tuples representing association keys.

**Implementation Details:**
- Key calls: `isinstance`, `association_keys_by_source.setdefault(source_index, set()).add`, `association_keys_by_source.setdefault`, `set`, `relation.get_key`, `self._dependency_graph.weighted_edge_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:854 (ClassDiagram.to_subdiagram_without_inherited_associations)`
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:33 (test_every_association_between_two_classes_is_keyed)`

#### `ClassDiagram.to_subdiagram_without_inherited_associations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L839-L877`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L839-L877) (39 LOC)

```python
@memoize
def to_subdiagram_without_inherited_associations(self, *, include_field_name: bool=False) -> ClassDiagram
```

**Explanation:** Memoized transformation returning a shallow copy of the `ClassDiagram` with a cloned `_dependency_graph` from which any `Association` edge whose key also appears on any transitive superclass (`all_ancestors`) of its source node is pruned, while preserving all `Inheritance` edges. Used by `to_dot()` to avoid visual clutter.

**Contract (Docstring):** Return a new class diagram where association edges that are present on any
ancestor of the source class are removed from descendants.

Inheritance edges are preserved.

**Parameters:**
- `include_field_name`: `bool` = `False`

**Returns:** `ClassDiagram`

**Implementation Details:**
- Key calls: `dependency_graph.remove_edge_from_index`, `isinstance`, `relation.get_key`, `set`, `result.all_ancestors`, `association_keys_by_source.get`, `edges_to_remove.append`, `dependency_graph.edge_index_map().items`, `dependency_graph.edge_index_map`, `result.get_association_keys_by_source` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1251 (ClassDiagram.to_dot)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:552 (SymbolGraph.to_dot)`
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:47 (test_the_diagram_without_inherited_associations_leaves_the_diagram_unchanged)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:62 (test_only_inherited_associations_are_left_out)`

#### `ClassDiagram.wrapped_classes`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L880-L884`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L880-L884) (5 LOC)

```python
@property
def wrapped_classes(self)
```

**Explanation:** Return all wrapped classes present in the diagram.

**Returns:** Returns `self._dependency_graph.nodes()`.

**Implementation Details:**
- Key calls: `self._dependency_graph.nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:576 (ClassDiagram.role_takers)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:973 (ClassDiagram._create_inheritance_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1026 (ClassDiagram._create_association_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1027 (ClassDiagram._create_association_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1323 (ClassDiagram._collect_specialized_generic_types)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:168 (WrappedField._build_initial_namespace)` (+5 more)
- Test references: `test/krrood_test/conftest.py:93 (generate_sqlalchemy_interface)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:24 (test_class_diagram_visualization)`, `test/krrood_test/test_eql/test_symbol_graph.py:24 (test_visualize_symbol_graph)`, `test/krrood_test/test_ormatic/test_forward_ref_resolution.py:74 (TestForwardReferenceResolution.test_multiple_forward_references_resolution)`, `test/semantic_digital_twin_test/test_orm/exception_fields_without_ros.py:30 (main)` (+1 more)

#### `ClassDiagram.associations`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L887-L895`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L887-L895) (9 LOC)

```python
@property
def associations(self) -> list[Association]
```

**Explanation:** Property returning a list of all `Association` edges (including `HasRoleTaker` and `AssociationThroughRoleTaker`) present in `self._dependency_graph`. Used cross-package by `krrood-ormatic` and `semantic_digital_twin`.

**Contract (Docstring):** Return all association relations present in the diagram.

**Returns:** `list[Association]`

**Implementation Details:**
- Key calls: `self._dependency_graph.edges`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 5)
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:258 (_ormatic_scalability_experiment)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1200 (ClassDiagram.role_association_subgraph)`
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:26 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:37 (test_every_association_between_two_classes_is_keyed)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:58 (test_only_inherited_associations_are_left_out)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:72 (test_only_inherited_associations_are_left_out)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:68 (test_only_inherited_associations_are_left_out)`

#### `ClassDiagram.inheritance_relations`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L898-L906`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L898-L906) (9 LOC)

```python
@property
def inheritance_relations(self) -> list[Inheritance]
```

**Explanation:** Property returning a list of all `Inheritance` edges in `self._dependency_graph`, used cross-package when analyzing class hierarchies or building ORM inheritance tables.

**Contract (Docstring):** Return all inheritance relations present in the diagram.

**Returns:** `list[Inheritance]`

**Implementation Details:**
- Key calls: `self._dependency_graph.edges`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 3)
- Cross-package callers: `experiments/src/experiments/ormatic_experiments/scalability.py:259 (_ormatic_scalability_experiment)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1154 (ClassDiagram.inheritance_subgraph_without_unreachable_nodes)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:316 (ORMatic._create_inheritance_graph)`
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:57 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:106 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:113 (test_create_nodes_for_specialized_generic)`

#### `ClassDiagram.ensure_wrapped_class`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L908-L920`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L908-L920) (13 LOC)

```python
def ensure_wrapped_class(self, *, clazz: type) -> WrappedClass
```

**Explanation:** Ensures that the provided class type has a corresponding WrappedClass instance.
If the class type is already a WrappedClass, it is returned as is. Otherwise, a
new WrappedClass instance is created and added to the internal mapping.

**Parameters:**
- `clazz`: `type` — The class type to ensure has a WrappedClass instance.

**Returns:** `WrappedClass` — The associated WrappedClass instance.

**Implementation Details:**
- Key calls: `self.get_wrapped_class`, `WrappedClass`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.get_wrapped_class`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L922-L938`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L922-L938) (17 LOC)

```python
def get_wrapped_class(self, *, clazz: type) -> WrappedClass
```

**Explanation:** Gets the wrapped class corresponding to the provided class type.

If the class type is already a WrappedClass, it will be returned as is.
Otherwise, the method checks if the class type has an associated WrappedClass in
the internal mapping and returns it if found.

**Parameters:**
- `clazz`: `type` — The class type to check or retrieve the associated WrappedClass.

**Returns:** `WrappedClass` — The associated WrappedClass if it exists, None otherwise.

**Implementation Details:**
- Key calls: `ClassIsUnMappedInClassDiagram`, `isinstance`
- Raises: `ClassIsUnMappedInClassDiagram`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (24 sites) (cross-pkg: 0, intra-pkg: 24, dynamic: 0, tests: 33)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:633 (ClassDiagram.get_outgoing_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:647 (ClassDiagram.get_incoming_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:661 (ClassDiagram.get_common_role_taker_associations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:662 (ClassDiagram.get_common_role_taker_associations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:685 (ClassDiagram.get_role_taker_associations_of_cls)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:706 (ClassDiagram.get_neighbors_with_relation_type)` (+18 more)
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:28 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:29 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:30 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:54 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:80 (test_underspecified_classes)` (+28 more)

#### `ClassDiagram.add_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L940-L958`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L940-L958) (19 LOC)

```python
def add_node(self, *, clazz: type | WrappedClass)
```

**Explanation:** Adds a new node to the dependency graph for the specified wrapped class.

The method sets the position of the given wrapped class in the dependency graph,
links it with the current class diagram, and updates the mapping of the
underlying class to the wrapped class.

**Parameters:**
- `clazz`: `type | WrappedClass` — The wrapped class object to be added to the dependency graph.

**Implementation Details:**
- Key calls: `self._dependency_graph.add_node`, `self.get_wrapped_class`, `WrappedClass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:550 (ClassDiagram._rebuild_diagram)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1377 (ClassDiagram._create_nodes_for_specialized_generic_type_hints)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:251 (ORMatic._add_field_typed_interfaces_to_class_diagram)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:325 (ORMatic._add_alternative_mappings_to_class_diagram)`
- Test references: `test/conftest.py:1192 (rclpy_node)`

#### `ClassDiagram._create_all_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L960-L963`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L960-L963) (4 LOC)

```python
def _create_all_relations(self)
```

**Explanation:** Coordinates the three relation-building passes during diagram construction in strict order: `_create_inheritance_relations()`, `_create_association_relations()`, and `_create_association_relations_inferred_from_role_takers()`.

**Implementation Details:**
- Key calls: `self._create_association_relations_inferred_from_role_takers`, `self._create_association_relations`, `self._create_inheritance_relations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:554 (ClassDiagram._rebuild_diagram)`

#### `ClassDiagram._create_inheritance_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L965-L996`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L965-L996) (32 LOC)

```python
def _create_inheritance_relations(self)
```

**Explanation:** Iterates all wrapped classes, extracts base classes via `origin.__bases__` for generic aliases or `_resolve_wrapped_base` over `get_original_bases(clazz.clazz)` for regular classes, and adds an `Inheritance(source=superclass, target=clazz)` edge for every base present in the diagram.

**Contract (Docstring):** Creates inheritance relations between wrapped classes.

Every wrapped class inherits each of its wrapped base classes. A class that
names a parametrized generic among its bases inherits the parametrization where
the diagram holds it, and the generic class otherwise.

**Implementation Details:**
- Key calls: `get_origin`, `inspect.isclass`, `self._resolve_wrapped_base`, `get_original_bases`, `self.get_wrapped_class`, `Inheritance`, `self.add_relation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:961 (ClassDiagram._create_all_relations)`

#### `ClassDiagram._resolve_wrapped_base`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L998-L1008`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L998-L1008) (11 LOC)

```python
def _resolve_wrapped_base(self, *, base: Any) -> Any
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `base`: `Any` — A base as a class statement names it, possibly a parametrized generic.

**Returns:** `Any` — The parametrization if the diagram holds it, and the class it parametrizes otherwise.

**Implementation Details:**
- Key calls: `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:980 (ClassDiagram._create_inheritance_relations)`

#### `ClassDiagram._create_association_relations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1010-L1060`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1010-L1060) (51 LOC)

```python
def _create_association_relations(self)
```

**Explanation:** Inspects every field of every wrapped class to create `HasRoleTaker` edges (resolving the target from `actual_cls.get_role_taker_type()` when `wrapped_field.is_role_taker`) or regular `Association` edges (using `wrapped_field.type_endpoint`, reducing `TypeVar` to its `__bound__`), skipping unmapped targets and emitting per-class `report_progress` lines when `is_progress_wanted()` is enabled.

**Contract (Docstring):** Creates association relations between wrapped classes and their fields.

This method analyzes the fields of wrapped classes and establishes relationships
based on their target types. It determines the appropriate type of association
(e.g., `Association` or `HasRoleTaker`) and adds the determined relations to the
internal collection. Relations are only created when the target class is found
among the wrapped classes.

Resolving a class's field types is the long part of building a diagram, so a
class finished here is what progress is reported against.

**Implementation Details:**
- Key calls: `get_origin`, `isinstance`, `actual_cls.get_role_taker_type`, `self.get_wrapped_class`, `association_type`, `self.add_relation`, `report_progress`, `len`, `is_progress_wanted`
- Raises: `Exception` (This method does not explicitly raise any exceptions.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:962 (ClassDiagram._create_all_relations)`

#### `ClassDiagram._create_association_relations_inferred_from_role_takers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1062-L1078`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1062-L1078) (17 LOC)

```python
def _create_association_relations_inferred_from_role_takers(self)
```

**Explanation:** Create association relations in the roles for associations inferred from role
takers.

**Implementation Details:**
- Key calls: `reversed`, `self.get_outgoing_associations_with_condition`, `isinstance`, `self._infer_role_associations_for_role_taker_association`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:963 (ClassDiagram._create_all_relations)`

#### `ClassDiagram._infer_role_associations_for_role_taker_association`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1080-L1092`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1080-L1092) (13 LOC)

```python
def _infer_role_associations_for_role_taker_association(self, *, role_taker_assoc: Association)
```

**Explanation:** Infer role associations through their role taker association.

**Parameters:**
- `role_taker_assoc`: `Association` — Association of the role taker.

**Implementation Details:**
- Key calls: `self._add_association_through_role_taker`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1076 (ClassDiagram._create_association_relations_inferred_from_role_takers)`

#### `ClassDiagram._add_association_through_role_taker`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1094-L1122`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1094-L1122) (29 LOC)

```python
def _add_association_through_role_taker(self, *, role_clazz: WrappedClass, role_taker_assoc: Association)
```

**Explanation:** Builds an `AssociationThroughRoleTaker` edge connecting `role_clazz` directly to `role_taker_assoc.target` by prepending the `HasRoleTaker` chain from `role_chain_starting_from_node(node=role_clazz)` up to `role_taker_assoc.source`, followed by `role_taker_assoc` itself.

**Contract (Docstring):** Adds an association through a role taker to the class diagram.

It connects the role class with the role taker association target class through
an AssociationThroughRoleTaker relation.

**Parameters:**
- `role_clazz`: `WrappedClass` — Wrapped class of the role.
- `role_taker_assoc`: `Association` — Association of the role taker.

**Implementation Details:**
- Key calls: `self.add_relation`, `AssociationThroughRoleTaker`, `association_path.append`, `list`, `self.role_chain_starting_from_node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1090 (ClassDiagram._infer_role_associations_for_role_taker_association)`

#### `ClassDiagram.wrapped_classes_of_role_associations_subgraph_in_topological_order`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1125-L1134`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1125-L1134) (10 LOC)

```python
@cached_property
def wrapped_classes_of_role_associations_subgraph_in_topological_order(self) -> list[WrappedClass]
```

**Explanation:** Cached property returning `[self._dependency_graph[index] for index in rx.topological_sort(self.role_association_subgraph)]`.

**Returns:** `list[WrappedClass]` — List of all classes in the association subgraph in topological order.

**Implementation Details:**
- Key calls: `rx.topological_sort`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1068 (ClassDiagram._create_association_relations_inferred_from_role_takers)`

#### `ClassDiagram.wrapped_classes_of_inheritance_subgraph_in_topological_order`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1137-L1146`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1137-L1146) (10 LOC)

```python
@cached_property
def wrapped_classes_of_inheritance_subgraph_in_topological_order(self) -> list[WrappedClass]
```

**Explanation:** Cached property returning `[self.inheritance_subgraph[index] for index in rx.topological_sort(self.inheritance_subgraph)]`.

**Returns:** `list[WrappedClass]` — List of all classes in the inheritance subgraph in topological order.

**Implementation Details:**
- Key calls: `rx.topological_sort`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.inheritance_subgraph_without_unreachable_nodes`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1149-L1155`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1149-L1155) (7 LOC)

```python
@cached_property
def inheritance_subgraph_without_unreachable_nodes(self)
```

**Explanation:** Cached property returning `self._dependency_graph.edge_subgraph([(r.source.index, r.target.index) for r in self.inheritance_relations])`.

**Returns:** The subgraph containing only inheritance relations and their incident nodes.

**Implementation Details:**
- Key calls: `self._dependency_graph.edge_subgraph`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.inheritance_subgraph`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1158-L1172`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1158-L1172) (15 LOC)

```python
@cached_property
def inheritance_subgraph(self)
```

**Explanation:** Cached property returning `inheritance_graph`.

**Returns:** The subgraph containing only inheritance relations and their incident nodes.

**Implementation Details:**
- Key calls: `inheritance_graph.remove_edges_from`, `inheritance_graph.edges`, `isinstance`, `self._dependency_graph.subgraph`, `self._dependency_graph.node_indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1145 (ClassDiagram.wrapped_classes_of_inheritance_subgraph_in_topological_order)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1144 (ClassDiagram.wrapped_classes_of_inheritance_subgraph_in_topological_order)`

#### `ClassDiagram.role_chain_starting_from_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1175-L1190`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1175-L1190) (16 LOC)

```python
@memoize
def role_chain_starting_from_node(self, *, node: WrappedClass) -> tuple[HasRoleTaker]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `node`: `WrappedClass`

**Returns:** `tuple[HasRoleTaker]` — The role chain starting from the given node following HasRoleTaker edges.

**Implementation Details:**
- Key calls: `tuple`, `self.role_association_subgraph.out_edges`, `chain.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1109 (ClassDiagram._add_association_through_role_taker)`

#### `ClassDiagram.role_association_subgraph`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1193-L1203`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1193-L1203) (11 LOC)

```python
@cached_property
def role_association_subgraph(self)
```

**Explanation:** Cached property returning `self._dependency_graph.edge_subgraph([(r.source.index, r.target.index) for r in self.associations if isinstance(r, HasRoleTaker)])`.

**Returns:** The subgraph containing only association relations and their incident nodes.

**Implementation Details:**
- Key calls: `self._dependency_graph.edge_subgraph`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:353 (WrappedClass.roles)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:352 (WrappedClass.roles)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1133 (ClassDiagram.wrapped_classes_of_role_associations_subgraph_in_topological_order)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1184 (ClassDiagram.role_chain_starting_from_node)`

#### `ClassDiagram.add_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1205-L1219`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1205-L1219) (15 LOC)

```python
def add_relation(self, *, relation: ClassRelation)
```

**Explanation:** Adds a relation to the internal dependency graph.

The method establishes a directed edge in the graph between the source and
target indices of the provided relation. This function is used to model
dependencies among entities represented within the graph.

:relation: The relation object that contains the source and target entities and
encapsulates the relationship between them.

**Parameters:**
- `relation`: `ClassRelation`

**Implementation Details:**
- Key calls: `clear_memoization_cache`, `self._dependency_graph.add_edge`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:996 (ClassDiagram._create_inheritance_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1058 (ClassDiagram._create_association_relations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1116 (ClassDiagram._add_association_through_role_taker)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1383 (ClassDiagram._create_nodes_for_specialized_generic_type_hints)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:260 (ORMatic._add_field_typed_interfaces_to_class_diagram)`, `krrood/krrood-ormatic/src/krrood/ormatic/ormatic.py:326 (ORMatic._add_alternative_mappings_to_class_diagram)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:88 (test_an_added_relation_is_among_the_outgoing_relations)`, `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:99 (test_a_removed_relation_is_no_longer_among_the_outgoing_relations)`

#### `ClassDiagram.remove_relation`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1221-L1229`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1221-L1229) (9 LOC)

```python
def remove_relation(self, *, relation: ClassRelation) -> None
```

**Explanation:** Removes a relation that `add_relation` added.

**Parameters:**
- `relation`: `ClassRelation` — The relation to remove.

**Returns:** `None`

**Implementation Details:**
- Key calls: `clear_memoization_cache`, `self._dependency_graph.remove_edge_from_index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic/src/krrood/parametrization/causal_relation.py:219 (CausalRelationsOfClass.replace_relations)`
- Test references: `test/krrood_test/test_class_diagram/test_several_relations_between_two_classes.py:102 (test_a_removed_relation_is_no_longer_among_the_outgoing_relations)`

#### `ClassDiagram.to_dot`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1231-L1255`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1231-L1255) (25 LOC)

```python
def to_dot(self, *, filepath: str, format_: str='svg', graph: rx.PyDiGraph | None=None, without_inherited_associations: bool=True)
```

**Explanation:** Exports the diagram (or an explicit `graph`) to a Graphviz output file via `graph_to_dot`. When `graph` is omitted and `without_inherited_associations=True`, uses `to_subdiagram_without_inherited_associations()._dependency_graph` to render a cleaner UML diagram.

**Contract (Docstring):** Convert the given graph or the current one if none is given to a dot file that
can be converted to the given specified output format.

**Parameters:**
- `filepath`: `str` — Filepath to save the output file in.
- `format_`: `str` = `'svg'` — Format of the output file.
- `graph`: `rx.PyDiGraph | None` = `None` — Graph to save the output file to.
- `without_inherited_associations`: `bool` = `True` — Whether to remove association relations that are inherited or not.

**Implementation Details:**
- Key calls: `self.graph_to_dot`, `self.to_subdiagram_without_inherited_associations`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1276 (ClassDiagram.graph_to_dot)`

#### `ClassDiagram.graph_to_dot`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1258-L1296`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1258-L1296) (39 LOC)

```python
@staticmethod
def graph_to_dot(*, filepath: str, graph: rx.PyDiGraph, format_: str='dot')
```

**Explanation:** Static exporter that lazily imports `pydot`, appends the `.{format_}` extension if missing, renders the `PyDiGraph` to DOT source with light-blue class boxes and relation-colored arrows (`rankdir="LR"`), and writes the requested format via `dot.write(...)` with a `/usr/bin/dot` CLI fallback if Graphviz invocation raises `FileNotFoundError`.

**Contract (Docstring):** Convert the given graph to a dot file then output it in the given format.

The format is `dot` by default which will output the raw dot file.

**Parameters:**
- `filepath`: `str` — Filepath to save the output file in.
- `graph`: `rx.PyDiGraph` — Graph to save the output file to.
- `format_`: `str` = `'dot'` — Format of the output file.

**Implementation Details:**
- Key calls: `dot.write`, `filepath.replace`, `os.system`, `os.remove`, `logger.error`, `pydot.graph_from_dot_data`, `graph.to_dot`, `dict`, `str`, `filepath.endswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1255 (ClassDiagram.to_dot)`, `krrood/krrood-core/src/krrood/symbol_graph/symbol_graph.py:559 (SymbolGraph.to_dot)`

#### `ClassDiagram.clear`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1298-L1304`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1298-L1304) (7 LOC)

```python
def clear(self)
```

**Explanation:** Clears all nodes and edges from `self._dependency_graph` and invalidates instance-scoped memoized methods (such as `role_chain_starting_from_node` and `to_subdiagram_without_inherited_associations`) via `clear_memoization_cache(self)`.

**Implementation Details:**
- Key calls: `clear_memoization_cache`, `self._dependency_graph.clear`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/control_loop_experiments/scenarios.py:733 (IsolatedBenchmarkSession.__exit__)`

#### `ClassDiagram.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1306-L1307`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1306-L1307) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `ClassDiagram` by object identity (`hash(id(self))`) so mutable diagram instances can be keys in `@memoize` caches.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1309-L1310`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1309-L1310) (2 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Defines `ClassDiagram` equality strictly by object identity (`self is other`), matching `__hash__`.

**Parameters:**
- `other`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClassDiagram._collect_specialized_generic_types`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1312-L1328`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1312-L1328) (17 LOC)

```python
def _collect_specialized_generic_types(self, *, additional_classes: list | None=None) -> set[type]
```

**Explanation:** Return the set of unique specialized generic types referenced by wrapped class
fields.

**Parameters:**
- `additional_classes`: `list | None` = `None` — Extra types to include in the initial collection set.

**Returns:** `set[type]` — A set of specialized generic type endpoints to be processed.

**Implementation Details:**
- Key calls: `to_process.update`, `to_process.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1346 (ClassDiagram._create_nodes_for_specialized_generic_type_hints)`

#### `ClassDiagram._create_nodes_for_specialized_generic_type_hints`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:L1330-L1395`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py#L1330-L1395) (66 LOC)

```python
def _create_nodes_for_specialized_generic_type_hints(self, *, additional_classes: list | None=None)
```

**Explanation:** Performs a worklist closure over field `type_endpoint`s and `additional_classes` to discover every specialized generic dataclass (e.g., `Box[float]`), substituting bounded `TypeVar` parameters with their bounds when applicable, wrapping each in a `WrappedSpecializedGeneric` node, linking it via `Inheritance` from its origin class, and enqueuing any nested specialized generics referenced by its fields.

**Contract (Docstring):** Creates nodes for specialized generic type hints utilized in the wrapped
classes.

This process involves analyzing fields for references to specialized generic
types, creating corresponding nodes, and establishing inheritance relations as
appropriate. The method ensures that all unique specialized generics referenced
are represented as nodes. This is similar to C++ template resolving.

**Parameters:**
- `additional_classes`: `list | None` = `None`

**Implementation Details:**
- Key calls: `to_process.pop`, `self.get_wrapped_class`, `is_dataclass`, `get_origin`, `all`, `isinstance`, `WrappedSpecializedGeneric`, `self.add_node`, `self.add_relation`, `Inheritance` (+2 more)
- Raises: `ClassIsUnMappedInClassDiagram` (If a class referenced by a field or origin type is not mapped in the class diagram, it will skip further processing for that type.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:551 (ClassDiagram._rebuild_diagram)`
