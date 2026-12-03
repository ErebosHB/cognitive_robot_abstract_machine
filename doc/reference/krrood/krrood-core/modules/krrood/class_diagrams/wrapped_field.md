[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.class_diagrams.wrapped_field`

- **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py) (619 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 2 classes, 3 top-level functions, 41 total functions/methods (35 active, 0 test-only, 6 unreferenced)

## Overview

Implements `WrappedField` and `TypeResolutionError`, wrapping a dataclass `Field` with lazy type-hint resolution (`resolved_type`, unwrapping `Annotated` and `TypeAliasType`), collection/optional/union/generic introspection (`is_container`, `is_optional`, `contained_type`, `type_endpoint`, `is_many_to_many_relationship`, `is_role_taker`, `is_underspecified_generic`), runtime value/element validation (`accepts_value`, `accepts_element`), and fallback `sys.modules` class search.

> **Module docstring:** The fields of the classes in a class diagram, with what their annotations declare.

## Contents

- **Top-Level Functions:** [`manually_search_for_class_name`](#manually_search_for_class_name), [`search_class_in_globals`](#search_class_in_globals), [`search_class_in_sys_modules`](#search_class_in_sys_modules)
- **Classes:** [`TypeResolutionError`](#class-typeresolutionerror) (1 methods), [`WrappedField`](#class-wrappedfield) (37 methods)

## Top-Level Functions

### `manually_search_for_class_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L563-L588`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L563-L588) (26 LOC)

```python
@lru_cache(maxsize=None)
def manually_search_for_class_name(target_class_name: str) -> type
```

**Explanation:** Memoized fallback resolver that searches the current module's `globals()` and every loaded module in `sys.modules` for classes named `target_class_name`. Raises `TypeResolutionError` if none are found, logs a warning if multiple matches exist, and returns the first match.

**Contract (Docstring):** Searches for a class with the specified name in the current module's `globals()`
dictionary and all loaded modules present in `sys.modules`. This function attempts
to find and resolve the first class that matches the given name. If multiple classes
are found with the same name, a warning is logged, and the first one is returned. If
no matching class is found, an exception is raised.

**Parameters:**
- `target_class_name`: `str` — Name of the class to search for.

**Returns:** `type` — The resolved class with the matching name.

**Implementation Details:**
- Key calls: `len`, `TypeResolutionError`, `logging.warning`, `search_class_in_sys_modules`, `search_class_in_globals`
- Raises: `TypeResolutionError`; `ValueError` (Raised when no class with the specified name can be found.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:200 (WrappedField._find_class_by_name)`

### `search_class_in_globals`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L591-L602`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L591-L602) (12 LOC)

```python
def search_class_in_globals(target_class_name: str) -> list[type]
```

**Explanation:** Searches for a class with the given name in the current module's globals.

**Parameters:**
- `target_class_name`: `str` — The name of the class to search for.

**Returns:** `list[type]` — The resolved classes with the matching name.

**Implementation Details:**
- Key calls: `globals().items`, `globals`, `inspect.isclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:575 (manually_search_for_class_name)`

### `search_class_in_sys_modules`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L605-L619`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L605-L619) (15 LOC)

```python
def search_class_in_sys_modules(target_class_name: str) -> list[type]
```

**Explanation:** Searches for a class with the given name in all loaded modules (via sys.modules).

**Parameters:**
- `target_class_name`: `str`

**Returns:** `list[type]` — Returns `found_classes`.

**Implementation Details:**
- Key calls: `copy(sys.modules).items`, `copy`, `hasattr`, `module.__dict__.items`, `inspect.isclass`, `found_classes.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:576 (manually_search_for_class_name)`

## Classes

### Class `TypeResolutionError`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L57-L65`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L57-L65) | **Bases:** `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Error raised when a type cannot be resolved, even if searched for manually.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* |  |

#### `TypeResolutionError.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L64-L65`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L64-L65) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes the parent `TypeError` message to `f"Could not resolve type for {self.name}"` when `manually_search_for_class_name` fails.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `WrappedField`

**Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L69-L559`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L69-L559) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 23 test

A class that wraps a field of dataclass and provides some utility functions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `WrappedClass` | *(required)* | The wrapped class that the field was created from. |
| `field` | `Field` | *(required)* | The dataclass field object that is wrapped. |
| `public_name` | `str \| None` | `None` | If the field is a relationship managed field, this is public name of the relationship that manages the field. |
| `property_descriptor` | `PropertyDescriptor \| None` | `None` | The property descriptor instance that manages the field. |

#### `WrappedField.container_types`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L96-L102`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L96-L102) (7 LOC)

