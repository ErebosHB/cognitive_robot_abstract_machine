[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.core.helpers`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py) (49 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 0 classes, 2 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Small core utility module supplying `unwrap_if_literal` (extracting raw Python values from `Literal` AST nodes) and `_resolve_domain` (normalizing user-supplied domains into `InstanceFilteredDomain`, `InstancesOfType` backed by `SymbolGraph` for `Symbol` subclasses, or empty domains for non-`Symbol` SQL/external variables).

> **Module docstring:** Helpers that read literals and resolve the domain a variable is created with.

## Contents

- **Top-Level Functions:** [`unwrap_if_literal`](#unwrap_if_literal), [`_resolve_domain`](#_resolve_domain)

## Top-Level Functions

### `unwrap_if_literal`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py:L20-L25`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py#L20-L25) (6 LOC)

```python
def unwrap_if_literal(value: Any) -> Any
```

**Explanation:** Unwrap a `krrood.entity_query_language.core.variable.Literal` wrapper to get
the raw value; a value that is not a `Literal` is returned as it is.

**Parameters:**
- `value`: `Any`

**Returns:** `Any` — Returns `value._value_ if isinstance(value, Literal) else value`.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:64 (Conclusion.__eq__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:67 (Conclusion.__hash__)`, `krrood/krrood-eql/src/krrood/entity_query_language/rules/conclusion.py:88 (Conclusion.unwrapped_value)`

### `_resolve_domain`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py:L28-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/helpers.py#L28-L49) (22 LOC)

```python
def _resolve_domain(type_: type[T], domain: DomainType | None) -> DomainType | None
```

**Explanation:** Resolve a variable's domain: what `variable` and
`krrood.entity_query_language.query.match.Match._create_or_update_variable_`
both range a variable's values over.

**Parameters:**
- `type_`: `type[T]` — The type of the variable the domain is for.
- `domain`: `DomainType | None` — Iterable of potential values for the variable, or None. If None, the domain is every instance of a Symbol type in the evaluation, else should not be evaluated by EQL but by another evaluator (e.g., EQL To SQL converter in Ormatic).

**Returns:** `DomainType | None` — The given `domain` filtered to instances of `type_`. For a Symbol type with no domain given, every instance of `type_` in the evaluation instead. Otherwise, an expression included, `domain` unchanged.

**Implementation Details:**
- Key calls: `issubclass`, `InstancesOfType`, `is_iterable`, `InstanceFilteredDomain`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/factories.py:161 (variable)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/match.py:517 (Match._create_or_update_variable_)`
