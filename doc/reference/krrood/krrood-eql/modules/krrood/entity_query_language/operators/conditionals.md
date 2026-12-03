[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.conditionals`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py) (105 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 1 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Implements the `CaseWhen(condition, then_value, else_value)` symbolic conditional expression selectable. Automatically promotes raw Python branch values to `Literal` nodes, propagates `then_value._type_`, and evaluates branch values conditionally per bound result row.

> **Module docstring:** Conditional EQL operator constructs.

## Contents

- **Classes:** [`CaseWhen`](#class-casewhen) (4 methods)

## Classes

### Class `CaseWhen`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:L17-L105`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py#L17-L105) | **Bases:** `Selectable` | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 8 prod, 0 test

Represents a conditional expression: CASE WHEN condition THEN value ELSE else_value END.

Supports both local Python evaluation and SQL translation via the EQL translator.

.. code-block:: python

    action = variable(MoveAction, domain=[])
    query = an(set_of(
        min(case_when(action.polymorphic_type == 'PickUpActionDAO', action.database_id))
    ))

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `SymbolicExpression` | *(required)* | The condition to evaluate. |
| `then_value` | `SymbolicExpression` | *(required)* | The value returned if the condition is true. |
| `else_value` | `SymbolicExpression \| None` | `None` | The value returned if the condition is false.  Defaults to None. |

#### `CaseWhen.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:L48-L60`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py#L48-L60) (13 LOC)

```python
def __post_init__(self)
```

**Explanation:** Initializes a conditional `CaseWhen` expression by propagating `then_value._type_` (if present) onto `self._type_` and registering `condition`, `then_value`, and optional `else_value` via `self._update_children_(...)` so plain Python values are automatically wrapped as `Literal` nodes before calling `super().__post_init__()`.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._type_`
- Key calls: `super().__post_init__`, `super`, `self._update_children_`, `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.Selectable.__post_init__, krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Selectable.__post_init__`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression.__post_init__`

#### `CaseWhen._replace_child_field_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:L62-L79`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py#L62-L79) (18 LOC)

```python
def _replace_child_field_(self, *, old_child: Any, new_child: Any) -> None
```

**Explanation:** Replace every operand that holds *old* with *new*.

**Parameters:**
- `old_child`: `Any` — The old child expression.
- `new_child`: `Any` — The new child expression.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.condition`, `self.else_value`, `self.then_value`
- Key calls: `all`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._replace_child_field_`

#### `CaseWhen._name_`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:L81-L85`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py#L81-L85) (5 LOC)

```python
def _name_(self) -> str
```

**Explanation:** Return the symbolic name of this expression node.

**Returns:** `str` — The name of this symbolic expression.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.Selectable._name_, krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.Selectable._name_`, `krrood.entity_query_language.core.base_expressions.SymbolicExpression._name_`

#### `CaseWhen._evaluate__`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py:L87-L105`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/conditionals.py#L87-L105) (19 LOC)

```python
def _evaluate__(self, *, sources: Any) -> Any
```

**Explanation:** Evaluate the condition locally in Python.

**Parameters:**
- `sources`: `Any` — The variable bindings for evaluation

**Returns:** `Any` — then_value if condition is true, else_value otherwise

**Implementation Details:**
- Key calls: `self.else_value._evaluate__`, `self.then_value._evaluate__`, `isinstance`, `bool`, `len`, `self.condition._evaluate__`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate__`
