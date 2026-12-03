[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.exceptions`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py) (103 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Declares structured `DataclassException` subclasses for `krrood-code-generation`: `FunctionMissingAnnotationsError` (missing parameter or return annotation during callable inspection), `ObjectNotSerializableError` (unsupported value type during constructor source serialization), and `NoApplicableSourceEmitterError` (no matching `SourceEmitter` found in a family).

> **Module docstring:** Exceptions raised by the code-generation package.

## Contents

- **Classes:** [`FunctionMissingAnnotationsError`](#class-functionmissingannotationserror) (2 methods), [`ObjectNotSerializableError`](#class-objectnotserializableerror) (2 methods), [`NoApplicableSourceEmitterError`](#class-noapplicablesourceemittererror) (2 methods)

## Classes

### Class `FunctionMissingAnnotationsError`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L17-L45`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L17-L45) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 5 test

Raised when a callable lacks a type annotation required for generation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `function` | `Callable` | *(required)* | The callable that is missing an annotation. |
| `missing_parameter_name` | `str \| None` | `None` | The parameter whose annotation is missing, or `None` when the return annotation is the one missing. |

#### `FunctionMissingAnnotationsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L33-L42`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L33-L42) (10 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FunctionMissingAnnotationsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L44-L45`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L44-L45) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ObjectNotSerializableError`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L49-L75`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L49-L75) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 5 test

Raised when an object, or one of its field values, has no constructor-source form.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` | *(required)* | The value that could not be serialized. |
| `supported_types` | `tuple[type, ...]` | *(required)* | The scalar types the serializer supports, besides `None` and nested dataclasses. |

#### `ObjectNotSerializableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L64-L72`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L64-L72) (9 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`, `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ObjectNotSerializableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L74-L75`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L74-L75) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoApplicableSourceEmitterError`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L79-L103`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L79-L103) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when no emitter of a source-emitter family can rebuild a subject.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `subject` | `Any` | *(required)* | The object no emitter of the family applies to. |
| `family` | `type` | *(required)* | The family of source emitters that was searched. |

#### `NoApplicableSourceEmitterError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L94-L98`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L94-L98) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoApplicableSourceEmitterError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py:L100-L103`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/exceptions.py#L100-L103) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