```python
@classproperty
def container_types(cls) -> tuple[type, ...]
```

**Explanation:** Class-level property returning `(*CollectionKind.ELEMENT_SEQUENCE.value, type, Sequence)`.

**Returns:** `tuple[type, ...]` — The container types that are supported by the parser: the `krrood.class_diagrams.collection_kind.CollectionKind.ELEMENT_SEQUENCE` collections, `type` for `type[X]` and `Sequence` for `Sequence[X]`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:210 (WrappedField.is_container)`

#### `WrappedField.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L104-L105`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L104-L105) (2 LOC)

```python
def __post_init__(self)
```

**Explanation:** Defaults `self.public_name` to `self.field.name` when no explicit descriptor/public alias was passed.

**Implementation Details:**
- Mutates state: `self.public_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.name`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L108-L109`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L108-L109) (2 LOC)

```python
@cached_property
def name(self)
```

**Explanation:** Cached property exposing `self.public_name` as the canonical identifier of the wrapped field throughout `ClassDiagram` and ORM/query consumers.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 91, tests: 6)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:176 (WrappedField._build_initial_namespace)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:174 (WrappedField._build_initial_namespace)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:393 (WrappedField.contained_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:243 (PropertyDescriptor.private_attr_name)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:351 (PropertyDescriptor._ensure_monitored_type)`, `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor_relation.py:533 (PropertyDescriptorRelation.statement)` (+1 more)
- Test references: `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:86 (test_only_marked_fields_are_discovered_in_declaration_order)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:97 (test_inherited_marked_fields_are_discovered)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:109 (test_discovery_discriminates_between_metadata_types)`, `test/krrood_test/test_class_diagram/test_fields_with_metadata.py:139 (_dataclass_field)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:39 (get_field_by_name)` (+1 more)

#### `WrappedField.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L111-L112`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L111-L112) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `WrappedField` by `(self.clazz.clazz, self.field)` for set membership and dictionary keys.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L114-L120`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L114-L120) (7 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Checks equality between two `WrappedField` objects by comparing their owning class `self.clazz.clazz` and underlying dataclass `self.field`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L122-L123`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L122-L123) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a concise diagnostic representation `"<module.Class>.<field_name>"` using `module_and_class_name(self.clazz.clazz)`.

**Implementation Details:**
- Key calls: `module_and_class_name`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.resolved_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L126-L153`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L126-L153) (28 LOC)

```python
@cached_property
def resolved_type(self) -> Any
```

**Explanation:** Cached property resolving postponed string annotations via `get_type_hints_of_object` (seeded with `_build_initial_namespace()`), stripping `Annotated[T, ...]` wrappers to `T`, and iteratively unwrapping PEP 695 `TypeAliasType` (including parameterized aliases) to their underlying concrete type expression.

**Contract (Docstring):** Resolve the type hint for this field.

A field typed `Annotated[T, ...]` resolves to `T`, and a field typed with a
type alias, such as `numpy.typing.NDArray`, to the type it stands for.

**Returns:** `Any` — The resolved type hint.

