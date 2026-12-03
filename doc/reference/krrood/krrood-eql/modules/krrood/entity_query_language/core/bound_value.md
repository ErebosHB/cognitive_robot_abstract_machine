[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.core.bound_value`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/bound_value.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/bound_value.py) (31 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Minimal leaf module depending solely on the Python standard library that declares the `HasBoundValue` abstract contract (`_bound_value_`). Keeping this interface isolated prevents circular imports between `core/variable.py` (which reads bound values during `InstantiatedVariable` evaluation) and `predicate.py` (which implements `SymbolicCallable` and `Predicate`).

> **Module docstring:** The bound-value contract shared by symbolic callables and read by the query evaluator.

Kept in its own leaf module (depending only on the standard library) so that both
`krrood.entity_query_language.core.variable` and
`krrood.entity_query_language.predicate` can import it without forming an import
cycle.

## Contents

- **Classes:** [`HasBoundValue`](#class-hasboundvalue) (1 methods)

## Classes

### Class `HasBoundValue`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/bound_value.py:L17-L31`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/bound_value.py#L17-L31) | **Bases:** `ABC` | **Class references:** 5 prod, 5 test

A type whose contribution to a query result is computed from keyword arguments.

`krrood.entity_query_language.core.variable.InstantiatedVariable` binds a callable class's
value through `_bound_value_` — the constructed instance for a boolean operation, the
constructed-and-called value for a value operation — rather than probing for the method by name. A
plain function or type does not implement this contract, so the evaluator calls it directly instead.

#### `HasBoundValue._bound_value_`

- **Kind:** `abstract_classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/core/bound_value.py:L29-L31`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/core/bound_value.py#L29-L31) (3 LOC)

```python
@classmethod
@abstractmethod
def _bound_value_(cls, **kwargs: Any) -> Any
```

**Explanation:** values.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `Any` — the value this operation contributes to a query result for the given argument

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.predicate.SymbolicCallable._bound_value_`, `krrood.entity_query_language.predicate.SymbolicFunction._bound_value_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/ground_term.py:409 (BoundValueTerm.live_value)`
