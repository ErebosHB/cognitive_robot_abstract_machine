[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.class_diagram_lookup`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py) (140 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 5 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Provides static type-introspection helpers (`get_wrapped_class`, `get_wrapped_field`, `get_dataclass_field`, `get_field_type_endpoint`, and `get_method_return_type`) querying the symbol graph's `ClassDiagram` with MRO fallbacks for `@property` getters and `TypeVar` bounds. Powers static type inference on `Attribute` and `Call` AST nodes, numeric validation, `Match` construction, and verbalization.

> **Module docstring:** Lookups of a class's wrapped fields and their types in the symbol graph's class diagram.

## Contents

- **Top-Level Functions:** [`get_method_return_type`](#get_method_return_type), [`get_field_type_endpoint`](#get_field_type_endpoint), [`get_wrapped_field`](#get_wrapped_field), [`get_dataclass_field`](#get_dataclass_field), [`get_wrapped_class`](#get_wrapped_class)

## Top-Level Functions

### `get_method_return_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:L32-L48`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py#L32-L48) (17 LOC)

```python
def get_method_return_type(owner_class: type, method_name: str) -> type | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `owner_class`: `type` — The class that owns the method.
- `method_name`: `str` — The name of the method.

**Returns:** `type | None` — The type the method is annotated to return, or `None` when *owner_class* has no such method, the method carries no return annotation, or that annotation cannot be resolved.

**Implementation Details:**
- Key calls: `get_type_hints_of_object(method).get`, `get_type_hints_of_object`, `inspect.isfunction`, `inspect.getattr_static`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:991 (Call._update_type_)`, `krrood/krrood-probabilistic/src/krrood/parametrization/parameterizer.py:584 (UnderspecifiedParameters._resolve_search_variable_name_and_type)`

### `get_field_type_endpoint`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:L51-L89`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py#L51-L89) (39 LOC)

```python
def get_field_type_endpoint(owner_class: type, field_name: str) -> type | None
```

**Explanation:** Resolves the concrete Python type of `field_name` on `owner_class` for EQL type inference, match construction, and verbalization. After unwrapping `TypeVar.__bound__` if needed, it queries `get_wrapped_field(owner_class, field_name)` in the symbol graph's `ClassDiagram` and returns `wrapped_field.type_endpoint` when available. If no dataclass field is registered, it falls back to `inspect.getattr_static` across the MRO for a `@property`, reads its return annotation via `get_type_hints_of_object`, normalizes `SymbolicScalar` subclasses to `float`, and returns `None` when resolution fails.

**Parameters:**
- `owner_class`: `type` — The class of that owns the field.
- `field_name`: `str` — The name of the field.

**Returns:** `type | None` — The type of the field from the class diagram.

**Implementation Details:**
- Key calls: `inspect.getattr_static`, `isinstance`, `get_type_hints_of_object(prop.fget).get`, `get_type_hints_of_object`, `issubclass`, `get_wrapped_field`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:799 (Attribute._update_type_)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:1053 (AttributeMatch._type_)`, `krrood/krrood-planning/src/krrood/planning/assertive_knowledge_action.py:98 (AssertiveKnowledgeAction.applicable_actions)`
- Test references: `test/krrood_test/test_class_diagram/test_annotation_resolution_by_module.py:112 (test_collection_field_resolves_to_the_declaring_modules_class)`, `test/krrood_test/test_class_diagram/test_annotation_resolution_by_module.py:119 (test_single_valued_field_resolves_to_the_declaring_modules_class)`, `test/krrood_test/test_class_diagram/test_annotation_resolution_by_module.py:131 (test_inherited_field_resolves_through_the_module_of_the_base_class)`, `test/krrood_test/test_class_diagram/test_annotation_resolution_by_module.py:140 (test_own_field_resolves_through_the_module_of_the_subclass)`, `test/krrood_test/test_class_diagram/test_annotation_resolution_by_module.py:147 (test_inherited_field_resolves_the_same_on_the_base_class)` (+5 more)

### `get_wrapped_field`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:L92-L111`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py#L92-L111) (20 LOC)

```python
def get_wrapped_field(owner_class: type, field_name: str) -> WrappedField | None
```

**Explanation:** wrapped field instance for it.

**Parameters:**
- `owner_class`: `type` — The class of that owns the field.
- `field_name`: `str` — The name of the field.

**Returns:** `WrappedField | None` — The wrapped field of the class from the symbol graph if it exists, otherwise create a new

**Implementation Details:**
- Key calls: `wrapped_class._wrapped_field_name_map_.get`, `get_dataclass_field`, `WrappedField`, `get_wrapped_class`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:63 (get_field_type_endpoint)`, `krrood/krrood-eql/src/krrood/entity_query_language/core/mapped_variable.py:809 (Attribute._declared_value_kind_)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:246 (AttributeTerm.accepts_value)`, `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:254 (AttributeTerm.accepts_element)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/underspecified.py:132 (RippleDownRulesMatchParser._guard_single_valued)`

### `get_dataclass_field`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:L114-L125`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py#L114-L125) (12 LOC)

```python
def get_dataclass_field(owner_class: type, field_name: str) -> Any | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `owner_class`: `type` — The class of that owns the field.
- `field_name`: `str` — The name of the field.

**Returns:** `Any | None` — The dataclass field of the class if it exists, otherwise None.

**Implementation Details:**
- Key calls: `next`, `fields`, `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:106 (get_wrapped_field)`

### `get_wrapped_class`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:L128-L140`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py#L128-L140) (13 LOC)

```python
def get_wrapped_class(owner_class: type) -> WrappedClass | None
```

**Explanation:** wrapped class instance for it.

**Parameters:**
- `owner_class`: `type`

**Returns:** `WrappedClass | None` — The wrapped owner class of the class from the symbol graph if it exists, otherwise create a new

**Implementation Details:**
- Key calls: `SymbolGraph().class_diagram.get_wrapped_class`, `SymbolGraph`, `WrappedClass`, `is_dataclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/class_diagram_lookup.py:99 (get_wrapped_field)`