**Implementation Details:**
- Key calls: `isinstance`, `get_origin`, `get_args`, `get_type_hints_of_object`, `tuple`, `self._build_initial_namespace().items`, `self._build_initial_namespace`
- Raises: `CouldNotResolveType` (If the type cannot be resolved.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (22 sites) (cross-pkg: 0, intra-pkg: 22, dynamic: 4, tests: 23)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:210 (WrappedField.is_container)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:250 (WrappedField._union_members_)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:249 (WrappedField._union_members_)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:251 (WrappedField._union_members_)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:329 (WrappedField.container_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:335 (WrappedField.is_collection_of_builtins)` (+16 more)
- Test references: `test/krrood_test/test_class_diagram/test_generic_type.py:19 (test_generic_type_resolution_simple)`, `test/krrood_test/test_class_diagram/test_generic_type.py:27 (test_generic_type_resolution_nested_single)`, `test/krrood_test/test_class_diagram/test_generic_type.py:28 (test_generic_type_resolution_nested_single)`, `test/krrood_test/test_class_diagram/test_generic_type.py:36 (test_generic_type_resolution_nested_double)`, `test/krrood_test/test_class_diagram/test_generic_type.py:37 (test_generic_type_resolution_nested_double)` (+18 more)

#### `WrappedField._build_initial_namespace`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L155-L177`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L155-L177) (23 LOC)

```python
def _build_initial_namespace(self) -> dict
```

**Explanation:** Build the fallback namespace for resolving the class's annotations.

It holds the class diagram's classes whose names the declaring modules do not
bind, such as names imported only for type checking, so that a module's own
binding wins over a same-named class from another module.

**Returns:** `dict`

**Implementation Details:**
- Key calls: `isinstance`, `self._names_bound_by_declaring_modules_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:142 (WrappedField.resolved_type)`

#### `WrappedField._names_bound_by_declaring_modules_`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L179-L189`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L179-L189) (11 LOC)

```python
def _names_bound_by_declaring_modules_(self) -> set[str]
```

**Explanation:** Implementation defined in source.

**Returns:** `set[str]` — The global names of the modules of the introspected class and its base classes, whose annotations the type resolution evaluates.

**Implementation Details:**
- Key calls: `getattr`, `sys.modules.get`, `names.update`, `vars`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:166 (WrappedField._build_initial_namespace)`

#### `WrappedField._find_class_by_name`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L191-L200`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L191-L200) (10 LOC)

```python
def _find_class_by_name(self, *, class_name: str) -> type
```

**Explanation:** Find a class by name in the class diagram or sys.modules.

**Parameters:**
- `class_name`: `str`

**Returns:** `type`

**Implementation Details:**
- Key calls: `manually_search_for_class_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.is_builtin_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L203-L206`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L203-L206) (4 LOC)

```python
@cached_property
def is_builtin_type(self) -> bool
```

**Explanation:** Cached property returning `True` when `self.type_endpoint` is a builtin type (via `krrood.utils.is_builtin_type`) or `datetime`/`NoneType`.

**Returns:** `bool`

**Implementation Details:**
- Recursive implementation.
- Key calls: `is_builtin_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:417 (WrappedField.is_many_to_one_relationship)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:424 (WrappedField.is_many_to_many_relationship)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:51 (test_builtin_not_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:65 (test_builtin_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:80 (test_builtin_optional_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:93 (test_optional_relationship_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:105 (test_one_to_one_relationship)` (+1 more)

#### `WrappedField.is_container`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L209-L210`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L209-L210) (2 LOC)

```python
@cached_property
def is_container(self) -> bool
```

**Explanation:** Cached property returning whether `get_origin(self.resolved_type)` is in `WrappedField.container_types` (`ELEMENT_SEQUENCE` collections plus `type` and `collections.abc.Sequence`).

**Returns:** `bool`

