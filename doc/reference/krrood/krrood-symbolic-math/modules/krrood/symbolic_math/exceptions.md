[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-symbolic-math`)](../../../README.md)

# Module `krrood.symbolic_math.exceptions`

- **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py) (279 lines)
- **Package / Subpackage:** `krrood/krrood-symbolic-math`
- **Definitions:** 18 classes, 0 top-level functions, 24 total functions/methods (24 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `SymbolicMathError` and `FloatVariableDataError` `DataclassException` hierarchies raised across `krrood-symbolic-math`. Covers operand/type errors (`UnsupportedOperationError`, `UnhashableExpressionError`, `CannotConvertToStringError`), dimension mismatches (`WrongDimensionsError`, `NotScalerError`, `NotSquareMatrixError`, `NotColumnVectorError`), variable/argument validation (`HasFreeVariablesError`, `NoFreeVariablesError`, `ExpressionEvaluationError`, `WrongNumberOfArgsError`, `NotEnoughArgumentsError`, `DuplicateVariablesError`), and `FloatVariableData` registration conflicts (`FloatVariableAlreadyHasResolveError`, `SymbolicMathExpressionNotRegisteredError`, `SymbolicMathExpressionAlreadyRegisteredError`).

> **Module docstring:** The errors symbolic math raises.

## Contents

- **Classes:** [`SymbolicMathError`](#class-symbolicmatherror) (0 methods), [`UnsupportedOperationError`](#class-unsupportedoperationerror) (2 methods), [`UnhashableExpressionError`](#class-unhashableexpressionerror) (2 methods), [`CannotConvertToStringError`](#class-cannotconverttostringerror) (2 methods), [`WrongDimensionsError`](#class-wrongdimensionserror) (2 methods), [`NotScalerError`](#class-notscalererror) (0 methods), [`NotSquareMatrixError`](#class-notsquarematrixerror) (0 methods), [`NotColumnVectorError`](#class-notcolumnvectorerror) (0 methods), [`HasFreeVariablesError`](#class-hasfreevariableserror) (2 methods), [`NoFreeVariablesError`](#class-nofreevariableserror) (2 methods), [`ExpressionEvaluationError`](#class-expressionevaluationerror) (0 methods), [`WrongNumberOfArgsError`](#class-wrongnumberofargserror) (2 methods), [`NotEnoughArgumentsError`](#class-notenoughargumentserror) (2 methods), [`DuplicateVariablesError`](#class-duplicatevariableserror) (2 methods), [`FloatVariableDataError`](#class-floatvariabledataerror) (0 methods), [`FloatVariableAlreadyHasResolveError`](#class-floatvariablealreadyhasresolveerror) (2 methods), [`SymbolicMathExpressionNotRegisteredError`](#class-symbolicmathexpressionnotregisterederror) (2 methods), [`SymbolicMathExpressionAlreadyRegisteredError`](#class-symbolicmathexpressionalreadyregisterederror) (2 methods)

## Classes

### Class `SymbolicMathError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L18-L21`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L18-L21) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 0 test

Represents an error specifically related to symbolic mathematics operations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnsupportedOperationError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L25-L49`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L25-L49) | **Bases:** `SymbolicMathError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 3 test

Represents an error for unsupported operations between incompatible types.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `operation` | `str` | *(required)* | The name of the operation that was attempted (e.g., '+', '-', etc.). |
| `left` | `Any` | *(required)* | The first argument involved in the operation. |
| `right` | `Any` | *(required)* | The second argument involved in the operation. |

#### `UnsupportedOperationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L45-L46`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L45-L46) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedOperationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L48-L49`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L48-L49) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnhashableExpressionError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L53-L67`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L53-L67) | **Bases:** `SymbolicMathError`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an expression that is not a scalar is hashed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicMathType` | *(required)* | The expression that was hashed. |

#### `UnhashableExpressionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L63-L64`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L63-L64) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnhashableExpressionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L66-L67`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L66-L67) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `CannotConvertToStringError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L71-L82`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L71-L82) | **Bases:** `SymbolicMathError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 4 test

Raised when a symbolic math expression cannot be converted to a string.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicMathType` | *(required)* |  |

#### `CannotConvertToStringError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L78-L79`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L78-L79) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotConvertToStringError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L81-L82`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L81-L82) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WrongDimensionsError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L86-L98`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L86-L98) | **Bases:** `SymbolicMathError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 16 prod, 10 test

