[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.lambda_function`

- **Source:** [`robokudo/src/robokudo/annotators/lambda_function.py`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py) (89 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `LambdaFunctionAnnotator`, a lightweight utility behavior-tree annotator that invokes an arbitrary user-configured Python callable (`func`) with `func_args` and `func_kwargs` during pipeline execution.

> **Module docstring:** Lambda function annotator for RoboKudo.

This module provides an annotator for executing arbitrary functions.
It supports:

* Dynamic function execution
* Custom function arguments
* Flexible parameter passing
* Generic function handling

The module is used for:

* Custom processing
* Dynamic behavior
* Testing and debugging
* Quick prototyping

## Contents

- **Classes:** [`LambdaFunctionAnnotator`](#class-lambdafunctionannotator) (2 methods), [`LambdaFunctionAnnotator.Descriptor`](#class-lambdafunctionannotatordescriptor) (0 methods), [`LambdaFunctionAnnotator.Descriptor.Parameters`](#class-lambdafunctionannotatordescriptorparameters) (1 methods)

## Classes

### Class `LambdaFunctionAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/lambda_function.py:L28-L89`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py#L28-L89) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 0 test

Annotator for executing arbitrary functions.

This annotator executes a provided function with configurable arguments, allowing
for dynamic behavior definition without creating new annotator classes.

#### `LambdaFunctionAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/lambda_function.py:L58-L70`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py#L58-L70) (13 LOC)

```python
def __init__(self, name: str='LambdaFunctionAnnotator', descriptor: LambdaFunctionAnnotator.Descriptor | None=None)
```

**Explanation:** Initialize the lambda function annotator.

**Parameters:**
- `name`: `str` = `'LambdaFunctionAnnotator'` — Annotator name
- `descriptor`: `LambdaFunctionAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `LambdaFunctionAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/lambda_function.py:L72-L89`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py#L72-L89) (18 LOC)

```python
def update(self) -> Status
```

**Explanation:** Execute the configured function.

The function is called with the annotator instance as first argument, followed
by any configured positional and keyword arguments.

**Returns:** `Status` — SUCCESS status

**Implementation Details:**
- Key calls: `func`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `LambdaFunctionAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/lambda_function.py:L36-L56`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py#L36-L56) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for lambda function annotator.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LambdaFunctionAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/lambda_function.py:L41-L53`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py#L41-L53) | **Class references:** 1 prod, 0 test

Parameter container for function configuration.

#### `LambdaFunctionAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/lambda_function.py:L50-L53`](../../../../../../robokudo/src/robokudo/annotators/lambda_function.py#L50-L53) (4 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes parameters for `LambdaFunctionAnnotator`, setting `func`, `func_args`, and `func_kwargs` to `None` so pipeline descriptors can attach arbitrary inline callbacks.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.func`, `self.func_args`, `self.func_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