**Implementation Details:**
- Key calls: `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (12 sites) (cross-pkg: 0, intra-pkg: 12, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:327 (WrappedField.container_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:333 (WrappedField.is_collection_of_builtins)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:344 (WrappedField.is_collection_of_types)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:367 (WrappedField.contained_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:417 (WrappedField.is_many_to_one_relationship)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:424 (WrappedField.is_many_to_many_relationship)` (+6 more)
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:50 (test_builtin_not_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:64 (test_builtin_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:79 (test_builtin_optional_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:163 (test_is_specialized_generic)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:172 (test_is_specialized_generic)`

#### `WrappedField.holds_collection`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L213-L222`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L213-L222) (10 LOC)

```python
@cached_property
def holds_collection(self) -> bool
```

**Explanation:** Whether the field's value is a collection of any
`krrood.class_diagrams.collection_kind.CollectionKind`, or, for a union
such as `Optional`, whether any member of the union is.

**Returns:** `bool` — Returns `any((get_origin(annotation) in CollectionKind.all_classes() for annotation in self._union_members_))`.

**Implementation Details:**
- Key calls: `any`, `get_origin`, `CollectionKind.all_classes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:137 (RippleDownRulesMatchParser._guard_single_valued)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:300 (test_holds_collection)`

#### `WrappedField.declared_value_kind`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L225-L241`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L225-L241) (17 LOC)

```python
@cached_property
def declared_value_kind(self) -> DeclaredValueKind
```

**Explanation:** Whether the field's annotation declares a collection, one value, or neither.

Of a union's members other than `None`, one that declares nothing makes the
union declare nothing, and otherwise one collection makes it a collection.

**Returns:** `DeclaredValueKind`

**Implementation Details:**
- Key calls: `DeclaredValueKind.from_annotation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:812 (Attribute._declared_value_kind_)`

#### `WrappedField._union_members_`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L244-L251`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L244-L251) (8 LOC)

```python
@cached_property
def _union_members_(self) -> tuple[Any, ...]
```

**Explanation:** The members of the field's annotation when it is a union, else the annotation
alone.

**Returns:** `tuple[Any, ...]`

**Implementation Details:**
- Key calls: `is_union_annotation`, `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:221 (WrappedField.holds_collection)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:234 (WrappedField.declared_value_kind)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:263 (WrappedField.accepts_value)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:276 (WrappedField.accepts_element)`

#### `WrappedField.accepts_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L253-L264`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L253-L264) (12 LOC)

```python
def accepts_value(self, *, value: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `value`: `Any` — A value the field may be given.

**Returns:** `bool` — Whether *value* is an instance of a member of the field's annotation, any real number standing for a `float` and any integral number for an `int`. A member no instance check can decide, such as a type variable or `Any`, accepts every value.

**Implementation Details:**
- Key calls: `any`, `self._annotation_accepts_value_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:247 (AttributeTerm.accepts_value)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:381 (test_field_accepts_values_of_its_declared_type)`

#### `WrappedField.accepts_element`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L266-L277`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L266-L277) (12 LOC)

```python
def accepts_element(self, *, element: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `element`: `Any` — A value that may be inserted into the collection the field holds.

**Returns:** `bool` — Whether a member of the field's annotation is a collection whose declared element type admits *element*, as `accepts_value` decides it, or is a member no instance check can decide. A field that declares no collection admits no element.

**Implementation Details:**
- Key calls: `any`, `self._annotation_accepts_element_`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:255 (AttributeTerm.accepts_element)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:403 (test_field_accepts_elements_of_the_collection_it_declares)`

#### `WrappedField._is_undecidable_class_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L280-L286`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L280-L286) (7 LOC)

```python
@staticmethod
def _is_undecidable_class_(*, annotated_class: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotated_class`: `Any` — The class one member of a field's annotation names.

**Returns:** `bool` — Whether no instance check can decide membership of *annotated_class*, as for `Any` or a type variable.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:297 (WrappedField._annotation_accepts_value_)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:314 (WrappedField._annotation_accepts_element_)`

#### `WrappedField._annotation_accepts_value_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L289-L303`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L289-L303) (15 LOC)

```python
@staticmethod
def _annotation_accepts_value_(*, annotation: Any, value: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — One member of a field's annotation.
- `value`: `Any` — A value the field may be given.

**Returns:** `bool` — Whether *value* is an instance of the class *annotation* names, or `True` when it names none.

**Implementation Details:**
- Key calls: `isinstance`, `WrappedField._is_undecidable_class_`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:262 (WrappedField.accepts_value)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:320 (WrappedField._annotation_accepts_element_)`

#### `WrappedField._annotation_accepts_element_`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L306-L323`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L306-L323) (18 LOC)

```python
@staticmethod
def _annotation_accepts_element_(*, annotation: Any, element: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `annotation`: `Any` — One member of a field's annotation.
- `element`: `Any` — A value that may be inserted into the collection the field holds.

**Returns:** `bool` — Whether *annotation* is a collection whose declared element type admits *element*, or names no class an instance check can decide.

**Implementation Details:**
- Key calls: `WrappedField._annotation_accepts_value_`, `CollectionKind.declared_element_type`, `get_args`, `CollectionKind.all_classes`, `WrappedField._is_undecidable_class_`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:275 (WrappedField.accepts_element)`

#### `WrappedField.container_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L326-L329`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L326-L329) (4 LOC)

```python
@cached_property
def container_type(self) -> type | None
```

**Explanation:** Cached property returning `get_origin(self.resolved_type)` when `self.is_container` is true, or `None` otherwise.

**Returns:** `type | None`

**Implementation Details:**
- Key calls: `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 6, tests: 2)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:394 (WrappedField.contained_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:429 (WrappedField.is_iterable)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1348 (WrappedTable.create_json_column)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1347 (WrappedTable.create_json_column)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:103 (test_one_to_one_relationship)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:115 (test_one_to_many_relationship)`

#### `WrappedField.is_collection_of_builtins`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L332-L336`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L332-L336) (5 LOC)

```python
@cached_property
def is_collection_of_builtins(self)
```

**Explanation:** Cached property returning whether the field is a container whose generic type arguments all satisfy `behaves_like_a_built_in_type` (builtins, `UUID`, `Enum`). Currently `UNREFERENCED`.

**Implementation Details:**
- Key calls: `all`, `behaves_like_a_built_in_type`, `get_args`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.is_collection_of_types`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L339-L347`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L339-L347) (9 LOC)

