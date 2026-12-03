[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.query.quantifiers`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py) (255 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 10 classes, 0 top-level functions, 15 total functions/methods (13 active, 0 test-only, 2 unreferenced)

## Overview

Defines result-cardinality quantifiers (`ResultQuantifier`, `An`, `The`) and validation constraints (`ResultQuantificationConstraint`, `SingleValueQuantificationConstraint`, `Exactly`, `ExactlyOne`, `AtLeast`, `AtMost`, `Range`). Enforces solution-count bounds during query streaming, raising `NoSolutionFound` or `MultipleSolutionFound` when violated.

> **Module docstring:** Result quantifiers and constraints for the Entity Query Language.

This module defines quantifiers that control how many results are acceptable (e.g.,
an/the) and the constraints used to evaluate result counts.

## Contents

- **Classes:** [`ResultQuantificationConstraint`](#class-resultquantificationconstraint) (2 methods), [`SingleValueQuantificationConstraint`](#class-singlevaluequantificationconstraint) (1 methods), [`Exactly`](#class-exactly) (2 methods), [`ExactlyOne`](#class-exactlyone) (1 methods), [`AtLeast`](#class-atleast) (2 methods), [`AtMost`](#class-atmost) (2 methods), [`Range`](#class-range) (3 methods), [`ResultQuantifier`](#class-resultquantifier) (1 methods), [`An`](#class-an) (0 methods), [`The`](#class-the) (1 methods)

## Classes

### Class `ResultQuantificationConstraint`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L26-L52`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L26-L52) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 1 test

A base class that represents a constraint for quantification.

#### `ResultQuantificationConstraint.assert_satisfaction`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L32-L49`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L32-L49) (18 LOC)

```python
@abstractmethod
def assert_satisfaction(self, *, number_of_solutions: int, quantified_expression: SymbolicExpression, done: bool) -> None
```

**Explanation:** Check if the constraint is satisfied, if not, raise a
QuantificationNotSatisfiedError exception.

**Parameters:**
- `number_of_solutions`: `int` — The current number of solutions.
- `quantified_expression`: `SymbolicExpression` — The query expression being quantified. This will be mentioned in errors.
- `done`: `bool` — Whether all results have been found.

**Returns:** `None`

**Implementation Details:**
- Raises: `Exception` (QuantificationNotSatisfiedError: If the constraint is not satisfied.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.quantifiers.Exactly.assert_satisfaction`, `krrood.entity_query_language.query.quantifiers.ExactlyOne.assert_satisfaction`, `krrood.entity_query_language.query.quantifiers.AtLeast.assert_satisfaction`, `krrood.entity_query_language.query.quantifiers.AtMost.assert_satisfaction`, `krrood.entity_query_language.query.quantifiers.Range.assert_satisfaction`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:126 (Quantification.transform)`, `krrood/krrood-eql/src/krrood/entity_query_language/query/result_transformers.py:132 (Quantification.transform)`

#### `ResultQuantificationConstraint.__repr__`

- **Kind:** `abstractmethod` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L52-L52`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L52-L52) (1 LOC)

```python
@abstractmethod
def __repr__(self)
```

**Explanation:** Abstract representation method implemented by concrete cardinality constraints (`Exactly`, `AtLeast`, `AtMost`, `Range`) to format compact mathematical notation such as `n==1` or `1<=n<=3`.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overridden by: `krrood.entity_query_language.query.quantifiers.Exactly.__repr__`, `krrood.entity_query_language.query.quantifiers.AtLeast.__repr__`, `krrood.entity_query_language.query.quantifiers.AtMost.__repr__`, `krrood.entity_query_language.query.quantifiers.Range.__repr__`

### Class `SingleValueQuantificationConstraint`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L56-L68`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L56-L68) | **Bases:** `ResultQuantificationConstraint`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

A class that represents a single value constraint on the result quantification.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `int` | *(required)* | The exact value of the constraint. |

#### `SingleValueQuantificationConstraint.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L66-L68`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L66-L68) (3 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validates that the cardinality threshold `self.value` is non-negative (`self.value < 0`), raising `NegativeQuantificationError` if an invalid negative count is supplied.

**Implementation Details:**
- Key calls: `NegativeQuantificationError`
- Raises: `NegativeQuantificationError`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `Exactly`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L72-L96`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L72-L96) | **Bases:** `SingleValueQuantificationConstraint` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

A class that represents an exact constraint on the result quantification.

#### `Exactly.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L77-L78`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L77-L78) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats an `Exactly` cardinality constraint as `n==<value>` for error diagnostics and verbalization debugging.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.__repr__`

