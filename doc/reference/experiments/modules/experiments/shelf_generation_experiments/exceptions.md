[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.shelf_generation_experiments.exceptions`

- **Source:** [`experiments/src/experiments/shelf_generation_experiments/exceptions.py`](../../../../../../experiments/src/experiments/shelf_generation_experiments/exceptions.py) (21 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Declares `PathError`, a `DataclassException` raised when a required mesh directory path passed to `RelationalCircuitExperimentObject2D.spawn` is `None` or does not exist on disk.

## Contents

- **Classes:** [`PathError`](#class-patherror) (2 methods)

## Classes

### Class `PathError`

**Source:** [`experiments/src/experiments/shelf_generation_experiments/exceptions.py:L10-L21`](../../../../../../experiments/src/experiments/shelf_generation_experiments/exceptions.py#L10-L21) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when a given path is either None or invalid.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path \| None` | *(required)* |  |

#### `PathError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/exceptions.py:L17-L18`](../../../../../../experiments/src/experiments/shelf_generation_experiments/exceptions.py#L17-L18) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PathError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/shelf_generation_experiments/exceptions.py:L20-L21`](../../../../../../experiments/src/experiments/shelf_generation_experiments/exceptions.py#L20-L21) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