```python
@cached_property
def is_collection_of_types(self) -> bool
```

**Explanation:** Cached property returning `self.is_container and all((field_type in (type, Type) or get_origin(field_type) is type for field_type in get_args(self.resolved_type)))`.

**Returns:** `bool` — Whether the field holds a collection of classes, such as `list[type[X]]`.

**Implementation Details:**
- Key calls: `all`, `get_origin`, `get_args`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.is_optional`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L350-L363`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L350-L363) (14 LOC)

```python
@cached_property
def is_optional(self)
```

**Explanation:** Cached property returning `True` when `self.resolved_type` represents an optional type, handling both `typing.Optional`/`typing.Union[X, None]` and PEP 604 `X | None` (`types.UnionType`) with two arguments including `NoneType`. Used cross-package by ORM and semantic relationship inspectors.

**Contract (Docstring):** `Optional[X]` and the PEP 604 spelling `X | None` denote the same type but
report different origins, so both are recognised here.

**Returns:** Whether the field holds an optional value.

**Implementation Details:**
- Key calls: `get_args`, `len`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 11, dynamic: 0, tests: 6)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:142 (PartRelationshipInspector.may_be_empty)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:367 (WrappedField.contained_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:369 (WrappedField.contained_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:424 (WrappedField.is_many_to_many_relationship)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:455 (WrappedField._unresolved_type_endpoint)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1016 (WrappedTable.create_builtin_column)`, `krrood/krrood-ormatic/src/krrood/ormatic/wrapped_table.py:1031 (WrappedTable.create_type_type_column)` (+5 more)
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:52 (test_builtin_not_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:63 (test_builtin_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:78 (test_builtin_optional_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:91 (test_optional_relationship_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:102 (test_one_to_one_relationship)` (+1 more)

#### `WrappedField.contained_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L366-L395`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L366-L395) (30 LOC)

```python
@cached_property
def contained_type(self)
```

**Explanation:** Cached property extracting the inner element type of a container or optional field (raising `ValueError` if neither). Returns `args[0]` for optionals, computes `common_base_class` across multi-arg `TypeVarTuple` expansions or inner `Union` element types, returns `Type` for bare `Type`, and raises `MissingContainedTypeOfContainer` for unparameterized containers like bare `list`.

**Implementation Details:**
- Key calls: `get_args`, `len`, `common_base_class`, `list`, `get_origin`, `MissingContainedTypeOfContainer`, `ValueError`
- Raises: `MissingContainedTypeOfContainer`; `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:456 (WrappedField._unresolved_type_endpoint)`
- Test references: `test/krrood_test/test_class_diagram/test_cyclic_imports.py:13 (test_unfinished_type_field_info)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:62 (test_builtin_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:77 (test_builtin_optional_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:92 (test_optional_relationship_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:116 (test_one_to_many_relationship)`

#### `WrappedField.is_type_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L398-L405`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L398-L405) (8 LOC)

```python
@cached_property
def is_type_type(self) -> bool
```

**Explanation:** `True` for both the parametrized form (`Type[X]`, whose origin is `type`)
and the bare `type` / `typing.Type` annotation, which has no origin at all.

**Returns:** `bool` — Returns `self.resolved_type in (type, Type) or get_origin(self.resolved_type) is type`.

**Implementation Details:**
- Key calls: `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:161 (Association.many_to_many)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:214 (FieldToStore.holds_a_storable_value)`, `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:415 (TypeRule.applies)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:53 (test_builtin_not_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:127 (test_is_type_type)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:141 (test_is_type_type_for_bare_type_annotation)`

#### `WrappedField.is_enum`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L408-L409`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L408-L409) (2 LOC)

```python
@cached_property
def is_enum(self) -> bool
```

**Explanation:** Cached property returning `issubclass(self.type_endpoint, enum.Enum)`. Currently `UNREFERENCED`.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `issubclass`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.is_many_to_one_relationship`

- **Kind:** `cached_property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L412-L417`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L412-L417) (6 LOC)

```python
@cached_property
def is_many_to_one_relationship(self) -> bool
```

**Explanation:** > **Note:** One-to-one relationships are not possible as its not enforceable that nobody references to the other side.
See `one-to-one relationships <https://docs.sqlalchemy.org/en/21/orm/basic_relationships.html#one-to-one>`_

**Returns:** `bool` — Returns `not self.is_container and (not self.is_builtin_type)`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.is_many_to_many_relationship`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L420-L424`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L420-L424) (5 LOC)

```python
@cached_property
def is_many_to_many_relationship(self) -> bool
```

**Explanation:** Cached property identifying non-optional container fields holding non-builtin domain objects (`self.is_container and not self.is_builtin_type and not self.is_optional`). Used cross-package in `semantic_digital_twin` (`PartRelationshipInspector.holds_many`, `HasSemanticRelationships._store_in_field`) and `ClassDiagram` association cardinality checks.

**Contract (Docstring):** > **Note:** One-to-many relationships are not possible as its not enforceable that nobody references to the other side.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 2, tests: 0)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:134 (PartRelationshipInspector.holds_many)`, `semantic_digital_twin/src/semantic_digital_twin/semantic_annotations/semantic_relationship.py:148 (HasSemanticRelationships._store_in_field)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:160 (Association.many_to_many)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:428 (WrappedField.is_iterable)`

#### `WrappedField.is_iterable`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L427-L430`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L427-L430) (4 LOC)

