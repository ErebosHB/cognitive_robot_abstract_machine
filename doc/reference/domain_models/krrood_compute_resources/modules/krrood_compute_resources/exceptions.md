[Master Index](../../../../README.md) / [Package Guide (`domain_models/krrood_compute_resources`)](../../README.md)

# Module `krrood_compute_resources.exceptions`

- **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py) (104 lines)
- **Package / Subpackage:** `domain_models/krrood_compute_resources`
- **Definitions:** 4 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines the structured `DataclassException` hierarchy for `krrood_compute_resources`: `MissingMemoryFieldError` (`LookupError`) for missing Linux `/proc` fields, `EmptyMachineDivisionError` (`ValueError`) and `MissingGraphicsProcessorError` (`LookupError`) for invalid `MachineDivision` configurations, and `NotEnoughMemoryForWorkers` for undersized `WorkerPool` budgets. Each exception carries diagnostic fields and implements `error_message` and `suggest_correction`.

> **Module docstring:** Exceptions of the compute resources model.

## Contents

- **Classes:** [`MissingMemoryFieldError`](#class-missingmemoryfielderror) (2 methods), [`EmptyMachineDivisionError`](#class-emptymachinedivisionerror) (2 methods), [`MissingGraphicsProcessorError`](#class-missinggraphicsprocessorerror) (2 methods), [`NotEnoughMemoryForWorkers`](#class-notenoughmemoryforworkers) (2 methods)

## Classes

### Class `MissingMemoryFieldError`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L16-L35`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L16-L35) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Exception raised when a Linux memory file lacks a field that is read from it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `memory_file` | `str` | *(required)* | The memory file that was read. |
| `memory_field` | `str` | *(required)* | The memory field that was not found in it. |

#### `MissingMemoryFieldError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L31-L32`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L31-L32) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingMemoryFieldError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L34-L35`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L34-L35) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyMachineDivisionError`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L42-L51`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L42-L51) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when a machine is divided into no shares at all.

#### `EmptyMachineDivisionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L47-L48`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L47-L48) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyMachineDivisionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L50-L51`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L50-L51) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingGraphicsProcessorError`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L55-L75`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L55-L75) | **Bases:** `DataclassException`, `LookupError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when shares of the GPU are asked of a machine without one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `graphics_processor_shares` | `int` | *(required)* | The number of shares of the GPU that were asked for. |

#### `MissingGraphicsProcessorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L65-L69`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L65-L69) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingGraphicsProcessorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L71-L75`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L71-L75) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NotEnoughMemoryForWorkers`

**Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L82-L104`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L82-L104) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when not even one worker of a pool fits into the free memory.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `memory_per_worker` | `int` | *(required)* | How many bytes each worker needs. |
| `free_bytes` | `int` | *(required)* | How many bytes the workers may use. |

#### `NotEnoughMemoryForWorkers.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L97-L101`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L97-L101) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotEnoughMemoryForWorkers.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py:L103-L104`](../../../../../../domain_models/krrood_compute_resources/src/krrood_compute_resources/exceptions.py#L103-L104) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