#### `Exactly.assert_satisfaction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L80-L96`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L80-L96) (17 LOC)

```python
def assert_satisfaction(self, *, number_of_solutions: int, quantified_expression: SymbolicExpression, done: bool) -> None
```

**Explanation (Inherited from `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`):** Check if the constraint is satisfied, if not, raise a
QuantificationNotSatisfiedError exception.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `number_of_solutions`: `int` — The current number of solutions.
- `quantified_expression`: `SymbolicExpression` — The query expression being quantified. This will be mentioned in errors.
- `done`: `bool` — Whether all results have been found.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GreaterThanExpectedNumberOfSolutions`, `LessThanExpectedNumberOfSolutions`
- Raises: `Exception` (QuantificationNotSatisfiedError: If the constraint is not satisfied.); `GreaterThanExpectedNumberOfSolutions`; `LessThanExpectedNumberOfSolutions`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`
- Overridden by: `krrood.entity_query_language.query.quantifiers.ExactlyOne.assert_satisfaction`

### Class `ExactlyOne`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L100-L125`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L100-L125) | **Bases:** `Exactly` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

A definite single-result constraint.

Unlike `Exactly`, it raises the definite-result errors
(`NoSolutionFound` / `MultipleSolutionFound`) directly, so a definite
query (`the`) enforces exactly one result without translating generic
quantification errors.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `int` | `1` | The required number of results, always one. |

#### `ExactlyOne.assert_satisfaction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L115-L125`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L115-L125) (11 LOC)

```python
def assert_satisfaction(self, *, number_of_solutions: int, quantified_expression: SymbolicExpression, done: bool) -> None
```

**Explanation (Inherited from `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`):** Check if the constraint is satisfied, if not, raise a
QuantificationNotSatisfiedError exception.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `number_of_solutions`: `int` — The current number of solutions.
- `quantified_expression`: `SymbolicExpression` — The query expression being quantified. This will be mentioned in errors.
- `done`: `bool` — Whether all results have been found.

**Returns:** `None`

**Implementation Details:**
- Key calls: `NoSolutionFound`, `MultipleSolutionFound`
- Raises: `Exception` (QuantificationNotSatisfiedError: If the constraint is not satisfied.); `MultipleSolutionFound`; `NoSolutionFound`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.Exactly.assert_satisfaction`, `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`

### Class `AtLeast`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L129-L149`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L129-L149) | **Bases:** `SingleValueQuantificationConstraint` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 4 test

A class that specifies a minimum number of results as a quantification constraint.

#### `AtLeast.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L134-L135`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L134-L135) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats an `AtLeast` lower-bound result cardinality constraint as `n>=<self.value>`. Used in `LessThanExpectedNumberOfSolutions` error diagnostics and quantifier debugging output to display the violated minimum solution count.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.__repr__`

#### `AtLeast.assert_satisfaction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L137-L149`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L137-L149) (13 LOC)

```python
def assert_satisfaction(self, *, number_of_solutions: int, quantified_expression: SymbolicExpression, done: bool) -> None
```

**Explanation (Inherited from `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`):** Check if the constraint is satisfied, if not, raise a
QuantificationNotSatisfiedError exception.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `number_of_solutions`: `int` — The current number of solutions.
- `quantified_expression`: `SymbolicExpression` — The query expression being quantified. This will be mentioned in errors.
- `done`: `bool` — Whether all results have been found.

**Returns:** `None`

**Implementation Details:**
- Key calls: `LessThanExpectedNumberOfSolutions`
- Raises: `Exception` (QuantificationNotSatisfiedError: If the constraint is not satisfied.); `LessThanExpectedNumberOfSolutions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:206 (Range.assert_satisfaction)`

### Class `AtMost`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L153-L171`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L153-L171) | **Bases:** `SingleValueQuantificationConstraint` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 3 test

A class that specifies a maximum number of results as a quantification constraint.

#### `AtMost.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L158-L159`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L158-L159) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats an `AtMost` upper-bound result cardinality constraint as `n<=<self.value>`. Used in `GreaterThanExpectedNumberOfSolutions` diagnostics and quantifier inspection to display the violated maximum solution cap.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.__repr__`

#### `AtMost.assert_satisfaction`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L161-L171`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L161-L171) (11 LOC)