```python
@cached_property
def is_iterable(self)
```

**Explanation:** Cached property returning `True` when the field represents a many-to-many relationship whose `container_type` implements `__iter__`.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-ontomatic/src/krrood/ontomatic/property_descriptor/property_descriptor.py:269 (PropertyDescriptor.is_iterable)`

#### `WrappedField.type_endpoint`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L433-L444`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L433-L444) (12 LOC)

```python
@cached_property
def type_endpoint(self) -> type
```

**Explanation:** Cached property returning the ultimate target type referenced by the field (unwrapping containers, optionals, and unions via `_unresolved_type_endpoint`), collapsing any bounded `TypeVar` to its `__bound__` while leaving unbounded `TypeVar`s intact. Heavily used across `ClassDiagram`, `krrood-ormatic`, and `semantic_digital_twin`.

**Contract (Docstring):** The concrete type this field ultimately points to, ready to be used directly.

A bounded `TypeVar` is reduced to its bound, since the field is specified to
that bound; an unbounded `TypeVar` is returned unchanged. Predicates that must
reason about the type variable itself use `_unresolved_type_endpoint`.

**Returns:** `type`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 19, dynamic: 7, tests: 5)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/part_finding/relationships.py:120 (PartRelationshipInspector.part_type)`
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:205 (WrappedField.is_builtin_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:204 (WrappedField.is_builtin_type)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:409 (WrappedField.is_enum)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:519 (WrappedField.is_instantiation_of_generic_class)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:526 (WrappedField.is_instantiation_of_generic_class)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:525 (WrappedField.is_instantiation_of_generic_class)` (+13 more)
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:97 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:102 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:212 (test_bounded_type_variable_field_is_specified_to_its_bound)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:86 (test_multi_generic_through_inheritance)`, `test/krrood_test/test_patterns/test_subclass_safe_generic.py:84 (test_multi_generic_through_inheritance)`

#### `WrappedField._unresolved_type_endpoint`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L447-L463`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L447-L463) (17 LOC)

```python
@cached_property
def _unresolved_type_endpoint(self) -> type
```

**Explanation:** The type this field points to before a bounded `TypeVar` is reduced to its
bound: the contained type for containers and optionals, the lowest common
ancestor for unions, otherwise the resolved type.

May be a `TypeVar`.

**Returns:** `type`

**Implementation Details:**
- Key calls: `get_origin`, `get_args`, `common_base_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:441 (WrappedField.type_endpoint)`, `krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:541 (WrappedField.is_underspecified_generic)`

#### `WrappedField.is_role_taker`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L466-L481`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L466-L481) (16 LOC)

```python
@cached_property
def is_role_taker(self) -> bool
```

