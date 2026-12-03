[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.datastructures.field_info`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py) (184 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 2 classes, 3 top-level functions, 9 total functions/methods (2 active, 0 test-only, 7 unreferenced)

## Overview

Provides dataclass field introspection (`FieldInfo`) that resolves forward-referenced type annotations (falling back to `manually_search_for_class_name` across `globals()` and `sys.modules` with `warn_multiple_classes` on collisions) and classifies fields into optional, container, `Type[...]`, builtin, `Enum`, or `datetime` categories.

## Contents

- **Top-Level Functions:** [`is_container`](#is_container), [`manually_search_for_class_name`](#manually_search_for_class_name), [`warn_multiple_classes`](#warn_multiple_classes)
- **Classes:** [`ParseError`](#class-parseerror) (0 methods), [`FieldInfo`](#class-fieldinfo) (6 methods)

## Top-Level Functions

### `is_container`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L126-L133`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L126-L133) (8 LOC)

```python
def is_container(clazz: type) -> bool
```

**Explanation:** Check if a class is an iterable.

**Parameters:**
- `clazz`: `type` — The class to check

**Returns:** `bool` — True if the class is an iterable, False otherwise

**Implementation Details:**
- Key calls: `get_origin`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `manually_search_for_class_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L136-L177`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L136-L177) (42 LOC)

```python
def manually_search_for_class_name(target_class_name: str) -> type
```

**Explanation:** Fallback forward-reference resolver used by `FieldInfo.__init__` when `get_type_hints` raises `NameError`. Scans `globals()` and every loaded module's `__dict__` in `sys.modules` for classes matching `target_class_name`, raises `ValueError` if none match, logs a warning via `warn_multiple_classes` if multiple matches exist, and returns the first match.

**Contract (Docstring):** Searches for a class with the specified name in the current module's `globals()`
dictionary and all loaded modules present in `sys.modules`. This function attempts
to find and resolve the first class that matches the given name. If multiple classes
are found with the same name, a warning is logged, and the first one is returned. If
no matching class is found, an exception is raised.

**Parameters:**
- `target_class_name`: `str` — Name of the class to search for.

**Returns:** `type` — The resolved class with the matching name.

**Implementation Details:**
- Key calls: `len`, `ValueError`, `warn_multiple_classes`, `tuple`, `sys.modules.items`, `hasattr`, `module.__dict__.items`, `inspect.isclass`, `found_classes.append`, `globals().items` (+1 more)
- Raises: `ValueError` (Raised when no class with the specified name can be found.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:81 (FieldInfo.__init__)`

### `warn_multiple_classes`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L181-L184`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L181-L184) (4 LOC)

```python
@memoize
def warn_multiple_classes(target_class_name, found_classes)
```

**Explanation:** Logs a `logging.warning` message listing all candidate classes found by `manually_search_for_class_name` when `target_class_name` resolves ambiguously across loaded modules.

**Parameters:**
- `target_class_name`
- `found_classes`

**Implementation Details:**
- Key calls: `logging.warning`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:174 (manually_search_for_class_name)`

## Classes

### Class `ParseError`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L19-L27`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L19-L27) | **Bases:** `TypeError` | **Class references:** 0 prod, 0 test

Error that will be raised when the parser encounters something that can/should not
be parsed.

For instance, Union types

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FieldInfo`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L31-L123`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L31-L123) | **Decorators:** `@dataclass(kw_only=True, unsafe_hash=True)` | **Class references:** 0 prod, 0 test

A class that wraps a field of dataclass and provides some utility functions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `clazz` | `type` | *(required)* | The class that the field is in. |
| `name` | `str` | *(required)* | The name of the field. |
| `type` | `tuple[type, ...]` | *(required)* | The type of the field or inner type of the container if it is a container. |
| `optional` | `bool` | *(required)* | True if the field is optional, False otherwise. |
| `container` | `type \| None` | *(required)* | The type of the container if it is one (list, set, tuple, etc.).  If there is no container this is None |
| `is_type_field` | `bool` | `False` | The field value is a type. |
| `field` | `Field` | `None` | The field instance. |

#### `FieldInfo.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L73-L103`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L73-L103) (31 LOC)

```python
def __init__(self, clazz: type, f: Field)
```

**Explanation:** Introspects a dataclass `Field` `f` on class `clazz` by resolving `get_type_hints(clazz)[self.name]`, catching `NameError` for unresolved forward references by searching loaded modules via `manually_search_for_class_name` and retrying with the imported class injected into `localns`. Unpacks typing arguments to classify `self.optional`, `self.container`, `self.is_type_field`, and normalized `self.type` tuple.

**Parameters:**
- `clazz`: `type`
- `f`: `Field`

**Implementation Details:**
- Mutates state: `self.clazz`, `self.container`, `self.field`, `self.is_type_field`, `self.name`, `self.optional`, `self.type`
- Key calls: `len`, `get_origin`, `make_tuple`, `typing.get_args`, `get_type_hints`, `manually_search_for_class_name`, `importlib.import_module`, `locals`, `getattr`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldInfo.is_builtin_class`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L106-L107`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L106-L107) (2 LOC)

```python
@property
def is_builtin_class(self) -> bool
```

**Explanation:** Property returning `True` when the field is not a generic container (`not self.container`) and every resolved member type in `self.type` originates from Python's `'builtins'` module. Currently unreferenced.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `all`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldInfo.is_container_of_builtin`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L110-L111`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L110-L111) (2 LOC)

```python
@property
def is_container_of_builtin(self) -> bool
```

**Explanation:** Property returning `True` when the field is a generic container (`self.container` is truthy) whose element types in `self.type` all belong to `'builtins'`. Currently unreferenced.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `all`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldInfo.is_type_type`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L114-L115`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L114-L115) (2 LOC)

```python
@property
def is_type_type(self) -> bool
```

**Explanation:** Property returning `self.is_type_field`, indicating whether the field was annotated as `Type[...]` rather than an instance type. Currently unreferenced.

**Returns:** `bool`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldInfo.is_enum`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L118-L119`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L118-L119) (2 LOC)

```python
@property
def is_enum(self)
```

**Explanation:** Property returning `True` when `self.type` resolves to a single class that subclasses `enum.Enum`. Currently unreferenced.

**Implementation Details:**
- Key calls: `len`, `issubclass`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FieldInfo.is_datetime`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:L122-L123`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py#L122-L123) (2 LOC)

```python
@property
def is_datetime(self)
```

**Explanation:** Property returning `True` when `self.type` contains exactly one type equal to `datetime.datetime`. Currently unreferenced.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
