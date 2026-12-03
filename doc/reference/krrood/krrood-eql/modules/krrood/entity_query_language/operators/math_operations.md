[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.operators.math_operations`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/math_operations.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/math_operations.py) (55 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 2 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Declares the `MathOperatorSpecification` dataclass and `MathOperator` enum pairing each symbolic arithmetic operator (`ADD`, `SUBTRACT`, `MULTIPLY`, `DIVIDE`, `FLOOR_DIVIDE`, `MODULO`, `POWER`, `NEGATE`) with its rendered symbol and Python `operator` callable.

> **Module docstring:** Arithmetic operators for the Entity Query Language.

An arithmetic node (see `krrood.entity_query_language.operators.arithmetic`) delegates its
computation to the `MathOperator` it carries: each operator owns both its rendered symbol and the
Python callable that performs it, so the node stays decoupled from the concrete operation.

## Contents

- **Classes:** [`MathOperatorSpecification`](#class-mathoperatorspecification) (0 methods), [`MathOperator`](#class-mathoperator) (0 methods)

## Classes

### Class `MathOperatorSpecification`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/math_operations.py:L20-L37`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/math_operations.py#L20-L37) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 1 prod, 0 test

The symbol and callable that make up one `MathOperator`.

Mixed into `MathOperator` itself (an Enum mix-in type), so each member's
`symbol`/`function` are its own attributes directly, with no separate value
object to forward through.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `symbol` | `str` | *(required)* | The mathematical symbol used when rendering the operator. |
| `function` | `Callable[..., numbers.Number]` | *(required)* | The callable that performs the operation over already-resolved operand values. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MathOperator`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/operators/math_operations.py:L40-L55`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/operators/math_operations.py#L40-L55) | **Bases:** `MathOperatorSpecification`, `Enum` | **Class references:** 21 prod, 0 test

An arithmetic operator usable inside a query.

Each member carries the symbol it renders as and the callable that computes it over
already-resolved operand values.

*No methods defined directly on this class (pure data/enum/marker class).*