**Explanation:** Cached property checking whether this field is the `role_taker` slot of a concrete `Role` subclass (lazily importing `Role` to avoid a circular import through `symbol_graph`). Unwraps generic alias origins on `self.clazz.clazz`, excludes the abstract `Role` base class itself, and compares `self.field.name == Role.role_taker_field_name()`.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `Role.role_taker_field_name`, `isinstance`, `issubclass`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:672 (ClassDiagram.get_common_role_taker_associations)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:687 (ClassDiagram.get_role_taker_associations_of_cls)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1038 (ClassDiagram._create_association_relations)`

#### `WrappedField.type_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L484-L500`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L484-L500) (17 LOC)

```python
@property
def type_name(self) -> str
```

**Explanation:** Property formatting a short, module-path-stripped display string for `self.resolved_type`: returns `"None"` for `NoneType`, `__name__` for plain classes, and regex-strips dotted module prefixes (`r"(\w+\.)+(\w+)"`) from generic alias strings.

**Contract (Docstring):** Return the string representation of the field's type.

**Returns:** `str`

**Implementation Details:**
- Key calls: `re.sub`, `str`, `hasattr`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 6, tests: 1)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/exceptions.py:81 (CouldNotResolveType.error_message)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/inference/assembler.py:189 (InferenceAssembler._antecedent_intro)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:87 (InstantiatedAssembler.realize)`, `krrood/krrood-eql/src/krrood/entity_query_language/verbalization/grammar/instantiated/assembler.py:113 (InstantiatedAssembler._bindings)`, `robokudo/src/robokudo/io/cas_view_codecs.py:144 (ViewPayload.to_document)`, `robokudo/src/robokudo/io/cas_view_codecs.py:345 (RosMessageCodec.decode)`
- Test references: `test/krrood_test/test_eql/test_verbalization/test_verbalization.py:2298 (test_instantiated_planner_decomposes_bindings_without_rendering)`

#### `WrappedField.is_required`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L503-L507`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L503-L507) (5 LOC)

```python
@property
def is_required(self) -> bool
```

**Explanation:** Check if the field is required (has no default or default_factory).

**Returns:** `bool` — Returns `self.field.default is MISSING and self.field.default_factory is MISSING`.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `WrappedField.is_instantiation_of_generic_class`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L510-L527`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L510-L527) (18 LOC)

```python
@cached_property
def is_instantiation_of_generic_class(self) -> bool
```

**Explanation:** Check if a type hint is a full parameterization of a generic class.

For example, `GenericClass[int]` is a full parameterization, but `GenericClass`
is not.

**Returns:** `bool` — True if the type hint is a full parameterization of a generic class.

**Implementation Details:**
- Key calls: `len`, `get_args`, `isclass`, `issubclass`, `get_origin`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 7)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:1391 (ClassDiagram._create_nodes_for_specialized_generic_type_hints)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:66 (test_builtin_optional)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:81 (test_builtin_optional_written_with_a_pipe)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:118 (test_one_to_many_relationship)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:150 (test_is_specialized_generic)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:157 (test_is_specialized_generic)` (+2 more)

#### `WrappedField.is_underspecified_generic`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py:L530-L559`](../../../../../../../krrood/krrood-core/src/krrood/class_diagrams/wrapped_field.py#L530-L559) (30 LOC)

```python
@cached_property
def is_underspecified_generic(self) -> bool
```

**Explanation:** Cached property determining whether the field's target type still contains free/unbound generic parameters: returns `True` for an unbounded `TypeVar`, a `Generic` class with non-empty `__parameters__`, or a generic alias with empty `get_args`, while returning `False` for bounded `TypeVar`s and concrete subclasses of generic parents.

**Contract (Docstring):** Check if a type hint is an underspecified generic class.

For example, `GenericClass` is underspecified, but `GenericClass[int]` is not.

**Returns:** `bool` — True if the type hint is an underspecified generic class.

**Implementation Details:**
- Key calls: `issubclass`, `len`, `get_args`, `isclass`, `get_origin`, `inspect.isclass`, `getattr`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-ormatic/src/krrood/ormatic/field_storage.py:198 (FieldToStore.cannot_be_stored)`
- Test references: `test/krrood_test/test_class_diagram/test_wrapped_field.py:202 (test_unbounded_type_variable_field_is_underspecified)`, `test/krrood_test/test_class_diagram/test_wrapped_field.py:211 (test_bounded_type_variable_field_is_specified_to_its_bound)`