Represents an error for mismatched dimensions.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_dimensions` | `tuple[int, int] \| str` | *(required)* |  |
| `actual_dimensions` | `tuple[int, int]` | *(required)* |  |

#### `WrongDimensionsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L94-L95`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L94-L95) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WrongDimensionsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L97-L98`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L97-L98) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotScalerError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L102-L107`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L102-L107) | **Bases:** `WrongDimensionsError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Exception raised for errors when a non-scalar input is provided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_dimensions` | `tuple[int, int]` | `field(default=(1, 1), init=False)` |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NotSquareMatrixError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L111-L118`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L111-L118) | **Bases:** `WrongDimensionsError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 3 test

Represents an error raised when an operation requires a square matrix but the input
is not.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_dimensions` | `tuple[int, int]` | `field(default='square', init=False)` |  |
| `actual_dimensions` | `tuple[int, int]` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `NotColumnVectorError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L122-L128`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L122-L128) | **Bases:** `WrongDimensionsError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when data that is expected to describe a vector has more than one column.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_dimensions` | `str` | `field(default='(n, 1)', init=False)` |  |
| `actual_dimensions` | `tuple[int, int]` | *(required)* |  |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `HasFreeVariablesError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L132-L143`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L132-L143) | **Bases:** `SymbolicMathError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 9 prod, 13 test

Raised when an operation can't be performed on an expression with free variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[FloatVariable]` | *(required)* |  |

#### `HasFreeVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L139-L140`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L139-L140) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `HasFreeVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L142-L143`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L142-L143) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoFreeVariablesError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L147-L156`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L147-L156) | **Bases:** `SymbolicMathError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an operation can't be performed on an expression with NO free variables.

#### `NoFreeVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L152-L153`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L152-L153) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoFreeVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L155-L156`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L155-L156) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ExpressionEvaluationError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L159-L163`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L159-L163) | **Bases:** `SymbolicMathError` | **Class references:** 1 prod, 0 test

Represents an exception raised during the evaluation of a symbolic mathematical
expression.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WrongNumberOfArgsError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L167-L180`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L167-L180) | **Bases:** `ExpressionEvaluationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

This error is specifically used in expression evaluation scenarios where a certain
number of arguments are required and the actual number provided is incorrect.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expected_number_of_args` | `int` | *(required)* |  |
| `actual_number_of_args` | `int` | *(required)* |  |

#### `WrongNumberOfArgsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L176-L177`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L176-L177) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WrongNumberOfArgsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L179-L180`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L179-L180) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotEnoughArgumentsError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L184-L206`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L184-L206) | **Bases:** `SymbolicMathError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Raised when an operation is called with fewer arguments than it requires.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `minimum_number_of_arguments` | `int` | *(required)* | The smallest number of arguments the operation accepts. |
| `actual_number_of_arguments` | `int` | *(required)* | The number of arguments the operation was called with. |

#### `NotEnoughArgumentsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L199-L203`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L199-L203) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotEnoughArgumentsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L205-L206`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L205-L206) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DuplicateVariablesError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L210-L222`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L210-L222) | **Bases:** `SymbolicMathError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when duplicate variables are found in an operation that requires unique
variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[FloatVariable]` | *(required)* |  |

#### `DuplicateVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L218-L219`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L218-L219) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DuplicateVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L221-L222`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L221-L222) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `FloatVariableDataError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L226-L229`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L226-L229) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Represents an error specific to FloatVariableData operations.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FloatVariableAlreadyHasResolveError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L233-L247`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L233-L247) | **Bases:** `FloatVariableDataError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when the float variables of an expression already have a resolver.

This indicates that the variable is managed by something else, e.g., the world's
state of semantic digital twin.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `FloatVariable` | *(required)* |  |

#### `FloatVariableAlreadyHasResolveError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L243-L244`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L243-L244) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FloatVariableAlreadyHasResolveError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L246-L247`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L246-L247) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SymbolicMathExpressionNotRegisteredError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L251-L263`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L251-L263) | **Bases:** `FloatVariableDataError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Raised when a symbolic math expression is not registered at this `FloatVariableData`
for evaluation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicMathType` | *(required)* |  |

#### `SymbolicMathExpressionNotRegisteredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L259-L260`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L259-L260) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SymbolicMathExpressionNotRegisteredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L262-L263`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L262-L263) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SymbolicMathExpressionAlreadyRegisteredError`

**Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L267-L279`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L267-L279) | **Bases:** `FloatVariableDataError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a symbolic math expression is already registered at a different
`FloatVariableData`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicMathType` | *(required)* |  |

#### `SymbolicMathExpressionAlreadyRegisteredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L275-L276`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L275-L276) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SymbolicMathExpressionAlreadyRegisteredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py:L278-L279`](../../../../../../../krrood/krrood-symbolic-math/src/krrood/symbolic_math/exceptions.py#L278-L279) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