```python
def assert_satisfaction(self, *, number_of_solutions: int, quantified_expression: SymbolicExpression, done: bool) -> None
```

**Explanation (Inherited from `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`):** Check if the constraint is satisfied, if not, raise a
QuantificationNotSatisfiedError exception.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `number_of_solutions`: `int` — The current number of solutions.
- `quantified_expression`: `SymbolicExpression` — The query expression being quantified. This will be mentioned in errors.
- `done`: `bool` — Whether all results have been found.

**Returns:** `None`

**Implementation Details:**
- Key calls: `GreaterThanExpectedNumberOfSolutions`
- Raises: `Exception` (QuantificationNotSatisfiedError: If the constraint is not satisfied.); `GreaterThanExpectedNumberOfSolutions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`
- Intra-package callers: `krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:211 (Range.assert_satisfaction)`

### Class `Range`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L175-L218`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L175-L218) | **Bases:** `ResultQuantificationConstraint` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

A class that represents a range constraint on the result quantification.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `at_least` | `AtLeast` | *(required)* | The minimum value of the range. |
| `at_most` | `AtMost` | *(required)* | The maximum value of the range. |

#### `Range.__post_init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L190-L197`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L190-L197) (8 LOC)

```python
def __post_init__(self)
```

**Explanation:** Validate quantification constraints are consistent.

**Implementation Details:**
- Key calls: `InvalidQuantificationRangeError`
- Raises: `InvalidQuantificationRangeError`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Range.assert_satisfaction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L199-L215`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L199-L215) (17 LOC)

```python
def assert_satisfaction(self, *, number_of_solutions: int, quantified_expression: SymbolicExpression, done: bool) -> None
```

**Explanation (Inherited from `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`):** Check if the constraint is satisfied, if not, raise a
QuantificationNotSatisfiedError exception.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `number_of_solutions`: `int` — The current number of solutions.
- `quantified_expression`: `SymbolicExpression` — The query expression being quantified. This will be mentioned in errors.
- `done`: `bool` — Whether all results have been found.

**Returns:** `None`

**Implementation Details:**
- Key calls: `self.at_most.assert_satisfaction`, `self.at_least.assert_satisfaction`
- Raises: `Exception` (QuantificationNotSatisfiedError: If the constraint is not satisfied.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.assert_satisfaction`

#### `Range.__repr__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L217-L218`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L217-L218) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Formats a two-sided `Range` cardinality constraint as `<at_least><=n<=<at_most>`.

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantificationConstraint.__repr__`

### Class `ResultQuantifier`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L222-L237`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L222-L237) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 18 prod, 0 test

Marker for the kind of result quantification a query requests (e.g. `An`,
`The`).

A query stores the requested kind, and its quantification pipeline stage enforces
that kind's default result-count constraint.

#### `ResultQuantifier._default_constraint_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L232-L237`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L232-L237) (6 LOC)

```python
@classmethod
def _default_constraint_(cls) -> ResultQuantificationConstraint | None
```

**Explanation:** Implementation defined in source.

**Returns:** `ResultQuantificationConstraint | None` — The result-count constraint this quantifier kind enforces by default, applied by the query's quantification pipeline stage when no explicit constraint is given.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overridden by: `krrood.entity_query_language.query.quantifiers.The._default_constraint_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:798 (Query._result_transformers_)`

### Class `An`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L241-L244`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L241-L244) | **Bases:** `ResultQuantifier` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 11 prod, 2 test

Quantifier that accepts all matching results.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `The`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L248-L255`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L248-L255) | **Bases:** `ResultQuantifier` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 10 prod, 2 test

Quantifier that requires exactly one result.

#### `The._default_constraint_`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py:L254-L255`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/query/quantifiers.py#L254-L255) (2 LOC)

```python
@classmethod
def _default_constraint_(cls) -> ResultQuantificationConstraint
```

**Explanation:** Implementation defined in source.

**Returns:** `ResultQuantificationConstraint` — The result-count constraint this quantifier kind enforces by default, applied by the query's quantification pipeline stage when no explicit constraint is given.

**Implementation Details:**
- Key calls: `ExactlyOne`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.entity_query_language.query.quantifiers.ResultQuantifier._default_constraint_`
- Polymorphic/dynamic production references: `krrood/krrood-eql/src/krrood/entity_query_language/query/query.py:798 (Query._result_transformers_)`
