[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../README.md)

# Module `krrood.entity_query_language.property_return_statement`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/property_return_statement.py`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/property_return_statement.py) (51 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Small AST inspection helper exposing `get_accessed_attribute_name_in_return_statement_of_property`, which parses a `@property` getter's source code to extract the field name in `return self.<attr>` and raises typed exceptions (`WrongPropertyReturnStatementImplementation`, `NoReturnStatementInProperty`) on non-conforming properties.

> **Module docstring:** Reading the attribute a property returns from the property's source code.

## Contents

- **Top-Level Functions:** [`get_accessed_attribute_name_in_return_statement_of_property`](#get_accessed_attribute_name_in_return_statement_of_property)

## Top-Level Functions

### `get_accessed_attribute_name_in_return_statement_of_property`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/property_return_statement.py:L21-L51`](../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/property_return_statement.py#L21-L51) (31 LOC)

```python
@lru_cache
def get_accessed_attribute_name_in_return_statement_of_property(property_object: property, clazz: type | None=None) -> str
```

**Explanation:** Statically inspects a Python `property` getter's source code via `inspect.getsource` and `ast.parse(dedent(...))` to extract the backing attribute name from a `return self.<attr>` statement. Raises `WrongPropertyReturnStatementImplementation` if the returned AST node is not an `ast.Attribute` on `self`, or `NoReturnStatementInProperty` if no `ast.Return` exists; used by `Triple` and role/field introspection to map properties to dataclass fields.

**Parameters:**
- `property_object`: `property` — The property to extract the accessed attribute name from.
- `clazz`: `type | None` = `None` — The clazz to extract the accessed attribute name from.

**Returns:** `str` — The accessed attribute name.

**Implementation Details:**
- Key calls: `NoReturnStatementInProperty`, `ast.walk`, `isinstance`, `WrongPropertyReturnStatementImplementation`, `ast.parse`, `dedent`, `inspect.getsource`
- Raises: `NoReturnStatementInProperty`; `WrongPropertyReturnStatementImplementation`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:432 (Triple.subject_field_name)`, `krrood/krrood-eql/src/krrood/entity_query_language/predicate.py:441 (Triple.object_field_name)`
