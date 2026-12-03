[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.circuit_learning.exceptions`

- **Source:** [`experiments/src/experiments/circuit_learning/exceptions.py`](../../../../../../experiments/src/experiments/circuit_learning/exceptions.py) (37 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Declares `NoShareForRunError`, a `DataclassException` and `RuntimeError` raised by `BenchmarkRunner.run_pending` when scheduled `BenchmarkRun` configurations require a device (GPU or CPU) for which no `MachineShare` is configured in `MachineDivision`.

> **Module docstring:** Exceptions of the circuit learning benchmark.

## Contents

- **Classes:** [`NoShareForRunError`](#class-noshareforrunerror) (2 methods)

## Classes

### Class `NoShareForRunError`

**Source:** [`experiments/src/experiments/circuit_learning/exceptions.py:L18-L37`](../../../../../../experiments/src/experiments/circuit_learning/exceptions.py#L18-L37) | **Bases:** `DataclassException`, `RuntimeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when a run needs a kind of share of the machine of which the
benchmark has none, so it could never start.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `runs` | `list[BenchmarkRun]` | *(required)* | The runs that could never start. |

#### `NoShareForRunError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/exceptions.py:L29-L31`](../../../../../../experiments/src/experiments/circuit_learning/exceptions.py#L29-L31) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoShareForRunError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/circuit_learning/exceptions.py:L33-L37`](../../../../../../experiments/src/experiments/circuit_learning/exceptions.py#L33-L37) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
